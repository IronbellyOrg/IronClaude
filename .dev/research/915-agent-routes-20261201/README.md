# Agent routes evidence (issue 915, 2026-12-01 UTC)

Every session was started in an Orca terminal (`orca-ide terminal create`, then the launch command typed with `terminal send`). The proxy log is `~/.cache/ccsession/proxy.log`; each `*-proxy-window-all.txt` is every log line of the time window, including other sessions' lines. A call is identified by the child's own transcript times in `*-transcript-extract.txt` (api-request start, assistant answer). Scratch agent files are in `agent-files/`.

| Route | Launch command | Evidence files |
|---|---|---|
| Inherit | `ccsession routes-inherit-915 --model muse-ember-1.0` | `inherit-*` (first call: agent `model: inherit`; second call, `inherit-nomodel-*`: agent with no model line) |
| Session override | `CLAUDE_CODE_SUBAGENT_MODEL=claude-gw-muse-wonder-1.0 ccsession routes-override-915` | `override-*` |
| Per-call alias, launch-time targets | see `alias-launch-command.txt` (a `--settings` env block) | `alias-*` (three calls: opus, sonnet, haiku) |
| Per-call alias, shell variable only | see `alias-envonly-launch-command.txt` | `alias-envonly-*` (one haiku call; first launch failed because the `claude` binary was being replaced, see `alias-envonly-note.txt`) |
| Agent file | pull request 960 | `docs/reference/model-aliases.md`, "What was observed on 2026-11-30" |

File kinds: `*-launch-time.txt` / `*-prompt-time.txt` (UTC), `*-terminal-create.json` (Orca reply), `*-terminal-screen.txt` (final screen), `*-agent-call-input.txt` (the Agent tool input, showing no `model` argument for inherit and override), `*-transcript-extract.txt`, `*-proxy-window-all.txt`.
