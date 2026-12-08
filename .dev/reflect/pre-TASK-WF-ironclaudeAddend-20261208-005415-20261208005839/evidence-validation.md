# Evidence validation (Wave 5 gate)

Validator: `evidence-validator` agent (read-only), run 2026-12-08 after the merged verdict and before REPORT.md was finalized. Input: `artifacts/evidence-draft.md` (48 citations: 27 repo rows, 12 plan rows, 9 source rows). The agent returned text; the orchestrator saved it here.

## Result

| Checked | Verified | Dropped |
|---|---|---|
| 48 | 48 | 0 |

Per-row verdicts: rows 1 to 48 each VERIFIED (the quote is a substring of the cited line).

## Zero-drop audit flag

A pass that drops nothing is suspect by protocol, so the validator listed the looser rows:
- Row 45 (SRC:16) "Make no code change." is short but is a full sentence on the cited line.
- Rows 35 and 37 (PLAN:113, PLAN:124) "Depends on: Task 3" and "Depends on: Task 7" are generic phrases that recur elsewhere; each is correct only on its own line.
- Row 17 (WORKER-CONTRACT.md:150) "What counts as answered." is a short bold label.
- Row 6 (test_confirmation_channels.py:48) is nearly the whole line.
- Row 28 (PLAN:19) "the independent final review" is short and could appear elsewhere; it is on line 19.
- Row 23 (qa.md:254) "through the two channels that" sits in the middle of a very long line.
- Rows 32 and 33 (PLAN:82) are two quotes on one long line; each is present.
- Rows 18 and 47 carry the same quote in two files (WORKER-CONTRACT.md:328 and SRC:22); both verified separately.

Orchestrator note: before the validator ran, the main session checked 31 of these quotes with `grep -F` at the cited lines and found two misses in its own first draft (a plan:143 quote worded "the marker grep over" instead of "an empty marker grep over", and a plan:33 quote taken from the finding text instead of the plan). Both were corrected in the draft before validation; they are not drops by the gate. Two earlier mistakes in this run (the claim that the Task 4 sentence could pass by lengthening the existing entry, and the lowercase "reading" wording) were caught by the reviewers' own reads, not by this gate.

## Caveat (from the validator)

Rows 1 to 27 cite the files as they stand before the plan's edits. Rows 28 to 48 cite the plan and the source as they stand now. After the executor edits the contract, the QA reference, the ledger and the tests, those line numbers will drift. The citations are correct for the tree at snapshot time (tree sha256 20198907b392291c9cceb05896d16cd9051873b4093e189bd773b380e4a2bd81, 17 files), and the input-drift guard recomputed the same hash before the validator ran (no drift).

## Recompute

`citations_total` 48, `citations_revalidated` 48, `citations_dropped` 0, `citations_inferred` 1. No INF row was dropped, so `coverage_pct_union` 0.85 and `S_dev_density` 0.15 stand.
