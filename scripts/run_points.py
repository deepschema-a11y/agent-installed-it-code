"""run_points.py - list the places an unpacked package could run code."""
import json
import pathlib

def run_points(root):
    root = pathlib.Path(root)
    found = []
    manifest = root / "package.json"
    if manifest.is_file():
        scripts = json.loads(manifest.read_text()).get("scripts", {})
        found += [f"npm {k}: {v}" for k, v in scripts.items()
                  if k in ("preinstall", "install", "postinstall")]
    for p in root.rglob("*"):
        if p.name in ("setup.py", "binding.gyp") or p.suffix == ".pth":
            found.append(str(p.relative_to(root)))
    return sorted(found)

if __name__ == "__main__":
    print(run_points("."))
