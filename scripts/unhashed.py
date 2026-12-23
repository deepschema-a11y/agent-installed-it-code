"""unhashed.py - requirement lines that lack a hash."""
import re
import sys

def unhashed(text):
    joined = re.sub(r"\\\s*\n\s*", " ", text)
    return [l.split()[0] for l in joined.splitlines()
            if l.strip() and not l.startswith(("#", "-")) and "--hash=" not in l]

if __name__ == "__main__":
    sample = "a==1.0 \\\n    --hash=sha256:00\nb>=2\n"
    print(unhashed(sys.stdin.read() or sample))
