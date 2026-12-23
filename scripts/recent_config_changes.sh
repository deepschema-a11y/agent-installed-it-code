# recent_config_changes.sh - who touched files that can run commands, last 14 days.
git log --since="14 days ago" --stat --format='%h %an %ad %s' -- \
  .github .claude .vscode .husky .mcp.json package.json pyproject.toml
