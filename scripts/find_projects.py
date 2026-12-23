"""find_projects.py - locate manifests and whether a lockfile sits beside them."""
import pathlib

PAIRS = {"package.json": ("package-lock.json", "pnpm-lock.yaml", "yarn.lock"),
         "pyproject.toml": ("uv.lock", "pylock.toml", "poetry.lock"),
         "requirements.in": ("requirements.txt",)}
SKIP = {"node_modules", ".venv", ".git"}

def projects(root="."):
    out = []
    for p in pathlib.Path(root).rglob("*"):
        if p.name in PAIRS and not SKIP & set(p.parts):
            locked = any((p.parent / name).exists() for name in PAIRS[p.name])
            out.append((str(p), locked))
    return sorted(out)

if __name__ == "__main__":
    for path, locked in projects():
        print("locked " if locked else "NO LOCK", path)
