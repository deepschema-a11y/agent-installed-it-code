"""risky_lines.py - added diff lines that deserve a second look."""
import re

RISK = {"tls off": r"verify\s*=\s*False|rejectUnauthorized:\s*false",
        "shell": r"shell\s*=\s*True|child_process\.exec\(",
        "runtime install": r"(pip|npm)\s+install",
        "eval": r"\beval\(|new Function\("}

def review(diff):
    return [(k, l[1:].strip()) for l in diff.splitlines() if l.startswith("+")
            for k, p in RISK.items() if re.search(p, l)]

if __name__ == "__main__":
    print(review("+ requests.get(url, verify=False)\n+ os.system('pip install x')\n"))
