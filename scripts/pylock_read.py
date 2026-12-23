"""pylock_read.py - package names and versions from pylock.toml."""
import re

def packages(text):
    blocks = text.split("[[packages]]")[1:]
    out = []
    for block in blocks:
        name = re.search(r'(?m)^name = "([^"]+)"', block)
        version = re.search(r'(?m)^version = "([^"]+)"', block)
        if name:
            out.append((name[1], version[1] if version else ""))
    return out

if __name__ == "__main__":
    print(packages('lock-version = "1.0"\n[[packages]]\nname = "rich"\nversion = "14.0.0"\n'))
