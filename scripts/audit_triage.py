"""audit_triage.py - order audit findings by what deserves attention first."""
RANK = {"critical": 0, "high": 1, "moderate": 2, "low": 3}

def order(findings):
    return sorted(findings, key=lambda f: (not f["malicious"], not f["runtime"],
                                           RANK.get(f["severity"], 9)))

if __name__ == "__main__":
    for f in order([
            {"id": "A", "severity": "high", "runtime": False, "malicious": False},
            {"id": "B", "severity": "low", "runtime": True, "malicious": False},
            {"id": "C", "severity": "critical", "runtime": True, "malicious": True}]):
        print(f["id"], f["severity"])
