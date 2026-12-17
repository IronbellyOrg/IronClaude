#!/usr/bin/env bash
# SubagentStart counter + Bash inspection policy injection. Synchronous, fail-open.
# The policy copy is skipped only when the subagent already gets it through
# ~/.claude/CLAUDE.md (@BASH_INSPECTION_POLICY.md). Any doubt prints the copy.

set -u

STATE_DIR="$HOME/.claude/state"
POLICY_FILE="$HOME/.claude/BASH_INSPECTION_POLICY.md"
mkdir -p "$STATE_DIR/bg-agents" 2>/dev/null || true

INPUT="$(cat 2>/dev/null || true)"
SESSION_ID=$(printf '%s' "$INPUT" | jq -r '.session_id // "unknown"' 2>/dev/null || echo "unknown")
case "$SESSION_ID" in
    ""|*[!A-Za-z0-9._-]*) SESSION_ID="unknown" ;;
esac
BG_FILE="$STATE_DIR/bg-agents/$SESSION_ID.txt"

(
    if command -v flock >/dev/null 2>&1; then
        exec 9>"$BG_FILE.lock"
        # The hook is synchronous so lock contention must not delay agent startup.
        flock -w 0.2 9 2>/dev/null || exit 0
    fi
    cur=0
    [ -f "$BG_FILE" ] && cur=$(cat "$BG_FILE" 2>/dev/null || echo 0)
    case "$cur" in ''|*[!0-9]*) cur=0 ;; esac
    echo $((cur + 1)) > "$BG_FILE" 2>/dev/null || true
) 2>/dev/null || true

# True only when this subagent type certainly loads ~/.claude/CLAUDE.md, which
# imports the policy. Explore and Plan never load CLAUDE.md. Unknown, empty or odd
# types, omitClaudeMd agents and a missing import all return false (print the copy).
policy_already_imported() {
    local type agent
    type=$(printf '%s' "$INPUT" | jq -r 'try (.agent_type | strings) catch ""' 2>/dev/null) || return 1
    case "$type" in
        ""|Explore|Plan|*[!A-Za-z0-9._-]*|.*) return 1 ;;
    esac
    [ -r "$POLICY_FILE" ] || return 1
    grep -qx '@BASH_INSPECTION_POLICY.md' "$HOME/.claude/CLAUDE.md" 2>/dev/null || return 1
    [ "$type" = "general-purpose" ] && return 0
    agent="$HOME/.claude/agents/$type.md"
    [ -r "$agent" ] || return 1
    # Frontmatter only (first line "---" to the next "---"). Any omitClaudeMd value
    # other than a plain "false" counts as omitted; a file without frontmatter is a doubt.
    awk '
        NR==1 { if ($0 != "---") exit 1; next }
        $0 == "---" { closed=1; exit }
        /^omitClaudeMd:/ { v=$0; sub(/^omitClaudeMd:[ \t]*/, "", v); sub(/[ \t\r]+$/, "", v); if (v != "false") bad=1 }
        END { exit (closed ? bad+0 : 1) }
    ' "$agent"
}

# additionalContext must be valid hook JSON. Missing dependencies fail open.
if command -v jq >/dev/null 2>&1 && [ -r "$POLICY_FILE" ] && ! policy_already_imported; then
    jq -nc --rawfile policy "$POLICY_FILE" \
        '{hookSpecificOutput:{hookEventName:"SubagentStart",additionalContext:$policy}}' \
        2>/dev/null || true
fi

exit 0
