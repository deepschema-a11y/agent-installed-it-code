"""pth_audit.py - .pth files that execute code at interpreter startup."""
import pathlib
import site

def executing(folders):
    found = []
    for folder in folders:
        for p in pathlib.Path(folder).glob("*.pth"):
            lines = p.read_text(errors="replace").splitlines()
            code = [l for l in lines if l.startswith(("import ", "import\t"))]
            if code:
                found.append((p.name, code[0][:80]))
    return sorted(found)

if __name__ == "__main__":
    for name, line in executing(site.getsitepackages()):
        print(name, "->", line)
