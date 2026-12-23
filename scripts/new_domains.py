"""new_domains.py - hosts in a proxy log that were never seen before."""
def new_hosts(log_lines, known):
    hosts = [l.split()[1] for l in log_lines if len(l.split()) > 1]
    return sorted(set(hosts) - set(known))

if __name__ == "__main__":
    log = ["10:01 registry.npmjs.org", "10:02 drop.example.invalid"]
    print(new_hosts(log, {"registry.npmjs.org"}))
