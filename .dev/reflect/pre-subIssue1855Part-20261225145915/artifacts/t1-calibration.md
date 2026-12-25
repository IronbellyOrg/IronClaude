# Calibration of the Tier 1 card (blind, calibrator on the opus class)

Card: `.dev/reflect/pre-subIssue1855Part-20261225145915/t1-card.md`
Rubric: `~/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md` (five dimensions, arithmetic mean)
Timestamp supplied: 2026-12-25T15:12:00Z
Saved by the orchestrator from the calibrator's reply. The reply arrived cut off after the Notes line on the pass-line arithmetic; nothing after that point is recorded here.

| Dimension | Score | Calibrator's reason (shortened, its own points) |
|---|---|---|
| Citation grounding | 0.90 | Every checked line citation supports the card. One claim names no file (where the reader model ids were found). |
| Coverage completeness | 0.90 | All 8 source rows, the seven acceptance checks and the 8 tasks are covered. Parsed coverage is undefined; INF-008 is marked covered although SUB:30 checks the line in `progress.md` and the plan checks `artifacts/plan.sha256`. |
| Deviation-classification clarity | 0.55 | Classes used are not the rubric's set; D-4 and D-5 carry a grade and no class. |
| Risk surface coverage | 0.75 | Misses a second pass number in the copied summary (REQ:9, "a hold limit of one quarter") and the effect of D-1 on the failing-first test (SUB:30). |
| Recommendation actionability | 0.80 | R-1 is incomplete (it fixes only the Risks line); R-3 has no success check; cutoff date and model ids get no recommendation. |

calibrated_confidence: 0.78
self_reported: 0.80
delta: -0.02
verdict: ESCALATE
reason: low_confidence (C below 0.85)

Notes of the calibrator:

- Citations whose text does not match the cited line: none found.
- D-3 paraphrases PLAN:184 loosely: Task 8 may also change one of Decide's four answers if the same message overrules it. The conclusion of D-3 still holds.
- D-2 and R-1 are incomplete: REQ:9 also carries "a hold limit of one quarter", the number of pass line 5.
- D-1's reason checked: `~/.claude/skills/sc-implement-protocol/refs/ledger.md` lines 127 and 239-244 support it.
- D-5 checked: REQ:292 carries the number twice and PLAN:116 speaks of it in the singular.
