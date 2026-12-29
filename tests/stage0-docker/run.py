"""Bounded local-only Docker test. Secrets cross stdin, never arguments or logs."""
import argparse
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import uuid

ROOT = Path(__file__).resolve().parent


class Failure(Exception):
    def __init__(self, message, stderr=''):
        super().__init__(message)
        self.stderr = stderr


def safe_diagnostic(stderr):
    # Never display arbitrary subprocess output, even with a plausible prefix.
    labels = {'PermissionError', 'HTTPError', 'URLError', 'TimeoutExpired',
              'AssertionError', 'KeyError', 'FileNotFoundError',
              'schema version', 'exact profile scope', 'false applied acknowledgement',
              'Hub did not become ready', 'credential in CLI output', 'health check',
              'invite replay', 'unassigned profile leaked', 'dedicated device scope',
              'policy update revision', 'B changed with A', 'A update absent',
              'offline failure not reported', 'offline cached profile missing',
              'offline revision changed', 'parent unexpectedly enrolled',
              'revocation not observed'}
    labels.update('unexpected account command exit: ' + user for user in ('parent', 'a', 'b'))
    return next((label for label in labels if stderr.strip() == 'CHECK FAILED: ' + label),
                'details withheld')


def command(args, *, timeout=30, input=None, env=None):
    process = subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, text=True, env=env,
                               start_new_session=True)
    try:
        out, err = process.communicate(input, timeout=timeout)
    except BaseException:
        # Kill this CLI process group, never other Docker processes. The daemon
        # may still be doing work: callers must preserve resources on uncertainty.
        os.killpg(process.pid, signal.SIGKILL)
        process.communicate(timeout=2)
        raise Failure('command interrupted or timed out; daemon outcome uncertain') from None
    if process.returncode:
        raise Failure(f'command failed (exit {process.returncode}); output withheld to protect credentials', err)
    return out.strip()


def project_name():
    return 'omanest-s0-' + uuid.uuid4().hex[:12]


def finish(compose, *, success):
    try:
        if success:
            compose('down', '--volumes', '--timeout', '5', timeout=30)
        else:
            compose('stop', '--timeout', '5', timeout=20)
        return True
    except Failure:
        return False


