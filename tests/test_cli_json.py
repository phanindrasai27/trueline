"""Every verb a script would call has a machine-readable form, and it prints only the object."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

NOTES = {
    "retention.md": "The retention period is 121 days for audit logs. Nothing else is kept that long.",
    "shipping.md": "Shipping within Europe takes four working days by road, and two by air.",
    "billing.md": "Invoices are issued on the first working day of the month and are due in 14 days.",
}


def run_cli(*args, state):
    return subprocess.run(
        [sys.executable, str(ROOT / "trueline"), "--state", str(state), *args],
        capture_output=True, text=True, cwd=str(ROOT))


class EveryVerbSpeaksJson(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        base = Path(self.tmp.name)
        self.notes = base / "notes"
        self.notes.mkdir()
        for name, text in NOTES.items():
            (self.notes / name).write_text(text, encoding="utf-8")
        self.state = base / "state"

    def test_init_prints_one_object_with_the_counts_the_human_output_names(self):
        result = run_cli("init", "--folder", str(self.notes), "--json", state=self.state)
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["documents"], len(NOTES))
        self.assertEqual(payload["k"], 5)   # the same k run --json reports, so recall_at_k reads
        self.assertGreater(payload["questions"], 0)
        self.assertEqual(payload["dev"] + payload["sealed"], payload["questions"])
        self.assertIn("C", payload["arms"])
        self.assertTrue(payload["digest"])

    def test_run_prints_one_object_with_the_arms_and_the_verdict(self):
        run_cli("init", "--folder", str(self.notes), state=self.state)
        result = run_cli("run", "--folder", str(self.notes), "--json", state=self.state)
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["documents"], len(NOTES))
        self.assertIn("C", payload["arms"])
        self.assertIn("verdict", payload)
        self.assertIsInstance(payload["prescription"], list)

    def test_explain_prints_one_object_with_the_cause_and_the_fix(self):
        run_cli("init", "--folder", str(self.notes), state=self.state)
        first = (self.state / "questions.jsonl").read_text(encoding="utf-8").splitlines()[0]
        question_id = json.loads(first)["id"]
        result = run_cli("explain", question_id, "--folder", str(self.notes), "--json",
                         state=self.state)
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["question"], json.loads(first)["question"])
        self.assertIn("cause", payload)
        self.assertIn("fix", payload)
        self.assertIn("baseline", payload)

    def test_a_failure_still_exits_non_zero_and_writes_only_stderr(self):
        missing = Path(self.tmp.name) / "not-there"
        result = run_cli("init", "--folder", str(missing), "--json", state=self.state)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), "")
        self.assertTrue(result.stderr.strip())


if __name__ == "__main__":
    unittest.main()
