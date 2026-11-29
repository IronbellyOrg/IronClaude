# Codegraph grounding: TASK-WF-issueSummary-20261126-182455 (regenerated plan)

## Run state

- index_state: stale (carried from the first run of this workflow: checked_at 2026-11-26T17:57:05Z; the CLI reported a truncated index and the codegraph server later disconnected; no second readiness check is run in one run)
- tokens: graph:stale, graph:unlisted
- floor used: Grep, Glob and Read for every lookup.

## Resolved symbols

Read directly from the files on 2026-11-26 (line numbers as in the plan): `record.py` (SCHEMA_VERSION 31, BACKOFF 437, mark_pending 538, mark_claimed 654, day_cap_count 699, reset_entry 706, set_considered 738, init_state 753, DRY_RUN_FILE 805, dry-run key check 818 to 820, 856), `cycle.py` (DAY_CAP 36, config version 54, _events 882, _hit 905, _examine 976 with _hit calls at 972 and 1009, project_check 1025, _revalidate 1055, build_claim_prompt 1149, _commit_store 1223, PROMPT_PATTERN use 1449), `predicates.py` (CLAIM_MARKER 14, ProjectItem 121, ALLOWED_STATUSES 300, marker_in_window 327), `github.py` (CLAIM_MARKER jq filter 66, argv_comments 298, events 997, marker_comments 1019, project_items 1070, reread 1127), `complete.py` (END_STATUS 55, MOVE_MUTATION 123, result_marker 130, _select 260, _marker_present 312, complete 346), `cli.py` (complete command 226, stage-status 409), `stage_predicates.py` (no-plan-reply 262 to 264), `launch-level-guard.sh` (IMPL:W deny at 807, release 351 to 354), `orca_worktree.py` (STAGES 757, render_prompt 760, already_launched 1751 to 1764, stage choices 1918), `launch-prompt.md` (plan block 45, result block 54).

## Dependents

Unchanged from the first plan of this workflow run (see the archived package of the superseded plan), plus: `argv_comments` callers (`marker_comments` only), `StoreDoc` constructors (`init_state`, `validate`, `set_considered` and every `replace(doc, ...)` caller), `SCHEMA_VERSION` readers (record.py lines 31, 220 to 237, 763, 820, 856; about 20 test sites), `STAGES` readers (`orca_worktree.py` argparse, `brief.py`).

## Pre-check

Checked 2026-11-26 after the gate passed: every path the plan names exists except `tests/issue_pipeline/test_claim_status.py`, which Task 12 creates (expected). Symbols resolved: all of the above. Not verified: the exact assertion lines of the `SCHEMA_VERSION` and Status-list tests in `tests/issue_watch/` (named by search method, the executor re-finds them); the `source.md` heading `# Summary: #<N> ` for every past claim (verified for issue 891 only).