def source(path, required):
    path = Path(path).resolve(strict=True)
    for name in required:
        if not (path / name).is_file():
            raise Failure(f'missing source file: {name}')
    revision = command(['git', '-C', str(path), 'rev-parse', 'HEAD'])
    if command(['git', '-C', str(path), 'status', '--porcelain']):
        raise Failure('source checkout must be clean for reproducibility')
    return str(path), revision


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--hub-source', required=True)
    parser.add_argument('--client-source', required=True)
    args = parser.parse_args()
    os.umask(0o077)
    hub, hub_rev = source(args.hub_source, ['Dockerfile', 'go.mod', 'hub.go'])
    client, client_rev = source(args.client_source, ['Cargo.toml', 'Cargo.lock'])
    # Freeze a local endpoint; never honor a remote DOCKER_HOST or context.
    context = command(['docker', 'context', 'show'])
    contexts = json.loads(command(['docker', 'context', 'inspect', context]))
    endpoint = contexts[0]['Endpoints']['docker']['Host']
    if not endpoint.startswith('unix://') or os.environ.get('DOCKER_HOST'):
        raise Failure('select a local Unix-socket Docker context and unset DOCKER_HOST')
    env = dict(os.environ, HUB_SOURCE=hub, CLIENT_SOURCE=client)
    for key in ('DOCKER_CONTEXT', 'DOCKER_HOST', 'COMPOSE_FILE', 'COMPOSE_PROJECT_NAME',
                'COMPOSE_PROFILES', 'COMPOSE_ENV_FILES'):
        env.pop(key, None)
    docker = ['docker', '--host', endpoint]
    info = command(docker + ['info', '--format', '{{.OSType}} {{.Architecture}}'], env=env, timeout=15)
    if not info.startswith('linux '):
        raise Failure('Linux containers required')
    project = project_name()
    scratch = Path.home() / '.hermes' / 'cache' / 'scratch'
    scratch.mkdir(mode=0o700, parents=True, exist_ok=True)
    evidence = Path(tempfile.mkdtemp(prefix=project + '-', dir=scratch))
    base = docker + ['compose', '--env-file', '/dev/null', '-p', project, '-f', str(ROOT / 'compose.json')]
    def compose(*words, **kwargs):
        return command(base + list(words), env=env, **kwargs)
    record = dict(project=project, endpoint=endpoint, hubSource=hub, clientSource=client,
                  hubRevision=hub_rev, clientRevision=client_rev, daemon=info)
    (evidence / 'run.json').write_text(json.dumps(record, indent=2) + '\n')
    print(f'Project: {project}\nPrivate diagnostic record: {evidence}\nDaemon: {info}', flush=True)
    success = False
    stage = 'compose config'
    try:
        compose('config', '--quiet')
        stage = 'build'
        print('Building the two services (15 minute bound)...', flush=True)
        compose('build', timeout=900)
        stage = 'start'
        compose('up', '-d', '--no-build', timeout=60)
        stage = 'runtime topology'
        ids = compose('ps', '-q').splitlines()
        if len(ids) != 2:
            raise Failure('expected exactly two running services')
        inspections = json.loads(command(docker + ['inspect', *ids], env=env))
        for item in inspections:
            host = item['HostConfig']
            if host['Privileged'] or host['PortBindings'] or any(m['Type'] != 'volume' for m in item['Mounts']):
                raise Failure('unsafe runtime topology')
            networks = list(item['NetworkSettings']['Networks'])
            if networks != [project + '_test']:
                raise Failure('unexpected network attachment')
        network = json.loads(command(docker + ['network', 'inspect', project + '_test'], env=env))[0]
        if not network['Internal']:
            raise Failure('network is not internal')
        record['images'] = {i['Config']['Labels']['com.docker.compose.service']: i['Image'] for i in inspections}
        (evidence / 'run.json').write_text(json.dumps(record, indent=2) + '\n')
        stage = 'Hub key'
        key = compose('exec', '-T', 'hub', '/hub', 'key')
        def scenario(phase):
            try:
                result = compose('exec', '-T', '--user', '0:0', 'desktop',
                                 'python3', '/harness/scenario.py', phase,
                                 input=key + '\n', timeout=90)
            except Failure as error:
                raise Failure(str(error) + '; ' + safe_diagnostic(error.stderr)) from None
            # Only allow known success lines onto the host terminal.
            if result != 'PASS ' + phase:
                raise Failure('unexpected scenario output (withheld)')
            print(result, flush=True)
        stage = 'online'
        scenario('online')
        stage = 'stop Hub'
        compose('stop', '--timeout', '5', 'hub', timeout=20)
        stage = 'offline'
        scenario('offline')
        stage = 'restart Hub'
        compose('start', 'hub', timeout=30)
        stage = 'reconnect and revoke'
        scenario('reconnect')
        success = True
    except (Failure, OSError, ValueError) as error:
        print(f'FAIL {stage}: {error}', file=sys.stderr, flush=True)
    finally:
        cleaned = finish(compose, success=success)
        record.update(success=success, cleanupConfirmed=cleaned, lastStage=stage)
        (evidence / 'run.json').write_text(json.dumps(record, indent=2) + '\n')
        if not success or not cleaned:
            print(f'PRESERVED/UNCERTAIN project {project}; do not share its volumes. See {evidence}/run.json.', file=sys.stderr)
    if not success or not cleaned:
        return 1
    print('PASS runtime smoke; project containers, network and volumes removed')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (Failure, OSError, ValueError) as error:
        print(f'FAIL preflight: {error}', file=sys.stderr)
        sys.exit(1)
