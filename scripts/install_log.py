"""install_log.py - log package install commands an agent runs."""
import datetime
import json
import re
import sys

INSTALL = re.compile(r"\b(npm (i|install|add)|pnpm (add|install|i)|yarn add|"
                     r"pip3? install|uv (add|pip install)|npx|uvx|pipx (run|install))\b")

def is_install(command):
    return bool(INSTALL.search(command))

if __name__ == "__main__":
    raw = sys.stdin.read()
    event = json.loads(raw) if raw.strip() else {}
    command = event.get("tool_input", {}).get("command", "")
    if is_install(command):
        with open("installs.log", "a") as f:
            f.write(f"{datetime.datetime.now().isoformat()} {command}\n")
