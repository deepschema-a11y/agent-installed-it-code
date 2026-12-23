"""conda_pip.py - pip packages hidden inside an environment.yml."""
import re

def pip_section(text):
    m = re.search(r"(?m)^\s*- pip:\s*\n((?:\s{4,}- .+\n?)+)", text)
    return [l.strip()[2:] for l in m[1].splitlines()] if m else []

if __name__ == "__main__":
    print(pip_section("dependencies:\n  - python\n  - pip:\n    - rich\n    - httpx\n"))
