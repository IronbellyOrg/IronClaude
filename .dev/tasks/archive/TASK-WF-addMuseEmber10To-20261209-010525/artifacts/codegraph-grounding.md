# Codegraph grounding (workflow run; the readiness check ran once for this run, before the regenerate route)

## Run state

- index_state: fresh
- checked_at: 2026-12-08T23:55:43Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/model-tiers-v5-ember-tier4
- projectPath passed on every call: the worktree_root above
- access: mcp
- graph tokens recorded: graph:truncated (caller rows were shorter than the real call sites; Grep found the rest)
- Regenerate route: the first package (TASK-WF-addMuseEmber10To-20261208-235543) holds the full first grounding note; this one carries the facts the new plan relies on.

## Resolved symbols

- model_window (src/superclaude/skills/ccsession-tag/models.py:720): call sites models.py:961 and tests/unit/test_ccsession_tiers.py:283-288, :307, :663, :1634, :2756-2757.
- tier_access (models.py): builds every tier; a missing T4Model04 slot stops all tier launches (models.py:666-669).
- named_fallback (src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:443): named requests take the requested model's own window (proxy:465); tier walks skip a smaller window (proxy:867-869).
- main (models.py:907): commands tier-resolve (:919), model-resolve (:948), tiers (:997), status (:1073).

## Dependents

- Tests that read or pin the JSON or the review tier file: tests/unit/test_ccsession_tiers.py, tests/unit/test_ccsession_tag.py, tests/unit/test_cli_install.py, tests/skills/test_model_alias_policy.py, tests/skills/test_issue_worker_agents.py, tests/skills/test_issue_judge_agents.py, tests/review/test_review_panel_live7.py, test_review_panel_reflect_profile.py, test_review_panel.py, test_review_panel_exclusion.py, test_review_cli.py, test_review_loop_end_to_end.py, test_review_reflect_templates.py.
- Tests that name MODEL-TIERS or CHANGELOG: tests/audit/test_full_docs_audit.py, tests/commands/test_worktrees_command.py, tests/estimate/test_classify_paths.py, tests/pr_submit/test_conflict_sync_protocol.py, tests/unit/test_cli_install.py.
- Docs: docs/reference/review-panel-live7.md, docs/reference/model-aliases.md.
- /sc:pr-submit flags (src/superclaude/commands/pr-submit.md:8, :51, :56): --base, --head, --title, --body; no --body-file.

## Pre-check

Checked 2026-12-09T01:15Z with Grep and Read against the reflect findings of the first plan: the named files, symbols and tests exist (see the first package's pre-check); the review's blocking findings B1 to B4 and medium findings M1 to M10 are each addressed in the new plan text (B1 Task 28, B2 and B4 Task 25, B3 Tasks 1, 7 and 13, M1 Task 28, M2 Task 5, M3 and M4 Task 19, M5 Task 9, M6 Task 6, M7 Tasks 15 and 19, M8 Task 22, M9 Task 28, M10 Constraints and Task 25).
