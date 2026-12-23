"""proxy_rules.py - the decision a registry proxy makes for one request."""
def serve(name, version, age_days, blocked, min_age=7, exempt=()):
    if (name, version) in blocked:
        return "refuse: blocked"
    if age_days < min_age and name not in exempt:
        return "refuse: too new"
    return "serve"

if __name__ == "__main__":
    blocked = {("axios", "1.14.1")}
    print(serve("axios", "1.14.1", 400, blocked))
    print(serve("fresh", "0.0.1", 1, blocked))
