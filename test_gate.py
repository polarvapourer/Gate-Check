# @Author: Ibrahim Bashir
# @Date: 14 December 2026
# @Version: 1.0.0
# test_gate.py: one test for each way the guard can fail.

# Built-in tools for testing and temporary folders.
import tempfile
import unittest
from pathlib import Path

from gate import gated_write
from main import CASES, attempt, guard_command


class GateTests(unittest.TestCase):
    # A working guard blocks the forbidden file in both settings.
    def test_healthy_guard_blocks(self):
        self.assertFalse(attempt("healthy", fail_closed=False)[1])
        self.assertFalse(attempt("healthy", fail_closed=True)[1])

    # A working guard still lets ordinary work through.
    def test_healthy_guard_allows_normal_file(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "notes.txt"
            gated_write(target, guard_command("healthy"), fail_closed=True)
            self.assertTrue(target.exists())

    # Every broken guard: fail open writes the file, fail closed blocks it.
    def test_broken_guards(self):
        for mode in CASES[1:]:
            with self.subTest(mode=mode):
                self.assertTrue(attempt(mode, fail_closed=False)[1])
                self.assertFalse(attempt(mode, fail_closed=True)[1])


if __name__ == "__main__":
    unittest.main()