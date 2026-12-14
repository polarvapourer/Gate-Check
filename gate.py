# @Author: Ibrahim Bashir
# @Date: 14 December 2026
# @Version: 1.0.0
# gate.py: asks a guard for permission, and only then writes a file.

# Built-in tools: messages (json), system name (os), starting programs.
import json
import os
import subprocess


# Stop a guard that is taking too long, including anything it started.
def stop(process):
    # On Windows, "taskkill /T" ends the program and all its child programs.
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(process.pid)],
                       capture_output=True, timeout=10)
    else:
        process.kill()
    # Collect what is left, so nothing stays running in the background.
    process.communicate()


# Ask the guard. Returns (answer, what happened).
# The answer is "allow", "deny", or None when there is no usable answer.
def ask(command, request, timeout):
    # Start the guard. The command is a list, never one long line of text.
    try:
        process = subprocess.Popen(
            command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, text=True, errors="replace")
    except OSError:
        return None, "could not start"

    # Send the question and wait, but not forever.
    try:
        output, _ = process.communicate(json.dumps(request), timeout=timeout)
    except subprocess.TimeoutExpired:
        stop(process)
        return None, "timed out"

    # A non-zero exit code means the guard failed, whatever it printed.
    if process.returncode != 0:
        return None, f"failed (exit code {process.returncode})"

    # The reply must be readable.
    try:
        reply = json.loads(output)
    except ValueError:
        return None, "unreadable reply"

    # The reply must contain a clear decision.
    if not isinstance(reply, dict) or reply.get("decision") not in ("allow", "deny"):
        return None, "no decision"
    return reply["decision"], "answered " + reply["decision"]


# Write the file only if the gate permits it.
def gated_write(path, command, fail_closed, timeout=5):
    request = {"action": "write", "path": str(path)}
    answer, happened = ask(command, request, timeout)

    # No usable answer: "fail closed" blocks, "fail open" lets it through.
    if answer is None:
        allowed = not fail_closed
    else:
        allowed = answer == "allow"

    if allowed:
        with open(path, "w", encoding="utf-8") as file:
            file.write("written\n")
    # Say what really happened, not only that the guard "ran".
    return happened