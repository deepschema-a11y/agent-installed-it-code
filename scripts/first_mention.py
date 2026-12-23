"""first_mention.py - where in a transcript a package name first appeared."""
import json

def first_mention(lines, name):
    for n, line in enumerate(lines, 1):
        event = json.loads(line)
        if name in json.dumps(event):
            return n, event.get("source", "unknown")
    return None

if __name__ == "__main__":
    log = ['{"source": "web_search", "text": "try fastfmt-utils"}',
           '{"source": "agent", "text": "npm install fastfmt-utils"}']
    print(first_mention(log, "fastfmt-utils"))
