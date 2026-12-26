# Merge log

Output: `.dev/reflect/pre-issueSummaryR2-20261226014342/adversarial/merged-output.md`
Plan executed: `refactor-plan.md`. Base: `variant-2-original.md` (V2, reviewer-2). Other card: `variant-1-original.md` (V1, reviewer-1).

## Changes

### Change 1: Regrade base F4 and F5 to Medium
- Status: applied.
- Written: M11 and M12 blocks and block lines, graded Medium. M11 correction stops on exit codes other than 0 or 1 and requires `screen parts: 1` on exit 0. M12 correction saves `before.txt` last and leaves both snapshot files out of the new-path list.
- Provenance: V2 F4 and F5, V1 finding 10, round 2 (X-001, X-002), INV-003.

### Change 2: Add the verdict hole (M9)
- Status: applied.
- Written: M9 block and line, with the line-pattern limit on the "refused only" rule.
- Provenance: V1 finding 1, round 2 advocate 2, INV-008.

### Change 3: Merge the pre-call check fix (M4)
- Status: applied.
- Written: M4 correction declares one probe call that makes one Read call, is read back by `selfcheck <agent id>`, and is counted apart from helper calls.
- Provenance: V2 F3, V1 finding 4, round 2, INV-002, INV-004.

### Change 4: Merge the "no action record" fix (M6)
- Status: applied.
- Written: M6 correction lists the files such a folder holds and adds the stop rule for an unreadable helper transcript.
- Provenance: V2 F8, V1 finding 6, round 2, INV-009.

### Change 5: Merge the run-folder fix (M1)
- Status: applied.
- Written: M1 correction moves run folders to `.dev/issues/draft-*`, lists each in `W/runs.md`, and allows only the listed folders in the final status check.
- Provenance: V2 F9, V1 finding 5, round 2 (A-002).

### Change 6: Tighten the contamination fix (M5)
- Status: applied.
- Written: M5 correction keeps the base fix and adds the content-returning call rule and the copies under `W/cases/` and `W/replies/`.
- Provenance: V2 F6, V1 finding 7, INV-007.

### Change 7: Line-break fix (M7) and quote-check fix (M8)
- Status: applied.
- Written: M7 and M8 blocks with the round 2 corrections.
- Provenance: V2 F7 and F10, V1 findings F13 and F15, round 2 (X-003, X-004).

### Change 8: Add the no-refusal case (M10)
- Status: applied.
- Written: M10 block and line, citations built from the probe's plan and source citations.
- Provenance: INV-001.

### Change 9: Add the Medium findings of V1 (M13 to M16)
- Status: applied.
- Written: M13 without the control-run rule and with the path-name limit; M14 with grouping by message id and the returned-text comparison; M15 and M16.
- Provenance: V1 findings 8, 9, 10 (F12, F14), round 2, INV-006, A-001.
- Note: V1 gives no fix line for F12 or F14, so the M15 and M16 corrections restate what each defect says is missing.

### Change 10: Add the verdict-split finding (M17)
- Status: applied.
- Written: M17 block and line.
- Provenance: INV-005.

### Change 11: Add the two Notes (M18, M19)
- Status: applied.
- Written: M18 and M19 blocks and lines.
- Provenance: V1 F16 and F17.
- Note: V1 gives no fix line for either, so each correction is the direct reverse of the stated defect.

### Change 12: Layout
- Status: applied.
- Written: three grades, the required section order, and `## Notes` with the checked and not-checked lists of both cards.
- Provenance: V1 layout; lists from both cards.

## Choices the plan did not settle

- Category where the two cards differ (M8): the base card's value is used. M10 and M17 have no card category and use `other`.
- M13 findings-block citations hold only the V1 card citations; plan:28, plan:37 and plan:49 from INV-006 appear in the prose.

## Source points the plan did not carry (not added)

- Round 2 advocate 1 on A-001 also asks to require a finished last message. Change 9 names only the comparison with the returned text.
- INV-003 also asks that exit 1 carry only `line <n>` or "the reply is empty" problem lines. Change 1 names only the exit 0 condition. The full probe text stays in the merged card's probe table.

## Post-merge validation

Checked by a script that read the written file, the plan, both cards and the probe.

- Structural integrity: all required sections present in order; three provenance header lines written; 19 finding blocks whose titles and grades equal the refactor-plan table; 19 findings-block lines, each valid JSON with keys in the required order; one fenced block, at the end of the file.
- Anchors: all seven Medium anchors are exact substrings of a plan line.
- Citations and refs: for every finding with card sources, they equal the union of the source card entries.
- Internal references: all nine probe items name a merged finding, and each of those M ids exists. The probe table rows are copied unchanged.
- Contradiction re-scan: heading grades equal the grade at the start of each claim; `blocking` is true exactly for M1 to M10; `severity` is MINOR only for M18 and M19.
- No em or en dashes in the merged card.
