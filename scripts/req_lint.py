"""req_lint.py - risky lines in a requirements file."""
import re
import sys

def lint(text):
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        l = line.split("#")[0].strip()
        if not l:
            continue
        if l.startswith(("--extra-index-url", "--trusted-host")):
            out.append((n, "unsafe option"))
        elif "://" in l:
            out.append((n, "direct link"))
        elif not l.startswith("-") and "==" not in l:
            out.append((n, "not pinned"))
    return out

if __name__ == "__main__":
    sample = "rich==14.0.0\nrequests>=2\n--extra-index-url https://x.invalid\n"
    print(lint(sys.stdin.read() or sample))
