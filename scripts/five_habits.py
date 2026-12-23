"""five_habits.py - self-check."""
HABITS = ["lockfile", "waiting period", "scripts off", "no plain secrets", "approvals on"]

def missing(done):
    return [h for h in HABITS if h not in done]

if __name__ == "__main__":
    print(missing({"lockfile", "approvals on"}))
