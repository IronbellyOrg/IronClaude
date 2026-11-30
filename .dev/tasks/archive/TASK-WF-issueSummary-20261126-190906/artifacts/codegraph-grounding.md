# Codegraph grounding: TASK-WF-issueSummary-20261126-190906 (regenerated plan, revision 2)

## Run state

- index_state: stale (carried from the earlier run of the same session: checked_at 2026-11-26T17:57:05Z; the CLI reported a truncated index and the codegraph server later disconnected; this `--revise` run did not run a second readiness check)
- tokens: graph:stale, graph:unlisted
- floor used: Grep, Glob and Read for every lookup.

## Resolved symbols

Read from the files on 2026-11-26 in this session (line numbers as in the plan): `record.py` (SCHEMA_VERSION 31, mark_pending 538, mark_claimed 654, day_cap_count 699, reset_entry 706, set_considered 738, init_state 753, dry-run key and version checks 818 to 820 and 856), `cycle.py` (MAX_CANDIDATES 34, DAY_CAP 36, config version 54, _locked_body 734, _events 882, _hit 905, _examine 976 with `_hit` calls at 972 and 1009, _revalidate 1055, _launch 1115, build_claim_prompt 1149, _commit_store 1223, PROMPT_PATTERN use 1449), `predicates.py` (CLAIM_MARKER 14, with_approval_field 206, ALLOWED_STATUSES 300, live_item 316, marker_in_window 327), `github.py` (CALL_CAP 49, CLAIM_MARKER filter 66, argv_comments 298, events 997, marker_comments 1019, project_items 1070, approval_events 1098, reread 1127), `complete.py` (END_STATUS 55, MOVE_MUTATION 123, result_marker 130, _select 260, _marker_present 312, complete 346), `cli.py` (complete command 226, `_load_stage_inputs` 266, stage-status 409), `launch-level-guard.sh` (release 351 to 354, IMPL:W deny 807, TAMPER pattern 455; the plugin copy `plugins/superclaude/hooks/scripts/launch-level-guard.sh` exists), `orca_worktree.py` (STAGES 757, render_prompt 760, already_launched 1751 to 1764, stage choices 1918), `launch-prompt.md` (plan block 45, result block 54), `claim.md` (summary fallback line 56, Wave 7 copy 103 to 105, Wave 8 118 to 126), `implement.md` (no `unattended` text: 0 matches).

## Dependents

As for the earlier plan of this session (archived packages of the superseded plans), plus: `StoreDoc` constructors and `replace(doc, ...)` callers, `SCHEMA_VERSION` readers (about 20 test sites), `argv_comments` (callers: `marker_comments`), `STAGES` readers (`orca_worktree.py` argparse), the guard TAMPER `case` pattern and its tests in `tests/hooks/test_launch_level_guard.py`.

## Pre-check

Checked 2026-11-26 after the gate passed with `test -e` on every `src/`, `tests/`, `docs/` and `plugins/` path the plan names: all exist except `src/superclaude/cli/issue_pipeline/claim_status.py` and `tests/issue_pipeline/test_claim_status.py`, which Task 12 creates (expected). Symbols resolved: all of the above. Not verified: the exact assertion lines of the `SCHEMA_VERSION` and Status-list tests in `tests/issue_watch/` (named by search method; the executor re-finds them); the `source.md` heading `# Summary: #<N> ` for claims other than issue 891.
