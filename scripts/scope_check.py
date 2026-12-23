"""scope_check.py - token scopes beyond what a task needs."""
NEEDED = {"contents:read", "contents:write", "pull_requests:write"}

def excess(granted, needed=NEEDED):
    return sorted(set(granted) - needed)

if __name__ == "__main__":
    print(excess(["contents:write", "pull_requests:write", "admin:org", "workflow"]))
