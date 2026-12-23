"""vendor_check.py - vendored files that differ from the recorded hashes."""
import hashlib
import pathlib

def altered(manifest, root="vendor"):
    out = []
    for name, digest in manifest.items():
        p = pathlib.Path(root) / name
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != digest:
            out.append(name)
    return out

if __name__ == "__main__":
    print(altered({"missing.py": "0" * 64}))
