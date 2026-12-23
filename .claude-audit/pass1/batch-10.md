# Batch 10 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/hooks/fixtures/launch_level/ob_h1/item7-sendmessage-mcp.json` — tests/hooks/test_launch_level_observations.py:53 (glob)
- `tests/hooks/fixtures/launch_level/ob_h1/item8-claude-no-p.json` — tests/hooks/test_launch_level_observations.py:53 (glob)
- `tests/hooks/fixtures/launch_level/ob_h1/item9-tool-names.json` — tests/hooks/test_launch_level_observations.py:53 (glob)
- `tests/hooks/fixtures/worker_stop/README.md` — src/superclaude/hooks/scripts/worker-stop-guard.sh:143
- `tests/hooks/fixtures/worker_stop/orca-worker-list.json` — tests/hooks/test_worker_stop_guard_block.py:27
- `tests/issue_pipeline/fixtures/recorded/OWNER-INPUT.md` — tests/issue_pipeline/fixtures/recorded/README.md:3 (provenance note; no code reads it)
- `tests/issue_pipeline/fixtures/recorded/README.md` — documents the folder loaded at tests/issue_pipeline/test_reads.py:16; not referenced by name
- `tests/issue_pipeline/fixtures/recorded/comments-page1.json` — tests/issue_pipeline/test_stage_predicates.py:195
- `tests/issue_pipeline/fixtures/recorded/edits-page1.json` — tests/issue_pipeline/test_stage_predicates.py:197
- `tests/issue_pipeline/fixtures/recorded/events-page1.json` — tests/issue_pipeline/test_stage_predicates.py:196
- `tests/issue_watch/fixtures/_assumed_shape/gh_api_user_include.json` — tests/issue_watch/conftest.py:938
- `tests/issue_watch/fixtures/_assumed_shape/gh_api_user_include_429.json` — tests/issue_watch/conftest.py:943
- `tests/issue_watch/fixtures/_assumed_shape/gh_collaborators_admin.json` — tests/issue_watch/test_github.py:2794
- `tests/issue_watch/fixtures/_assumed_shape/gh_collaborators_maintain_with_admin.json` — tests/issue_watch/test_github.py:2793
- `tests/issue_watch/fixtures/_assumed_shape/gh_graphql_insufficient_scopes.json` — tests/issue_watch/conftest.py:623
- `tests/issue_watch/fixtures/_assumed_shape/gh_graphql_rate_limited.json` — tests/issue_watch/conftest.py:624
- `tests/issue_watch/fixtures/_assumed_shape/gh_issue_list.json` — tests/issue_watch/conftest.py:963
- `tests/issue_watch/fixtures/_assumed_shape/gh_issue_reread.json` — tests/issue_watch/conftest.py:1152
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_auth_401.json` — tests/issue_watch/conftest.py:616
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_403_plain.json` — tests/issue_watch/test_cli.py:592
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_404.json` — tests/issue_watch/test_github.py:2914
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_http_502.json` — tests/issue_watch/conftest.py:619
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_rate_403.json` — tests/issue_watch/conftest.py:618
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_rate_429.json` — tests/issue_watch/conftest.py:617
- `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_scope_read_project.json` — tests/issue_watch/conftest.py:620
- `tests/issue_watch/fixtures/_assumed_shape/graphql_edits.json` — tests/issue_watch/conftest.py:1098
- `tests/issue_watch/fixtures/_assumed_shape/graphql_issue_field_events.json` — tests/issue_watch/test_github.py:1761
- `tests/issue_watch/fixtures/_assumed_shape/graphql_project_items.json` — tests/issue_watch/conftest.py:1124
- `tests/issue_watch/fixtures/_assumed_shape/orca_launch_empty_operation_id.json` — tests/issue_watch/test_cycle.py:4201
- `tests/issue_watch/fixtures/_assumed_shape/orca_launch_no_operation_id.json` — tests/issue_watch/test_cycle.py:4190
- `tests/issue_watch/fixtures/_assumed_shape/orca_launch_replay_refused_locally.json` — tests/issue_watch/test_cycle.py:10335
- `tests/issue_watch/fixtures/_assumed_shape/orca_launch_unknown.json` — tests/issue_watch/conftest.py:491
- `tests/issue_watch/fixtures/_assumed_shape/orca_retry_error_envelope.json` — tests/issue_watch/test_launch.py:1236
- `tests/issue_watch/fixtures/_assumed_shape/orca_retry_refused.json` — tests/issue_watch/test_launch.py:1194
- `tests/issue_watch/fixtures/_assumed_shape/rest_comments_marker.json` — tests/issue_watch/conftest.py:580
- `tests/issue_watch/fixtures/_assumed_shape/rest_events_page.json` — tests/issue_watch/conftest.py:542
- `tests/issue_watch/fixtures/captured/orca_launch_success.json` — tests/issue_watch/conftest.py:485
- `tests/issue_watch/fixtures/captured/orca_retry_conflict.json` — tests/issue_watch/test_launch.py:1214
- `tests/issue_watch/fixtures/captured/orca_retry_success.json` — tests/issue_watch/test_launch.py:1191
- `tests/merged_pr_log/fixtures/commits/IronbellyOrg-alpha-103.json` — tests/merged_pr_log/test_merged_pr_log.py:74
- `tests/merged_pr_log/fixtures/commits/IronbellyOrg-alpha-104.json` — tests/merged_pr_log/test_merged_pr_log.py:77
- `tests/merged_pr_log/fixtures/orgs/IronbellyGroup-repos-run1.json` — tests/merged_pr_log/test_merged_pr_log.py:65 (built path)
- `tests/merged_pr_log/fixtures/orgs/IronbellyGroup-repos-run2.json` — tests/merged_pr_log/test_merged_pr_log.py:65 (built path)
- `tests/merged_pr_log/fixtures/orgs/IronbellyOrg-repos-run1.json` — tests/merged_pr_log/test_merged_pr_log.py:64
- `tests/merged_pr_log/fixtures/pulls/IronbellyGroup-delta-new.json` — tests/merged_pr_log/test_merged_pr_log.py:83
- `tests/merged_pr_log/fixtures/pulls/IronbellyGroup-gamma.json` — tests/merged_pr_log/test_merged_pr_log.py:71
- `tests/merged_pr_log/fixtures/pulls/IronbellyOrg-alpha.json` — tests/merged_pr_log/test_merged_pr_log.py:66
- `tests/merged_pr_log/fixtures/pulls/IronbellyOrg-beta-private.json` — tests/merged_pr_log/test_merged_pr_log.py:68
- `tests/merged_pr_log/fixtures/pulls/IronbellyOrg-quiet.json` — tests/merged_pr_log/test_merged_pr_log.py:70
- `tests/merged_pr_log/fixtures/rate_limit.json` — tests/merged_pr_log/test_merged_pr_log.py:79

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
