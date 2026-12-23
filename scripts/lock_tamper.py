"""lock_tamper.py - same version but different source or hash, or a foreign host."""
def tampered(old, new, host="https://registry.npmjs.org/"):
    out = []
    for key, info in new.get("packages", {}).items():
        url = info.get("resolved", "")
        before = old.get("packages", {}).get(key)
        if url and not url.startswith(host):
            out.append((key, "foreign source"))
        if before and before.get("version") == info.get("version") \
                and before.get("integrity") != info.get("integrity"):
            out.append((key, "hash changed"))
    return out

if __name__ == "__main__":
    a = {"packages": {"node_modules/x": {"version": "1.0", "integrity": "sha512-A"}}}
    b = {"packages": {"node_modules/x": {"version": "1.0", "integrity": "sha512-B",
                                        "resolved": "https://x.invalid/x.tgz"}}}
    print(tampered(a, b))
