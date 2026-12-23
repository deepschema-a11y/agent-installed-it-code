"""lock_npm.py - names, versions and sources from package-lock.json."""
import json
import sys

def entries(lock):
    for path, info in lock.get("packages", {}).items():
        if path:
            name = info.get("name") or path.split("node_modules/")[-1]
            yield (name, info.get("version", ""), info.get("resolved", ""))

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "package-lock.json"
    try:
        with open(path) as f:
            for row in sorted(entries(json.load(f))):
                print(*row)
    except FileNotFoundError:
        print("no lockfile at", path)
