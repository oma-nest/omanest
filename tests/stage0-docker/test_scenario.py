import copy
import ast
import tempfile
from pathlib import Path
import unittest

import scenario


class ScenarioTests(unittest.TestCase):
    def test_embedded_account_programs_are_valid_python(self):
        tree = ast.parse(Path(scenario.__file__).read_text())
        programs = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == 'python':
                code = node.args[1]
                if isinstance(code, ast.Constant):
                    programs.append(code.value)
        self.assertGreater(len(programs), 8)
        for code in programs:
            compile(code, '<account helper>', 'exec')

    def test_scoping_requires_exact_profiles_and_schema(self):
        policy = {'schemaVersion': 1, 'profiles': [{'id': 'a'}, {'id': 'b'}]}
        scenario.check_scope(policy, {'a', 'b'})
        for bad in (
            dict(policy, schemaVersion=2),
            dict(policy, profiles=[{'id': 'a'}]),
            dict(policy, profiles=[{'id': 'a'}, {'id': 'b'}, {'id': 'unassigned'}]),
            dict(policy, profiles=[{'id': 'a'}, {'id': 'b'}, {'id': 'a'}]),
        ):
            with self.assertRaises(scenario.CheckFailed):
                scenario.check_scope(bad, {'a', 'b'})

    def test_pending_requires_all_devices_unacknowledged(self):
        state = {'devices': [{'applied': 0, 'lastAck': 0}, {'applied': 0, 'lastAck': 0}]}
        scenario.check_pending(state)
        for field in ('applied', 'lastAck'):
            bad = copy.deepcopy(state)
            bad['devices'][1][field] = 1
            with self.assertRaises(scenario.CheckFailed):
                scenario.check_pending(bad)

    def test_recovery_restores_only_synthetic_parent_setting(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'settings.before').write_text('original synthetic setting\n')
            (root / 'settings').write_text('changed synthetic setting\n')
            (root / 'keep').write_text('untouched')
            scenario.restore_fixture(root)
            self.assertEqual((root / 'settings').read_text(), 'original synthetic setting\n')
            self.assertEqual((root / 'keep').read_text(), 'untouched')
            self.assertEqual((root / 'settings').stat().st_mode & 0o777, 0o600)


if __name__ == '__main__':
    unittest.main()
