#!/usr/bin/env bash
# Every 10 min while any runner is alive: refresh README tables from results/, commit and push.
cd "$(dirname "$0")/.."
while true; do
  sleep 600
  python3 phantomfix/inject_readme.py >/dev/null 2>&1
  git add -A README.md docs results
  if ! git diff --cached --quiet && python3 scripts/secret_guard.py; then
    git commit -qm "Update results (runs continuing after deadline)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XTAk4dUHNdzfZKb6Haw2pS"
    for i in 1 2 3 4; do git push -q origin HEAD:main 2>/dev/null && break; sleep $((i*5)); done
    git push -q origin claude/admiring-turing-chcko6 2>/dev/null
  fi
  pgrep -f phantomfix/run.py >/dev/null || break
done
