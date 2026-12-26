# Source snapshot (inline prompt with its expanded file references)

Origin: inline prompt given to /sc:workflow on 2026-12-26, flags --depth standard --handoff none.

## Prompt

Issue 1765, part 05: swarm run reports failed and partial runs in the exit code and records real times. Work item text: /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/issues/1765/sub-issues/05-exit-codes-and-times.md ; design: /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/issues/1765/design-spec.md part A.2 row D5 and part B section D5. Practice and mock transports only, no model call, no real swarm run. One commit; new test ids that two CI lanes collect get keep rows in tests/ci_support/ledger.yaml (approver COORD-IronClaude, 2026-12-26) and the pinned counts in tests/ci_support/test_selection_check.py in that same commit. Only the affected test files while building, the full run once before the commit.

## Reference 1, in full: .dev/issues/1765/sub-issues/05-exit-codes-and-times.md

# Swarm run: report failed and partial runs in the exit code, and record real times

Parent: issue 1765 (swarm command line faults). Findings: C-0467, C-0466. Size: at most 4 hours (a ceiling from the parent's effort table, not measured). Grade: medium.

## In plain words

Background: `superclaude swarm run` exits with code 0 for every run that finishes, even when all reviewers failed. A script or skill that checks only the exit code takes a failed run for a success. The result file (`return-contract.yaml`) also leaves its start time, finish time and duration empty.

What each answer does: No answer needed. This is a work item.

Risks: callers that treat every non-zero code as failure will now stop on a partial run. The two known callers (the bare-review skill and the swarm wizard's reference list) change in the same pull request; other callers need the notice in the pull request text.

## What it delivers

The exit code of `swarm run`, new and resumed, reports the run's status, and the result file holds start, finish and elapsed time.

| Code | Meaning |
|---|---|
| 0 | success (also: a background job was launched). It does not promise a merged report; the caller reads `merged_path`. |
| 1 | failed, or refused before any model was called |
| 2 | usage error, as today |
| 3 | partial: enough reviewers succeeded, but not all (new) |
| 130 | interrupted, as today |

1. A new constant `EXIT_PARTIAL = 3` and one table from status to code in `src/superclaude/cli/swarm/commands.py`, used by new and resumed runs.
2. For codes 1 and 3, one line on the error output: `swarm run: status=<status> succeeded=<M>/<N>; see <contract path>`. The path is given only when this attempt wrote a result file.
3. Start, finish and elapsed time are passed to every result-writing call. On resume they describe the resumed attempt only.
4. Same pull request, never separated: `src/superclaude/skills/sc-bare-review/SKILL.md` lines 41-42 are replaced so that exit 3 is not a stop (continue with the reviews that succeeded and say the result is partial) and any other non-zero exit is a stop; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md:10` gains code 3. The exact replacement text is in the design specification.
5. `swarm status` keeps its own rule (1 for partial and failed).

Full design: `.dev/issues/1765/design-spec.md`, part A.2 row D5 and part B section D5.

## Acceptance checks

- With the default status rule, 3 of 3 reviewers gives 0, 2 of 3 gives 3, and 0 or 1 of 3 gives 1, for new and resumed runs.
- With a custom status rule, the computed status decides the code.
- The table has exactly one entry per status value.
- The error line never names a result file that this attempt did not write.
- The times are filled, finish is not before start, and the elapsed value is a whole number of 0 or more.
- The bare-review skill file holds the sentence that exit 3 is not a stop.

## Failing-first tests

Tests live in `tests/swarm/`. Stub workers and a patched clock; no model call, no skill run.

| Test file | What it asserts |
|---|---|
| `test_commands_run.py` | New runs give the codes above and the exact error line; the table covers every status; a custom status rule decides the code. |
| `test_commands_run.py` | Reused folder with an older result file and completion file: the code and error line describe the current attempt only, for 0, 3 and 1. |
| `test_resume_crash_recovery.py` | Resumed runs give the same codes. |
| `test_done_sentinel.py` | For partial and failed runs the order is result file, state, completion file. |
| `test_contract_emission.py` | With a patched clock, new, resumed and failed-start result files hold the expected times. |
| `test_bare_review_parity.py` | The partial scenario exits 3, and the skill file holds the new sentence. |

Tests that pin exit 0 for a run that did not succeed, found by reading (the suite may show more): `test_commands_run.py:579, :1000`, `test_bare_review_parity.py:272`, `test_resume_crash_recovery.py:693`, `test_raw_retention.py:91`, `test_battle_resume_20261120.py:188, :354`. Fake dispatch functions that return no reviewers (`test_swarm_run_inputs.py:185, 411`, `test_commands_run.py:312, 415`, `test_tmux_fallback.py` test at line 200) must return successful reviewers; the assertion is not weakened.

## Gate

`uv run pytest tests/swarm`, `make lint`, and because a skill file changes also `make sync-dev` and `make verify-sync` (stage only the `src/` side) pass before the single commit.

## Document lines to correct

`docs/swarm/command-reference.md:7-8, 63-70`; `docs/swarm/README.md:128-136`; `docs/swarm/operator-runbook.md:28`. Check each line before editing; the list comes from reading.

## What it needs first

Deliverable 04 merged: its `_finish_run` and its failed-start result file are used here.

## Parallel work

It may run beside deliverable 06 only. It shares `commands.py` with 01 to 04.

## Reference 2: .dev/issues/1765/design-spec.md, rules of section 2 and part B section D5 (line numbers in it were read before parts 01 to 04 changed the files, so each is a lead to check, not a fact)

- **R1. Failing first.** Each new test is run before the change and must fail for the reason the finding gives, unless its row says that it already passes. The pull request shows that output and the passing output.
- **R2. No paid call.** Tests use the stub transport, `httpx.MockTransport` or a patched dispatch function. No test starts a real swarm run against a proxy.
- **R3. Gate.** `uv run pytest tests/swarm` and `make lint` pass before the single commit. `uv run pytest tests/cli/reflect` also runs when `reduce.py`, `normalize.py`, `merge.py` or the transport factory changed. `make sync-dev` and `make verify-sync` run only when a skill file changed; stage only the `src/` side.
- **R4. Existing tests.** A test that pins the faulty behaviour is changed in the same pull request, and the pull request names it with the reason. No other test is loosened. Each deliverable lists the ones found under "Tests that pin the old behaviour".
- **R5. Old job records.** A manifest that lacks a new field still resumes. New fields are optional and `None` means "not recorded". `contract_version` stays `"1.0"`. Resume never rewrites the manifest.
- **R6. Documents.** This is decided. The coordinator answered Yes on 2026-12-25 (Orca message msg_e3cdd03de8f6): "Each pull request corrects exactly the docs/swarm lines its code change makes wrong, listed in the sub-issue text, and nothing else under docs/swarm." Each deliverable has a "Document lines" entry. The implementer checks each line before editing, because the lists come from reading.
- **R7. Files.** No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded.
- **R8. Moves first.** Where a deliverable starts with a pure move (the branch move in D2, the single build of the resumed job in D3, `_finish_run` in D4), run `uv run pytest tests/swarm` after the move and before the behaviour change. Both land in the one commit.

### D5. Exit codes and times tell the truth (C-0466, C-0467)

<!-- Source: Base (variant-A), modified by P-05, P-06, P-07, P-50, P-51, P-52 -->

**Delivers.** The exit code reports the run's status, and the contract holds start, finish and elapsed time.

**Design decision: exit codes of `swarm run`, fresh and resumed.**

| Code | Meaning | Usable results |
|---|---|---|
| 0 | `success`; also a launched background job. Exit 0 does not promise a merged report: the caller reads `merged_path`. | yes |
| 1 | `failed`, or refused before dispatch (as today) | no |
| 2 | Usage error (as today) | no |
| 3 | `partial`: enough workers succeeded, but not all (new) | yes, some |
| 130 | Interrupted during `--tui` (as today) | no |

1. Add `EXIT_PARTIAL = 3` and one table, `RUN_STATUS_EXIT_CODES`, from status to code. Use it at `commands.py:2294` and `:3039`.
2. Partial gets its own code because a caller must tell "use what is there" from "stop". With a shared code 1, the caller would have to open the contract, and a file left by an earlier run in the same folder could mislead it. Failed shares code 1 with "refused", because both mean there is nothing to use.
3. For codes 1 and 3 after a run, print one line on stderr in this exact form: `swarm run: status=<status> succeeded=<M>/<N>; see <contract path>`. The line gives the contract path only when a contract of the current attempt exists. The stdout line stays as it is, because tests and documents pin it.
4. `swarm status` keeps its own rule (1 for partial and failed). It is not in this finding.
5. **Times.** Record a UTC start with `_utc_now_iso` (`state.py:127`) and a monotonic clock value when the attempt starts. Pass `started`, `finished` and `elapsed_ms` to all three `reduce_wave3` calls (fresh, resume, and the failed start from D4). On resume, the times describe the resumed attempt only.

**Skill text, same pull request.** The exit codes and the skill text must never be separated into two pull requests. In `src/superclaude/skills/sc-bare-review/SKILL.md`, replace lines 41-42 with:

> - **Exit 3 (partial) is not a stop.** Some reviewers failed, but enough succeeded. Continue as for exit 0, say that the result is partial, and use only the `output_files` entries whose `status` is `success`.
> - **Exit 0 does not promise a merged report.** Read `merged_path` in the contract.
> - **Any other non-zero exit → STOP**; surface stderr verbatim. Exit 1 means the run failed or was refused (empty target and missing environment variables are refused before any reviewer starts). Exit 2 means a usage error.

Line 43 then starts "On exit 0 or 3, `Read` ..." and is otherwise unchanged. In `src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md:10`, add "**3** partial result (`swarm run` only)" to the list of codes. The wizard's own success check stays: it concerns a stub run, which must exit 0.

**Acceptance checks.**

- With the default status rule, 3 of 3 workers gives 0, 2 of 3 gives 3, and 0 or 1 of 3 gives 1, both fresh and resumed.
- With a custom status rule, the computed status decides the code, not a fixed count.
- The table has exactly one entry for each `ResultStatus` value.
- The stderr line never names a contract that the current attempt did not write.
- The contract's times are filled, `finished` is not before `started`, and `elapsed_ms` is an integer of 0 or more.

**Failing-first tests.**

| Test file | Asserts |
|---|---|
| `test_commands_run.py` | Fresh runs give the codes above and the stderr line in its exact form; the table covers every status. A custom status rule decides the code. |
| `test_commands_run.py` | Reused-folder cases for codes 0, 3 and 1: with an older contract and marker file present, the code and the stderr line describe the current attempt only. |
| `test_resume_crash_recovery.py` | Resumed runs give the same codes. |
| `test_done_sentinel.py` | For partial and failed runs, the order is contract, then state, then marker file. |
| `test_contract_emission.py` | With a patched clock, fresh, resumed and failed-start contracts hold the expected times. |
| `test_bare_review_parity.py` | The partial scenario exits 3, and the skill file holds the sentence that exit 3 is not a stop. |

**Tests that pin the old behaviour.** These were found by reading; the suite may show more.

- Exit 0 for a run that did not succeed: `test_commands_run.py:579` and `:1000` (partial and failed cases), `test_bare_review_parity.py:272`, `test_resume_crash_recovery.py:693`, and `test_raw_retention.py:91` (one worker whose status varies).
- `test_battle_resume_20261120.py:188` and `:354` accept `(0, 1)`; add 3.
- Fake dispatch functions that return no workers, which is a failed run: `test_swarm_run_inputs.py:185, 411`, `test_commands_run.py:312, 415`, and the one in `test_tmux_fallback.py` (test at line 200). Let them return successful workers; do not weaken the assertion.
- A refusal that leaves nothing: `test_commands_run.py:1052` (the `transport` case) and `test_e2e_user_guide.py:694`. D4 changes what a failed start leaves, so D4 may already have had to change these two; D5 then confirms them.

**Document lines.** `docs/swarm/command-reference.md:7-8, 63-70`; `docs/swarm/README.md:128-136`; `docs/swarm/operator-runbook.md:28`.

**Needs first.** D4, whose `_finish_run` and failed-start contract it uses.

**Parallel.** With D6 only. It shares `commands.py` with D1 to D4.

**Upper size.** 4 h. This is a ceiling from the issue's effort table, not measured.

## Reference 3: facts read at commit `8188dc558` (part 04 merged) and the coordinator's orders for this part

Line numbers in References 1 and 2 are older and are leads only. These were read at commit `8188dc558`.

### The code today

- `src/superclaude/cli/swarm/commands.py`: `EXIT_OK`, `EXIT_INVALID`, `EXIT_USAGE` at lines 222 to 224. `_finish_run` at line 857. `_finish_failed_start` at line 880: it calls `reduce_wave3` (line 914) without times and returns nothing. `run_cmd` at line 1768. The empty-model-list ending calls `_finish_failed_start` at line 2098 and exits at line 2135 with `EXIT_INVALID`; that exit line also serves a plain refusal. The failed transport ending calls `_finish_failed_start` at line 2261 and exits at line 2281. The new run calls `reduce_wave3` at line 2556, `_finish_run` at line 2580, prints `swarm run: dispatched job (...)` at lines 2589 to 2593 and exits with `EXIT_OK` at line 2594. `_run_resume_branch` at line 2820 calls `reduce_wave3` at line 3326, `_finish_run` at line 3346, prints `swarm run --resume: ...` at lines 3353 to 3358 and exits with `EXIT_OK` at line 3359. The interrupted exit 130 is at line 2443. The background launcher exits with `EXIT_OK` at line 1544. `swarm status` has its own rule at lines 3513 to 3514.
- The new run builds its result only when `state_output_dir is not None and recipe_name` (line 2467). Since part 04 an accepted run always has a folder and a recipe, so the case with no result is not reachable through the command; the branch is still in the code.
- `src/superclaude/cli/swarm/reduce.py`: `reduce_wave3` at line 536 already accepts `started`, `finished` and `elapsed_ms` (lines 544 to 546) and passes them into the result (lines 699 to 701). Its production callers are `run_cmd`, `_finish_failed_start` and `_run_resume_branch`; `src/superclaude/cli/reflect/ensemble.py` line 405 also calls it and is not part of this work.
- `src/superclaude/cli/swarm/models.py`: `ResultStatus = Literal["success", "partial", "failed"]` at line 68; `StatusPolicy` (`floor`, `success_first`, `partial_threshold`) at line 515; the result fields `started`, `finished`, `elapsed_ms` at lines 999 to 1001.
- `src/superclaude/cli/swarm/state.py`: `_utc_now_iso` at line 127 (form `YYYY-MM-DDTHH:MM:SSZ`). `commands.py` imports `time` at line 38.
- `src/superclaude/skills/sc-bare-review/SKILL.md`: the two bullets to replace are lines 41 to 42 ("Non-zero exit → STOP ...") and the next bullet starts at line 43 ("On success, `Read` ..."). `src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md` line 10 holds "Global exit codes: **0** ok · **1** rule/contract failure · **2** usage error." Neither skill has a copy under `plugins/superclaude/skills/`.
- Documents: `docs/swarm/command-reference.md` lines 7 to 8 (global convention) and lines 65 to 72 (the exit code table of `swarm run`; the row for code 0 is line 69); `docs/swarm/operator-runbook.md` line 28 (global convention); `docs/swarm/README.md` lines 126 to 137 (the passage the part text lists as 128 to 136).

### Tests that pin exit 0 for a run that did not succeed (measured)

Measured on a scratch copy of `src/` with only the two success exits replaced by a status table (`success` 0, `partial` 3, `failed` 1), run as `uv run pytest tests/swarm tests/cli/reflect`: 38 failures in `tests/swarm` that come from the change, none in `tests/cli/reflect`. Six more failures of `tests/swarm/test_per_lens_templates.py` came from the scratch copy's path, not from the change. The 38, by place:

- `tests/swarm/test_bare_review_parity.py`: the helper `_run_cli` asserts exit 0 at line 272; the scenario `partial-with-timeout` now exits 3 (5 tests).
- `tests/swarm/test_battle_resume_20261120.py` lines 188 and 354 accept `(0, 1)`; the resumes there now exit 3 (12 tests).
- `tests/swarm/test_commands_run.py`: line 333 (`test_run_cmd_spec_file_mode_invokes_preflight_and_dispatch`) and line 430 (`test_run_cmd_target_override_propagates_to_preflight`) use a fake dispatch that returns no workers; line 579 (`test_refactor_find_partial_handoff`, two failed cases and one partial case); line 1000 (`test_completion_uses_reduced_status_and_order`, cases `2-partial` and `0-failed`).
- `tests/swarm/test_parse_error_salvage.py`: the helper `_run_job_with_one_parse_error` asserts exit 0 at line 403; with the salvage switched off one worker keeps its parse error, so the run is partial (2 tests). Not in the part text's list.
- `tests/swarm/test_raw_retention.py` line 90: the three `parse-error` cases have one worker that fails, so the run is failed.
- `tests/swarm/test_resume_crash_recovery.py` line 693 (`test_resume_completion_policy_status_and_order`): cases `False-0-*` are failed, cases `False-2-*` are partial.
- `tests/swarm/test_swarm_run_inputs.py`: the fake dispatch at line 185 returns no workers (4 tests: lines 275, 303, 352, 428).
- `tests/swarm/test_tmux_fallback.py`: the fake dispatch at line 228 returns no workers (1 test, line 237).

### The coordinator's orders for this part (2026-12-26)

- "New test ids that two lanes collect get their keep rows in tests/ci_support/ledger.yaml in the first commit this time (approver \"COORD-IronClaude, 2026-12-26\", my approval stands for rows of that kind in part 05), so the Test Summary check does not fail first." The two lanes are the big job and a swarm lane: a test module in `tests/swarm` marked `imm` or `inv` is collected by both (`tests/ci_support/lanes.yaml` lines 35 to 50). The pinned row counts are in `tests/ci_support/test_selection_check.py` line 1697 (219 keep rows, 242 rows at commit `8188dc558`).
- The pull request text says "Refs #1765 (part 05)" and never a closing word. No GitHub issue is created; a follow-up goes on a list in the pull request text.
- A generated record of more than 1000 lines stays out of the commit and is listed with its sha256 in a `raw-records.md`, checked before the commit.
- Only the affected test files are run while building; the full test run happens once before the commit.

## Revision 1

- Replaces package: TASK-WF-issue1765Part05S-20261226-031152 (archived under .dev/tasks/archive/TASK-WF-issue1765Part05S-20261226-031152/)
- Review report: .dev/reflect/pre-TASK-WF-issue1765Part05S-20261226032525/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issue1765Part05S-20261226-041617 (archived under .dev/tasks/archive/TASK-WF-issue1765Part05S-20261226-041617/)
- Review report: .dev/reflect/rereview-TASK-WF-issue1765Part05S-20261226-0430/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
