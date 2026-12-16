# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
Status: complete
## Findings
none
## Checked
Read all 25 lines of refs/return-contract.md and compared each sentence and table row with the code and data below.

Code and data read:
- scripts/lib/closeout.py (whole file): BLOCK_KEYS (nine keys, same order as the template); OUTCOMES; NO_BLOCK (E-ITER-NOT-A-PERSON-SESSION, E-ITER-USAGE); WAIT_CODES (the exit-5 codes print no block); last_wave (unbroken run from 0, else null); plan_code_or_none (null until plan/map.json exists); board_counts and JOURNAL_COUNT (last state per action); published (first sorted sub-folder of publish/, else null); escalations (the "wave <n> is not built" text) and outcome_of (complete / partial / stopped; escalations empty when a stop is set); values_for; check_lock (E-ITER-RUN-LOCKED, exit 4, only while another session holds the lock and the run is not stopped); close (record first line flipped to "Status: complete", lock released).
- scripts/iterplan.py: emit (ITERPLAN line, then the wait line, then the block last, once); _main (status is registered needs_run=False, so no state.hold and no run lock for status; a stopping verb returns a Result with no block); _status and _status_args (--final, --stop, writes a new status/<stamp>.md on every call, result.md written only with --final, `--stop` without `--run` allowed only without `--final`; a wait code gives a wait and no block; a usage or not-a-person code gives no block).
- scripts/lib/state.py: WAVES = 0 to 13; UNBUILT_LINE and has_unbuilt_line (the exact line "wave {n} not built in this version"); ends_8 and ends_12 (met by that line); ends_13; hold, take_over and release_lock (a closed run has no lock, so it cannot be resumed or taken over); plan_code (first 12 hex digits of a sha256); refuse_if_stopped.
- scripts/lib/journal.py: last_states (last row per action id).
- templates/build/result.md: fenced yaml, root key iteration_plan_return, nine keys in the stated order.
- data/vocabulary.json (unbuilt_waves 8 and 12, unbuilt_wave_line, unbuilt_wave_escalation) and data/error-codes.json (E-ITER-RUN-LOCKED exit 4 and its "status takes no lock; status --final is refused only while another session holds it and the run is not stopped" text; E-ITER-USAGE and E-ITER-NOT-A-PERSON-SESSION "no result block"; the only exit-5 codes are E-ITER-ROLE-UNRESOLVED and E-ITER-REVIEW-CAP).
- Searched scripts/ for "publish": nothing creates a publish/ folder (publish-prep is an unbuilt verb for wave 12), so "nothing in this version creates one" holds.
- SKILL.md line 95 names wave 13 "Close and return" and points to this ref, so the title and file name match.

No sentence disagrees with the code or data. The sentences I weighed as possible gaps are all true as written: a wait code given to `status --stop` prints no block (the file says a wait adds its DECISION NEEDED line and a stopping verb prints no block), and `--final` does nothing when no lock exists (only after an earlier `--final`, when the record is already complete).
## Counts
blocking=0 medium=0 note=0
