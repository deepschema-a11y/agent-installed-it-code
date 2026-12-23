"""lookalike.py - names within a small edit distance of packages you trust."""
import re

def norm(name):
    return re.sub(r"[-_.]+", "-", name.lower())

def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        prev, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (x != y))
    return row[-1]

def close_to(name, trusted):
    n = norm(name)
    return [t for t in trusted if n != norm(t) and distance(n, norm(t)) <= 2]

if __name__ == "__main__":
    for candidate in ("reqeusts", "lodahs", "numpy"):
        print(candidate, close_to(candidate, ["requests", "lodash", "numpy"]))
