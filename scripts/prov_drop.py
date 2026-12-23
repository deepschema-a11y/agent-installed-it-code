"""prov_drop.py - releases that lost provenance compared with the previous one."""
def dropped(history):
    out = []
    for previous, current in zip(history, history[1:]):
        if previous["attested"] and not current["attested"]:
            out.append(current["version"])
    return out

if __name__ == "__main__":
    print(dropped([{"version": "1.0", "attested": True},
                   {"version": "1.1", "attested": True},
                   {"version": "1.2", "attested": False}]))
