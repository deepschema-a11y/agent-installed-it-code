"""blast_radius.py - packages a single stolen identity could publish to."""
def blast_radius(owners, person):
    return sorted(pkg for pkg, people in owners.items() if person in people)

if __name__ == "__main__":
    owners = {"teasel-ui": {"amara", "noor"}, "teasel-api": {"pieter"},
              "logfmt-lite": {"amara"}}
    print(blast_radius(owners, "amara"))
