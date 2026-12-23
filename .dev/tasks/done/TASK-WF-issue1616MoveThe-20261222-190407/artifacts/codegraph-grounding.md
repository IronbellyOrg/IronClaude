# Codegraph grounding: TASK-WF-issue1616MoveThe-20261222-190407

This package is the third placement of the plan (regenerate, then one surgical repair, then the one Medium pass). The readiness check was made once, for the first package of the run, and is not repeated.

## Run state

- index_state: fresh
- checked_at: 2026-12-22T17:43:59Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1616
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1616
- access: mcp (lookup tools listed)
- tokens: none for the check; markdown, JSON and YAML files are not indexed, so the files this plan changes were located with Grep, Glob and Read (the floor), `graph:empty` for those lookups.

## Resolved symbols, Dependents and Pre-check

The full sections are in the archived package of the regeneration: `.dev/tasks/archive/TASK-WF-issue1616MoveThe-20261222-184439/artifacts/codegraph-grounding.md` (resolved symbols, dependents of the create rule, the claim waves, the SKILL.md tables, the pin tests and the proxy log writer, and the pre-check result). The review rounds added these checked facts, each read in the file before it was cited:

- The proxy writes `REQUEST alias=<id>` only for named `claude-gw-` ids; a tier id (`claude-gw-tier1a`) goes through `_forward_tier` and logs `TIER <tier>: <slot> -> <model>; answered status=<n>` (src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py lines 689-719, 901-909).
- Proxy log lines carry a timestamp and a message only, no request id (same file, lines 151-175 and 1071).
- Wave 4 of refs/claim.md has four lines holding `--root` and `uv run` (lines 74, 83, 87, 88); SKILL.md line 85 is pinned word for word by `_SPAWN_PROMPT_LINE` (tests/skills/test_issue_worker_agents.py lines 256-262).
- UNVERIFIED and left to Task 6 (the probe): the headless `claude -p` JSON field names, the tool-limiting flag, whether `claude -p` reaches the proxy, whether background requests add foreign `RESPONSE` lines to a window, and whether the gold request through `claude-gw-tier1a` is served by Opus.
