#!/bin/bash
# Like cc.sh but configurable per project. env: CC_TOOLS (comma list), CC_ALLOW (space list of allowedTools), CC_MCP (json), CC_MODEL (optional)
# usage: cc2.sh <workdir> <transcript.jsonl> "<prompt>"
set -e; D="$1"; T="$2"; P="$3"; shift 3; cd "$D"
TOOLS=${CC_TOOLS:-"Bash,Read,Write,Edit,Glob,Grep"}; MCP=${CC_MCP:-'{"mcpServers":{}}'}
read -r -a ALLOW <<< "${CC_ALLOW:-Read Write Edit Glob Grep}"
MODEL=(); [ -n "$CC_MODEL" ] && MODEL=(--model "$CC_MODEL")
exec claude -p "$P" --output-format stream-json --verbose --strict-mcp-config --mcp-config "$MCP" --setting-sources project \
  --tools "$TOOLS" --permission-mode acceptEdits --allowedTools "${ALLOW[@]}" "${MODEL[@]}" \
  --append-system-prompt "Work only inside the current directory. Never read or write outside it. Do not use any account, email, calendar or chat data." "$@" > "$T" 2>"$T.err"
