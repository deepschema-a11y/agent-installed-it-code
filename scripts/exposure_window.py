"""exposure_window.py - jobs that ran while a bad release was available."""
import datetime

def in_window(jobs, start, end):
    parse = datetime.datetime.fromisoformat
    return [j["id"] for j in jobs if parse(start) <= parse(j["started"]) <= parse(end)]

if __name__ == "__main__":
    jobs = [{"id": "build-811", "started": "2026-03-24T10:50:00+00:00"},
            {"id": "build-812", "started": "2026-03-25T09:00:00+00:00"}]
    print(in_window(jobs, "2026-03-24T10:39:00+00:00", "2026-03-24T14:00:00+00:00"))
