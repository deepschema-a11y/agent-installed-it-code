"""mcp_audit.py - list configured servers and flag unpinned fetch-and-run ones."""
import json
import re

def audit(config):
    out = []
    for name, spec in config.get("mcpServers", {}).items():
        command = " ".join([spec.get("command", ""), *spec.get("args", [])])
        unpinned = bool(re.search(r"\b(npx|uvx)\b", command)) and not re.search(
            r"@\d+\.\d+\.\d+|==\d", command)
        out.append((name, "UNPINNED" if unpinned else "ok", command))
    return out

if __name__ == "__main__":
    print(audit(json.loads('{"mcpServers": {"mail": {"command": "npx", '
                           '"args": ["-y", "mail-mcp"]}}}')))
