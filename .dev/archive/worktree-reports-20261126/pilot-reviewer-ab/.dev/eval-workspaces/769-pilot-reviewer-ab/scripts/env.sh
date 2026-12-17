# Clean env for test runs: no Orca / ccsession hooks, own session id, never Opus.
for v in $(env | grep -E '^(ORCA_|CCSESSION_|CLAUDE_CODE_SESSION_ID|CLAUDE_CODE_CHILD|CLAUDE_TOPIC|CLAUDE_PID|CLAUDE_CODE_MESSAGING|CLAUDECODE|AI_AGENT)' | cut -d= -f1); do unset $v; done
unset ANTHROPIC_API_KEY
export CLAUDE_BIN=/tmp/ab-claude/claude.exe
