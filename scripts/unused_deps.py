"""unused_deps.py - declared npm dependencies never imported in source."""
import pathlib
import re

def unused(declared, root="src"):
    text = "\n".join(p.read_text(errors="ignore") for p in pathlib.Path(root).rglob("*.[tj]s*"))
    return sorted(d for d in declared
                  if not re.search(rf"""['"]{re.escape(d)}(/|['"])""", text))

if __name__ == "__main__":
    print(unused(["react", "lodash"]))
