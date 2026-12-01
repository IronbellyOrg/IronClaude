# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 4507 files, 0 added, 0 modified, 0 removed; latest file indexed 2026-12-01T06:49:00Z)
- checked_at: 2026-12-01T06:50Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-916
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-916
- access: MCP
- tokens: none. The change is Markdown frontmatter plus one test file and one docs page, so no symbol lookup beyond Grep and Read was needed.

## Resolved symbols

- `src/superclaude/agents/`: the 12 agents with `model: sonnet` are audit-analyzer, audit-comparator, audit-consolidator, audit-scanner, audit-validator, confidence-calibrator, eval-docs-loader, eval-run-reporter, evidence-validator, reflect-reviewer, reuse-auditor, workflow-reviser (Grep `-l '^model: sonnet'`, 2026-12-01).
- `tests/skills/test_model_alias_policy.py`: `test_every_agent_has_an_explicit_model_outcome` at line 186; `test_cleanup_audit_docs_match_the_audit_scanner_pin` at line 323 asserts `_frontmatter_model(SRC / "agents/audit-scanner.md") == "sonnet"` at line 325; helpers `_frontmatter_model`, `_rel`, `_gateway_id_allowed`, `TIER_IDS`, `SRC`.
- `plugins/superclaude/agents/`: 22 agent copies plus `__init__.py` (no README). Model lines today: `implement-retry-adviser.md` inherit, `workflow-reviser.md` sonnet, the other 20 none.
- `docs/reference/model-aliases.md`: lines about issue 916 and 932 at 3, 33, 50 and 194 (Grep `#932`, `#916`).

## Dependents

- `tests/agents/test_workflow_reviser_readonly.py` requires `plugins/superclaude/agents/workflow-reviser.md` byte-equal to its source.
- `tests/skills/test_task_workspace_lifecycle.py:919-923` requires the plugin copy of `implement-retry-adviser.md` byte-equal to its source (already inherit, not edited here).
- Tests that read the 12 agents' files: `tests/audit/test_agent_regression.py`, `tests/cli/reflect/test_reviewer_readonly_tools.py`, `tests/cli/reflect/test_reviewer_brief_constraints.py`, `tests/agents/test_codegraph_rosters.py`, `tests/troubleshoot/test_diagnostic_worker_contract.py`, `tests/troubleshoot/test_inline_fallback_parity.py`, `tests/skills/test_review_severity_rule.py`, `tests/skills/test_codegraph_adoption.py`, `tests/skills/test_worker_contract.py`, `tests/pr_submit/` (finding_verify, merge_guard, cosmos, conflict_sync) and `tests/unit/test_cli_install.py`. None asserts `sonnet` for these agents except the audit-scanner assertion above (Grep for `model: sonnet|== "sonnet"` in `tests/`).
- The `.claude/agents/` dev copies are ignored output of `make sync-dev`; the audit tests read them, so each task that runs those tests runs `make sync-dev` first.
- Callers that pass a per-call model (a per-call model beats frontmatter): `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 7.1 starts `reflect-reviewer` with model aliases by design. A first quick name sweep of the three trees was too narrow (its pattern found no model mention for any of the 12); Task 1 redoes it with a plain name match.

## Pre-check

Checked 2026-12-01 (Wave 4, Grep and Read, no new readiness check): all 12 source agents named in Tasks 2 to 5 say `model: sonnet`; the 20 plugin copies of Task 6 exist, have no model line, and their sources say `model: inherit`; `plugins/superclaude/agents/workflow-reviser.md` is byte-equal to its source today; `docs/reference/model-aliases.md` lines 3, 33, 50 and 194 each mention issue 932; `.dev/issues/916/blocker.md` has its title on line 1 and no `Resolved` section. No dependent of the touched files is left without a task.
