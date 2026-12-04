#!/usr/bin/env bash
# SubagentStart counter + Bash inspection policy injection. Synchronous, fail-open.
# The policy copy is skipped only when the subagent already gets it through CLAUDE.md
# (see skip_policy); any doubt prints the full copy.

set -u

STATE_DIR="$HOME/.claude/state"
POLICY_FILE="$HOME/.claude/BASH_INSPECTION_POLICY.md"
CLAUDE_MD="$HOME/.claude/CLAUDE.md"
AGENTS_DIR="$HOME/.claude/agents"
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

# Returns 0 only when this subagent already receives the policy through CLAUDE.md:
# a plain-name agent_type that is general-purpose or an installed agent without
# omitClaudeMd (not Explore or Plan), and a CLAUDE.md that imports the policy.
skip_policy() {
    command -v jq >/dev/null 2>&1 || return 1
    local agent_type cwd
    # jq -j adds no newline, and the trailing x keeps one that the value itself ends with.
    agent_type=$(printf '%s' "$INPUT" | jq -j \
        'if type == "object" and (.agent_type | type) == "string" then .agent_type else "" end' \
        2>/dev/null; printf x) || return 1
    agent_type=${agent_type%x}
    case "$agent_type" in
        ""|Explore|Plan) return 1 ;;
    esac
    [[ "$agent_type" =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ ]] || return 1
    [ -r "$CLAUDE_MD" ] && grep -qxF '@BASH_INSPECTION_POLICY.md' "$CLAUDE_MD" 2>/dev/null || return 1
    # A project agent file of the same name wins over the global one and is not read here: keep the copy.
    cwd=$(printf '%s' "$INPUT" | jq -j 'if type == "object" and (.cwd | type) == "string" then .cwd else "" end' 2>/dev/null; printf x)
    cwd=${cwd%x}
    cwd=${cwd:-$PWD}
    case "$cwd" in /*) ;; *) return 1 ;; esac
    case "$cwd" in *$'\n'*) return 1 ;; esac
    while [ -n "$cwd" ] && [ "$cwd" != "/" ]; do
        [ "$cwd" != "$HOME" ] && [ -e "$cwd/.claude/agents/$agent_type.md" ] && return 1
        cwd=${cwd%/*}
    done
    local agent_file="$AGENTS_DIR/$agent_type.md"
    if [ -e "$agent_file" ]; then
        [ -f "$agent_file" ] && [ -r "$agent_file" ] || return 1
        # Closed frontmatter; every line that names omitClaudeMd (any case, indented, quoted
        # or in flow style) must be the plain top-level line omitClaudeMd: false.
        awk '
            NR == 1 { if ($0 != "---") exit 2; next }
            $0 == "---" { closed = 1; exit }
            index(tolower($0), "omitclaudemd") {
                v = $0
                sub(/[ \t\r]+$/, "", v)
                if (v !~ /^omitClaudeMd:[ \t]*false$/) bad = 1
            }
            END { if (!closed) exit 2; exit bad ? 1 : 0 }
        ' "$agent_file" 2>/dev/null || return 1
        return 0
    fi
    [ "$agent_type" = "general-purpose" ]
}

# additionalContext must be valid hook JSON. Missing dependencies fail open.
if command -v jq >/dev/null 2>&1 && [ -r "$POLICY_FILE" ] && ! skip_policy; then
    jq -nc --rawfile policy "$POLICY_FILE" \
        '{hookSpecificOutput:{hookEventName:"SubagentStart",additionalContext:$policy}}' \
        2>/dev/null || true
fi

exit 0
