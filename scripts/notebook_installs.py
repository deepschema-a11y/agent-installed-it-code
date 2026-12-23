"""notebook_installs.py - install lines inside Jupyter notebooks."""
import json
import pathlib
import re

def installs(path):
    nb = json.loads(pathlib.Path(path).read_text())
    out = []
    for i, cell in enumerate(nb.get("cells", [])):
        src = "".join(cell.get("source", []))
        out += [(i, l.strip()) for l in src.splitlines()
                if re.match(r"\s*[!%]\s*(pip|conda|uv)\b.*install", l)]
    return out

if __name__ == "__main__":
    for p in pathlib.Path(".").rglob("*.ipynb"):
        print(p, installs(p))
