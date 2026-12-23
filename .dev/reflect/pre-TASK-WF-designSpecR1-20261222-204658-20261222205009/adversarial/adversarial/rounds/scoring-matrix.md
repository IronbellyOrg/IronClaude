# Per-point scoring matrix after Round 2

Winner key: A = Variant A (haiku analyzer card), B = Variant B (opus qa card), tie = both cards carry the point. Confidence is the orchestrator's reading of the two advocates' stated confidences after Round 2.

| Point | Winner | Conf | Evidence summary | Round 2 state |
|-------|--------|------|------------------|---------------|
| C-001 Task 18 / `--range` | tie | 0.95 | plan 121, 294, 301; both fixes use `--files` before the commit; A narrowed "already cited" to conditional, B accepted | agreed |
| C-002 durable raw then atomic summary | A | 0.90 | requirements 248 and spec 92 step 4; A states the durability rule, B states the temp-file swap; merged into one finding | agreed |
| C-003 `--keep-first`, unknown kind exit 2 | B | 0.90 | requirements 240, 244; A conceded | agreed |
| C-004 raw-fixture stop | B | 0.90 | requirements 308 vs plan 45; A conceded and narrowed the fix | agreed |
| C-005 `cleanup.backup` vs closed key set | A | 0.95 | handoff.py 103, 219, 382, 467-470; B conceded | agreed |
| C-006 header lines vs FINAL comparison | A | 0.70 | qa.md 297; plan 76, 107, 205; B conceded after re-reading | agreed |
| C-007 execution facts in reuse | A | 0.85 | requirements 249 vs plan 93, 100; B conceded | agreed |
| C-008 truthful outcome | A | 0.80 | requirements 105 vs plan 76, 81, 107 | agreed |
| C-009 NFR limits | A | 0.85 | requirements 278-279; B accepted it should be a finding | agreed |
| C-010 review and transcript | A | 0.85 | requirements 118-119 vs plan 107, 112 | agreed |
| C-011 red test first | A | 0.80 | requirements 309, spec 137, plan 32, 227; B withdrew "reasoned deviation" because the plan states no reason | agreed (Blocking) |
| C-012 `range-check.md` | B | 0.80 | plan 274, 294; A accepted, narrowed to a collision | agreed (Medium) |
| C-013 whole-package move | B | 0.60 | requirements 180, plan 222; consumer-unknown | agreed (Medium) |
| C-014 Tasks 11-12 assertion | B | 0.80 | plan 197, 211, 220 | agreed (Medium) |
| C-015 E2 counts source | B | 0.75 | plan 45, 61 | agreed (Medium) |
| C-016 CR cases, 70,000-line wording | B | 0.65 | spec 172 vs plan 82; A holds Blocking(Missing), B now Medium, 70,000-line wording Note | NOT agreed on the CR grade |
| C-017 verdicts on F1 to F6 | tie | 0.95 | identical verdicts | agreed |
| X-001 grade of publication gap | tie | 0.85 | both Blocking(Missing); merged with B's part 1 | agreed |
| X-002 range check role | tie | 0.90 | compatible | agreed |
| X-003 red-test order | A | 0.80 | B conceded Blocking(Decision) | agreed |
| X-004 NFR and sweep grading | A | 0.80 | B accepted | agreed |
