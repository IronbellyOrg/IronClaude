# Fix log, cycle 2 of 2 (the last), for review-r3h-2 (revisions 3f and 3g)

Brief: review-r3h/fix-brief-2.md. Review: review-r3h/review-r3h-2.md (FAIL, 1 blocking: H-7; H-1 to H-6 found fixed; no medium findings or notes reported).
Editor: single editor, 11 Dec 2026.
Files edited: design-spec.md (added-by-design.json and the check script only if a new name or check needs it).
Backup: review-r3h/design-spec-before-fix2.md (cmp identical to design-spec.md before any edit; 1252 lines).

## Sources verified by Read

- `merged-requirements.md` lines 325 to 330 (REQ 5.4): rule 3 "owner ruling `include` | in `owner-added`" comes before rule 4 "board value is another iteration that is not the ending one | out `other-iteration`" and rule 5 "board value is the ending iteration and the issue is open | in `carried-over`".
- The selection file's real name: REQ's `select` verb row (`merged-requirements.md` line 504) writes `plan/selection.tsv` with the columns "key, in or out, reason, detail, ...", and REQ's `plan/` folder list (line 767) names `selection.tsv`. The design does not rename it (REQ stands where the design is silent), so `plan/selection.tsv` is the name used.

## H-7 (the left-alone Iteration escalation covered only `carried-over` stories): applied as given

- Section 7.1 "Values already set" (line 351): the escalation now names "a selected story whose Iteration is left alone (one in as `carried-over`, or one in as `owner-added` whose board value is another iteration)". Added in the same sentence group, so the reason reads true for both: the "One visible result" sentence also says that a story brought in by an approver's `include` ruling (reason `owner-added`, select rule 3, before rule 4) still holds its other iteration and stays there on the board. The next step and its text are unchanged.
- Section 9 `message.md` row (line 558): "for each of the owner's stories whose Iteration is left alone".
- Section 14 `test_never_overwrite.py` (line 882): added "an `owner-added` story whose board Iteration is an older iteration yields the same escalation and message line, beside the carried-over case"; the carried-over case stays.
- Section 17 Q22: title now "Should a story selected in once stay in later plans without a person moving its Iteration?"; Research names the `owner-added` case (an older dropped issue, or the escalated story re-included by an `include` ruling instead of a board move) and cites the second review (H-7) and REQ line 327; Overview's "as designed now" names both kinds; the durable rule reads "the open issues whose board Iteration is earlier than the ending one and which an earlier run selected in (its `plan/selection.tsv` in rows, `carried-over` or `owner-added`)", replacing "which an earlier run's `carryover.tsv` carried"; Recommendation says it keeps carry-over and an approver's `include` working.
- Section 17 decision 12: title as Q22; the question line names both kinds; Yes reads "the open issues on an earlier Iteration that an earlier run selected in (its `plan/selection.tsv` in rows, `carried-over` or `owner-added`)". No is unchanged.
- Section 17 count sentence: Q22 "widened by the second review (`review-r3h/review-r3h-2.md`, H-7) to stories brought in by an `include` ruling".
- Section 15: I-1 "the left-alone Iteration escalation"; I-3 "the owners' left-alone Iteration line in `message.md`".
- Grep of every other "carried-over", "carry-over", "carried over" and "owner-added" mention (sections 5, 7, 8, 11, 14, 15, 17, 18): the rest are the selection rules, the `carryover` verb, the refresh keeping carried-over keys, the closeout note and the risk row on the watcher's store, none about the Iteration escalation, so none changed. The carry-over selection rules (REQ 5.4) and the `carryover` verb are not changed by this fix.

## Line 3 (review state)

- Added: the second review (`review-r3h/review-r3h-2.md`) found H-1 to H-6 fixed and one more blocking finding, H-7; a last fix cycle applied it (`review-r3h/fix-log-2.md`; before-text `review-r3h/design-spec-before-fix2.md`), and a third review follows. The earlier "and a second review follows" became the end of the previous sentence.

## Not applied

- No other finding: review-r3h-2 reported no medium findings or notes. The follow-up candidates of the first review (M-1, M-3, M-4, M-5, N-3, N-6) stay recorded in `review-r3h/fix-log-1.md` and are not applied.

## New names and ids

- None. `plan/selection.tsv` is REQ's file; `owner-added` and `carried-over` are REQ's selection reasons. added-by-design.json and the check script are unchanged.

## Final check output

`cd BS && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"`: every row PASS (sections 1 to 19; 15 waves; 33 verbs; 26 templates; G1 to G14; 37 codes, none unknown; 48 config fields; HND max 17; every added name present; every [REQ n.n] pointer a REQ heading; every epic line allowed; no em or en dash; no placeholder; grounding line present). Last line: `Result: PASS`.

`grep -n -i epic design-spec.md`: only lines 3, 54, 73, 91, 288, 407, 482, 568, 897, 976, 995 and 1111 (the same allowed lines as before this cycle).

No em or en dash in design-spec.md or this log; no TODO or TBD in design-spec.md. design-spec.md is still 1252 lines (edits were within existing lines).
