# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

- The guard also blocks push and PR submission at worktree, approved worktree and full levels; commit classification, decision grid and refusal message are in `src/superclaude/hooks/scripts/launch-level-guard.sh:46`, `:594`, `:710`, `:800`.
- The reproduction sequence, medium severity, affected launch levels and High priority are derived from the description and `src/superclaude/hooks/scripts/launch-level-guard.sh:800`; the High trigger is other work blocked (`~/.claude/skills/sc-issue-protocol/refs/create.md:78`).
- The prompt parser ignores subagent prompts, the existing approval unlocks implementation only, and prompt events do not establish human origin: `src/superclaude/hooks/scripts/launch-level-guard.sh:186`, `:319`, `:345`; `docs/designs/sc-issue-launch-level-hook.md:187`.
- Preserve existing protected-branch and merge safeguards and the separate L2 pre-push check: `src/superclaude/hooks/scripts/launch-level-guard.sh:810`, `src/superclaude/hooks/scripts/launch-level-pre-push.sh:187`.
- The claim launcher installs and checks L2: `~/.claude/skills/sc-issue-protocol/scripts/orca_worktree.py:48`.
- Existing tests assert implementation approval does not unlock commit, push or submit: `tests/hooks/test_launch_level_guard.py:3878`.
- Related issues #825 and #702 come from `scout.md:41`.
- Base branch master is the recorded origin default (`git symbolic-ref refs/remotes/origin/HEAD`); ordered workflow, implementation, PR submission, test and regression commands are proposed execution guidance, including `make test`, `make lint`, `make verify-sync` (`Makefile:13`, `:48`, `:166`).
- Proposed regression scenarios cover human go, human-invoked submission, unapproved and spoofed or automated turns, launch levels, protected destinations, merge denial and full-submit behavior; the test location follows `tests/hooks/test_launch_level_guard.py:3420` and `:3878`.
- Codegraph index was fresh but MCP lookup tools were unavailable; Auggie was unavailable, so the analysis used Glob, Grep and Read and did not reproduce the issue at runtime.
- Assumption: The precise trusted approval mechanism and its scope must be established during implementation, not inferred from arbitrary prompt text.
- Assumption: The selected approval mechanism exposes a testable trustworthy origin signal; if it cannot, report the limitation rather than treating arbitrary text as approval.

## Contradictions

- None
