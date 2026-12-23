"""rotation_plan.py - order secrets for rotation by what they unlock."""
ORDER = {"publish": 1, "cloud-admin": 2, "repo-write": 3, "deploy": 4, "model-api": 5}

def plan(secrets):
    return sorted(secrets, key=lambda s: (ORDER.get(s["power"], 9), s["name"]))

if __name__ == "__main__":
    found = [{"name": "openai key", "power": "model-api"},
             {"name": "npm token", "power": "publish"},
             {"name": "aws profile", "power": "cloud-admin"}]
    for s in plan(found):
        print(s["power"], "-", s["name"])
