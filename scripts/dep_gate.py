"""dep_gate.py - new direct npm dependencies that are not on the approved list."""
import json
import sys

def direct(manifest):
    names = set()
    for k in ("dependencies", "devDependencies", "optionalDependencies"):
        names |= set(manifest.get(k, {}))
    return names

def unapproved(before, after, approved):
    return sorted(direct(after) - direct(before) - set(approved))

if __name__ == "__main__":
    before = {"dependencies": {"react": "19"}}
    after = {"dependencies": {"react": "19", "fastfmt-utils": "1.0.0"}}
    found = unapproved(before, after, approved=["zod"])
    print(found)
    sys.exit(1 if found else 0)
