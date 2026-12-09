"""Non-destructive checks for the seven-category native RHEL catalog."""
import collections
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from linux_gym import cli, native


class BalancedTraining(unittest.TestCase):
    def test_catalog_balance(self):
        groups = collections.defaultdict(set)
        ids = [t['id'] for t in cli.TASKS]
        self.assertEqual(len(ids), len(set(ids)))
        for task in cli.training_tasks():
            groups[cli.training_category(task)].add(cli.training_family(task))
        self.assertEqual(set(groups), set(cli.TRAINING_CATEGORIES))
        counts = [len(groups[c]) for c in cli.TRAINING_CATEGORIES]
        self.assertGreaterEqual(min(counts), 20)
        self.assertLessEqual(max(counts) - min(counts), 7)

    def test_round_has_one_task_per_category(self):
        with patch.object(cli, 'tools_available', return_value=True):
            for iface, disk in [(None, None), ('enp7s0', '/dev/vdb')]:
                for _ in range(100):
                    selected = cli.choose_tasks(7, False, iface, disk)
                    self.assertEqual([cli.training_category(t) for t in selected],
                                     list(cli.TRAINING_CATEGORIES))
                    self.assertEqual(len({t['id'] for t in selected}), 7)
                    conflicts = [t['conflict'] for t in selected if t.get('conflict')]
                    self.assertEqual(len(conflicts), len(set(conflicts)))
                    if iface is None:
                        self.assertFalse(any(t.get('interface') for t in selected))
                    if disk is None:
                        self.assertFalse(any(t.get('disk') for t in selected))

    def test_no_history_required_and_missing_tools_skipped(self):
        with patch.object(cli, 'tools_available', side_effect=lambda t: t['kind'] != 'native'):
            selected = cli.choose_tasks(7, False)
            self.assertTrue(all(t['kind'] != 'native' for t in selected))

    def test_native_shell_syntax(self):
        values = dict(number=24, expiry='2027-01-01', expiry_days=20819,
                      password='Gym-abc123Aa9', fixture='/opt/gym-rpm',
                      flatpak_fixture='/opt/gym-flatpak-build.sh',
                      iface='enp7s0', disk='/dev/vdb', user='student',
                      target='/tmp/gym/ex01', result='/tmp/gym/results/ex01.txt',
                      network_prepare='true')
        for task in cli.training_tasks():
            if task['kind'] != 'native':
                continue
            for source in [task['setup'], *task['checks']]:
                with self.subTest(task=task['id'], command=source):
                    result = subprocess.run(['bash', '-n', '-c', native.render(source, values)],
                                            capture_output=True, text=True)
                    self.assertEqual(result.returncode, 0, result.stderr)
        subprocess.run(['bash', '-n', str(ROOT / 'fixtures/flatpak/build.sh')], check=True)

    def test_workers_compile(self):
        compile(cli.workbench.WORKER, '<practice worker>', 'exec')

    def test_real_background_worker(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            target = workspace / 'ex01'
            task = cli.workbench.prepare({'target': str(target), 'operation': 'process_start'})
            script = target / 'task101.sh'
            self.assertFalse(cli.workbench.check(task))
            script.chmod(0o755)
            proc = subprocess.Popen([str(script)], start_new_session=True)
            try:
                for _ in range(50):
                    if (target / '.worker.json').exists():
                        break
                    time.sleep(0.05)
                self.assertTrue(cli.workbench.check(task))
            finally:
                cli.workbench.stop_workers(workspace)
                if proc.poll() is None:
                    proc.terminate()
                proc.wait(timeout=5)

    def test_cpu_and_memory_workers(self):
        for operation in ('process_cpu', 'process_memory'):
            with tempfile.TemporaryDirectory() as directory:
                workspace = Path(directory)
                target = workspace / 'ex01'
                try:
                    task = cli.workbench.prepare({'target': str(target), 'operation': operation})
                    answer = target / 'answer.txt'
                    answer.write_text(str(next(w['pid'] for w in task['workers'] if w['pid'] != task['answer_pid'])))
                    self.assertFalse(cli.workbench.check(task))
                    answer.write_text(str(task['answer_pid']))
                    self.assertTrue(cli.workbench.check(task))
                finally:
                    cli.workbench.stop_workers(workspace)


if __name__ == '__main__':
    unittest.main(verbosity=2)
