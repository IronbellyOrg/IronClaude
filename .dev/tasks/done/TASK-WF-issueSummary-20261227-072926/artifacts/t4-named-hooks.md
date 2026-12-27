# Do the hooks of an agent's own file run for a named subagent?

## Finding (the pull request body carries this sentence)

On Claude Code 2.1.351 the estimate agent runs of 2026-12-27 that were started with a name were recorded as in-process teammates and left no `guard.log`, while unnamed runs on the same version left one, so the guard hook of the agent's own file was not seen to run for a named start.

## What the documentation says

- https://code.claude.com/docs/en/sub-agents : in an interactive session with agent teams on, a subagent that Claude spawns from the main conversation with a `name` launches as a teammate, unless the call is a fork or passes `isolation`. In `-p` and SDK sessions a named agent runs as an ordinary subagent with its own hooks: the "ordinary subagent" statement is on the agent-teams page below (the plan attributed it to this page), and this page's section "Hooks in subagent frontmatter" covers the hooks of an ordinary subagent.
- https://code.claude.com/docs/en/agent-teams : in `-p` and Agent SDK sessions Claude spawns no teammates, and a subagent that Claude names runs as an ordinary subagent. The section "Use subagent definitions for teammates" lists which parts of a definition apply to a teammate; `hooks` is not in that list.

Neither page was found to state that hooks are skipped for a teammate. That part rests on the observation alone.

## What was observed

`../source.md`, section "Relevant files and systems": named runs of 2026-12-27, recorded as in-process teammates, no `guard.log`; unnamed runs on version 2.1.351 have the log. Why the hook did not run is inferred, not observed.
