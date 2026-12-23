"""supplier_score.py - a simple record of answers and evidence."""
def score(answers):
    points = {"evidence": 2, "claim": 1, "none": 0}
    total = sum(points[a] for a in answers.values())
    return total, total / (2 * len(answers))

if __name__ == "__main__":
    print(score({"dependencies": "evidence", "patching": "claim", "notify": "none"}))
