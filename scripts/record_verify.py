"""record_verify.py - installed files that no longer match their RECORD hash."""
import base64
import csv
import hashlib
import pathlib

def changed(site_packages):
    root = pathlib.Path(site_packages)
    bad = []
    for record in root.glob("*.dist-info/RECORD"):
        for row in csv.reader(record.read_text().splitlines()):
            if len(row) < 2 or not row[1].startswith("sha256="):
                continue
            target = root / row[0]
            if target.is_file():
                digest = base64.urlsafe_b64encode(
                    hashlib.sha256(target.read_bytes()).digest()).rstrip(b"=").decode()
                if digest != row[1].split("=", 1)[1]:
                    bad.append(row[0])
    return sorted(bad)

if __name__ == "__main__":
    import sys
    print(changed(sys.argv[1] if len(sys.argv) > 1 else "."))
