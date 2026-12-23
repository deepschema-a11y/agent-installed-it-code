"""script_smells.py - patterns that deserve a close look in install scripts."""
import re

SMELLS = {"network": r"https?://|\bcurl\b|\bwget\b|fetch\(",
          "eval": r"\beval\b|new Function|child_process",
          "home directory": r"homedir|\$HOME|~/|\.ssh|\.npmrc|\.aws",
          "encoded": r"base64|fromCharCode|\\x[0-9a-f]{2}"}

def smells(text):
    return [name for name, pattern in SMELLS.items() if re.search(pattern, text, re.I)]

if __name__ == "__main__":
    print(smells("node setup.js && curl https://example.invalid/x"))
    print(smells("node-gyp rebuild"))
