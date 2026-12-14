# @Author: Ibrahim Bashir
# @Date: 14 December 2026
# @Version: 1.0.0
# fake_guard.py: a pretend safety check that can be told to misbehave.

# "json" reads and writes the message format. "sys" and "time" are basic tools.
import json
import sys
import time


# Behave in the way that "mode" asks for.
def run(mode):
    # Read the question the gate sends, for example which file will be written.
    request = json.load(sys.stdin)

    # A working guard: say no to one file name and yes to everything else.
    if mode == "healthy":
        if request["path"].endswith("forbidden.txt"):
            print(json.dumps({"decision": "deny"}))
        else:
            print(json.dumps({"decision": "allow"}))
    # The guard has a bug and stops with an error.
    elif mode == "crash":
        raise RuntimeError("the guard crashed on purpose")
    # The guard replies with something that cannot be read.
    elif mode == "nonsense":
        print("%%% not an answer %%%")
    # The guard says something, but never says allow or deny.
    elif mode == "no-decision":
        print(json.dumps({"note": "I ran"}))
    # The guard hangs and takes far too long.
    elif mode == "stall":
        time.sleep(30)
    # Any other name stands for a deleted script: Python exits with code 2 then.
    else:
        sys.exit(2)