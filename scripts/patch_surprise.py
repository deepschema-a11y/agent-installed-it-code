"""patch_surprise.py - new dependencies added in a patch or minor release."""
def surprises(old, new):
    same_major = old["version"].split(".")[0] == new["version"].split(".")[0]
    added = sorted(set(new["dependencies"]) - set(old["dependencies"]))
    return added if same_major else []

if __name__ == "__main__":
    print(surprises({"version": "1.14.0", "dependencies": ["form-data"]},
                    {"version": "1.14.1", "dependencies": ["form-data", "new-helper"]}))
