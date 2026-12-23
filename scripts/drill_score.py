"""drill_score.py - score a tabletop drill against targets in minutes."""
TARGETS = {"affected_list": 30, "machines_isolated": 60, "secrets_listed": 90}

def score(actual):
    return {k: ("met" if actual.get(k, 10**6) <= v else "missed") for k, v in TARGETS.items()}

if __name__ == "__main__":
    print(score({"affected_list": 22, "machines_isolated": 75}))
