# Notes for the pull request: issue 1765, part 05

`swarm run` reports failed and partial runs in its exit code and records real times.

## 1. Notice for callers

- Exit code 3 is new. `swarm run`, new and resumed, now exits 0 for status `success`, 3 for `partial` and 1 for `failed`. Before this change every run that finished exited 0.
- A caller that treats every non-zero code as failure now stops on a partial run. A caller that needs the old behaviour reads `status` in `return-contract.yaml`, or accepts 3.
- For codes 1 and 3 of a finished run, one line goes to the error output: `swarm run: status=<status> succeeded=<M>/<N>; see <contract path>`.
- The two known callers are corrected in this change: the bare-review skill (`src/superclaude/skills/sc-bare-review/SKILL.md`, lines 41 to 44) and the wizard's code list (`src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md`, line 10).
- `scripts/run_swarm_real_e2e.sh` never sees the exit code of `swarm run`: it only runs pytest on `tests/swarm/test_e2e_real_proxy.py`.
- Follow-up (review finding F5 of the plan review): a partial run would break the exit-0 assertions at lines 338, 369 and 386 of `tests/swarm/test_e2e_real_proxy.py`. These three tests spend real tokens; they were not run and are not changed. The real end-to-end script was not run either.

## 2. Existing tests changed (rule R4)

Except the last two rows, each of these pinned exit 0 for a run that did not succeed, or used a fake dispatch that returned no worker (a run with no successful worker is now `failed`, exit 1). The last two rows are a set of accepted codes that gets one more code, and one added assertion. No assertion is weakened except where the table says so.

| File | Test or helper | Change | Reason |
|---|---|---|---|
| `tests/swarm/test_commands_run.py` | `test_run_cmd_spec_file_mode_invokes_preflight_and_dispatch`, `test_run_cmd_target_override_propagates_to_preflight` | the fake dispatch returns one successful worker per requested worker (new helper `_successful_workers`) | it returned no worker, which is now a failed run; the exit 0 assertion is kept |
| `tests/swarm/test_commands_run.py` | `test_refactor_find_partial_handoff` | expected code is 1 for the failed cases and 3 for the partial case | it expected 0 for all three |
| `tests/swarm/test_commands_run.py` | `test_completion_uses_reduced_status_and_order` | expected code follows the status (0, 3, 1) | it expected 0 for `partial` and `failed` |
| `tests/swarm/test_swarm_run_inputs.py` | fixture `fake_dispatch`, used by `test_spec_file_mode_dispatches_end_to_end`, `test_stdin_mode_dispatches_end_to_end`, `test_lens_mode_dispatches_end_to_end` and `test_three_modes_resolve_to_equivalent_jobspec` | the fake dispatch returns successful workers | as the first row |
| `tests/swarm/test_tmux_fallback.py` | `test_run_cmd_inline_default_succeeds_without_tmux` | the fake dispatch returns successful workers | as the first row |
| `tests/swarm/test_raw_retention.py` | `test_fresh_run_raw_retention_at_contract_emission` | expected code is 1 for the three `parse_error` cases; the guard lets the exit of a finished run through | one worker fails there, so the run is failed |
| `tests/swarm/test_parse_error_salvage.py` | helper `_run_job_with_one_parse_error`, as used by `test_run_with_salvage_off_keeps_the_parse_error` (`test_run_with_salvage_on_promotes_the_same_worker` uses it too and still expects 0) | expected code is 3 when the salvage is off | one worker keeps its parse error, so the run is partial. Not in the part text's list; the suite showed it. |
| `tests/swarm/test_parse_error_salvage.py` | `test_resume_with_salvage_off_keeps_the_parse_error` | expected code of the resume is 3 | the resumed result is partial (2 of 3) |
| `tests/swarm/test_bare_review_parity.py` | helper `_run_cli`, used by `test_cli_bodies_byte_match_frozen_golden`, `test_cli_contract_aggregate_status`, `test_cli_contract_per_slot_status_and_counts`, `test_cli_contract_suspect_and_adversarial_handoff` and `test_cli_contract_output_files_length` | expected code is 3 for the scenario `partial-with-timeout` | that scenario is partial |
| `tests/swarm/test_resume_crash_recovery.py` | `test_resume_completion_policy_status_and_order` | expected code is 1 for the cases `False-0-*`, 3 for `False-2-*`, 0 for the others | it expected 0 for all |
| `tests/swarm/test_battle_resume_20261120.py` | `test_two_partial_resumes_truthful_paths`, `test_saved_retention_toggle_between_partial_resumes` (12 cases) | accepted codes are `(0, 1, 3)` | the resumes there are partial; this is the one place where a set of codes is widened, as the part text orders ("accept `(0, 1)`; add 3") |
| `tests/swarm/test_done_sentinel.py` | `test_failed_transport_build_ends_with_a_failed_result` | one more assertion: the `status=failed` line is the last line of the error output and names an existing file | strengthened, not loosened |

## 3. Left as it is, on purpose

- `swarm status` keeps its own rule (1 for partial and failed).
- The launching process of a background run (`--detached`) exits 0 for "launched" and records no times; its child runs the command again and records its own.
- The branch with no result exits 0 and prints nothing. It is not reachable for an accepted run, which always has a result.
- On resume the three times describe the resumed attempt only; the first attempt's times are not reused.
- A failed start (the transport cannot be built, or the model list is empty) still exits 1 and now prints the `status=failed` line after its own message. A plain refusal (it wrote no result) prints no `status=` line.
- `reduce_wave3` is not changed; it already accepted the three time values.
- The frozen expected output under `fixtures/` is not re-recorded; no comparison in `tests/swarm/test_bare_review_golden_regen.py` reads the three time fields.

