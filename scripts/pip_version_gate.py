"""pip_version_gate.py - is pip new enough for duration cooldowns?"""
import re

def new_enough(version_line, need=(26, 1)):
    m = re.search(r"pip (\d+)\.(\d+)", version_line)
    return bool(m) and (int(m[1]), int(m[2])) >= need

if __name__ == "__main__":
    print(new_enough("pip 26.1 from /usr"), new_enough("pip 24.0 from /usr"))
