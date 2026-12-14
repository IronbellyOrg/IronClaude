# Codegraph grounding for TASK-WF-planTheBuildOfTh-20261212-155110

## Run state

- index_state: stale (`codegraph_status` at 2026-12-12T15:51:39Z lists about 90 files "indexing in progress" after the branch switch to `clayphi/issue-1270`, and one reference from an interrupted index run)
- checked_at: 2026-12-12T15:51:39Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-post-release-update
- access mode: MCP tool `codegraph_status`
- token: graph:stale
- Effect: every lookup in this run uses Glob, Grep and Read. The targets are Markdown, JSON and test text, which codegraph does not index anyway (`~/.claude/CODEGRAPH.md` section 1).

## Resolved symbols

Files and tests the design names, resolved with Read, Grep and `git show` on 2026-12-12 (the design's own section 4.5 and the accuracy check `.dev/issues/1270/accuracy-check.md` hold the line-number checks):

- `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, `templates/user-test-guide.md`, `templates/sysop-test-guide.md`
- `src/superclaude/commands/post-release.md`
- `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (byte copies)
- `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`
- `tests/skills/test_post_release_base_branch.py` (new tests), `tests/unit/test_cli_install.py` (two lines deleted)
- Tests that must stay green: `tests/skills/test_worker_contract.py`, `tests/core/test_how_we_work_routing_table.py`, `tests/commands/test_routing_plugin_parity.py`, `tests/recommend/`, `tests/docs/test_release_procedure.py`

## Dependents

- The two guide templates are named by `tests/unit/test_cli_install.py` (install snapshot) and by no other code (`rg` over `src`, `scripts`, `tests`, 2026-12-12).
- SKILL lines pinned by text: the Anchor paragraph and the WARN line by `tests/skills/test_post_release_base_branch.py`, two audit rows by `tests/skills/test_worker_contract.py` (design section 2.6).
- The six S13 phrases in the post-release row of HOW-WE-WORK are read by `tests/core/test_how_we_work_routing_table.py`.
- Piece 2 (`#1267`), piece 3 (`#1269`) and prep (`#1321`) edit the routing guide, plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md` and the never-as-worker lists (design section 7.1).

## Pre-check

Read-only check on 2026-12-12 (Glob, Grep, Read; codegraph stale, token `graph:stale`):

- Files named by the 18 tasks: all 16 product files exist on the branch (checked with `test -f`); the two guide templates are the files Task 1 deletes.
- Symbols and lines named: the Anchor paragraph, the WARN bullet, the `**PR target**` and `**Never stage machine-generated / sync-output dirs**` guardrail lines, the Wave 0 `Required`, `STOP` and `Detect previous release tag` bullets exist in SKILL.md; the two audit rows of `tests/skills/test_worker_contract.py` quote the Anchor paragraph and the `Never stage` line (read at the development tip). The design's row E1 to E24 wording was read from the design, not re-derived.
- Dependents no task names: the eval suite `src/superclaude/cli/eval/suites/post_release_command_contract.yaml` (names neither D nor E per design section 9, so no task) and the release page `docs/developer-guide/release-procedure.md` Step 6 (piece 3's, design row 10 of section 7). Neither is edited by this plan on purpose.
- Count: 18 tasks, 0 named files missing, 2 known dependents left out by design.
