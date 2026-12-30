#!/usr/bin/env bash
set -euo pipefail

# Keeps `main` cleanly mirroring `upstream/main` (zero conflicts) and merges
# latest upstream lessons into your `python-only` learning branch.
# Automatically resolves modify/delete conflicts on removed non-Python files.

CURRENT_BRANCH=$(git branch --show-current)

echo "1) Fetching latest from upstream..."
git fetch upstream main

echo "2) Fast-forwarding main to upstream/main and pushing to origin..."
git checkout main
git merge --ff-only upstream/main
git push origin main

echo "3) Merging main into python-only..."
git checkout python-only
if ! git merge -X theirs --no-edit main; then
  # Auto-resolve modify/delete conflicts on non-Python files/dirs under phases/
  CONFLICTS=$(git diff --name-only --diff-filter=UD)
  UNRESOLVED=0
  while IFS= read -r path; do
    [ -z "$path" ] && continue
    case "$path" in
      phases/*.ts|phases/*.jl|phases/*.rs|phases/*/code/ts/*|phases/*/code/rs/*|phases/*/code/jl/*)
        echo "   auto-removing deleted non-Python conflict: $path"
        git rm -f "$path"
        ;;
      *)
        echo "   UNRESOLVED conflict (needs manual review): $path"
        UNRESOLVED=1
        ;;
    esac
  done <<< "$CONFLICTS"

  if [ "$UNRESOLVED" -ne 0 ]; then
    echo "Manual conflict resolution required before continuing."
    exit 1
  fi
fi

echo "4) Stripping any newly added non-Python implementations under phases/..."
python3 scripts/make_python_only.py

if [ -f .git/MERGE_HEAD ]; then
  git add -A phases/
  git commit --no-edit
elif ! git diff --quiet phases/ || [ -n "$(git ls-files --others --exclude-standard phases/)" ]; then
  git add -A phases/
  git commit -m "chore: strip non-Python files after upstream sync" || true
fi

echo "5) Pushing python-only branch to origin..."
git push origin python-only

echo "6) Verifying personal governance harness..."
python3 my-ai-journey/governance/audit_harness.py

if [ "$CURRENT_BRANCH" != "python-only" ] && [ -n "$CURRENT_BRANCH" ]; then
  echo "Synced! Staying on python-only (previous branch: $CURRENT_BRANCH)."
else
  echo "Done! You are on python-only with the latest upstream lessons."
fi
