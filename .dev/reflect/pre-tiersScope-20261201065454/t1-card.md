# Tier 1 reflection card (UC-1, orchestrator pass)

## Deviation and structure notes (analyzer slice)

- The plan has 10 tasks in 3 phases. Tasks 2 to 5 name 2 + 5 + 4 + 1 = 12 source agents, which matches the 12 files with `model: sonnet` today (Grep `-l '^model: sonnet'` on `src/superclaude/agents/`, 2026-12-01, recorded in `artifacts/codegraph-grounding.md` in the plan package).
- The spec (source.md:18) says the docs sentences sit at lines "3, 33, 50 and 150"; Task 8 says "3, 33, 50 and 194". The grounding pre-check found the issue 932 text at 3, 33, 50 and 194, so the plan follows the live file. The plan does not tell the executor that the spec's 150 is stale.
- Task 7 says to add the new test "directly after `test_every_agent_has_an_explicit_model_outcome` (line 186)". That function spans lines 186 to 198 of `tests/skills/test_model_alias_policy.py` and the next test starts at line 201, so the insert point is after line 198, not line 186.
- Task 1's sweep covers `src/superclaude/skills`, `src/superclaude/commands`, `src/superclaude/cli` and the plugin skill and command trees. The spec names only the first three, so the plan is wider; no gap.

## Coverage and acceptance (qa slice)

- 17 inferred requirement rows; 16 map to tasks and 1 (live proof, PR, result.md) is excluded by the spec itself ("Outside the plan"). Parsed ids: 0, so coverage is `parsed-sparse`. See `artifacts/coverage-matrix.md`.
- Task 10 acceptance counts 33 agent files: 12 sources + 1 plugin mirror = 13 files that change an existing line (`1 1`), plus 20 plugin copies that gain a line (`1 0`). The arithmetic matches Tasks 2 to 6.
- Task 6's pytest list covers the two tests that read `plugins/superclaude/agents/pm-agent.md` (`tests/commands/test_help_text_fixes.py:91`, `tests/skills/test_review_severity_rule.py:429`) and the byte-equality test for `implement-retry-adviser`. `tests/agents/test_workflow_reviser_readonly.py:53` covers the workflow-reviser mirror.
- Task 7's acceptance asks the executor to change a plugin copy temporarily and restore it byte for byte with a `git hash-object` check. The proof is useful, and it mutates a delivery file mid-task.
- Task 10 stages `.dev/tasks`, `.dev/issues/916`, the agent folders, the test and the docs page, but not `.dev/reflect/pre-tiersScope-*`, which `git check-ignore` shows is not ignored. That is outside the plan's acceptance list; the commit step after the plan must stage it.

## Structural / tech-debt (refactorer slice)

- The new test reuses `_frontmatter_model` (test file line 134) and `_rel` (line 118); no new helper is added.
- No allow-list needs a change for `claude-gw-tier1b` in an ordinary agent: `_model_allowed` (lines 152 to 161) accepts any id in `TIER_IDS` (lines 67 to 72) under `src/superclaude/agents/`, the parametrized `test_ordinary_agent_model_boundary` (line 382) already covers every tier id, and `test_tier_ids_appear_only_in_allowed_paths` (line 228) allows `src/superclaude/agents/`.
- The `sonnet` alias exports `claude-gw-tier1b[1m]` (`docs/reference/model-aliases.md` lines 11 to 13) while the new line is the bare id `claude-gw-tier1b`. The docs say the `[1m]` suffix does not raise or lower any window (lines 15 and 167). So "no behaviour change" is plausible but the served model for the bare id is UNVERIFIED until the live proof.
- The plan keeps `test_cleanup_audit_docs_match_the_audit_scanner_pin` by name and updates its docstring; it is the only test line in the repo that asserts `sonnet` for these agents (Grep of `tests/`, grounding artifact).

## Self-assessed confidence

0.85 (not the calibrated value).
