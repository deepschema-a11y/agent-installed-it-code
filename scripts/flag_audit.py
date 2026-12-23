"""flag_audit.py - find approval-bypass flags in scripts, aliases and configs."""
import pathlib
import re

FLAGS = re.compile(r"--dangerously-skip-permissions|--yolo\b|--trust-all-tools|"
                   r"--dangerously-bypass-approvals-and-sandbox")

def scan(paths):
    out = []
    for path in paths:
        p = pathlib.Path(path).expanduser()
        if p.is_file():
            for n, line in enumerate(p.read_text(errors="replace").splitlines(), 1):
                if FLAGS.search(line):
                    out.append((str(p), n))
    return out

if __name__ == "__main__":
    files = ["~/.bashrc", "~/.zshrc", "package.json", "Makefile"]
    print(scan(files))