## 4. Follow-up list (documents)

### Result of the README check (Task 6)

`docs/swarm/README.md` lines 126 to 137 were read against the new behaviour on 2026-12-26. No sentence there is wrong after the change, so the file is not edited:

- "A marker means completion, not that every worker succeeded." Still true: `done.json` is written for `success`, `partial` and `failed` alike; only the exit code now differs.
- "A missing proxy env contract fails the run at transport construction with a clear `missing: …` diagnostic and exit `1`; a new run then leaves `manifest.json`, a `return-contract.yaml` with `status: failed`, the final state ... and, unless switched off, `done.json`". Still true: the exit code stays 1. The run now also prints the line `swarm run: status=failed succeeded=0/<N>; see <path>` after its own message; the sentence does not say otherwise.
- No sentence in the passage states an exit code for a partial run or says that a finished run exits 0.

### Passages outside the listed lines that the change makes wrong or incomplete

Found with `grep -n -i -E 'exit' docs/swarm/*.md` and read one by one on 2026-12-26. They are outside the lines this pull request may correct (rule R6), so they are not edited here.

| Place | Text now | What is wrong |
|---|---|---|
| `docs/swarm/operator-runbook.md` line 84 | "**Exit codes:** `0` dispatched · `1` preflight failed ... · `2` usage error" (for `swarm run`) | a dispatched run exits 0 only with status `success`; 3 (partial) and 1 for a failed run are missing |
| `docs/swarm/operator-runbook.md` lines 230 to 231 | "**Exit codes:** as for `run` — `0` dispatched · `1` preflight/contract failure · `2` usage error." (for `--resume`) | the same |
| `docs/swarm/README.md` lines 199 to 200 | "Exit codes follow a consistent convention: **0** success, **1** rule/contract failure, **2** usage error." | incomplete: `swarm run` also uses 3 |
| `docs/swarm/user-guide.md` lines 14 to 15 | "Exit codes: **0** success, **1** rule/contract failure, **2** usage error." | incomplete: `swarm run` also uses 3 |

Read and found still right: `docs/swarm/command-reference.md` lines 24 to 26, 36, 47, 54; `docs/swarm/README.md` lines 134, 149, 168; `docs/swarm/user-guide.md` line 63 (the practice run succeeds, exit 0), 188, 265 to 268, 341, 382, 534 to 540; `docs/swarm/runbook.md` lines 177, 228 to 229 (a run whose workers succeed exits 0); `docs/swarm/monitoring-patterns.md` line 162 (that is `swarm status`). The other hits need no change.

### Other follow-up candidates (not documents under `docs/swarm`)

- `src/superclaude/skills/sc-bare-review/SKILL.md` line 67: the table of failure cases says a partial result lists only successful files, but the result file lists every worker with its status. The line predates this change (Task 5 review, note F1.1).
- `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md` lines 16 and 24 and `SKILL.md` line 131 of that skill say "exit 0" for the wizard's own practice run. That run uses the stub transport and must succeed, so the text stays right; it is listed only so that nobody extends it to real runs.
- The plan's evidence command names the replaced package id (ending 031152) as owner. The saved runs are filed under the current package id (ending 042249), which the coordinator accepted on 2026-12-26.

## 5. Evidence files

All under `./artifacts/`; each is the Markdown summary of one captured test run (the raw log is in the ignored folder `.dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/`). Every run had the proxy key variable unset.

| Task | Failing run before the change | Passing run after the change |
|---|---|---|
| 1 | `t1-fail.md` (line 189: 14 failed, 68 passed; lines 151 to 153 name the three cases that pass before the change) | `t1-pass.md` (line 8: 256 passed); `t1-refusals.md` (line 8: 92 passed, the two refusal files, unchanged) |
| 2 | `t2-fail.md` (line 38: 3 failed, 3 passed; lines 32 to 34 name the 3-of-3 case and the two refused-resume cases as passing) | `t2-pass.md` (line 8: 314 passed, 4 skipped) |
| 3 | `t3-fail.md` (line 51: 3 failed) | `t3-pass.md` (line 8: 186 passed, 2 skipped) |
| 4 | `t4-fail.md` (line 54: 6 failed) | `t4-pass.md` (line 8: 263 passed, 5 skipped) |
| 5 | `t5-fail.md` (line 16: 1 failed) | `t5-pass.md` (line 8: 151 passed) |
| 6 | none (documents only) | `t6-guide.md` (line 8: 39 passed, the test that follows the user guide) |

## 6. Test ids and the two lanes

None of the ten test modules this work changed carries the `imm` or `inv` marker (`grep -n -E 'pytestmark|pytest\.mark\.(imm|inv)'` over `git diff --name-only -- tests/swarm` has no hit), and no new test was added to a marked module (`tests/swarm/test_inv007_empty_pool.py` is unchanged). So no new test id is collected by two lanes, no keep row is added to `tests/ci_support/ledger.yaml`, and the counts in `tests/ci_support/test_selection_check.py` stay 219 keep rows of 242. `make ci-check` ended with "ledger ok: 242 row(s)" and "check plan: ok" on 2026-12-26 (saved run: `./artifacts/t7-ci-check.md`).
