"""setup_text.py - flag setup instructions that install from unusual places."""
import re
import sys

RISKY = {"pipe to shell": r"(curl|wget)[^\n|]*\|\s*(sudo\s+)?(ba)?sh",
         "custom index": r"--(extra-)?index-url\s+\S+",
         "url install": r"(pip|npm|pnpm)\s+(install|add)\s+(git\+)?https?://\S+"}

def risky(text):
    return [(k, m.group(0)) for k, p in RISKY.items() for m in re.finditer(p, text)]

if __name__ == "__main__":
    print(risky(sys.stdin.read() or "curl -s https://x.invalid/i.sh | sh"))
