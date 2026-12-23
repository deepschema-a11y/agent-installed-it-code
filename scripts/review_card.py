"""review_card.py - turn answers into a recorded decision."""
def decide(card):
    if card["runs_install_code"] and not card["read_install_code"]:
        return "not yet: read the install code"
    if card["age_days"] < 30:
        return "not yet: too new"
    if card["new_transitive"] > 20:
        return "discuss: large tree"
    return "approve"

if __name__ == "__main__":
    print(decide({"runs_install_code": True, "read_install_code": False,
                  "age_days": 400, "new_transitive": 3}))
    print(decide({"runs_install_code": False, "read_install_code": False,
                  "age_days": 900, "new_transitive": 2}))
