"""mini_sbom.py - a minimal CycloneDX-style list from name and version pairs."""
import json

def sbom(pairs, ecosystem):
    return {"bomFormat": "CycloneDX", "specVersion": "1.6", "version": 1,
            "components": [{"type": "library", "name": n, "version": v,
                            "purl": f"pkg:{ecosystem}/{n}@{v}"} for n, v in pairs]}

if __name__ == "__main__":
    print(json.dumps(sbom([("rich", "14.0.0")], "pypi"), indent=2))
