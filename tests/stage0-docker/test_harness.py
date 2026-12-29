import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import threading
import time
import unittest
from unittest.mock import patch

import relay
import run

ROOT = Path(__file__).resolve().parent


class RunnerTests(unittest.TestCase):
    def test_timeout_is_bounded_and_does_not_echo_secrets(self):
        start = time.monotonic()
        with self.assertRaises(run.Failure) as error:
            run.command([sys.executable, '-c',
                         'import time; print("secret", flush=True); time.sleep(30)'],
                        timeout=.1)
        self.assertLess(time.monotonic() - start, 3)
        self.assertNotIn('secret', str(error.exception))

    def test_nonzero_does_not_echo_credentials(self):
        with self.assertRaises(run.Failure) as error:
            run.command([sys.executable, '-c', 'raise SystemExit("secret")'])
        self.assertNotIn('secret', str(error.exception))

    def test_diagnostics_accept_only_declared_safe_labels(self):
        self.assertEqual(run.safe_diagnostic('CHECK FAILED: PermissionError\n'), 'PermissionError')
        self.assertEqual(run.safe_diagnostic('CHECK FAILED: token-secret\n'), 'details withheld')
        self.assertEqual(run.safe_diagnostic('secret\nCHECK FAILED: PermissionError\n'), 'details withheld')

    def test_unique_project_names(self):
        names = {run.project_name() for _ in range(20)}
        self.assertEqual(len(names), 20)
        for name in names:
            self.assertRegex(name, r'^omanest-s0-[a-f0-9]{12}$')

    def test_failure_stops_but_preserves_volumes(self):
        calls = []
        run.finish(lambda *a, **kw: calls.append(a), success=False)
        self.assertEqual(calls, [('stop', '--timeout', '5')])

    def test_uncertain_stop_never_attempts_removal(self):
        calls = []
        def stalled(*args, **kwargs):
            calls.append(args)
            raise run.Failure('timeout')
        self.assertFalse(run.finish(stalled, success=False))
        self.assertEqual(calls, [('stop', '--timeout', '5')])

    def test_success_removes_only_project_resources(self):
        calls = []
        self.assertTrue(run.finish(lambda *a, **kw: calls.append(a), success=True))
        self.assertEqual(calls, [('down', '--volumes', '--timeout', '5')])


class TopologyTests(unittest.TestCase):
    def test_two_services_private_network_and_no_host_mounts(self):
        c = json.loads((ROOT / 'compose.json').read_text())
        self.assertEqual(set(c['services']), {'hub', 'desktop'})
        self.assertEqual(c['networks'], {'test': {'internal': True}})
        for service in c['services'].values():
            self.assertEqual(service['networks'], ['test'])
            self.assertTrue(service['read_only'])
            self.assertEqual(service['cap_drop'], ['ALL'])
            self.assertIn('no-new-privileges:true', service['security_opt'])
            for forbidden in ('ports', 'privileged', 'network_mode', 'devices',
                              'pid', 'ipc', 'container_name', 'platform'):
                self.assertNotIn(forbidden, service)
            for mount in service['volumes']:
                self.assertEqual(mount['type'], 'volume')
                self.assertIn(mount['source'], c['volumes'])
        self.assertIn('HUB_SOURCE', c['services']['hub']['build']['context'])
        self.assertIn('CLIENT_SOURCE', str(c['services']['desktop']['build']))


class RelayTests(unittest.TestCase):
    def test_only_fixed_loopback_listener_and_fixed_upstream(self):
        self.assertEqual(relay.LISTEN, ('127.0.0.1', 8787))
        self.assertEqual(relay.UPSTREAM, ('hub', 8787))

    def test_bidirectional_bytes_and_half_close(self):
        listener = socket.socket()
        listener.bind(('127.0.0.1', 0))
        listener.listen(1)
        def upstream():
            conn, _ = listener.accept()
            with conn:
                data = b''
                while chunk := conn.recv(1024):
                    data += chunk
                conn.sendall(b'reply:' + data)
            listener.close()
        worker = threading.Thread(target=upstream, daemon=True)
        worker.start()
        client, server = socket.socketpair()
        client.settimeout(2)
        with patch.object(relay, 'UPSTREAM', listener.getsockname()):
            thread = threading.Thread(target=relay.forward, args=(server,), daemon=True)
            thread.start()
            with client:
                client.sendall(b'synthetic')
                client.shutdown(socket.SHUT_WR)
                self.assertEqual(client.recv(1024), b'reply:synthetic')
            thread.join(2)
        worker.join(2)
        self.assertFalse(thread.is_alive())

    def test_upstream_failure_closes_without_fake_response(self):
        client, server = socket.socketpair()
        client.settimeout(1)
        with patch('relay.socket.create_connection', side_effect=OSError('offline')):
            relay.forward(server)
        with client:
            self.assertEqual(client.recv(1024), b'')


if __name__ == '__main__':
    unittest.main()
