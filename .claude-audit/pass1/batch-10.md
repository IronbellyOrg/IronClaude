# Batch 10 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

Method note: I read the first lines of all 50 files (none are binary). Reference searches covered `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `skills/`, `agents/` and `.github/`. I did not grep the root files (`Makefile`, `pyproject.toml`), `.claude/settings.json` or `.dev/`. No Python files are in this batch, so the wiring check did not apply.

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/issue_pipeline/fixtures/recorded/OWNER-INPUT.md` — one-line record (`ISSUE: 452`) of which issue the owner named for the recording. No test opens it; the only mention is the sibling `README.md:3` (pattern `OWNER-INPUT|OWNER_INPUT`, 1 hit). Provenance note or leftover task input: unclear.

## Keep (verified legitimate)

- `tests/cli/eval/fixtures/summary_schema/invalid_missing_required.json` — negative case for the eval summary schema (referenced by: tests/cli/eval/test_summary_schema.py:158)
- `tests/cli/eval/fixtures/summary_schema/valid_full.json` — full valid summary case (referenced by: tests/cli/eval/test_summary_schema.py:149)
- `tests/cli/eval/fixtures/summary_schema/valid_minimal.json` — minimal valid summary case (referenced by: tests/cli/eval/test_summary_schema.py:142)
- `tests/cli/reflect/fixtures/reviewer-personas/reviewer-persona-no-tools.md` — negative fixture for the read-only reviewer guard (referenced by: tests/cli/reflect/test_reviewer_readonly_tools.py:27)
- `tests/cli/reflect/fixtures/stable_contract_1_9_0_block.yaml.txt` — pinned copy of the reflect return contract; 1.9.0 is still the live version in `src/superclaude/skills/sc-reflect-protocol/SKILL.md:727` (referenced by: tests/cli/reflect/test_shadow_skill_contract.py:44)
- `tests/complexity_facts/rescore_expected/compare-all12.stdout.txt` — expected output of `.dev/issues/923/rescore/compare-all12.py`, which exists (referenced by: tests/complexity_facts/test_rescore_scripts.py:173)
- `tests/complexity_facts/rescore_expected/compare.stdout.txt` — expected output of `.dev/issues/923/rescore/compare.py`, which exists (referenced by: tests/complexity_facts/test_rescore_scripts.py:172)
- `tests/hooks/fixtures/launch_level/ob_h1/README.md` — explains the synthetic hook payloads; its presence is asserted (referenced by: tests/hooks/test_launch_level_observations.py:60)
- `tests/hooks/fixtures/launch_level/ob_h1/item1-subagent-ids.json` — synthetic hook payload, item 1 (referenced by: glob `item[1-9]-*.json` at tests/hooks/test_launch_level_observations.py:53)
- `tests/hooks/fixtures/launch_level/ob_h1/item2-skill-keys.json` — synthetic Skill-call payload (referenced by: tests/hooks/test_launch_level_observations.py:66)
- `tests/hooks/fixtures/launch_level/ob_h1/item3-agent-isolation.json` — synthetic Agent-call payload (referenced by: glob at tests/hooks/test_launch_level_observations.py:53)
- `tests/hooks/fixtures/launch_level/ob_h1/item4-typed-implement-prompt.json` — synthetic typed-prompt payload (referenced by: glob at tests/hooks/test_launch_level_observations.py:53)
- `tests/hooks/fixtures/launch_level/ob_h1/item5-monitor-approved-line.json` — synthetic `approved` prompt payload (referenced by: tests/hooks/test_launch_level_guard.py:4005)
- `tests/hooks/fixtures/launch_level/ob_h1/item6-taskcreate.json` — synthetic TaskCreate payload (referenced by: glob at tests/hooks/test_launch_level_observations.py:53)
- `tests/hooks/fixtures/launch_level/ob_h1/item7-sendmessage-mcp.json` — synthetic MCP tool payload (referenced by: glob at tests/hooks/test_launch_level_observations.py:53)
- `tests/hooks/fixtures/launch_level/ob_h1/item8-claude-no-p.json` — synthetic `claude` command payload (referenced by: glob at tests/hooks/test_launch_level_observations.py:53)
- `tests/hooks/fixtures/launch_level/ob_h1/item9-tool-names.json` — synthetic Edit-call payload (referenced by: glob at tests/hooks/test_launch_level_observations.py:53)
- `tests/hooks/fixtures/worker_stop/README.md` — records the observed shape and status values behind the worker Stop guard (referenced by: src/superclaude/hooks/scripts/worker-stop-guard.sh:143)
- `tests/hooks/fixtures/worker_stop/orca-worker-list.json` — synthetic Orca worker-list reply (referenced by: tests/hooks/test_worker_stop_guard_identity.py:25)
- `tests/issue_pipeline/fixtures/recorded/README.md` — provenance of the three recorded GitHub replies beside it, which tests load from this folder at tests/issue_pipeline/test_reads.py:16. No file names the README itself (pattern `fixtures/recorded`, 0 hits for this folder).
- `tests/issue_pipeline/fixtures/recorded/comments-page1.json` — recorded issue comments reply (referenced by: tests/issue_pipeline/test_reads.py:104)
- `tests/issue_pipeline/fixtures/recorded/edits-page1.json` — recorded edits GraphQL reply (referenced by: tests/issue_pipeline/test_reads.py:332)
- `tests/issue_pipeline/fixtures/recorded/events-page1.json` — recorded issue events reply (referenced by: tests/issue_pipeline/test_reads.py:309)
- `tests/issue_watch/fixtures/_assumed_shape/gh_api_user_include.json` — assumed `gh api user --include` reply (referenced by: tests/issue_watch/conftest.py:942)
- `tests/issue_watch/fixtures/_assumed_shape/gh_api_user_include_429.json` — assumed rate-limited user reply (referenced by: tests/issue_watch/conftest.py:947)
- `tests/issue_watch/fixtures/_assumed_shape/gh_collaborators_admin.json` — collaborator list, admin read (referenced by: tests/issue_watch/test_github.py:2794)
- `tests/issue_watch/fixtures/_assumed_shape/gh_collaborators_maintain_with_admin.json` — collaborator list, maintain read (referenced by: tests/issue_watch/test_github.py:2793)
- `tests/issue_watch/fixtures/_assumed_shape/gh_graphql_insufficient_scopes.json` — assumed GraphQL scope error (referenced by: tests/issue_watch/conftest.py:627)
- `tests/issue_watch/fixtures/_assumed_shape/gh_graphql_rate_limited.json` — assumed GraphQL rate-limit error (referenced by: tests/issue_watch/conftest.py:628)
- `tests/issue_watch/fixtures/_assumed_shape/gh_issue_list.json` — assumed `gh issue list` reply (referenced by: tests/issue_watch/conftest.py:967)
- `tests/issue_watch/fixtures/_assumed_shape/gh_issue_reread.json` — assumed issue re-read reply (referenced by: tests/issue_watch/conftest.py:1156)
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_auth_401.json` — assumed bad-credentials error text (referenced by: tests/issue_watch/conftest.py:620)
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_403_plain.json` — assumed plain 403 error text (referenced by: tests/issue_watch/test_cli.py:592)
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_404.json` — assumed 404 error text (referenced by: tests/issue_watch/test_github.py:2914)
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_502.json` — assumed 502 error text (referenced by: tests/issue_watch/conftest.py:623)
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_rate_403.json` — assumed 403 rate-limit text (referenced by: tests/issue_watch/conftest.py:622)
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_rate_429.json` — assumed 429 rate-limit text (referenced by: tests/issue_watch/conftest.py:621)
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_scope_read_project.json` — assumed missing-scope error text (referenced by: tests/issue_watch/conftest.py:624)
- `tests/issue_watch/fixtures/_assumed_shape/graphql_edits.json` — assumed edits query reply (referenced by: tests/issue_watch/conftest.py:1102)
- `tests/issue_watch/fixtures/_assumed_shape/graphql_issue_field_events.json` — issue field events reply, real shape with trimmed values (referenced by: tests/issue_watch/test_github.py:1761)
- `tests/issue_watch/fixtures/_assumed_shape/graphql_project_items.json` — assumed project items reply (referenced by: tests/issue_watch/conftest.py:1128)
- `tests/issue_watch/fixtures/_assumed_shape/orca_launch_empty_operation_id.json` — launch reply with an empty operation id (referenced by: tests/issue_watch/test_launch.py:1091)
- `tests/issue_watch/fixtures/_assumed_shape/orca_launch_no_operation_id.json` — launch reply with no operation id (referenced by: tests/issue_watch/test_launch.py:1078)
- `tests/issue_watch/fixtures/_assumed_shape/orca_launch_replay_refused_locally.json` — assumed local replay refusal (referenced by: tests/issue_watch/test_cycle.py:10415)
- `tests/issue_watch/fixtures/_assumed_shape/orca_launch_unknown.json` — assumed unknown-outcome launch error (referenced by: tests/issue_watch/conftest.py:495)
- `tests/issue_watch/fixtures/_assumed_shape/orca_retry_error_envelope.json` — assumed retry error with exit 0 (referenced by: tests/issue_watch/test_launch.py:1236)
- `tests/issue_watch/fixtures/_assumed_shape/orca_retry_refused.json` — assumed retry refusal (referenced by: tests/issue_watch/test_launch.py:1194)
- `tests/issue_watch/fixtures/_assumed_shape/rest_comments_marker.json` — assumed comment-marker reply (referenced by: tests/issue_watch/conftest.py:584)
- `tests/issue_watch/fixtures/_assumed_shape/rest_events_page.json` — assumed events page reply (referenced by: tests/issue_watch/conftest.py:546)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none)

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0

Notes for later passes:
- The 26 `_assumed_shape` files are pinned as a set: `tests/issue_watch/test_github.py:713` asserts the folder holds exactly 26 JSON files, and `tests/issue_watch/test_github.py:730` fails if any of them is not loaded by name in a test. Removing one breaks both tests.
- `docs/designs/issue-watcher.md:904` says a live test is meant to replace every one of these assumed files with captured replies. Most still say UNVERIFIED in their own `source` line, so that replacement is unfinished; this is not a reason to delete them.
- The two `rescore_expected` files depend on scripts under `.dev/issues/923/rescore/`, so archiving that folder would break `tests/complexity_facts/test_rescore_scripts.py`.
