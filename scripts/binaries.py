"""binaries.py - compiled files inside a dependency folder."""
import pathlib

SUFFIXES = {".node", ".so", ".dll", ".dylib", ".exe", ".pyd"}

def binaries(root="node_modules"):
    return sorted(str(p) for p in pathlib.Path(root).rglob("*")
                  if p.suffix in SUFFIXES and p.is_file())

if __name__ == "__main__":
    for path in binaries():
        print(path)
