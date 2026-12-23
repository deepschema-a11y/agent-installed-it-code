"""image_pins.py - Dockerfile FROM lines without a digest."""
import re

def unpinned(dockerfile):
    stages, out = set(), []
    for m in re.finditer(r"(?im)^FROM\s+(\S+)(?:\s+AS\s+(\S+))?", dockerfile):
        image, alias = m[1], m[2]
        if "@sha256:" not in image and image not in stages:
            out.append(image)
        if alias:
            stages.add(alias)
    return out

if __name__ == "__main__":
    print(unpinned("FROM python:3.12-slim AS build\nFROM build\n"))
