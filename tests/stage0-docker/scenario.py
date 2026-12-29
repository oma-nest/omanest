"""Synthetic container checks; never claim desktop enforcement or OS login testing."""
import json
import os
from pathlib import Path
import pwd
import subprocess
import sys
import time
from urllib import request

HTTP = request.build_opener(request.ProxyHandler({}))
KEY = ''
SECRETS = []


class CheckFailed(Exception):
    pass


def require(condition, label):
    if not condition:
        raise CheckFailed(label)


def check_scope(policy, ids):
    require(policy['schemaVersion'] == 1, 'schema version')
    actual = [p['id'] for p in policy['profiles']]
    require(set(actual) == ids and len(actual) == len(ids), 'exact profile scope')


def check_pending(state):
    require(all(d['applied'] == 0 and d['lastAck'] == 0 for d in state['devices']),
            'false applied acknowledgement')


def restore_fixture(root):
    """Recover only a parent-owned synthetic setting; no production recovery claim."""
    target = root / 'settings'
    target.write_bytes((root / 'settings.before').read_bytes())
    target.chmod(0o600)


def as_user(user, args, *, input='', success=True):
    account = pwd.getpwnam(user)
    env = dict(os.environ, HOME=account.pw_dir,
               OMANEST_STATE_DIR=account.pw_dir + '/client',
               HTTP_PROXY='http://127.0.0.1:1', NO_PROXY='')
    result = subprocess.run(args, input=input, text=True, capture_output=True,
                            user=account.pw_uid, group=account.pw_gid,
                            extra_groups=[], env=env, timeout=12)
    require((result.returncode == 0) == success, 'unexpected account command exit: ' + user)
    return result.stdout + result.stderr


def python(user, code, *, data='', success=True):
    return as_user(user, ['python3', '-c', code], input=data, success=success)


def cli(user, *args, secret='', success=True):
    output = as_user(user, ['omanest', *args], input=secret + '\n', success=success)
    require(not any(s and s in output for s in [KEY, secret, *SECRETS]), 'credential in CLI output')
    return output


def cache(user):
    return python(user, 'import os; from pathlib import Path; '
                  'print(Path(os.environ["OMANEST_STATE_DIR"], "state.json").read_text(), end="")')


def api(route, data=None):
    req = request.Request('http://127.0.0.1:8787/api/' + route,
                          headers={'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json'},
                          data=None if data is None else json.dumps(data).encode())
    with HTTP.open(req, timeout=4) as response:
        return json.load(response)


def ready():
    for _ in range(30):
        try:
            with HTTP.open('http://127.0.0.1:8787/healthz', timeout=1) as response:
                if json.load(response)['status'] == 'ok':
                    return
        except OSError:
            pass
        time.sleep(.2)
    raise CheckFailed('Hub did not become ready')


def metadata(value=None):
    if value is None:
        return json.loads(python('parent', 'from pathlib import Path; '
                                 'print(Path("/state/parent/scenario.json").read_text())'))
    python('parent', 'import sys; from pathlib import Path; '
           'Path("/state/parent/scenario.json").write_text(sys.stdin.read())',
           data=json.dumps(value))


def separation():
    for user, others in [('a', ['b', 'parent']), ('b', ['a', 'parent'])]:
        for other in others:
            # Both read and write must fail with PermissionError (not missing file).
            python(user, f'''from pathlib import Path
p = Path('/state/{other}/private.txt')
for operation in (p.read_text, lambda: p.write_text('tampered')):
    try:
        operation()
    except PermissionError:
        continue
    raise SystemExit(1)
''')
        other = 'b' if user == 'a' else 'a'
        python(user, f'''from pathlib import Path
try:
    Path('/state/{other}/client/state.json').read_bytes()
except PermissionError:
    pass
else:
    raise SystemExit(1)
''')
    for user in ('parent', 'a', 'b'):
        python(user, '''import os
from pathlib import Path
home = Path(os.environ['HOME'])
assert os.getuid() != 0
assert home.stat().st_mode & 0o777 == 0o700
assert (home / 'private.txt').read_text() == 'synthetic private file\\n'
assert (home / 'private.txt').stat().st_mode & 0o777 == 0o600
''')
    for user in ('a', 'b'):
        python(user, '''import os
from pathlib import Path
p = Path(os.environ['OMANEST_STATE_DIR'])
assert p.stat().st_uid == os.getuid() and p.stat().st_mode & 0o777 == 0o700
assert (p / 'state.json').stat().st_uid == os.getuid()
assert (p / 'state.json').stat().st_mode & 0o777 == 0o600
''')


