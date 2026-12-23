"""doc_hosts.py - is a suggested source an official documentation host?"""
from urllib.parse import urlparse

OFFICIAL = {"docs.python.org", "nodejs.org", "docs.npmjs.com", "pip.pypa.io",
            "docs.astral.sh", "pnpm.io"}

def official(url):
    return urlparse(url).hostname in OFFICIAL

if __name__ == "__main__":
    print(official("https://pip.pypa.io/en/stable/"),
          official("https://pip.pypa.io.example.invalid/"))
