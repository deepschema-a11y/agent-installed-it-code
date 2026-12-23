"""token_age.py - tokens older than a limit, from your own register."""
import datetime

def old(register, today, days=30):
    return sorted(name for name, issued in register.items()
                  if (today - datetime.date.fromisoformat(issued)).days > days)

if __name__ == "__main__":
    register = {"ci-deploy": "2026-03-01", "docs-upload": "2026-12-20"}
    print(old(register, datetime.date(2026, 12, 23)))
