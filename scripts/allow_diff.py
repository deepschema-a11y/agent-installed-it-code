"""allow_diff.py - packages newly allowed to run scripts in package.json."""
def newly_allowed(before, after):
    def allowed(m):
        return {k for k, v in m.get("allowScripts", {}).items() if v}
    return sorted(allowed(after) - allowed(before))

if __name__ == "__main__":
    print(newly_allowed({"allowScripts": {"sharp": True}},
                        {"allowScripts": {"sharp": True, "mystery": True}}))
