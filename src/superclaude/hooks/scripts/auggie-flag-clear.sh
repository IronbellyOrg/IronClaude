#!/usr/bin/env bash
# PostToolUse: clear auggie-first sticky after any auggie-prefixed or Augment proxy tool call
# (mcp__auggie__*, mcp__auggie-mcp__*, mcp__airis-mcp-gateway__auggie_*, mcp__litellm__augment_code-*).
# auggie-first-hook-proposal-v2.1.md §6 — synchronous (no async:true) per spec-panel Wh-8.
# Fail-open per NFR-3.
set -u

[ "${AUGGIE_FIRST_DISABLE:-0}" = "1" ] && exit 0

STATE_DIR="$HOME/.claude/state"
LOG_DIR="$HOME/.claude/logs"
AUGGIE_LOG="$LOG_DIR/auggie-first.jsonl"
INPUT="$(cat 2>/dev/null || true)"

SESSION_ID=$(printf '%s' "$INPUT" | jq -r '.session_id // "unknown"' 2>/dev/null || echo "unknown")
TOOL_NAME=$(printf '%s' "$INPUT" | jq -r '.tool_name // empty' 2>/dev/null || true)

# Sentinel guard: never operate on the "unknown" bucket (collision risk per Wh-1/Wh-6).
[ "$SESSION_ID" = "unknown" ] && exit 0
[ -z "$SESSION_ID" ] && exit 0
# An unsafe id (a character outside [A-Za-z0-9._-]) never names a state file.
case "$SESSION_ID" in
    *[!A-Za-z0-9._-]*) exit 0 ;;
esac

case "$TOOL_NAME" in
    mcp__auggie__*|mcp__auggie-mcp__*|mcp__airis-mcp-gateway__auggie_*|mcp__litellm__augment_code-*)
        STICKY="$STATE_DIR/auggie-first-pending/$SESSION_ID.txt"
        if [ -f "$STICKY" ]; then
            rm -f "$STICKY" 2>/dev/null || true
            NOW_ISO=$(date -Iseconds 2>/dev/null || date "+%Y-%m-%dT%H:%M:%S")
            printf '{"ts":"%s","session_id":"%s","event":"sticky_cleared","tool":"%s"}\n' \
                "$NOW_ISO" "$SESSION_ID" "$TOOL_NAME" >> "$AUGGIE_LOG" 2>/dev/null || true
        fi
        ;;
esac
exit 0
