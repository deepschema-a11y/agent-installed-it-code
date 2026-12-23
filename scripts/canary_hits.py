"""canary_hits.py - uses of canary identifiers in an access log."""
def hits(log_lines, canaries):
    return [(c, l) for l in log_lines for c in canaries if c in l]

if __name__ == "__main__":
    print(hits(["2026-12-20 auth fail key=CANARY-7f3a from 203.0.113.9"],
               ["CANARY-7f3a"]))
