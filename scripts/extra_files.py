"""extra_files.py - files in a published package that are not in the source tag."""
import pathlib

def files(root):
    base = pathlib.Path(root)
    return {str(p.relative_to(base)) for p in base.rglob("*") if p.is_file()}

def extra(published, source, generated=("dist/", "PKG-INFO", ".egg-info")):
    return sorted(f for f in files(published) - files(source)
                  if not any(g in f for g in generated))

if __name__ == "__main__":
    print(extra(".", "."))
