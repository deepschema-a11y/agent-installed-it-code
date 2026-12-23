"""age_units.py - the same number of days in each tool's unit."""
def units(days):
    return {"npm days": days, "pnpm minutes": days * 24 * 60,
            "bun seconds": days * 24 * 60 * 60}

if __name__ == "__main__":
    print(units(7))
