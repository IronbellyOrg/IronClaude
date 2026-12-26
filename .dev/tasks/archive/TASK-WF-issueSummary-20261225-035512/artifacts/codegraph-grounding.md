# Codegraph grounding: TASK-WF-issueSummary-20261225-035512

## Run state

- index_state: stale
- checked_at: 2026-12-25T03:55Z
- worktree_root: the issue-1742 worktree (repo root of this package)
- projectPath: the same worktree root
- access: mcp (lookup tools listed), not used
- tokens: graph:stale
- Why stale: `codegraph_status` reported 0 added, 0 modified, 0 removed, but also "Pending resolution: 146747 references from an interrupted index run; some caller/impact edges are missing". Caller and impact answers could be incomplete, so this run used the floor (Grep, Read) for every lookup.

## Resolved symbols

All in `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` (1127 lines, Read in full on 2026-12-25):

- `LIMIT` (line 53), `LOCK_SECONDS` (64), `JEV_FIELDS` (121)
- `locked` (297), `create_record` (350), `read_records` (378), `update_record` (383)
- `post` (440), `check_reply` (474), `_reason` (495), `not_sent` (508), `send_all` (513), `run_job` (589)
- `_listed` (695), `_coverage` (704), `_row` (729), `_total` (752), `report_text` (764), `maybe_report` (880)
- `_fill_and_send` (937), `start` (974), `_start` (1006)
- `_set_up` (1018), `begin_check` (1027), `read_check` (1069), `_arm` (1101), `main` (1110)

Test file `tests/skills/test_issue_jev_trial.py` (1421 lines): helpers `repo` (38), `_draft` (60), `Fake` (340), `fake` (350), `_job` (396), `_fill` (699), `_scored` (706), `_twenty` (723), `armed` (863), `_filing` (871), `_start` (877), `_wait` (886), `_many` (1187), `_arm` (1191); tests `test_a_reply_cut_off_partway_is_a_network_error` (567), `test_an_error_after_the_record_leaves_it_not_run` (1053), `test_a_passed_check_switches_the_trial_on_and_takes_no_place` (1261).

## Dependents

Grep for `jev_trial` under `src/`, `tests/`, `docs/`, `plugins/`, `scripts/` (4 files, 9 hits):

- `tests/skills/test_issue_jev_trial.py`: the script's own tests (imports it as `jev`).
- `tests/skills/test_decide_pipeline_suite.py`: pins the `TARGET = 20` text of the script; no task changes `TARGET`.
- `src/superclaude/skills/sc-issue-protocol/refs/create.md` line 49: runs `start --draft <D>` and repeats its one line; it does not parse the line, so a changed wording breaks nothing there.
- `src/superclaude/skills/sc-issue-protocol/SKILL.md` line 49: one table row describing the script; still true after the changes.

No other module imports the script; every changed function is called only inside the script and from its test file.

## Pre-check

- Checked 8 tasks against the two delivery files (Read in full, floor only, token graph:stale).
- Files named by tasks: both exist (`src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, `tests/skills/test_issue_jev_trial.py`); `refs/create.md` line 49 exists and is named as unchanged.
- Symbols named by tasks: all resolve at the cited lines (see Resolved symbols).
- Dependents named: real (see Dependents). Dependents of touched symbols that no task names: none.
- Result: 8 of 8 tasks grounded, 0 unresolved.
