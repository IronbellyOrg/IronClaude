# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md
Status: complete
## Findings
none
## Checked
Read refs/review.md in full (19 lines) and compared every sentence with the code and data below.

- Driver `scripts/iterplan.py`: `_prepare_qa` / `_qa_round` (1872-1996: cap check, plan-stale check with E-ITER-LIVE-STALE exit 4, candidate, live reads, fix map from n>=2, stub, prompt, one worker registered, replacement id suffix, `--rebuild` through `check_overwrite`), `_check_qa` (2010-2094: judges report, flips first line to `Status: complete` only when no problems, stalls via `workers.stalled` when 2+ worker ids held the stub), `_worker` (790-902: `--wave`, `--end-check`, `--root` exist), `_brief` (2123-2205) and `_approve` (2242-2352) call `review.refuse_while_blocking`; `_apply` goes through `applymod.check_approved`, which calls it at `lib/apply.py:85` (the dry run does not).
- `scripts/lib/qa.py`: `TARGET_WAVE` (links 4, plan 9), `CAP=3`, `check_cap` (three rounds or last decision ESCALATE gives E-ITER-REVIEW-CAP, exit 5, one DECISION NEEDED line naming open blocking rows or "nothing blocking open"), `plan_stale` (missing/stale live read or apply-plan.tsv), `loop_hash` (team-file config slice plus facts files), `fix_lines` (rows named by an effective ruling as `<target>:L<n>`), `candidate_parts`.
- `scripts/lib/review.py`: `refuse_while_blocking` (strict = safety, data-loss, missing-requirement, unreadable; status not resolved; E-ITER-REVIEW-CAP exit 5), `acceptance_problems` (only `other` rows, only at escalate), `loop_state`.
- `scripts/lib/workers.py`: `stalled` = E-ITER-WORKER-STALLED exit 4, `register_worker` (replacement rules), `worker_ids_for`, `reset_wave`; `lib/state.py` `check_overwrite` / `worker_started` (started/filled workers need `--rebuild`).
- `lib/brief.py` `parse_line` (`accept-findings <target>:<ledger id>[,...]`, last in the line).
- Shared engine `src/superclaude/cli/review/merge_cmd.py` (flags `--ledger --doc --round --report ID=PATH --out`) and `cli/review/ledger_cmd.py` (`revise --ledger --old --new --fixmap`; `defer --ledger --lid --reason`; `verdict` exit 0/10/11 for PASS/REVISE/ESCALATE); `cli/review/ledger.py` round records carry `decision`.
- Data `data/error-codes.json` entries for E-ITER-REVIEW-CAP, E-ITER-LIVE-STALE, E-ITER-WORKER-STALLED agree with the sentences (including the `check qa` two-worker-ids stall). Existence checks: `refs/cards.md` has the section `The worker loop` and the replacement start (step 3); `refs/approve.md` covers `live`, `plan-writes` and `accept-findings`; agent `iterplan-worker` exists.

No sentence disagrees with the code or data, and none names a missing file, verb, flag, code or exit code.
## Counts
blocking=0 medium=0 note=0
