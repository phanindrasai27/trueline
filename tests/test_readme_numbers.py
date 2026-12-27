"""The front page's numbers are the numbers the commands print.


Every figure on the front page is typed into prose by hand, and prose does not fail when
the code moves. v1.1.0 shipped a page that claimed 56 demo questions where the wheel
people installed produced 25, and a 4.0% recall drop where the command printed 2.0%. The
acceptance suite catches a command that no longer runs; this catches a command that runs
and prints something else.


So this runs the commands a stranger runs first and asserts what they print against what
the page says. No expected number is stored here: the README is the expectation and the
command output is the fact, which means the test can fail in either direction, a page that
drifts from the code and a code change that makes the page wrong.
"""
from __future__ import annotations


import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
DEMO = ROOT / "demo"
TRUELINE = [sys.executable, str(ROOT / "trueline")]


# the commands are the point, so a slow or offline machine fails loudly rather than silently
TIMEOUT = 300




def run(argv: list[str], cwd: Path) -> str:
    """Run one command the page shows, and return what it printed."""
    r = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, timeout=TIMEOUT)
    if r.returncode != 0:
        raise AssertionError(
            f"`{' '.join(argv)}` exited {r.returncode}, so the page's commands do not run:\n"
            f"{r.stdout[-2000:]}\n{r.stderr[-2000:]}"
        )
    return r.stdout




def printed(pattern: str, output: str, command: str) -> str:
    """The one number a command prints for this pattern, or a message naming the command."""
    m = re.search(pattern, output)
    if not m:
        raise AssertionError(f"`{command}` no longer prints anything matching {pattern!r}:\n{output[-2000:]}")
    return m.group(1)




def anchor(pattern: str) -> tuple[re.Match[str], int, str]:
    """Find the README sentence that states a figure, with its line number."""
    for number, line in enumerate(README.read_text(encoding="utf-8").splitlines(), start=1):
        m = re.search(pattern, line)
        if m:
            return m, number, line.strip()
    raise AssertionError(
        f"README.md no longer states the figure this test reads with {pattern!r}. "
        "The page is the expectation, so the sentence has to stay on the page."
    )



