#!/usr/bin/env python3
"""Tests for .claude/tools/require-routine-completion.sh."""
import json
import os
import shutil
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

SCRIPT_SRC = Path(__file__).resolve().with_name("require-routine-completion.sh")


class RequireRoutineCompletionTests(unittest.TestCase):
    def _init_repo(self, td: str) -> tuple[Path, Path]:
        repo = Path(td)
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        tools = repo / ".claude/tools"
        tools.mkdir(parents=True, exist_ok=True)
        script = tools / "require-routine-completion.sh"
        shutil.copy2(SCRIPT_SRC, script)
        script.chmod(0o755)
        return repo, script

    def test_unarmed_exits_zero(self):
        with tempfile.TemporaryDirectory() as td:
            repo, script = self._init_repo(td)
            res = subprocess.run([str(script)], cwd=repo, capture_output=True, text=True)
            self.assertEqual(res.returncode, 0)

    def test_arm_blocks_until_fresh_proof_written(self):
        with tempfile.TemporaryDirectory() as td:
            repo, script = self._init_repo(td)
            proof = repo / "reports/mindmap-pass/2026-12-13-page12-handoff.md"
            proof.parent.mkdir(parents=True, exist_ok=True)
            proof.write_text("stale proof\n")
            stale_ts = time.time() - 60
            os.utime(proof, (stale_ts, stale_ts))

            arm = subprocess.run(
                [str(script), "arm", "page-1-2-no-clicks-pass-auto", "reports/mindmap-pass/2026-12-13-page12-handoff.md", "run handoff"],
                cwd=repo,
                capture_output=True,
                text=True,
            )
            self.assertEqual(arm.returncode, 0, arm.stderr)

            blocked = subprocess.run([str(script)], cwd=repo, capture_output=True, text=True)
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("refusal 1/3", blocked.stderr)

            time.sleep(0.02)
            proof.write_text("# Fresh chart\n")
            allowed = subprocess.run([str(script)], cwd=repo, capture_output=True, text=True)
            self.assertEqual(allowed.returncode, 0, allowed.stderr)

    def test_releases_after_three_refusals(self):
        with tempfile.TemporaryDirectory() as td:
            repo, script = self._init_repo(td)
            subprocess.run(
                [str(script), "arm", "page-1-2-no-clicks-pass-auto", "reports/mindmap-pass/missing.md", "run handoff"],
                cwd=repo,
                check=True,
                capture_output=True,
            )
            for idx in (1, 2, 3):
                r = subprocess.run([str(script)], cwd=repo, capture_output=True, text=True)
                self.assertEqual(r.returncode, 2)
                self.assertIn(f"refusal {idx}/3", r.stderr)
            final = subprocess.run([str(script)], cwd=repo, capture_output=True, text=True)
            self.assertEqual(final.returncode, 0)
            self.assertIn("still missing after 3 refusals", final.stderr)

    def test_settings_json_wires_stop_hook(self):
        settings = json.loads((SCRIPT_SRC.parents[1] / "settings.json").read_text())
        stop_cmds = [
            h.get("command", "")
            for entry in settings.get("hooks", {}).get("Stop", [])
            for h in entry.get("hooks", [])
        ]
        self.assertTrue(any("require-routine-completion.sh" in c for c in stop_cmds))


if __name__ == "__main__":
    unittest.main()
