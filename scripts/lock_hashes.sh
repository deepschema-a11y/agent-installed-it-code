# lock_hashes.sh - write fully pinned requirements with hashes.
uv pip compile --generate-hashes requirements.in -o requirements.txt
