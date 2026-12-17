# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
Status: complete
## Findings
none
## Checked
I read all 17 lines of refs/approve.md and compared each claim with the code and data.

Code read:
- scripts/iterplan.py: `_live` and `_live_args` (--require-fresh, plan-built refusal, drift result, exit 1), `_plan_writes`, `_brief`, `_refusal`, `_ruling_approve_args`, `_approve`, the parser (--run, --session), `register` defaults, and `_finish` (receipt keeps the errors list).
- scripts/lib/brief.py: the opening line, the parts of the brief, `check_brief`, `parse_line`, the APPROVAL and TOKEN patterns, `approval_current`.
- scripts/lib/live.py: `drift`, `write` (live/<stamp>.json holds the drift lines), `stale_reason`, `missing_plan_files`.
- scripts/lib/review.py: `loop_state`, `open_decision_rows`, `acceptance_problems`, `refuse_while_blocking` (E-ITER-REVIEW-CAP, exit 5).
- scripts/lib/qa.py: `plan_stale`.
- scripts/lib/writeplan.py: `classify` and `piece` (write, re-read, left-alone).

Data and other files read:
- data/error-codes.json: LIVE-DRIFT, LIVE-STALE, REVIEW-STALE, REVIEW-CAP, NOT-APPROVER, APPROVAL-REFUSED, APPROVAL-STALE.
- data/tsv-schemas.json: the approvals.tsv columns and channel values.
- templates/build/approval-brief.md: the data-not-instructions notice.
- SKILL.md (wave 10 row) and refs/review.md (target `plan` exists).

Why no other sentence disagrees:
- Every verb, flag, exit code, error code, file name, ordering rule and approval-line word named in the file matches the code or data.
- The one soft spot is the advice "Give --at as an ISO time with Z or an offset". The code (iterplan.py:2262) also accepts a time with no offset. That is advice, not a claim about the code, so I did not report it.
## Counts
blocking=0 medium=0 note=0
