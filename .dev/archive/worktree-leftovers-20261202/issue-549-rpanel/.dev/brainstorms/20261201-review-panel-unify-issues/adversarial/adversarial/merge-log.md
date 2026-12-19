# Merge log

## Metadata

- Base: Variant A (opus:scribe), `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/adversarial/adversarial/variant-1-opus-scribe.md`
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/adversarial/adversarial/refactor-plan.md` (revision r3, 19 changes, PASSED `refactor-plan-review-r3.md`)
- Incorporated sources: Variant B `variant-2-sonnet-analyzer.md`, Variant C `variant-3-haiku-architect.md`, probe `invariant-probe.md`
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/adversarial/merged-output.md`
- Merge date: 2026-12-01
- Counts: applied 19, failed 0, skipped 0
- Method: stub created first, then filled section by section. Plan changes were applied in order 1 to 19, but because the plan's changes cut across sections, each section was written once with all changes that touch it.

## Changes Applied

### Change 1: Owner answers replace cards D1 and D11; authority section updated
- Status: Applied
- Source: Plan Change 1; Variant B reason 1 of "Parent shape" (U-010, X-004)
- Target: "How to read", "Parent shape", "Open owner decisions"
- Before: base cards D1 (which issue is the parent) and D11 (may #550 be re-parented) were open cards that blocked the restructure.
- After: both removed. A "Settled by the owner" table holds S1 (921 Full parent, Standard children, copy-then-fill, `--body-file`) and S2 (#550 moved, nothing written on it, write limit). Parent shape keeps reasons 1 to 3 and adds reason 4 (cards must be the first comment; #549 and #520 carry 6 and 5 comment blocks).
- Provenance tag: "Base (original, modified)" on the three sections; inline "Variant B ... merged per Change #1" on reason 4
- Validation: no card D1 or D11 of the base remains; S1 and S2 are referenced from How to read, Parent shape, Disposition and Coordinator sections.

### Change 2: Sub-issue table rebuilt (14 new children, #550 row)
- Status: Applied
- Source: Plan Change 2 (A RP-1 to RP-12, B S1 to S11, C S07, INV-001, B-1)
- Target: "Sub-issues in execution order"
- Before: 12 rows, RP-2 was #550, RP-12 closeout.
- After: 14 new rows RP-1 to RP-14 in the plan's order with scope, depends on, base, size, gate; a 15th row "#550 (existing)" with no chain position. Strict blocked-by chain stated. RP-13 can close without D7 and D8 if no design is proven.
- Provenance tag: "Base (original, modified)" with the variant list
- Validation: RP-1 to RP-14 contiguous; each row's cards are within D1 to D12; #550 row says moved, linked, never claimed, commented, edited or closed by an agent.
- Note: sizes in the plan were not given. S, M, L were taken from the base and Variant B where a base row maps (RP-1 M, RP-2 S, RP-3 M, RP-4 M, RP-5 M, RP-6 M, RP-7 L, RP-8 S, RP-10 L, RP-11 S, RP-12 M, RP-13 M to L, RP-14 S); RP-9 is "not sized" because no source gives one. All are INFERRED, as the table intro says.

### Change 3: Card set rebuilt; id map
- Status: Applied
- Source: Plan Change 3
- Target: "Open owner decisions"
- Before: 11 cards D1 to D11.
- After: the full 12-card table of the plan (D1 to D12), suggested answer order, and the old-to-new id map. The map was applied to every base reference (RP and card ids in Disposition, Gates, Coordinator, Risks, Dropped, comment drafts). Gate P text now says "stops RP-4".
- Provenance tag: "Base (original, modified)"
- Validation: `grep` of all RP-n shows only 1 to 14; all Dn only 1 to 12.
- Note: the plan says each card has a "default line" but its table gives the text only for D4, D5, D11 and the D8 row. The merged text says the line is written when the card is filed, from the do-nothing option or stated default. No default text was invented.

### Change 4: Parent close rule rewritten
- Status: Applied
- Source: Plan Change 4
- Target: "Parent shape", close rule
- Before: close when RP-1 to RP-12 closed, check passes, every card answered or moot.
- After: rule (a) to (e) exactly as planned, with the allowed not-planned closes listed and the final sentence on D3-a.
- Provenance tag: "Base (original, modified): close rule rewritten per Change #4"
- Validation: allowed not-planned closes (RP-8 D6-b, RP-10 D3-c, RP-11 D2-b or D2-c, RP-13 variants, RP-10 under D3-b with D8 unanswered) match the RP-8, RP-10, RP-11 and RP-13 rows and the D8 card row; rule (c) exempts D8.

### Change 5: G-A starts with `make sync-dev`; G-contract
- Status: Applied
- Source: Plan Change 5 (B G-base, A G-A, INV-003)
- Target: "Gates", G-A block
- Before: G-A listed pytest, verdict count, `make verify-sync`, `make lint`, no sync.
- After: first line of the code block is `make sync-dev`, then `make verify-sync`, `make lint`, the pytest set, and `grep -c "def test_" ... ` (at least 38); the RP-1 contract test; the red-baseline rule. G-contract added (empty `contract.py` diff, checked in RP-5 and RP-10; in RP-5 also the wider reflect diff).
- Provenance tag: "Base (original, modified)" and "Variant B (G-contract, S-006), merged per Change #5"
- Validation: line 168 of the merged file is `make sync-dev`, the first command in the block.

### Change 6: Per-child gate table extended
- Status: Applied
- Source: Plan Change 6 (B G2, G4, G5, G6)
- Target: "Gates", per-sub-issue table
- Before: rows for RP-3 to RP-10 and RP-12.
- After: 14 rows RP-1 to RP-14 with the planned checks.
- Provenance tag: "Base (original, modified)"
- Validation: each row names a gate and a pass condition; RP-12 conditional leg as in Change 2.

### Change 7: Quality-eval hygiene
- Status: Applied
- Source: Plan Change 7 (B Q1, U-015; A G-Q1, G-Q2)
- Target: "Gates", quality evals (appended list)
- After: four-item hygiene list (D8 answered; re-grade the 44-defect ledger; fix bar and MDE, "inconclusive"; INVALID on unserved, substituted or unknown model, needing RP-9's field). G-Q1 runs inside RP-10 only under D3-b.
- Provenance tag: "Variant B (Q1, U-015) and Variant A (G-Q1, G-Q2), merged per Change #7"
- Validation: hygiene item 1 agrees with the not-planned closes of RP-10 and RP-13.

### Change 8: Coordinator claim rules
- Status: Applied
- Source: Plan Change 8 (A-005, INV-001, X-011, M-7)
- Target: "Coordinator instructions"
- After: blocked-by links make `/sc:issue --claim <N>` (no `--repo` flag) refuse out-of-order claims; #550 never claimed, commented, edited or closed except the D10-a close; verification block, recording rule and do-not-touch list kept; rebase and "every child re-runs G-A" added.
- Provenance tag: "Base (original, modified)"
- Validation: the claim rule and the PR rule do not conflict (the PR rule keeps `--repo IronbellyOrg/IronClaude` on `gh` calls; the `--claim` form is the one the plan states).

### Change 9: Disposition table, comments and write order
- Status: Applied
- Source: Plan Change 9
- Target: "Disposition of existing issues"
- After: #520 fully superseded (comment, close as not planned, last); #549 not fully superseded while AC8 is pending (comment, #550 removed from its list, stays open, card D9); #487 kept open (comment naming what moved and what stays, plus suggested edit 6); #550 moved, nothing written; #890, #489, #877, #733, #734, #878, #731, #531, #552 linked only. Eight-step write order, `wc -m` and 20,000-character checks, API facts, no Type/Complexity/mode label.
- Provenance tag: "Base (original, modified)"
- Validation: writes only to #549, #520, #487 and new issues; #550 is written only in step 5 as a move (removal and addition on the sub-issue lists of #549 and the parent), never on #550 itself; close of #520 is the last step.

### Change 10: Root-cause section
- Status: Applied
- Source: Plan Change 10 (Variant B RC1 to RC5, U-009)
- Target: new "### Root causes" under "Parent shape"
- Provenance tag: "Variant B (RC1 to RC5, U-009), merged per Change #10"
- Validation: RC rows use the new ids (RP-1, RP-4, D7, D12).

### Change 11: Maintainability boundary
- Status: Applied
- Source: Plan Change 11 (Variant C U-019)
- Target: "Parent shape", new paragraph under a "###" heading
- Provenance tag: "Variant C (U-019), merged per Change #11"
- Validation: text matches the plan's integration point.
- Note: the citation of Variant C's evidence was changed to `IR520 sections 1 to 2; CC487 section 1` (the base's own keys) because Variant C used keys E3 and E6.

### Change 12: Risks as a table
- Status: Applied
- Source: Plan Change 12
- Target: "Risks"
- After: table with risk, likelihood, impact, evidence, mitigation. The base's 13 risks kept (ids updated, #969 shown as merged, card counts to 12). Rows 14 to 19 added: reflect cap of 3, #487 spec only on a branch, headless rule vs reflect live runs, `make verify-sync` without `make sync-dev`, open PRs #953 and #951, closeout reads 20,000 characters.
- Provenance tag: "Base (original, modified) ... rows 14 to 19 merged from Variant B and C and the probe"
- Validation: likelihood and impact are new ratings the plan asked for but no source gives; they are marked INFERRED in the section. Rows 18 and 19 overlap rows 7 and 9 as the plan lists them separately; row 19 points to row 9.

### Change 13: Already-done table corrected
- Status: Applied
- Source: Plan Change 13
- Target: "Already done"
- After: #550 row reads "to be moved under the parent" (not claimed as done, since the move happens at write order step 5); "PR not identified" kept for the AC2 escalation; PR #969 row added.
- Provenance tag: "Base (original, modified)"
- Validation: no row claims a write that has not happened.

### Change 14: Dropped-as-stale additions
- Status: Applied
- Source: Plan Change 14 (Variant B rows)
- Target: "Dropped as stale"
- After: rows for the stacked-PR decision, the 2026-11-26 findings link, #487 Part E premises, `/sc:issue --create` as a route. Base rows kept with ids updated; the base row on the 487 model names kept.
- Provenance tag: "Base (original, modified)"
- Validation: the `feat_review-panel/<name>` row now points to card D11.

### Change 15: Out-of-scope list
- Status: Applied
- Source: Plan Change 15 (B, C-031)
- Target: new "## Out of scope" before "Open owner decisions" (the task's section order puts it after "Dropped as stale" and before the cards and Risks)
- Provenance tag: "Variant B / Variant C (C-031), merged per Change #15"
- Validation: six bullets as planned.

### Change 16: Gloss and numbering fixes
- Status: Applied
- Source: Plan Change 16
- Target: whole document
- After: `OQ-7`, `C520-1`, `AC1b`, `wonsol`, `Tier 0`, `L1 to L6` glossed in "How to read" item 4; every range reads RP-1 to RP-14; the id map applied everywhere including Gate P and the comment drafts.
- Provenance tag: part of the "How to read" tag
- Validation: the L1 to L6 definition was read from `I921` lines 229 to 234; OQ-7 and C520-1 from IR549 section 3 and CC520 section 5 as quoted in the diff-analysis.

### Change 17: Parent body composition
- Status: Applied
- Source: Plan Change 17 (B S-013)
- Target: "Parent shape", new "###" block
- Provenance tag: "Variant B (S-013), merged per Change #17"
- Validation: `[HUMAN]` block, `[AGENT]` block, first comment = cards D1 to D12.

### Change 18: Evidence register with full paths
- Status: Applied
- Source: Plan Change 18 (C S-001)
- Target: "How to read"
- After: each key (IR549, IR520, IR487, CC549, CC520, CC487, I<N>, I921, SEED, PROBE) shows its full absolute path; a note says the Task 1 reports live in a working checkout, not on a branch, so the parent quotes repo paths and PR links.
- Provenance tag: "Base (original, modified)"
- Validation: all seven evidence files and `seed-brief.md` were checked to exist with `test -e` before writing.

### Change 19: Parent link list completed
- Status: Applied
- Source: Plan Change 19 (N-5)
- Target: "Disposition", related rows
- After: #731 is in the linked-only row with #531 and #552.
- Provenance tag: part of the Disposition tag
- Validation: #731 appears in the Disposition table and in the #549 context.

## Post-Merge Validation

### Structural Integrity

- Title is level 1 and the only level 1 heading. Twelve `##` sections in the order the task lists: How to read, Parent shape, Disposition, Sub-issues, Gates, Already done, Dropped as stale, Out of scope, Open owner decisions, Coordinator instructions, Risks, Not verified. `###` headings appear only under a `##`. No heading level gaps.
- The provenance comment block is the first three lines; every one of the 12 sections has a `<!-- Source: ... -->` tag directly above it (checked: 12 of 12). Eleven further Source tags mark significant blocks.
- No fill markers remain. No em dashes (count 0).
- No front matter besides the provenance comments.

### Internal References

- RP references found: RP-1 to RP-14 only (14 distinct, none outside the range).
- Card references found: D1 to D12 only (12 distinct, none outside the range).
- Settled rows S1 and S2 resolve in "Open owner decisions". Gate names G-A, G-contract, G-Q1, G-Q2, Gate P and Gate C resolve in "Gates". Section names cited in text ("Gates", "Dropped as stale", "Open owner decisions", "Disposition of existing issues") exist.
- Evidence keys all resolve to paths in "How to read".

### Contradiction Re-Scan

- Close rule against allowed not-planned closes: rule (a) lists every not-planned close that the RP-8, RP-10, RP-11, RP-13 rows and the D8 card row allow; no row allows a not-planned close the rule omits.
- #550: the only write allowed on #550 is the D10-a close the owner grants, stated in the #550 row, the Coordinator claim rule, risk 2 and card D10. Nowhere does a child, a comment draft or a gate post on #550 (results go on RP-3, RP-13, the parent).
- Writes: only #549, #520, #487 and new issues (Disposition intro, write order, risk 2, S2). Linked-only issues get no comment or dependency edge.
- G-A starts with `make sync-dev`.
- The plan's one open point: the review r3 note that D3-b with D7 b or c leaves G-Q1 without a host and the close rule names only "D8 unanswered". The plan was not changed by the review, so the merge follows the plan text; the note is carried here for the orchestrator.
- Risk rows 7 and 18, and 9 and 19, repeat each other by plan design.
- New contradictions found: none.

## Summary

All 19 changes applied; none failed or were skipped. Choices the plan left open: card default lines are written when the cards are filed (Change 3); size letters and likelihood/impact ratings are INFERRED (Changes 2 and 12); the "Out of scope" section sits after "Dropped as stale", as the task lists. The merged file is `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/adversarial/merged-output.md`.
