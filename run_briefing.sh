#!/bin/bash
# What a weekday-morning schedule would run: back up the vault, then ask Claude Code for today's /briefing (no connectors except the local lifedata one).
# Example crontab entry (weekdays 07:00):  0 7 * * 1-5  /path/to/run_briefing.sh /path/to/vault
set -e; V="$(cd "$1" && pwd)"; HERE="$(cd "$(dirname "$0")" && pwd)"; TODAY="${BRIEFING_DATE:-$(date +%F)}"
[ "$(date -d "$TODAY" +%u)" -le 5 ] || { echo "weekend, skipping"; exit 0; }
"$HERE/sync.sh" "$V" >/dev/null
export CC_MCP="$(sed "s#/workspace/nextwork-portfolio/scratch/secondbrain2/vault/data#$V/data#" "$HERE/mcp.json")"
export CC_ALLOW='Read Write Edit Glob Grep Bash(ls:*) Bash(date:*) Bash(cat:*) mcp__lifedata__calendar_events mcp__lifedata__tasks_list'
"$HERE/cc2.sh" "$V" "${BRIEFING_LOG:-/tmp/briefing.jsonl}" "/briefing Use $TODAY as today."
"$HERE/sync.sh" "$V" >/dev/null; echo "briefing for $TODAY written to $V/briefings/$TODAY.md"
