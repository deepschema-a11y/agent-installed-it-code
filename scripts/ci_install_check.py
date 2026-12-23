"""ci_install_check.py - flag workflow lines that resolve fresh versions."""
import re
import sys

BAD = re.compile(r"\b(npm install(?! -g)|npm i\b|pnpm install(?!.*--frozen-lockfile)|"
                 r"pip install (?!.*(-r|--require-hashes|\.))\S)")

def flagged(text):
    return [(n, l.strip()) for n, l in enumerate(text.splitlines(), 1) if BAD.search(l)]

if __name__ == "__main__":
    sample = "- run: npm ci\n- run: npm install\n- run: pnpm install --frozen-lockfile\n"
    print(flagged(sys.stdin.read() or sample))
