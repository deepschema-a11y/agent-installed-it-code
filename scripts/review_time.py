"""review_time.py - yearly hours spent on dependency review."""
def hours(new_packages_per_month, minutes_each):
    return round(new_packages_per_month * 12 * minutes_each / 60, 1)

if __name__ == "__main__":
    print(hours(6, 10), "hours a year")
