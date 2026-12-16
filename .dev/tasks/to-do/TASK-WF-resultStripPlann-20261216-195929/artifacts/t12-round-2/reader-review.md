# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md
Status: complete
## Findings
none
## Checked
Read all 19 lines of refs/review.md and compared every checkable sentence with code and data:
- scripts/lib/qa.py (check_cap and its DECISION NEEDED wait line, plan_stale, loop_hash, fix_lines, fixmap_text, candidate_parts, run_reads, TARGET_WAVE 4/9, CAP 3, blocking_rows).
- scripts/lib/review.py (refuse_while_blocking and the verbs that call it, loop_state, acceptance_problems, open_decision_rows).
- scripts/iterplan.py: _prepare_qa and _qa_round (cap check, then E-ITER-LIVE-STALE exit 4 for the plan target, --rebuild, round 2 fix map, worker id naming, reset_wave and one registered reviewer), _check_qa (stalls with E-ITER-WORKER-STALLED when two or more worker ids held the stub and the report fails; flips Status only on a pass), _worker args (--wave, --end-check, --root), _brief, _approve and _ruling_approve (both call refuse_while_blocking; defer nothing), and _apply (--approved path through check_approved, which calls refuse_while_blocking).
- scripts/lib/workers.py (register_worker, end_check, reset_wave, worker_ids_for) and scripts/lib/state.py (check_overwrite and worker_started: --rebuild needed once a worker started the stub; config_slice and PLAN_CONFIG_WAVE).
- The review engine src/superclaude/cli/review/ledger_cmd.py (revise --ledger --old --new --fixmap; defer --ledger --lid --reason; verdict exits 0, 10, 11) and merge_cmd.py (--ledger --doc --round --report ID=PATH --out).
- data/qa-reads.json, data/error-codes.json (E-ITER-REVIEW-CAP exit 5, E-ITER-LIVE-STALE exit 4, E-ITER-WORKER-STALLED exit 4), and refs/cards.md (section "The worker loop" exists; its replacement step matches), refs/approve.md (`live`, `plan-writes`, `accept-findings`), agents/iterplan-worker.md.
No other sentence disagrees: each step, flag, file name, exit code and error code in the file matched a real line above.
## Counts
blocking=0 medium=0 note=0
