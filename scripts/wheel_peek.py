"""wheel_peek.py - list risky contents of a wheel without installing it."""
import re
import sys
import zipfile

def peek(path):
    out = []
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if name.endswith(".pth"):
                out.append(("startup file", name))
            elif name.endswith((".so", ".pyd", ".dll")):
                out.append(("compiled code", name))
            elif name.endswith(".py"):
                text = z.read(name).decode("utf-8", "replace")
                if re.search(r"exec\(.*b64decode|\.aws/credentials|\.ssh/id_", text):
                    out.append(("suspicious text", name))
    return out

if __name__ == "__main__":
    print(peek(sys.argv[1]) if len(sys.argv) > 1 else "usage: wheel_peek.py file.whl")
