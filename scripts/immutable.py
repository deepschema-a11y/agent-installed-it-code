"""immutable.py - refuse to publish a version that already exists."""
def may_publish(version, existing):
    if version in existing:
        return False, f"{version} already exists; choose a new number"
    return True, "ok"

if __name__ == "__main__":
    print(may_publish("1.4.0", {"1.3.0", "1.4.0"}))
