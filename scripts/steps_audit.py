"""steps_audit.py - third-party steps inside jobs that hold publishing rights."""
import re

def third_party_in_release(job_text, trusted=("actions/", "pypa/", "docker/")):
    if not re.search(r"id-token:\s*write|NPM_TOKEN|PYPI", job_text):
        return []
    used = re.findall(r"uses:\s*([^\s@]+)@", job_text)
    return [u for u in used if not u.startswith(trusted)]

if __name__ == "__main__":
    print(third_party_in_release("id-token: write\n- uses: someone/scan@v1\n"
                                 "- uses: actions/checkout@v4"))
