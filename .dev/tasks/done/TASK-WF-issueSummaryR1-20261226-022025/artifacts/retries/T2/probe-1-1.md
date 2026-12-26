1b76e56ff9ec5c63d6e7dde71f152de2cf17479a
family=hook-description
defect form: the What-it-does cell of a hook table row states more than the script does
command: grep -n -E -e 'resets per-session counters|gives each the shell inspection policy' docs/designs/worktree-write-boundary.md
before:
47:| `freshness-session-start.sh` | hooks.json: SessionStart (matcher `*`) | Prints the session context block and resets per-session counters. | No. It gives context and checks no write. |
48:| `freshness-subagent-start.sh` | hooks.json: SubagentStart | Counts running helpers and gives each the shell inspection policy. | No. It gives context and checks no write. |
coupled sites: none; no other line of docs/designs/worktree-write-boundary.md restates what freshness-session-start.sh or freshness-subagent-start.sh does (grep -n -E -e 'freshness-session-start|freshness-subagent-start' lists lines:)
47:| `freshness-session-start.sh` | hooks.json: SessionStart (matcher `*`) | Prints the session context block and resets
48:| `freshness-subagent-start.sh` | hooks.json: SubagentStart | Counts running helpers and gives each the shell inspect
after:
no hit
