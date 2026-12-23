
## Margin analysis and tiebreaker

| | reviewer-1-card | reviewer-2-card |
|---|---|---|
| quant_score (weight 0.50) | 0.8250 | 1.0000 |
| qual_score (weight 0.50), final MET count over 30 | 0.7667 (23) | 0.6667 (20) |
| combined variant_score | 0.7958 | 0.8333 |

- Ranking by combined score alone: reviewer-2-card first, reviewer-1-card second. Margin 0.0375, under the 0.05 tiebreaker trigger, so the protocol's tiebreaker decides.
- Level 1, debate performance: points on which both Round 2 advocates named the same winner among the two cards. reviewer-1-card won 11 (S-002, S-003, C-004, C-005, C-006, C-007, C-009, C-010, X-001, X-002, X-004); reviewer-2-card won 3 (C-012, C-013, C-014). The remaining agreed points went to MERGE or NEITHER (C-001, C-002, C-003, X-003, C-011, C-015) and two points stayed split (S-001, C-008). Level 1 separates the two cards, so levels 2 and 3 are not needed.
- Tiebreaker applied: yes, level 1. Margin before the tiebreaker: 3.75 points of the 100-point combined scale.
- The quantitative layer favours reviewer-2-card mainly through RC (it lists all six requirement ids on one invalid finding) and SC (it has two more headings); the qualitative layer favours reviewer-1-card by 3 criteria, chiefly CORR (2 against 0) because the debate found two of the eight findings of reviewer-2-card invalid (C-011, C-015) and others over-graded.

## Selected Base: Variant 1 (reviewer-1-card, analyzer)

### Selection rationale

- Eleven of the points on which the two advocates agreed went to reviewer-1-card against three for reviewer-2-card, and the findings that decide the verdict (C-004 the exact-key test pin, C-005 the unread-worktree path, C-006 the dropped spec-run activity clause) were raised, with code evidence that both advocates re-read and confirmed, only by this card.
- reviewer-1-card grades each finding on its own (five blocking, two non-blocking MAJOR, three MINOR); reviewer-2-card marks all eight blocking, and the debate found two of them invalid (C-011 asks for a verification-only task that `quality-gates.md:22` bars; C-015 asks for a verbatim acceptance block that `quality-gates.md:30` bars) and two over-graded (C-003, C-008).
- The base is not complete: it missed C-012, C-013 and C-014, which reviewer-2-card found and the debate confirmed, and it graded C-008 below the grade that one advocate argued for. The refactor plan adds those.
- The scoring block above is complete for both cards; the eligibility floor (at least 1 of 5 on the invariant dimension) is met by both (5 of 5 each), so no card was excluded and no floor suspension applies.

### Strengths to preserve (from the base)

- Per-finding grading with a blocking flag and a separate category for each finding.
- Citations to the code and test files that make a finding checkable (`tests/sweep/test_cli_contract.py:1110-1132`, `tests/observe/test_render.py:2421-2447`, `src/superclaude/cli/sweep/probes.py:1402-1443`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:92-104`, `Makefile:520-523`).
- The statement of what was not verified (sweep run time and byte sizes).

### Strengths to incorporate (from the non-base variant)

- C-012 (reviewer-2-card F5): the locator reads that the spec lists against the allowed-read test of Task 8. Blocking.
- C-013 (reviewer-2-card F6): the ledger-only parser of Task 2 cannot count an untouched task, so "open 2" cannot pass as written. Blocking.
- C-014 (reviewer-2-card F7): the two reader time rules of `merged-requirements.md:211` appear in no task. Medium (an inherited spec gap).
- C-001 clause (reviewer-2-card F1): Task 9's "every old key unchanged" forbids the fallback that spec 4.6 step 2 requires.
- C-003 clause (reviewer-2-card F4): applying a schema file is file reading, against the spec's "pure, no I/O" producer.
- Findings to drop from the merged output: reviewer-2-card F3 (C-011) and F8 (C-015).
