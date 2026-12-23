"""policy_status.py - which policy lines are enforced by something."""
def unenforced(policy, checks):
    return [line for line in policy if line not in checks]

if __name__ == "__main__":
    print(unenforced(["lockfile", "cooldown", "approval"], {"lockfile": "npm ci"}))
