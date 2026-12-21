import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


LAUNCHER = Path(__file__).resolve().parents[1] / "aicommit"


class AicommitTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        root = Path(scratch.name)
        self.repo = root / "repo"
        self.repo.mkdir()
        self.command = root / "aicommit"
        self.command.symlink_to(LAUNCHER)
        self.codex = root / "codex"
        self.env = {
            **os.environ,
            "PATH": f"{root}:{os.environ['PATH']}",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
            "TMPDIR": str(root),
            "NO_COLOR": "1",
        }
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")

    def git(self, *args):
        return subprocess.check_output(
            ["git", *args], cwd=self.repo, env=self.env, text=True
        ).strip()

    def launch(self, fixture, *args):
        self.codex.write_text(f"#!{sys.executable}\n" + fixture)
        self.codex.chmod(0o755)
        return subprocess.run(
            [self.command, *args], cwd=self.repo, env=self.env,
            stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=30,
        )

    def test_help_skips_codex(self):
        result = self.launch("raise SystemExit(99)", "--help")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Usage: aicommit", result.stdout)

    def test_commit_through_installed_link(self):
        (self.repo / "example.txt").write_text("example\n")
        result = self.launch(
            """import subprocess, sys
assert sys.argv[-1] == "add, commit and push changes. Skip the push."
subprocess.run(["git", "add", "example.txt"], check=True)
subprocess.run(["git", "commit", "-qm", "Add example"], check=True)
print('{"type":"turn.completed"}')
""",
            "Skip the push.",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(self.git("show", "HEAD:example.txt"), "example")
        self.assertIn(self.git("rev-parse", "--short", "HEAD"), result.stdout)
        self.assertIn("example.txt", result.stdout)

    def test_changed_working_files_fail_the_run(self):
        for name in ("edited.txt", "deleted.txt", "kept.txt"):
            (self.repo / name).write_text("committed\n")
        self.git("add", ".")
        self.git("commit", "-qm", "Start")
        (self.repo / "edited.txt").write_text("my unsaved work\n")
        result = self.launch(
            """import pathlib, subprocess
subprocess.run(["git", "restore", "edited.txt"], check=True)
pathlib.Path("deleted.txt").unlink()
print('{"type":"turn.completed"}')
"""
        )
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("Working files changed during this run", result.stdout)
        self.assertIn("edited.txt", result.stdout)
        self.assertIn("deleted.txt", result.stdout)
        self.assertNotIn("kept.txt", result.stdout)

    def test_committing_a_deletion_passes(self):
        (self.repo / "old.txt").write_text("old\n")
        self.git("add", ".")
        self.git("commit", "-qm", "Start")
        (self.repo / "old.txt").unlink()
        result = self.launch(
            """import subprocess
subprocess.run(["git", "commit", "-qam", "Remove old"], check=True)
print('{"type":"turn.completed"}')
"""
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_failed_run_preserves_error(self):
        result = self.launch("import sys\nprint('Push failed', file=sys.stderr)\nsys.exit(7)")
        self.assertEqual(result.returncode, 7)
        self.assertIn("Push failed", result.stdout)
        self.assertIn("Session failed", result.stdout)
