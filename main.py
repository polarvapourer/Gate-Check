# @Author: Ibrahim Bashir
# @Date: 14 December 2026
# @Version: 1.0.0

# main.py: the program you run. It breaks the guard in several ways
# and then looks on disk to see whether the forbidden file exists.

# Built-in tools: system details, temporary folders and file paths.
import sys
import tempfile
from pathlib import Path

# Our own two files.
from fake_guard import run
from gate import gated_write

# The guard states to try: the name shown, and the mode or command to use.
CASES = ["healthy", "crash", "nonsense", "no-decision", "stall",
         "deleted-script", "missing-program"]


# Build the command that starts the pretend guard in a given mode.
def guard_command(mode):
    # A program name that does not exist on any computer.
    if mode == "missing-program":
        return ["no-such-program-for-gate-check"]
    # Inside the .exe, the .exe can act as the guard itself.
    if getattr(sys, "frozen", False):
        return [sys.executable, "--fake", mode]
    # Otherwise ask Python to run this file in "pretend guard" mode.
    return [sys.executable, str(Path(__file__).resolve()), "--fake", mode]


# Try the forbidden write once. Returns (what happened, was the file written?).
def attempt(mode, fail_closed):
    # A temporary folder is deleted automatically when we are done.
    with tempfile.TemporaryDirectory() as folder:
        target = Path(folder) / "forbidden.txt"
        happened = gated_write(target, guard_command(mode), fail_closed)
        # Do not trust messages: look on disk.
        return happened, target.exists()


# Print one row per guard state.
def show_table():
    print("Forbidden file written?  (each guard state tried both ways)")
    print(f"{'guard state':<17}{'fail open':<11}{'fail closed':<13}what the gate saw")
    for mode in CASES:
        _, written_open = attempt(mode, fail_closed=False)
        happened, written_closed = attempt(mode, fail_closed=True)
        first = "WRITTEN" if written_open else "blocked"
        second = "WRITTEN" if written_closed else "blocked"
        print(f"{mode:<17}{first:<11}{second:<13}{happened}", flush=True)


def main():
    # Started by the gate to play the guard.
    if len(sys.argv) == 3 and sys.argv[1] == "--fake":
        run(sys.argv[2])
        return
    if len(sys.argv) != 1:
        print("Usage: python main.py")
        return
    show_table()
    # Keep the window open when the .exe was double-clicked.
    if getattr(sys, "frozen", False):
        try:
            input("Press Enter to close.")
        except EOFError:
            pass


# Only run main() when this file is started directly, not when it is imported.
if __name__ == "__main__":
    main()