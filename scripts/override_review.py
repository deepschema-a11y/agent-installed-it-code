"""override_review.py - overrides that are not pinned to an exact version."""
import re

def loose(manifest):
    return {k: v for k, v in manifest.get("overrides", {}).items()
            if isinstance(v, str) and not re.fullmatch(r"\d+\.\d+\.\d+", v)}

if __name__ == "__main__":
    print(loose({"overrides": {"a": "2.4.1", "b": "^3.0.0"}}))
