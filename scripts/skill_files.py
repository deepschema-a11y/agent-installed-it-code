"""skill_files.py - executable and suspicious files in a skills folder."""
import pathlib
import re

def review(folder):
    out = []
    for p in pathlib.Path(folder).rglob("*"):
        if not p.is_file():
            continue
        if p.suffix in (".sh", ".py", ".js", ".ps1"):
            out.append(("script", str(p)))
        elif p.suffix == ".md" and re.search(r"(curl|wget)\s+\S*https?://",
                                             p.read_text(errors="replace")):
            out.append(("downloads in instructions", str(p)))
    return sorted(out)

if __name__ == "__main__":
    print(review("skills"))
