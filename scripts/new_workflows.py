"""new_workflows.py - workflow files that are not in your approved list."""
import pathlib

def unknown(root=".", approved=("test.yml", "release.yml")):
    folder = pathlib.Path(root) / ".github" / "workflows"
    return sorted(p.name for p in folder.glob("*.y*ml") if p.name not in approved)

if __name__ == "__main__":
    print(unknown())
