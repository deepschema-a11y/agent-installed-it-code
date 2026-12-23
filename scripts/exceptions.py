"""exceptions.py - cooldown exceptions that have expired."""
import datetime

def expired(items, today):
    return [i["package"] for i in items
            if datetime.date.fromisoformat(i["until"]) < today]

if __name__ == "__main__":
    print(expired([{"package": "urllib3", "until": "2026-11-01"}],
                  datetime.date(2026, 12, 23)))
