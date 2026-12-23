"""plain_secrets.py - lines in .env files that look like real values."""
import re

def plain(text):
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        m = re.match(r"\s*([A-Z0-9_]*(KEY|TOKEN|SECRET|PASSWORD)[A-Z0-9_]*)\s*=\s*(\S+)", line)
        if m and not m[3].startswith(("op://", "vault:", "${", "<")):
            out.append((n, m[1]))
    return out

if __name__ == "__main__":
    print(plain("API_KEY=abc123\nDB_PASSWORD=op://team/db/password\nDEBUG=1"))
