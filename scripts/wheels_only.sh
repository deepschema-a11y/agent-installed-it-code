# wheels_only.sh - refuse to build from source.
pip install --only-binary=:all: -r requirements.txt
