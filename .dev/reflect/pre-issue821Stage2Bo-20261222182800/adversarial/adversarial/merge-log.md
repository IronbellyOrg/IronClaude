# Merge Log

## Metadata

- Date: 2026-12-22
- Executor: merge-executor (adversarial pipeline, Step 5)
- Base variant: `.dev/reflect/pre-issue821Stage2Bo-20261222182800/adversarial/adversarial/variant-2-original.md` (variant 2, reviewer 2, qa lens)
- Plan: `.dev/reflect/pre-issue821Stage2Bo-20261222182800/adversarial/adversarial/refactor-plan.md` (review status auto-approved)
- Sources read: `.dev/reflect/pre-issue821Stage2Bo-20261222182800/t1-card.md`, `variant-1-original.md`, `variant-2-original.md`, `invariant-probe.md`, `round2-rebuttal-1.md`, `round2-rebuttal-2.md` (all in the adversarial folder except the Tier 1 card)
- Output: `.dev/reflect/pre-issue821Stage2Bo-20261222182800/adversarial/adversarial/merged-output.md`
- Method: the base card holds 3 findings (R2-F1 to R2-F3) in a different shape from the plan's card format, so the output was rebuilt in the plan's "Merged card format" with finding text and citations copied from the named sources. Citations are repo-relative; `plan:N` shorthand in the sources was expanded to the plan's full repo-relative path.

## Changes Applied

- B-1: applied; source Variant 1 R1-F1 / Variant 2 R2-F1 / Tier 1 F-01
- B-2: applied; source Variant 1 R1-F4 / Tier 1 F-05 / probe INV-003
- B-3: applied; source probe INV-004 / Tier 1 F-04 / Variant 1 R1-F3
- M-1: applied; source Tier 1 F-02 / probe INV-013 (Variant 2 confirm)
- M-2: applied; source Tier 1 F-03 / Variant 1 R1-F2 (debate X-001)
- M-3: applied; source Variant 1 R1-F5 (fix wording follows the R1 rebuttal: named tests use `mark_claimed`)
- M-4: applied; source Tier 1 F-06 (Variant 2 confirm)
- M-5: applied; source Tier 1 F-07 (Variant 2 confirm)
- M-6: applied; source Tier 1 F-08 (Variant 1 concession; `discover.py:131-140` from round2-rebuttal-1.md)
- M-7: applied; source Tier 1 F-14 (Variant 1 regrade)
- M-8: applied; source Tier 1 F-15 (Variant 2 regrade, debate X-003)
- M-9: applied; source probe INV-002 (the probe gives no fix; Fix line states the disclosure the finding says is missing)
- M-10: applied; source probe INV-012 (the probe gives no fix; Fix line extends the scratch-copy remedy named in the finding)
- N-1: applied; source Tier 1 F-09
- N-2: applied; source Tier 1 F-10
- N-3: applied; source Tier 1 F-11 / Variant 2 R2-F2
- N-4: applied; source Tier 1 F-12
- N-5: applied; source Tier 1 F-13
- N-6: applied; source Variant 2 R2-F3 (Fix line is the missing list entry the finding names)

## Post-Merge Validation

- Structural: pass. `merged-output.md` has the three provenance header comments, the header lines (`merge_method`, `verdict`, `base`, `source_cards`), and the four second-level headings in order: Findings, Checked and sound, Disagreements resolved in debate, Finding counts. No stub marker is left (checked by search for the stub token).
- References: pass. A search for the pattern `^- [BMN]-<n>; <grade>;` returns 19 bullets, one each for B-1 to B-3, M-1 to M-10 and N-1 to N-6, with the grade strings exactly as in the plan; 19 `<!-- Source: ... -->` comments, one before each bullet. Counts line reads blocking 3, label_high 0, medium 10, note 6, which matches the bullets (3, 10, 6). Citations were copied from the source files; none was added that no source gave (the plan's shorthand `plan:N` became the full plan path).
- Contradictions: none introduced. Two statements in the source cards that would clash with merged findings were reworded in "Checked and sound": the Tier 1 note that the reader needs no change (true only under the plan's definition of "finished", now B-2) is not carried, and variant 2's "chains are correct" is carried as "acyclic" with a pointer to M-2. One source conflict was resolved by wording: variant 2 says Task 11 depends on Task 3 through Task 4, the Tier 1 card says not directly; N-4 says both ("lists Tasks 4, 5, 7 and 9, reaching Task 3 only through Task 4").
- Not validated: the cited line numbers were not re-read against the repository in this step (the merge executor copies them from the sources, as instructed).

## Summary

Planned 19, applied 19, failed 0, skipped 0.

Items to confirm: the Fix lines of M-9, M-10 and N-6 are short and follow the finding text because their sources (probe INV-002, INV-012, round 2 note R2-F3) name no fix beyond what is missing; M-3's Fix follows the round 2 rebuttal of variant 1.
