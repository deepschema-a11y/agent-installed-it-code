"""hooks_list.py - active Git hooks and configured hook paths."""
import pathlib

def active(repo="."):
    hooks = pathlib.Path(repo) / ".git" / "hooks"
    if not hooks.is_dir():
        return []
    return sorted(p.name for p in hooks.iterdir() if p.suffix != ".sample")

if __name__ == "__main__":
    print(active())
