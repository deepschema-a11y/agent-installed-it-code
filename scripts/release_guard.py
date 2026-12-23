"""release_guard.py - refuse a release whose files were not built from the tag."""
import hashlib
import pathlib

def manifest(folder):
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(pathlib.Path(folder).glob("*")) if p.is_file()}

def matches(built, about_to_publish):
    return manifest(built) == manifest(about_to_publish)

if __name__ == "__main__":
    print(manifest("dist"))
