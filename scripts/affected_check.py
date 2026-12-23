"""affected_check.py - match lockfile entries against a list of bad releases."""
BAD = {("litellm", "1.82.7"), ("litellm", "1.82.8"), ("axios", "1.14.1")}

def hits(entries, bad=BAD):
    return sorted({(n, v) for n, v, *_ in entries if (n.lower(), v) in bad})

if __name__ == "__main__":
    print(hits([("litellm", "1.82.6"), ("litellm", "1.82.8"), ("rich", "14.0.0")]))
