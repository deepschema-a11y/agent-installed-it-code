"""rollout.py - progress across repositories for a set of controls."""
def progress(repos, controls):
    return {c: f"{sum(c in r for r in repos.values())}/{len(repos)}" for c in controls}

if __name__ == "__main__":
    repos = {"api": {"lockfile", "cooldown"}, "web": {"lockfile"}, "docs": set()}
    print(progress(repos, ["lockfile", "cooldown"]))
