#!/usr/bin/env bash
set -euo pipefail

# Keeps `main` cleanly mirroring `upstream/main` (zero conflicts) and merges
# latest upstream lessons into your `python-only` learning branch.

CURRENT_BRANCH=$(git branch --show-current)

echo "1) Fetching latest from upstream..."
git fetch upstream main

echo "2) Fast-forwarding main to upstream/main and pushing to origin..."
git checkout main
git merge --ff-only upstream/main
git push origin main

echo "3) Merging main into python-only (keeping upstream version on conflicts)..."
git checkout python-only
git merge -X theirs --no-edit main

echo "4) Stripping non-Python implementations under phases/..."
python3 scripts/make_python_only.py

if ! git diff --quiet || [ -n "$(git ls-files --others --exclude-standard)" ]; then
  git add -A phases/
  git commit -m "chore: strip non-Python files after upstream sync" || true
fi

echo "5) Pushing python-only branch to origin..."
git push origin python-only

if [ "$CURRENT_BRANCH" != "python-only" ] && [ -n "$CURRENT_BRANCH" ]; then
  echo "Synced! Staying on python-only (previous branch: $CURRENT_BRANCH)."
else
  echo "Done! You are on python-only with the latest upstream lessons."
fi
