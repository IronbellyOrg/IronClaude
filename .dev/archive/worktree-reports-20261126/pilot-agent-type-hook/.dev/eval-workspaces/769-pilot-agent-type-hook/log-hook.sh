#!/usr/bin/env bash
# Pilot logger: appends stdin JSON (one line per event) to a scratch file. Reads nothing else.
cat | jq -c . >> /home/coder/workspaces/worktrees/IronClaude/pilot-agent-type-hook/.dev/eval-workspaces/769-pilot-agent-type-hook/raw/subagent-start-payloads.jsonl
exit 0
