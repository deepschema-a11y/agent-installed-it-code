"""lock_uv.py - names and versions from uv.lock without extra libraries."""
import re

def entries(text):
    return re.findall(r'\[\[package\]\]\s+name = "([^"]+)"\s+version = "([^"]+)"', text)

if __name__ == "__main__":
    print(entries('[[package]]\nname = "rich"\nversion = "14.0.0"\n'))
