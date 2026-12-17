# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
Status: complete
## Findings
none
## Checked
Read all 17 lines of refs/approve.md and compared each claim with the code and data below.

- Verbs and order: `live` (iterplan.py:1717-1783, wave 10), `plan-writes` (1786-1850), `brief` (2123-2208), `ruling approve` (2233-2355) are all registered at wave 10 and take `--run` (iterplan.py:6, 392). SKILL.md:94 gives the same order, with the plan review between `plan-writes` and `brief`. `brief` itself refuses when the plan review has not passed (2147-2164).
- `live`: it is read-only. A difference from the earlier read gives E-ITER-LIVE-DRIFT, exit 1, not a stop (iterplan.py:1772-1779; error-codes.json:193-198). The "rebuild from the wave the drift touches" wording matches SKILL.md:133.
- `plan-writes`: it plans from the newest live read (iterplan.py:1804-1811). A set value the release may not write over is a left-alone row (writeplan.py:193-216). `brief.left_alone_section` lists those rows under "## Left alone" (brief.py:284-305).
- Plan review: target `plan` exists (`--target`, iterplan.py:1856) and refs/review.md exists.
- `brief --root`: `--root` is a flag (iterplan.py:2101-2105). It writes approval-brief.md from the template at templates/build/approval-brief.md, which exists (brief.py:29, 386-403). It returns status wait, exit 5, with a single line `DECISION NEEDED: ... exactly <approval line>` (iterplan.py:2194-2205).
- `ruling approve`: flags `--message`, `--at`, `--by`, `--channel` (choices chat|relay) and `--relayed-by` exist (iterplan.py:2211-2230). It appends to approvals.tsv with `plan_hash` (iterplan.py:2324-2339). `--at` is parsed as ISO 8601 with Z replaced by +00:00 (2262). apply.py:41-79 later compares it with an aware datetime, so the advice to give Z or an offset is correct.
- Approval line: brief.py:448-520 gives `approved ap-<run>-plan-<12 hex code>`, then optional `without <kinds>` (each must be in config.WRITE_KINDS), then `no-publish`, then `accept-findings` with tokens `(links|plan):L<n>`, in that order. `brief.approval_line` (368) matches. The relay channel may quote the line (brief.py:454-463) and needs `--relayed-by` (iterplan.py:2249-2260).
- Refusals: another person gives E-ITER-NOT-APPROVER (2245); an old plan code gives E-ITER-APPROVAL-STALE (2275); a stale plan review gives E-ITER-REVIEW-STALE (2300-2308); a stale live read gives E-ITER-LIVE-STALE (2281-2286). All are exit 4 and a stop.
- Staleness: the plan code is the first 12 hex digits of the plan hash (state.py:371-376). The hash covers rulings.tsv, cards/, plan/ and apply-plan.tsv (state.py:339-368), so a ruling or a rebuild changes it and an earlier approval no longer matches (brief.approval_current, 523-530). `ruling add` exists (iterplan.py:527).
- Opening sentence: apply without `--approved` is a dry run that writes nothing to GitHub (iterplan.py:2381-2389). SKILL.md:152 and 158 say the same.

Code files read: scripts/iterplan.py (1690-1880, 2090-2430, greps), scripts/lib/brief.py (whole), scripts/lib/qa.py (plan_stale), scripts/lib/live.py (stale_reason), scripts/lib/state.py (plan hash and inputs), scripts/lib/apply.py (time parsing), scripts/lib/writeplan.py (classify). Data read: error-codes.json (LIVE-DRIFT, LIVE-STALE, REVIEW-STALE, NOT-APPROVER, APPROVAL-REFUSED, APPROVAL-STALE, NOT-APPROVED), tsv-schemas.json (approvals.tsv). Docs read: SKILL.md (greps).
## Counts
blocking=0 medium=0 note=0
