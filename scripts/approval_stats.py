"""approval_stats.py - which commands are approved over and over."""
from collections import Counter

def frequent(log, minimum=5):
    heads = Counter(" ".join(c.split()[:2]) for c in log)
    return [(h, n) for h, n in heads.most_common() if n >= minimum]

if __name__ == "__main__":
    print(frequent(["npm test"] * 7 + ["git status"] * 5 + ["npm install x"]))
