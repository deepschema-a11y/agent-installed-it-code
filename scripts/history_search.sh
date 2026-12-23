# history_search.sh - did a bad version ever appear in a lockfile?
git log -p --all -S'"version": "1.14.1"' -- '**/package-lock.json' | grep -n axios
