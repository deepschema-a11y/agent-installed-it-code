"""zone_for.py - where a task should run."""
def zone(untrusted_code, needs_secrets, publishes):
    if publishes:
        return "CI release job"
    if untrusted_code:
        return "throwaway machine" if not needs_secrets else "stop: rethink"
    return "development container"

if __name__ == "__main__":
    print(zone(True, False, False), "|", zone(True, True, False))
