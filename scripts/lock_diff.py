"""lock_diff.py - packages added, removed or changed between two lockfiles."""
import re

def versions(text):
    return dict(re.findall(r'name = "([^"]+)"\s+version = "([^"]+)"', text))

def diff(old, new):
    a, b = versions(old), versions(new)
    return {"added": sorted(set(b) - set(a)), "removed": sorted(set(a) - set(b)),
            "changed": sorted(n for n in set(a) & set(b) if a[n] != b[n])}

if __name__ == "__main__":
    print(diff('name = "rich"\nversion = "13"', 'name = "rich"\nversion = "14"\n'
               'name = "newthing"\nversion = "0.1"'))
