"""oneoff_guard.py - ask before a fetch-and-run command (pre-tool hook)."""
import json
import re
import sys

ONEOFF = re.compile(r"\b(npx|pnpm dlx|yarn dlx|uvx|pipx run)\b")

def decision(command):
    if not ONEOFF.search(command):
        return None
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "Fetch-and-run is blocked. Ask for the tool "
                                        "to be added as a dependency."}}

if __name__ == "__main__":
    raw = sys.stdin.read()
    command = json.loads(raw)["tool_input"]["command"] if raw.strip() else "npx cowsay"
    result = decision(command)
    if result:
        print(json.dumps(result))
