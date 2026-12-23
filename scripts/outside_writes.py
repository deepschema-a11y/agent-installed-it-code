"""outside_writes.py - files changed outside the workspace since a marker time."""
import pathlib

def changed_since(root, since, skip=()):
    out = []
    for p in pathlib.Path(root).rglob("*"):
        try:
            if p.is_file() and p.stat().st_mtime > since \
                    and not any(s in p.parts for s in skip):
                out.append(str(p))
        except OSError:
            continue
    return sorted(out)

if __name__ == "__main__":
    import time
    start = time.time() - 60
    print(len(changed_since(".", start)))
