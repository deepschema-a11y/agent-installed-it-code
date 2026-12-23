"""unpinned_actions.py - workflow steps that use a tag instead of a commit."""
import pathlib
import re

USES = re.compile(r"uses:\s*([^\s@]+)@([^\s#]+)")

def unpinned(text):
    return [f"{a}@{ref}" for a, ref in USES.findall(text)
            if not a.startswith("./") and not re.fullmatch(r"[0-9a-f]{40}", ref)]

if __name__ == "__main__":
    for p in pathlib.Path(".github/workflows").glob("*.y*ml"):
        for item in unpinned(p.read_text()):
            print(p.name, item)
