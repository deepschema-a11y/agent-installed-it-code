"""repo_autorun.py - files in a repository that can make tools run commands."""
import pathlib

WATCH = [".claude/settings.json", ".claude/settings.local.json", ".mcp.json",
         ".vscode/tasks.json", ".cursor/mcp.json", ".husky", ".devcontainer",
         ".gemini/settings.json", ".codex"]

def present(root="."):
    return [w for w in WATCH if (pathlib.Path(root) / w).exists()]

if __name__ == "__main__":
    print(present())