def online():
    ready()
    for user in ('parent', 'a', 'b'):
        python(user, '''import os
from pathlib import Path
os.umask(0o077)
(Path(os.environ['HOME']) / 'private.txt').write_text('synthetic private file\\n')
''')
    python('parent', '''from pathlib import Path
p = Path('/state/parent')
(p / 'settings.before').write_text('original synthetic setting\\n')
(p / 'settings').write_text('changed synthetic setting\\n')
''')
    def profile(name, minutes):
        return api('profiles', dict(name=name, dailyMinutes=minutes, layout='guided',
                                    paused=False, allowedApps=['drawing'], allowedHosts=['school.example']))
    a, b = profile('Synthetic A', 60), profile('Synthetic B', 90)
    profile('Synthetic Unassigned', 30)
    shared = api('devices', dict(name='Synthetic shared desktop', profileIds=[a['id'], b['id']]))
    dedicated = api('devices', dict(name='Synthetic dedicated A', profileIds=[a['id']]))
    for user, device in [('a', shared), ('b', dedicated)]:
        invitation = api('invite', {'id': device['id']})['invite']
        cli(user, 'enroll', secret=invitation)
        require('healthy' in cli(user, 'doctor'), 'health check')
        SECRETS.append(json.loads(cache(user))['credential']['token'])
        # Replay from a fresh parent state, not an already-enrolled directory.
        require('already used' in cli('parent', 'enroll', secret=invitation, success=False), 'invite replay')
    first = json.loads(cache('a'))['policy']
    check_scope(first, {a['id'], b['id']})
    check_scope(json.loads(cache('b'))['policy'], {a['id']})
    require('Synthetic Unassigned' not in cli('a', 'profiles'), 'unassigned profile leaked')
    require('Synthetic B' not in cli('b', 'profiles'), 'dedicated device scope')
    # Update through the real API, then fetch with real client commands.
    a.update(paused=True, dailyMinutes=25)
    api('profiles', a)
    for user in ('a', 'b'):
        cli(user, 'sync')
        require('Revision 2' in cli(user, 'status'), 'policy update revision')
    changed = json.loads(cache('a'))['policy']
    check_scope(changed, {a['id'], b['id']})
    profiles = {p['id']: p for p in changed['profiles']}
    require(profiles[b['id']] == b, 'B changed with A')
    require(profiles[a['id']]['paused'] and profiles[a['id']]['dailyMinutes'] == 25, 'A update absent')
    separation()
    check_pending(api('state'))
    # Store reference bytes within each owning account, not in the parent metadata.
    for user in ('a', 'b'):
        python(user, '''import os
from pathlib import Path
p = Path(os.environ['HOME'])
(p / 'offline-reference').write_bytes((p / 'client/state.json').read_bytes())
''')
    metadata(dict(shared=shared['id'], dedicated=dedicated['id'], a=a['id'], b=b['id']))


def offline():
    for user in ('a', 'b'):
        require('offline' in cli(user, 'sync', success=False).lower(), 'offline failure not reported')
        require('25 min' in cli(user, 'profiles'), 'offline cached profile missing')
        require('Revision 2' in cli(user, 'status'), 'offline revision changed')
        python(user, '''import os
from pathlib import Path
p = Path(os.environ['HOME'])
assert (p / 'offline-reference').read_bytes() == (p / 'client/state.json').read_bytes()
''')
    require('Not enrolled' in cli('parent', 'status'), 'parent unexpectedly enrolled')
    # Runs as the independent, unprivileged parent account while Hub is stopped.
    python('parent', '''import sys
from pathlib import Path
sys.path.insert(0, '/harness')
from scenario import restore_fixture
p = Path('/state/parent')
restore_fixture(p)
assert (p / 'settings').read_bytes() == (p / 'settings.before').read_bytes()
''')
    separation()


def reconnect():
    ready()
    meta = metadata()
    for user in ('a', 'b'):
        cli(user, 'sync')
    check_scope(json.loads(cache('a'))['policy'], {meta['a'], meta['b']})
    check_pending(api('state'))
    api('revoke', {'id': meta['shared']})
    require('revoked' in cli('a', 'sync', success=False).lower(), 'revocation not observed')
    python('a', 'from pathlib import Path; assert not Path("/state/a/client/state.json").exists()')
    cli('a', 'profiles', success=False)
    cli('b', 'sync')
    check_scope(json.loads(cache('b'))['policy'], {meta['a']})
    cli('a', 'enroll', secret=api('invite', {'id': meta['shared']})['invite'])
    check_scope(json.loads(cache('a'))['policy'], {meta['a'], meta['b']})
    check_pending(api('state'))
    separation()


if __name__ == '__main__':
    os.umask(0o077)
    KEY = sys.stdin.readline().strip()
    phase = sys.argv[1]
    try:
        {'online': online, 'offline': offline, 'reconnect': reconnect}[phase]()
        print('PASS ' + phase)
    except Exception as error:
        # No traceback, request, response, token, invitation or cache in logs.
        label = str(error) if isinstance(error, CheckFailed) else type(error).__name__
        print('CHECK FAILED: ' + label, file=sys.stderr)
        sys.exit(1)
