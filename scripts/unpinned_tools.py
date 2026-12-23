"""unpinned_tools.py - tool invocations without an exact version."""
import re

CALL = re.compile(r"\b(uvx|pipx run)\s+(?:--\S+\s+)*([A-Za-z0-9_.\-]+)(@\S+|==\S+)?")

def unpinned(text):
    return [m[2] for m in CALL.finditer(text) if not m[3]]

if __name__ == "__main__":
    print(unpinned("uvx ruff@0.14.0 check\npipx run cowsay hello\n"))
