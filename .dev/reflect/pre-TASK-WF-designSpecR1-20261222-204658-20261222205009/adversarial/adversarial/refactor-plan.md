# Refactoring Plan (second review)

Base: variant-1-original (Variant A, reviewer 1, haiku analyzer). Non-base variant: variant-2-original (Variant B, reviewer 2, opus qa). The merged register is `rounds/consensus-after-round2.md` (M-01 to M-20); `merged-output.md` is the plan-ready form of it.

## Improvements from the non-base variant (to integrate)

| # | Source | Target in base | Rationale (debate evidence) | Approach | Risk |
|---|--------|----------------|-----------------------------|----------|------|
| I-1 | B R2-1 | A R1-1 (M-01) | both fixes agree; B adds the stop for the owner and the closing record text | merge into one finding: `--files` over `./artifacts/`, convert uncited, end `partial` listing cited refusals, range check kept as a separate post-commit check (A) | Low |
| I-2 | B R2-3 part 1 | A R1-4 (M-04) | one finding with A's durable-raw rule and B's temp-file swap (S:92 step 4) | merge | Low |
| I-3 | B R2-3 parts 2, 3 | new M-05 | A conceded in Round 2 (requirements 240, 244) | add as its own Blocking(Missing) finding | Low |
| I-4 | B R2-2 | new M-06 | A conceded; the narrower fix (the stop only) is kept, the `review-input-*.md` reclassification is dropped | add | Low |
| I-5 | B R2-4 to R2-7 | new M-12 to M-15 | A accepted all four as Medium | add | Low |
| I-6 | B R2-8 | new M-16 | B regrades to Medium after A's challenge; A holds Blocking; ruling Medium | add, unresolved conflict recorded | Low |
| I-7 | B R2-9, F2, F4, F5 | new Notes M-17 to M-20 | form or recorded-only items | add as Notes | Low |

## Weaknesses of the base fixed from the other variant

| # | Base weakness | Better variant | Fix |
|---|---------------|----------------|-----|
| W-1 | A grades all nine findings Blocking with no Medium or Note | B grades by consequence | R1-9 stays Blocking(Decision) after B conceded in Round 2; no A finding is downgraded |
| W-2 | A's R1-1 asserts the logs are already cited | B and A's own Round 2 | narrow to "conditional: no ledger exists yet"; the `--range` versus work-tree mismatch still blocks |
| W-3 | A's R1-9 fix could keep a failing test in the default suite | A's Round 2 text | add the strict expected-failure mark until Task 13 (INV-004) |
| W-4 | A's R1-2 fix names only the allow-list | handoff.py:103, 219, 382, 467-470, 635 | make `backup` an optional fifth key and accept old records (INV-001) |

## Changes not being made

- B's R2-2 second fix sentence (classify `review-input-*.md` as saved-prompt): over-reach, dropped after both advocates agreed.
- A's R1-1 claim that Task 18's acceptance has no out clause: dropped; P:301 has a hook-not-installed alternative.
- The Tier 1 findings F3 (no allow-list test), F2, F4 and F5 stay Note or dismissed: both cards agreed.
- Coverage-audit items (CI "advisory for one week", spec test names, matrix mis-mappings) stay audit lines, not findings.
