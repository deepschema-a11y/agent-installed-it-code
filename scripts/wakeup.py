"""wakeup.py - releases that follow a long silence."""
import datetime

def woke(dates, days=365):
    d = sorted(datetime.date.fromisoformat(x) for x in dates)
    return [b.isoformat() for a, b in zip(d, d[1:]) if (b - a).days > days]

if __name__ == "__main__":
    print(woke(["2022-01-10", "2022-03-02", "2026-11-30"]))
