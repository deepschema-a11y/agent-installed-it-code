"""trigger_audit.py - workflows that mix privileged triggers with untrusted code."""
import re

def risks(text):
    out = []
    if "pull_request_target" in text and re.search(r"ref:.*head", text):
        out.append("checks out fork code with a privileged trigger")
    if re.search(r"run:[^\n]*\$\{\{\s*github\.event\.(pull_request|issue|comment)", text):
        out.append("event text is pasted into a shell command")
    return out

if __name__ == "__main__":
    print(risks("on: pull_request_target\n  ref: ${{ github.event.pull_request.head.sha }}"))
