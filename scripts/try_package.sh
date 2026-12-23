# try_package.sh - look at a package in a throwaway container, no network at run time.
name="$1"
docker build -q -t trial - <<DOCKER
FROM python:3.12-slim
RUN pip install --only-binary=:all: "$name"
DOCKER
docker run --rm --network none --cap-drop ALL --read-only trial \
  python -c "import importlib.metadata as m; print(m.metadata('$name')['Summary'])"
