# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
Status: complete
## Findings
- R1 | Note | "Anything unfinished in a run that has not stopped is listed in `escalations` with its one next step and the outcome is `partial`." | refs/return-contract.md:5 | scripts/lib/closeout.py:225-238 (escalations calls state.next_wave once, scripts/lib/state.py:596-604, which returns only the FIRST stale or unfinished wave) | Only the first unfinished built wave is listed (plus unresolved review rows, write items and the unbuilt waves 8 and 12); a second unfinished wave behind it gets no line of its own. The next step of the first one covers it, so no action changes.
## Checked
Read in full: refs/return-contract.md (26 lines). Compared every sentence and table row with these code and data files, which I read:
- scripts/iterplan.py: `_status_args` (--final, --stop), `_status` (2499-2548), `register("status", ..., needs_run=False)` (2551), `emit` (221-227), `_main` (362-422; no lock held for `status`, `block=` is passed only by `_status`, wait lines come from other verbs via `wait=`).
- scripts/lib/closeout.py (whole file): BLOCK_KEYS (nine keys, same order as the table), OUTCOMES, NO_BLOCK, WAIT_CODES (exit 5), `prints_block`, `wait_line`, `last_wave`, `plan_code_or_none`, `published`, `board_counts` and JOURNAL_COUNT, `stop_of`, `escalations`, `outcome_of`, `values_for`, `render_block`, `check_lock` (refused only when another session holds the lock and the run is not stopped), `close`, NEXT_UNBUILT text.
- scripts/lib/state.py: WAVES = 0..13, UNBUILT_WAVES from data/vocabulary.json = [8, 12], `ends_13`, `hold` (a closed run has no lock, so every locked verb is refused), `take_over` (refuses when there is no lock), `release_lock` (only `status --final`), `plan_code` (first 12 hex of the plan hash), `next_wave`.
- scripts/lib/intake.py:602-646 (record stub and `ensure_unbuilt_lines` put the "wave 8/12 not built" lines in the record, so waves 8 and 12 always appear in `escalations` while the run has not stopped, so such a run always ends `partial`).
- scripts/lib/journal.py (`last_states`: last row per action id).
- templates/build/result.md (fenced yaml, root key `iteration_plan_return`, nine keys in the table's order).
- data/error-codes.json (E-ITER-USAGE and E-ITER-NOT-A-PERSON-SESSION print no result block; exit-5 codes are waits; E-ITER-RUN-LOCKED text says `status` takes no lock and `--final` is refused only while another session holds it and the run is not stopped).
- data/vocabulary.json (`unbuilt_waves`, `unbuilt_wave_line`).
- SKILL.md lines 31, 48, 58, 92, 98 agree with the ref (cross-checked, no disagreement).
No other sentence disagrees: the verb names, flags (`--run`, `--final`, `--stop`), the "no run lock without --final" claim, "prints the block last, once", "only `status` prints the block", the wait/usage exceptions, the nine keys and their values, the three outcomes and the "cannot be resumed or taken over once closed" claim all match the code above.
## Counts
blocking=0 medium=0 note=1
