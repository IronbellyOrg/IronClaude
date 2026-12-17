# Merge log

## Metadata

- Base: Variant A (`blind/variant-A.md`, 253 lines), selected in `base-selection.md`.
- Plan: `refactor-plan.md`, 22 planned changes in 5 groups.
- Executor: merge-executor (Step 5, blind mode; no model or vendor names written).
- Output: `.dev/brainstorms/20261213-regen-surgical-fix/adversarial/merged-output.md`, 403 lines (limit 430).
- Changes applied: 22 of 22 (21 applied, 1 partially applied, 0 skipped).
- Status: complete; post-merge validation passed after two fixes (below).
- Timestamp: 2026-12-13.
- Citations the plan relies on were re-read in the working tree before use: `remediate.py` 30-169, 540-804, 1015-1079, 1184-1338; `refs/remediation.md` (whole); `refs/return-contract.md` (whole); `SKILL.md:93-118`; `agents/workflow-reviser.md` (whole); `pragmatic.md:316-324`; `hooks/scripts/pragmatic-subagent.js:1-15`; `document_review_loop_prompts.md:40-69`; `WORKER-CONTRACT.md:324-326`; tests `test_workflow_remediation.py:15-189,1088-1201`, `test_plan_gate.py:218-259`, `test_worker_contract.py:4588-4645`, `test_workflow_reviser_readonly.py` (whole), `test_review_severity_rule.py:178-207,300-459`, `test_review_severity_mapping.py:115-134`, `test_implement_severity_static.py:503-517`, `test_workflow_command.py:93-103` (grep); `docs/developer-guide/review-severity-rule.md:18-62` and headings; `docs/designs/surgical-remediation.md:40-51` (grep of the rest); `commands/workflow.md:54,102` and `docs/user-guide/commands.md:829` (grep); `Makefile` (grep: no target writes `plugins/`); `.dev/issues/1319/issue-body.md:51`; reflect and troubleshoot SKILL `remediation_route` lines (grep). All held. Marked UNVERIFIED in the output: the per-file line numbers of the 11 S2 copies (not re-read). Dropped as not re-verified: A's `Makefile:108-167` (the sync-dev target starts at `:110`; replaced by "grep of `Makefile`"), A's `surgical-remediation.md:155-158` and `review-severity-rule.md:104-110` (replaced by the verified headings `:71`, `:104`).

## Changes Applied

