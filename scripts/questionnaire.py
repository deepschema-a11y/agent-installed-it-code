"""questionnaire.py - answers you can back with evidence, and those you cannot."""
def gaps(questions, evidence):
    return [q for q in questions if not evidence.get(q)]

if __name__ == "__main__":
    print(gaps(["sbom", "patch time", "incident contact"],
               {"sbom": "release artifacts", "incident contact": "security page"}))
