"""bakeoff.py - which test cases each tool caught."""
def caught(results, cases):
    return {tool: f"{len(set(found) & cases)}/{len(cases)}" for tool, found in results.items()}

if __name__ == "__main__":
    cases = {"lookalike", "install-script", "fresh-release"}
    print(caught({"tool-a": ["lookalike"], "tool-b": ["lookalike", "fresh-release"]}, cases))
