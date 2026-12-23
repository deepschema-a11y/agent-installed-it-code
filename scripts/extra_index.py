"""extra_index.py - find settings that add a second package index."""
import pathlib
import re

PATTERN = re.compile(r"extra-index-url|extra_index_url|--extra-index")
FILES = ("requirements*.txt", "pip.conf", "Dockerfile*", "*.yml", "*.yaml")

def hits(root="."):
    out = set()
    for pattern in FILES:
        for p in pathlib.Path(root).rglob(pattern):
            if p.is_file() and PATTERN.search(p.read_text(errors="replace")):
                out.add(str(p))
    return sorted(out)

if __name__ == "__main__":
    print(hits())
