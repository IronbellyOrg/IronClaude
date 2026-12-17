# Reader report: refs/review.md
Status: complete
## Findings
none
## Checked
Read all 19 lines of `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md` and compared every statement with the code and data below. Each statement agrees.

Code and data read:
- `scripts/iterplan.py`:
  - `_prepare_qa_args`, `_prepare_qa` and `_qa_round` (lines 1854-1996): `--target`, `--root` and `--rebuild` exist; the round is prepared; one reviewer is registered; the fix map is written only when n >= 2; a second run for the same round gives a second worker id `-r<k>`; `--rebuild` is needed once a worker started the stub; exit 5 comes from the cap.
  - `_check_qa` (2010-2094): judges the report.
  - `_worker_args` and `_worker` (790-899): `--wave`, `--end-check`, `--root`.
  - `_plan_writes` and `_live`: the plan target needs `live` and then `plan-writes`.
  - `_brief` (2123-2205), `_ruling_approve` and `_approve` (2233-2352), and `_apply` (2368-2413): each refuses with E-ITER-REVIEW-CAP, exit 5, while a strict row stands. `_approve` writes `approvals.tsv` and defers nothing.
- `scripts/lib/qa.py`:
  - `TARGET_WAVE` (links is 4, plan is 9).
  - `check_cap` (cap or last decision ESCALATE gives `QaRefused` E-ITER-REVIEW-CAP, exit 5, and a `DECISION NEEDED:` line that names the open blocking rows or says none is open).
  - `loop_hash` (what starts a new ledger).
  - `fix_lines` and `fixmap_text` (rows that an effective ruling answers, matched on `<target>:L<n>` in the ruling's source).
  - `candidate_parts`.
- `scripts/lib/review.py`:
  - `refuse_while_blocking` (called by `brief`, `ruling approve` and, through `lib/apply.py:85`, `apply --approved`).
  - `acceptance_problems`.
  - `open_decision_rows`.
  - `loop_state`.
  - `check_report`.
- `scripts/lib/apply.py` `check_approved`, `scripts/lib/workers.py` (`start_wave`, `register_worker`, `end_check`, `reset_wave`, `worker_ids_for`) and `scripts/lib/state.py` (`check_overwrite`, `worker_started`).
- `src/superclaude/cli/review/ledger_cmd.py`:
  - `revise`: `--ledger`, `--old`, `--new`, `--fixmap`.
  - `defer`: `--ledger`, `--lid`, `--reason`.
  - `verdict`: `--ledger`, exit 0 for PASS, 10 for REVISE, 11 for ESCALATE.
- `src/superclaude/cli/review/merge_cmd.py`: `--ledger`, `--doc`, `--round`, `--report ID=PATH`, `--out`. It reads report paths relative to the current folder, so "from the run folder" is right.
- `src/superclaude/cli/review/ledger.py`: `merge_round`, `_decision`, `apply_revision`, `defer`, `verdict`.
- `data/error-codes.json` (E-ITER-REVIEW-CAP, exit 5, waves 4, 9, 10, 11).
- `refs/cards.md`: the section `The worker loop` and its step 3 replacement exist. `refs/approve.md`: `live`, `plan-writes` and `accept-findings <links|plan>:L<n>` exist.
- Agent `iterplan-worker` exists.

No other sentence disagrees: every verb, flag, code, exit and file name in the file was matched to a definition. I did not run the driver.

## Counts
blocking=0 medium=0 note=0
