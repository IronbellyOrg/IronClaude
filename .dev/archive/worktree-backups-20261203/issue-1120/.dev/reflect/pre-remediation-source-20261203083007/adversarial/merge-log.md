# Merge Log

## Metadata

- Base: Variant 2 (variant-2-original.md, reviewer-2 card, qa, haiku class)
- Incorporated: Variant 1 (variant-1-original.md), Variant 3 (variant-3-original.md), debate-transcript.md, invariant-probe.md, base-selection.md
- Refactor plan: refactor-plan.md (12 planned changes)
- Executor: merge-executor (sc:adversarial Mode A, Step 5)
- Output: merged-output.md (same directory)
- Changes applied: 12 of 12
- Status: COMPLETE
- Timestamp: 2026-12-03T09:01:13Z
- Nothing was run; no git command; only merged-output.md and merge-log.md were written.

## Changes

### Change 1: Blocking B1, test 5 cannot pass after Task 5
- Status: applied
- Provenance tag: `Source: Base finding 1 (modified); V1 finding 1; V3 finding 1; debate C-001, X-002, A-001, A-002, A-003; INV-002, INV-006, INV-009`
- Before: base finding 1 said the test needs "a fixture that reaches an identity read and makes that read fail", with no mechanism.
- After: row B1, `Blocking (Decision)`, with why it passes today, the wrapper limit (test:383-395), rejected repairs (a) and (b) with reasons, the sufficiency trace, the named falsifier, the fallback, and the plan edits at plan:30, :50, :53, :86.

### Change 2: Blocking B2, test 4 cannot show the author time is load-bearing
- Status: applied
- Provenance tag: `Source: invariant-probe.md INV-001; invariant-response round (unanimous ACCEPT); INV-008`
- Before: no finding (no card raised it).
- After: row B2, `Blocking (Missing)`, with the subject-only trace (same_sets 2 prints `same`) and the plan:48 edit.

### Change 3: Medium M1, squash helper lacks subject and author-date support
- Status: applied
- Provenance tag: `Source: V1 finding 2; V3 finding 2; INV-008`
- Before: absent from the base (V1 and V3 had it as Medium).
- After: row M1, `Medium`, including the `extra_env` leak (test:454, :535, :550) and the plan:30 edit.

### Change 4: Medium M2, "No new lint or type errors" not verified
- Status: applied
- Provenance tag: `Source: Base finding 2 (regraded from Blocking (Missing); V2 conceded in Round 2); V2 Round 2 CI evidence; INV-012`
- Before: base finding 2, `Blocking (Missing)`, type check only, matrix cited as coverage-matrix.txt:19-23.
- After: row M2, `Medium`, adds the CI `ruff format --check` gap (test.yml:104-106) and mypy facts (pyproject.toml:55, :210, :214); matrix cited as coverage-matrix.txt:19-20 per the refactor plan.

### Change 5: Medium M3, design doc line 332 second phrase
- Status: applied
- Provenance tag: `Source: V3 finding 5 (regraded from Note); INV-011; invariant-response round`
- Before: V3 finding 5, Note.
- After: row M3, `Medium`, with the plan:123 and plan:126 edits.

### Change 6: Notes on the other design-doc lines
- Status: applied
- Provenance tags: `Source: V3 finding 3` (N1), `Source: V3 finding 4` (N2), `Source: V3 finding 6` (N3), `Source: V1 finding 5` (N4)
- Before: absent from the base.
- After: N1 (sc-closeout.md:77, :429), N2 (:617), N3 (:632), N4 (plan:126, folded into M3).

### Change 7: Note, Task 5 acceptance wording and filter
- Status: applied
- Provenance tag: `Source: Base acceptance assessment; V1 finding 3; V3 finding 7; debate C-005`
- Before: inside the base acceptance assessment only.
- After: row N5 (plan:53, :60, :70, :89, :90, :95).

### Change 8: Note, Task 6 comment edit beyond line 387
- Status: applied
- Provenance tag: `Source: Base finding 4`
- Before: base finding 4, grade "Note: cosmetic expansion".
- After: row N6, grade `Note`, adds source.md:33.

