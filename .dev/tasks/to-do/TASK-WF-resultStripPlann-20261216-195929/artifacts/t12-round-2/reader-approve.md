# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
Status: complete
## Findings
none
## Checked
Read all 16 lines of refs/approve.md and compared every code-decided sentence with the code and data.

- Step 1 `live` (scripts/iterplan.py `_live`, 1717-1783): refuses with exit 1 until the plan is built (no keys.tsv, or `live.missing_plan_files`). Drift is `E-ITER-LIVE-DRIFT`, exit 1. The printed fields are `drift` (count) and `first`. The full list goes to the receipt (`errors=` into `state.write_receipt`, iterplan.py 290-306) and to `live/<stamp>.json` key `drift` (lib/live.py 365-381). error-codes.json says "not a stop" and "rebuild from the wave" is in SKILL.md 146.
- Step 2 `plan-writes` (iterplan.py 1786-1850): writes `apply-plan.tsv` from the newest live read. It writes nothing to GitHub. `writeplan.classify` (lib/writeplan.py 193-197) gives write, re-read or left-alone, as the sentence says. The brief has a Left alone section (brief.py `check_brief`, 440-443).
- Step 3: `refs/review.md` exists, and its target `plan` is wave 9. Its line 5 says to run `live` and `plan-writes` first.
- Step 4 `brief --root` (iterplan.py 2101-2208): refuses (exit 4) while the live read, the write plan or the plan review is stale. `review.refuse_while_blocking` (lib/review.py 399-411) waits with E-ITER-REVIEW-CAP (exit 5) while a strict row is unresolved. A built brief returns exit 5 with one `DECISION NEEDED:` line that carries `approval_line` (brief.py 368). The template is `templates/build/approval-brief.md` (brief.py 29, and the file exists).
- Step 5 `ruling approve` (iterplan.py 2211-2355): flags `--message`, `--at`, `--by`, `--channel chat|relay` and `--relayed-by` all exist. It appends to `approvals.tsv` with `plan_hash`. `--at` is parsed with `fromisoformat` after `Z` is replaced by `+00:00`.
- Approval line (lib/brief.py `parse_line`, 448-520): the order is `without`, then `no-publish`, then `accept-findings`. `without` kinds must be in `config.WRITE_KINDS`. The accept token must match `^(links|plan):L[0-9]+$`. Any other word or order gives E-ITER-APPROVAL-REFUSED.
- Channels: relay needs `--relayed-by`, and chat refuses it. A quoted line counts on the relay channel only.
- Refusals: another person gives E-ITER-NOT-APPROVER, an old plan code gives E-ITER-APPROVAL-STALE, and a stale plan review gives E-ITER-REVIEW-STALE. The doc says only "is refused" for these, which is true.
- Plan review state (iterplan.py 2300-2308, review.py `loop_state`): pass, accepted-at-cap, or escalate with every open Decision row named in accept-findings. This matches the last sentence of line 14.
- Final paragraph: a ruling or rebuild changes the plan code, so an earlier approval goes stale. This matches `approval_current` and `parse_line` and the plan-code check.
- Code files read: scripts/iterplan.py, lib/brief.py, lib/review.py, lib/live.py (write), lib/writeplan.py (classify), lib/qa.py (PLAN_STALE), lib/config.py (WRITE_KINDS), data/error-codes.json.
- Formatting only, not graded: line 5 runs steps 1 and 2 together ("touches.2. `plan-writes`").
## Counts
blocking=0 medium=0 note=0
