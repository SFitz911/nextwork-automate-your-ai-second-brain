#!/bin/sh
# Back up the vault: commit whatever changed and push it to a remote (a local bare repo by default; any git remote works).
# usage: sync.sh <vault-dir> [remote-path]. Does nothing (and makes no commit) when nothing changed.
set -e; V="$1"; R="${2:-$V/../vault-backup.git}"; cd "$V"
[ -d .git ] || { git init -q -b main; git config user.name "vault-sync"; git config user.email "vault-sync@local"; }
[ -d "$R" ] || git init -q --bare -b main "$R"; git remote get-url origin >/dev/null 2>&1 || git remote add origin "$R"
git add -A
if git diff --cached --quiet; then echo "sync: nothing to commit"; else git commit -q -m "vault sync $(date '+%Y-%m-%d %H:%M')"; echo "sync: committed $(git rev-parse --short HEAD)"; fi
git push -q origin main && echo "sync: pushed"
