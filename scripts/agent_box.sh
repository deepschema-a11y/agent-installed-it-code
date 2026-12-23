# agent_box.sh - start a restricted container for agent work.
docker run -it --rm \
  --cap-drop ALL --security-opt no-new-privileges \
  --pids-limit 512 --memory 6g \
  -v "$PWD":/work -w /work \
  -e NPM_CONFIG_MIN_RELEASE_AGE=7 \
  -e UV_EXCLUDE_NEWER="7 days" \
  node:22-slim bash
