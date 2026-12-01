# Codegraph grounding: estimator plan (issue 721)

## Run state

- index_state: fresh (codegraph_status at the start of Wave 1: 4462 files, 0 added, 0 modified, 0 removed since the index)
- access: mcp
- checked_at: 2026-12-01T00:35:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721
- tokens: none. The grounding read of the files below was delegated to one read-only agent that used Grep, Glob and Read (codegraph rows only as leads); its digest is `./grounding-digest.md`, every line of which cites a `path:line` that agent read.

## Resolved symbols

Files and symbols the source names, resolved by `./grounding-digest.md` (section numbers):

- `src/superclaude/skills/sc-issue-protocol/refs/claim.md` Wave 4 (`claim.md:54-64`, unnumbered bullets), rubric (`claim.md:66-74`), Wave 5 step 3 (`claim.md:82`): digest sections 2.1 to 2.3.
- `src/superclaude/skills/sc-issue-protocol/SKILL.md` (claim-mode list item at `SKILL.md:88`; Files table at `SKILL.md:24-50`): digest sections 1 and 2.1.
- `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md` (`:8-10`), `templates/scout-report.md` (`:21-38`), `refs/tiers.md` (`:11-15`, `:42`): digest sections 3.2 and 9.
- `src/superclaude/agents/issue-worker-t2.md` (frontmatter `:1-7`), `tests/skills/test_model_alias_policy.py` (`ISSUE_WORKER_PINS` `:29-33`): digest section 4.
- `src/superclaude/hooks/scripts/reject-workspace-writes.sh`, `block-bare-python.sh`, `src/superclaude/cli/install_hooks.py:42-99` (`_FRESHNESS_SCRIPTS`), `Makefile:307-326`: digest section 5.
- `src/superclaude/cli/main.py:577-596` (registration pattern), `cli/issue_pipeline/cli.py:57-59` (group definition): digest section 6.
- `.dev/estimation/tools/*.py` and their imports (`from tools import X`): digest section 7.

## Dependents

- Adding `refs/estimate.md` breaks `tests/skills/test_issue_protocol.py:224-231`, `:248` and `:292` (they expect five refs) and requires a `SKILL.md` table row and the spawn-rule sentence (`:147-164`).
- Adding `issue-estimator.md` with `model: claude-gw-tier2` requires an entry in `ISSUE_WORKER_PINS` (`tests/skills/test_model_alias_policy.py:29-33`).
- New text files under `skills/` and `agents/` are scanned for write verbs by `tests/skills/test_worker_contract.py:1886-1948` and for `src/superclaude/` paths by `tests/skills/test_issue_protocol.py:972-983`.
- The new hook script must be in `_FRESHNESS_SCRIPTS` or `make verify-sync` fails (`Makefile:307-326`); `tests/cli/test_install_hooks.py` pins other scripts the same way.
- The Wave 5 step 3 pins (`tests/skills/test_issue_protocol.py:878-927`) and `tests/issue_pipeline/test_brief.py:104-111` stay green if the label is placed before "Resolve the level `<L>`" and the `spec-route:` strings are untouched.
- The evidence generators that stay under `.dev/estimation/tools/` import the promoted modules as `tools.<name>`; they need the `sys.modules` stubs of Tasks 1 and 2.

## Pre-check

- Files named by tasks exist: the `refs`, `templates`, `agents`, `hooks`, `cli` and `tests` paths above were read by the digest; the files the plan creates (`refs/estimate.md`, `scripts/estimate_lookup.py`, `scripts/estimate_filter.py`, `data/estimate-table.json`, `agents/issue-estimator.md`, `hooks/scripts/estimate-agent-guard.sh`, `cli/estimate/`) do not exist yet, as intended.
- Differences from the design that the plan already corrects: the design's "Wave 4 step 4b" has no numbered step to extend (Task 12 adds a lettered sub-step); the design says the test file `test_issue_protocol.py` stays unedited, but Task 4 edits it outside lines 878-927; `SKILL.md` has no restated 16-hour rule; the plugin tree has no issue skill, so the design's plugin-install question concerns a copy that does not exist.
- Not verified by reading: the PreToolUse input field names for Grep and Glob, whether a frontmatter hook runs under `bypassPermissions`, and whether it runs for plugin subagents (Task 11 settles them first).