### Change 9: Note, matrix extraction gaps
- Status: applied
- Provenance tag: `Source: Base finding 3`
- Before: base finding 3, grade "Note: incomplete requirement extraction".
- After: row N7, grade `Note`, same citations.

### Change 10: Notes on risks and small facts
- Status: applied
- Provenance tags: `Source: V1 finding 4` (N8), `Source: V1 finding 4; V1 cross-checks; V3 findings 8, 9, 10` (N9), `Source: INV-005` (N10), `Source: INV-007` (N11); MARK_AT literal compare under "Confirmed, no finding" (`Source: ... INV-010`)
- Before: absent from the base.
- After: N8 (R1), N9 (R2-R5), N10 (PR number 52), N11 (stderr); MARK_AT compare listed as confirmed.

### Change 11: Coverage, acceptance assessment and confirmations
- Status: applied
- Provenance tag: `Source: Base (original, modified per refactor-plan.md Change 11)`; confirmations block `Source: refactor-plan.md Change 10 and Change 11 (confirmations); V1 cross-checks; V3 call-count check; INV-004, INV-010`
- Before: INF-015 listed as confirmed covered; INF-016 the only gap; Task 8 judged only on the type check.
- After: INF-015 not delivered (B2), INF-016 not delivered (B1); Task 2 blocked by B1 and B2; Task 4 count 8 (1 + 6 + 1) and Task 6 scope confirmed; Task 8 tied to M2 and M3. The base's adherence summary was updated in the same pass so its counts match the merged findings (covered 19, delivery gaps 2, Blocking 2, Medium 3, Note 11); the base's "Drift findings 4" count was replaced by the per-grade count, since the findings set changed.

### Change 12: Verdict and provenance
- Status: applied
- Provenance tag: HTML provenance header; `Source: Base (original, modified per refactor-plan.md Change 12)` on the verdict; `Source: refactor-plan.md Changes 1 and 2` on the blocking list
- Before: "FAIL. Findings 1 and 2 are Blocking." with no plan edits.
- After: `## Verdict` stating `FAIL`; `## Blocking findings and plan edits` lists B1 (edits at plan:30, :50, :53, :86) and B2 (edit at plan:48); "Debate record" line in the header block.

### Changes NOT made (respected)
- Read-every-pair-first (V3 option 1): kept only as rejected repair (a) in B1.
- Count past the root (V1 / V3 option 2): kept only as rejected repair (b) in B1.
- V2's original Blocking (Missing) for source.md:34: not kept; M2 is Medium.
- Grading sc-closeout.md:77 and :429 Medium: not done; N1 is Note.
- V1's `FAKE_GIT_FAIL_IDENTITY` as primary fix: not used; the fallback named in B1 is the `{head}~0` form from refactor-plan.md Change 1.

## Post-Merge Validation

- Heading hierarchy: PASS. One H1 (line 7), then H2 only: Findings, Coverage slice verdicts, Acceptance-check assessment, Adherence summary, Best-practice grade, Verdict, Blocking findings and plan edits. No skipped levels. The card ends with Verdict then Blocking findings and plan edits, as required.
- Internal references: PASS. B1, B2, M1, M2, M3 and N5 are referenced outside their rows; every one resolves to a row in the findings table. Every finding row has a file:line cell.
- Grade vocabulary: PASS. Grade cells use only `Blocking (Decision)`, `Blocking (Missing)`, `Medium`, `Note`.
- Contradiction re-scan: PASS, no new contradictions against the variants. Each finding has one grade (M2 is Medium only; the old Blocking (Missing) appears only in a provenance comment and the log; M3 is Medium only). The rejected repairs appear only as rejected. INF-015 no longer appears in the confirmed-covered list. The verdict (FAIL) matches two Blocking rows.
- Style: PASS. No em dashes or en dashes (grep found none); no emojis.
- Provenance: PASS. Header comments present (produced by /sc:adversarial, Base: Variant 2, merge date 2026-12-03); every section and every finding row carries a `Source:` tag.
- Not verified: the file:line citations were taken from the refactor plan's orchestrator-verified evidence list and the debate record; plan lines 28-127 were re-read during the merge, other cited files were not re-read.

## Summary

| Planned | Applied | Failed | Skipped |
|---|---|---|---|
| 12 | 12 | 0 | 0 |
