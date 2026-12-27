"""A note with no date of its own is not evidence about recency.


A document's date is either in the document or it is unknown. The file's modification time
is a fact about the checkout, not about the note: a fresh clone changes it, and with it the
digest, so the same content would score differently on two machines that hold the same
notes. These tests pin both halves of that rule: the digest ignores mtimes, and no recency
question is built from, or answered by, a note that carries no date.
"""
from __future__ import annotations


import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
TRUELINE = [sys.executable, str(ROOT / "trueline")]




def init(folder: Path, state: Path) -> subprocess.CompletedProcess:
    return subprocess.run([*TRUELINE, "--state", str(state), "init", "--folder", str(folder)],
                          cwd=ROOT, capture_output=True, text=True)




def documents(state: Path) -> list[dict]:
    return [json.loads(line) for line in
            (state / "corpus" / "documents.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]




def questions(state: Path) -> list[dict]:
    return [json.loads(line) for line in
            (state / "questions.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]

