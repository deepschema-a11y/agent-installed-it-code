"""hidden_chars.py - invisible characters in instruction files."""
import pathlib
import unicodedata

def hidden(text):
    return [(i, f"U+{ord(c):04X}") for i, c in enumerate(text)
            if unicodedata.category(c) == "Cf"]

if __name__ == "__main__":
    for name in ("CLAUDE.md", "AGENTS.md", ".cursorrules"):
        p = pathlib.Path(name)
        if p.is_file():
            print(name, hidden(p.read_text(errors="replace"))[:10])
    print(hidden("use pip\u200b only"))
