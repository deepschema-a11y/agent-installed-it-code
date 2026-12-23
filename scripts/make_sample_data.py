"""make_sample_data.py - write invented name and version pairs as CSV."""
import csv
import random

def rows(n=40, seed=5):
    r = random.Random(seed)
    names = ["teasel-ui", "teasel-api", "logfmt-lite", "chart-core", "date-pick"]
    for i in range(n):
        yield {"project": f"service-{i % 9}", "name": r.choice(names),
               "version": f"{r.randint(1, 3)}.{r.randint(0, 9)}.{r.randint(0, 9)}"}

if __name__ == "__main__":
    data = list(rows())
    with open("sample_packages.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(data[0]))
        w.writeheader()
        w.writerows(data)
    print(f"wrote {len(data)} invented rows to sample_packages.csv")
