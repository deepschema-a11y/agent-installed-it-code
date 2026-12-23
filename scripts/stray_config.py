"""stray_config.py - package manager config files below the workspace root."""
import pathlib

NAMES = {".npmrc", "bunfig.toml", ".yarnrc.yml", "pip.conf", "uv.toml"}

def strays(root="."):
    root = pathlib.Path(root)
    return sorted(str(p.relative_to(root)) for p in root.rglob("*")
                  if p.name in NAMES and p.parent != root
                  and "node_modules" not in p.parts and ".venv" not in p.parts)

if __name__ == "__main__":
    print(strays())
