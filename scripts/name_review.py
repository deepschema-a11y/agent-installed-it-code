"""name_review.py - reasons to stop and look before adding a package."""
import datetime

def concerns(info, today, known):
    out = []
    if info["name"] not in known:
        out.append("not used here before")
    if (today - info["first_release"]).days < 90:
        out.append("very new project")
    if info["releases"] < 3:
        out.append("few releases")
    if not info.get("repository"):
        out.append("no source repository")
    return out

if __name__ == "__main__":
    info = {"name": "fastfmt-utils", "releases": 1,
            "first_release": datetime.date(2026, 12, 1), "repository": ""}
    print(concerns(info, datetime.date(2026, 12, 23), {"requests", "rich"}))
