"""update_lane.py - sort proposed updates into normal and urgent."""
def lane(update):
    if update["fixes_known_vuln"]:
        return "urgent: review today"
    if update["age_days"] < 7:
        return "wait"
    return "weekly batch"

if __name__ == "__main__":
    for u in ({"fixes_known_vuln": True, "age_days": 1},
              {"fixes_known_vuln": False, "age_days": 2},
              {"fixes_known_vuln": False, "age_days": 30}):
        print(lane(u))
