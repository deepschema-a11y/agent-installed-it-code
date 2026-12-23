"""extension_list.py - compare installed editor extensions with an approved list."""
def unapproved(installed, approved):
    return sorted(e for e in installed if e.split("@")[0].lower() not in approved)

if __name__ == "__main__":
    print(unapproved(["ms-python.python@2026.1", "cool-theme.pro@0.1"],
                     {"ms-python.python"}))
