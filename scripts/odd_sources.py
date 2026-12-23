"""odd_sources.py - dependencies that do not come from a registry version."""
import json
import re
import sys

ODD = re.compile(r"^(git|http|file:|github:|[\w-]+/[\w.-]+(#|$))")

def odd(manifest):
    out = {}
    for section in ("dependencies", "devDependencies", "optionalDependencies"):
        for name, spec in manifest.get(section, {}).items():
            if ODD.match(spec):
                out[name] = spec
    return out

if __name__ == "__main__":
    text = sys.stdin.read() or '{"dependencies": {"a": "^1.0.0", "b": "github:x/y"}}'
    print(odd(json.loads(text)))
