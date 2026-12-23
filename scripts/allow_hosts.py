"""allow_hosts.py - decide whether an outbound host is permitted."""
ALLOWED = ("api.anthropic.com", "api.openai.com", "registry.npmjs.org",
           "pypi.org", "files.pythonhosted.org", "github.com")

def allowed(host, rules=ALLOWED):
    host = host.lower().rstrip(".")
    return any(host == r or host.endswith("." + r) for r in rules)

if __name__ == "__main__":
    for h in ("pypi.org", "evil-pypi.org", "api.github.com", "models.example.net"):
        print(h, allowed(h))
