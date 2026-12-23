"""exposure.py - score a setup on the three conditions."""
def exposure(runs_unreviewed_code, secrets_in_reach, open_network):
    count = sum([runs_unreviewed_code, secrets_in_reach, open_network])
    return ["low", "guarded", "high", "severe"][count]

if __name__ == "__main__":
    print(exposure(True, True, True))
    print(exposure(True, False, True))