1. Applied. `--cycles`/`cycles` renamed `--fix-cycles`/`fix_cycles` in code, CLI, tables, sequencing and tests; required, 0 to 2. Landed in 1.1, 1.2, 1.3, 3, 7.
2. Applied. Derived chain count with loop start (no `remediation_route` or `reviewed_plan_sha256`), `E-REMEDIATE-ARGS` on mismatch, `E-REMEDIATE-STATE` on missing ancestor, cycle or inconsistent boundary (example "a count above 2" added as an illustration), new `--revise` of a finished package at 0; B's dissent kept. Landed in new 1.3 and 2.1 row "Blocker cycles used".
3. Applied. Rows R1-R9 in the plan's order and content; R4 is enforced inside R3's condition so the rows stay first-match in id order. Truth table redrawn to exactly 22 rows: A's old row 18 dropped; A's rows 9 and 10 merged (row 10); A's row 17 widened to "with or without an owner order" (the dropped forced regenerate under an owner order); C-013 added (row 18); B 0/H 6/M 0 gives `none` added (row 4). A's row 19 corrected to exclude B > 6 at a first review (R5 precedes R6). Landed in 1.1, 1.2.
4. Applied. `FORCED_ROUTES` for argparse `choices` and validation; `ROUTES` gains `medium`; `PRINTED_ROUTES` adds `escalate`; mapped forced route prints false. Landed in 1.1.
5. Applied. One strict reader for `remediation_route` and `medium_pass` generalised from `_read_regenerations`. Landed in 2.2.
6. Applied. Package validation list, archive/`superseded_by` refusals, unlinked-replacement `E-REMEDIATE-CONTRACT`, slug check only when a slug key exists, residual risk named (K13). Landed in new 1.4.
7. Applied. `place --route surgical|medium` (default `surgical`) replaces A's flag; one contract write; `LINEAGE_KEYS` loop kept; A's revision-log line renamed to `- route: <surgical|medium>`. Landed in 2.1, 2.2.
8. Applied. A's `mark` regenerate-link carry dropped, `mark` unchanged; `medium_pass` added to the Wave 5 keep-list and to `refs/return-contract.md` (lines 20, 24, 27, 33, 47). Landed in 2.2, 5.3, 6.
9. Applied. `medium-ids` subcommand with sources, walk stops, Medium-row rule, `R<k>:<id>`, de-duplication rule, count reconciliation, `stale` list, `declined <id>: anchor text no longer in the copy`, all-rejected `release`, and the five tests. Interpretation recorded in the text: `n` = unique readable ids + `unreadable`, so "M >= 1 but no id readable" (change 10) can occur and an unreadable inventory never reads as zero. Landed in new 1.5, 3 step 6, 4.2, 7.
10. Applied. No id readable: skip, one `unresolved` line, marker unset; partial: run on readable ids with one `unresolved` line per unreadable id; missing block `incomplete`, empty block zero. C's dissent (skip on any discrepancy) is not restated separately; it is covered by K20's source note only. Landed in 1.5, 3 step 6.
11. Applied. All of A's `gate` text removed; `gate` unchanged with the `unreviewed`/`ok` facts, case A22, REQ-1319006, and the follow-up issue with its draft title. Landed in 2.3, 9 (K11, K16), 11 (OQ-5).
12. Applied. One retry with identical inputs, `partial` stop, no digest, no handoff, marker kept, no invented FAIL, no second Medium repair; B's rollback rejected. Landed in 3 step 7, 9 (K15), 7.
13. Applied. Regeneration counts one cycle; link flags repeat only when the final package is the regenerated package itself (REF `:83,88,90,91`); final review routed with the marker read from the package; blocker in the final review returns with the remaining budget; stop trigger wording and the phrase kept exactly twice. Landed in 3 steps 3, 7-10, 6 (REF `:84`, `:90`, `:91`, `:93`).
14. Applied. Local final-review brief: baseline, surface, "context only; do not mark them resolved or open", header `review: final, outside the 3-review cap`, next N = chain count + 1. Landed in 4.3, 3 step 4.
15. Applied. One agent, allowlist unchanged, `pass_kind: blocking|medium` in description, Triggers, Role, Method 2, Output; `mixed brief`; fix-map id equality before `archive`; A's Medium brief word for word (preceded by the `pass_kind: medium` line); plugin byte copy. Landed in 4.1, 4.2.
16. Applied. S2 sentence word for word from the plan; pins and scan hazards stated; S3 untouched. Landed in 5, 5.1.
17. Applied. Medium-bullet clause word for word; opening and consent tail kept; full bullet given. Landed in 5.2.
18. Applied. Copy inventory with change/leave and reasons for every listed site. Landed in 5.3, 6.
19. Applied. O8 text with the pinned prefix and key phrase, the regeneration-consumes-one-cycle clause and the outside-cap clause; limits tuple replaced by the three phrases. Landed in 6.
20. Applied. A's list kept (renamed), plus failure injection, all-ids-rejected pass, incomplete-final-review sequence, B's at-most-once invariants, `route --package` validation cases, chain-count cases, `remediate.py` twin pin, all existing callers `:20-185` and pins `:1091-1200`; `test_review_loop_extension.py` only if its scan hits. Landed in 7.
21. Applied. Files list with the allowed-list column re-read from `issue-body.md:51`; not-edited list; new 8.1 "Scope clearance" (also names the updated wording pins, which the issue's stop-and-ask rule covers). Landed in 8, 8.1, 11 (OQ-4).
22. Partially applied. (a) applied as: the clamp sentence keeps its exact pinned wording and a new following sentence limits it to the first review; the pin is updated to assert both (the plan's "update the pin instead of inserting" read this way, because the old sentence alone would no longer be true). (b), (c) applied in 4.4. (d) applied in 11 (OQ-1 to OQ-3, OQ-5). Partial because the exact wording of the added clamp sentence is the executor's, not the plan's. Landed in 4.4, 6, 10, 11.

## Post-Merge Validation

### Structural

- Headings: one H1, then H2 "Requirements traceability", H2 sections 1 to 11 in order, H3 subsections 1.1-1.5, 2.1-2.3, 4.1-4.4, 5.1-5.3, 8.1. No level gaps (no H4 used). Sections 1 to 10 keep A's order and names; the front section and section 11 were added per the merge brief.
- Provenance: top comment present; 32 `<!-- Source: ... -->` tags, one per section and per significant block (code, row list, tables, O8, briefs).
- Length: 403 lines.

### References

- Row ids R1-R9 all defined in 1.1 and used consistently; no R10/R11 survives. K1-K20 defined in section 9, every cited K resolves. Q1-Q2 defined in section 10 (the only "Q3" is inside a provenance comment naming A's old numbering). OQ-1 to OQ-5 defined in section 11, all cited ones resolve. Table rows 1-22, steps 1-10 and sections 1-11 / 1.1-8.1 cited in the text all exist; "REF section N" refers to the repository file, not this spec.
- Removed names: grep for `--cycles`, `--pass`, the two old route flags, `review_pending`: only `review_pending` remains, inside K16 (rejected alternatives). The old route flags are referred to only as "the two old route flags" with line numbers. A's old row 18 content (owner order forcing a later regeneration) appears only in K18. No `gate` change is proposed anywhere; `gate` is stated unchanged in 2.3, 3, 8 and the traceability table. `REGEN_CAP` appears only as "removed/replaces".
- Blind check: no model or vendor name in the output (grep).

### Contradictions

Re-scan of the six named invariants: a regeneration counts as one fix cycle (1.1, 1.2, 1.3, 3 step 3, RC:24, REF :57/:84, SKILL :101, O8): consistent. A forced `regenerate` at a later review is dropped even under an owner order (R2, row 17, 1.2, REF :23, SKILL :101): consistent. `mark` and `gate` unchanged (2.2, 2.3, 3): consistent. S3 untouched (5): consistent. `place --route surgical|medium` (2.1, 2.2, 3): consistent. The final review does not re-grade repaired Medium ids (4.3, 5.2): consistent.

New contradictions found and fixed:
1. 1.1 said `--forced`/`--owner-order` keep their "unchanged meaning (`REM:85-86`)", while R1 and R2 now beat an owner order. Fixed: the bullet now says the flags are unchanged but their effect is set by R1-R6, against today's docstring.
2. A's `commands/workflow.md:102` text "edit a plan outside the surgical route" contradicted the new `medium` route, which also edits a copy. Fixed: "outside the surgical and Medium routes".
3. A's row 19 ("forced none", B any) contradicted the row order (R5 regenerates a first review with B > 6 before R6). Fixed: B "0-6 (any when F = n)".

Also: a first draft marked the reflect and troubleshoot `remediation_route` citations in 2.3 UNVERIFIED; a grep then confirmed both lines (`sc-reflect-protocol/SKILL.md:382`, `sc-troubleshoot-protocol/SKILL.md:81`), so the tag was removed.

## Summary

- Planned: 22
- Applied: 21
- Partially applied: 1 (#22)
- Failed: 0
- Skipped: 0
