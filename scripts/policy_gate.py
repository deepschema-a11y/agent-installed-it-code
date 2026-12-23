"""policy_gate.py - classify an install command under the three levels."""
import re
import shlex

def level(command):
    words = shlex.split(command)
    joined = " ".join(words)
    if re.search(r"\b(npm ci|uv sync --locked|--frozen-lockfile)\b", joined):
        return "allowed"
    if re.match(r"(npm (install|i|add)|pnpm add|yarn add|uv add|pip3? install)\s+[^-]", joined):
        return "needs approval"
    return "review"

if __name__ == "__main__":
    for c in ("npm ci", "npm install left-pad", "uv add rich", "npm run test"):
        print(f"{c:25} {level(c)}")
