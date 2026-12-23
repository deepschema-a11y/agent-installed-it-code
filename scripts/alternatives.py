"""alternatives.py - suggest a known package for a requested capability."""
KNOWN = {"dataframe": "pandas", "http": "httpx", "validation": "pydantic",
         "dates": "python-dateutil"}

def suggest(need):
    return KNOWN.get(need, "no approved package: ask")

if __name__ == "__main__":
    print(suggest("dataframe"), "|", suggest("pdf"))
