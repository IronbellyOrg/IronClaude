# Calibration Report (confidence-calibrator, model class opus, saved verbatim by the orchestrator)

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/reflect/pre-TASK-WF-estimatorPlanSou-20261201-003358-20261201010000/t1-card.md
**Rubric**: /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md (reflection rubric, five dimensions)
**Card tier**: 1 (pinned by `--tier 1`)
**Timestamp**: 2026-12-01T01:00:00Z
**claim_class**: n/a (this is a UC-1 reflection card, not a troubleshoot hypothesis card)

**Result: C = 0.81. The card should escalate, because C is below the 0.85 floor. The tier is pinned, so the orchestrator should record the recommendation and not act on it.** All four Blocking findings check out against the files. Three cited statements, all outside the Blocking findings, do not match the files.

## Per-dimension scores

| Dimension | Score | Justification (cites card content) |
|---|---|---|
| Citation grounding | 0.88 | About 75 citations checked; about 72 match. Every citation behind F-B1 to F-B4 matches its quote exactly. The misses are an off-by-two line in F-M2 (`visibility.py:10-11`) and two partly false statements in F-N1 (plan:154-156 and plan:204). A few supporting claims have no source: the F-M6 claim that an environment variable cannot be set per spawn, the F-B3 reference to "the six sentences of the digest, section 2.3" with no file path, and the F-M2 `git ls-files` / `git status` results, which Read cannot rerun. Fits the 0.70-0.99 band. |
| Coverage completeness | 0.80 | `coverage_pct_union` 0.7381 is below the 0.90 floor. The card flags `coverage_degraded: parsed-sparse`; S_dev_density 0.2619; Pass 1 found 0 labelled ids. The gap list is explicit (all 11 unmapped rows assigned by reviewer reading, every deliverable of spec lines 29-36 mapped, all 15 tasks walked for dependency order). Fits "partial coverage with explicit gap registry", upper end. The reviewer mapping is a manual reading, not a matcher result. FR-1 to FR-71 are only sampled through the findings. |
| Deviation-classification clarity | 0.75 | Each finding has exactly one grade, Blocking ones carry a kind, each has a rationale. Pulled down by: the card does not use the rubric's own categories; HIGH/MED/LOW labels are not defined and on three findings disagree with the grade (F-M2 and F-M5 Medium but HIGH; F-M9 Medium but LOW); F-B4's Blocking grade rests on reading FR-23 (the basis) as binding the result JSON, defensible but could be Medium. |
| Risk surface coverage | 0.85 | Names likely regressions (F-B1 import cycle breaking Task 1's acceptance, F-B2 package depending on a tool that never moves, F-B3 test red after commit), safety checks that could pass vacuously (F-M1, F-M6, F-M7) and blast radius (F-M2 CI job, F-B4 into Tasks 14 and 15). No separate risk register. One same-kind secondary risk not named (see Notes). |
| Recommendation actionability | 0.78 | Most findings name a concrete target (F-B1, F-B3, F-B4, F-M1, F-M2 SHA-256 half, F-M4, F-M5, F-M8, F-M9). Others are directional (F-B2 does not pick a fix, F-M2 untracked half, F-M3, F-M6, F-M7, F-N1 to F-N3). Almost none states how to check the fix worked. |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_five) | 0.81 | (0.88 + 0.80 + 0.75 + 0.85 + 0.78) / 5 = 0.812 |
| gate_M1 / gate_M2 | n/a | the reflection rubric uses a plain mean |
| verdict_cap | n/a | claim_class n/a |
| **calibrated** | **0.81** | final |
| spot_check_unverifiable | none | runtime results of `git ls-files` / `git status` cannot be reproduced with Read |
| structural_flags | skipped | no assertions_path |

## Confidence

- Self-reported (in card): 0.88 on line 3 (0.87 in the card's own rubric self-grade, line 110); read, not used.
- Calibrated: 0.81. Delta -0.07, mostly classification clarity (rubric categories not used, labels undefined), then recommendations without success criteria and two partly false statements in F-N1.

## Escalation recommendation

- **Verdict**: `ESCALATE`; **Reason**: `low_confidence`.
- **Rubric rule fired**: "`C < 0.85` is an automatic ESCALATE" (rubric line 80); also the card's S_dev_density 0.2619 is above 0.20 (rubric line 122, rule 5, a Wave 1B signal).
- **Execution restriction**: `--mode pre --tier 1` is an explicit pin, so no escalation is possible; the recommendation is advisory.

## Spot-check (Read, about 75 citations)

Matched exactly: F-B1 (plan:32, :44, :35, `transcripts.py:30`, `:163`, `build_dataset.py:19`); F-B2 (plan:44, plan:48, `backtest_baseline.py:33`, `:107`, `:202`, `:420`, `:431`, `:451`, `:458`, `:482`, `:488`, `:627`, `:632`, docstring `:20-22`); F-B3 (plan:180, `claim.md:82`); F-B4 (plan:115, :68, :22, :186, :199, `merged-requirements.md:557`, `table-report.md:193-206`, `policy.json:7-9`, `:22-24`); F-M1 (ten `__file__` anchors, `test_gh_calls.py:16`, plan:37); F-M2 (`test.yml:47`, plan:38, :48, :49, :82, :85, :104, :202, spec 57); F-M3, F-M4, F-M5, F-M6, F-M7, F-M8, F-M9, F-N2, F-N3 (all cited lines).

Did not match:

1. F-M2 `visibility.py:10-11` ("(committed)"): the word is on line 9; lines 10-11 read "anywhere under ``.dev/estimation/local/``;" and "- non-public repository: anywhere under ``.dev/estimation/local/`` only." Off by two lines; the point holds.
2. F-N1 plan:154-156 ("Task 11 omits it"): plan:155 does run `make sync-dev` and `make verify-sync`; Task 11 lacks only the `src/superclaude` grep.
3. F-N1 "only Task 15 (plan:204) runs it once at the end": plan:204 has `make lint`, `make sync-dev` and `make verify-sync` but no grep; the sync and verify pair also appears in Tasks 4 (:73), 5 (:84), 8 (:122), 10 (:145), 11 (:155), 12 (:170); a narrower grep appears in Task 10 (:145) and Task 12 (:170).

Small inaccuracies that change no finding: F-B2 says ten helpers, `backtest_baseline.py:486` also calls `ff.counted` (eleven); the card's "30 claims: 27 verified, 1 off by one, 2 false, 1 blind, 1 not run" adds to 32 (the off-by-one is inside the 27 and the "2 false" is one table row).

## Notes

- Same pattern as F-B2, not named in the card: `test_classify_paths.py:13` imports `per_claim` and `test_backtest_baseline.py:13` imports `findings_figures`, both tools that stay behind, so moved tests also import from `.dev/`.
- The card's runtime claims agree with `.dev/estimation/.gitignore`, which contains only `local/`.
- Not checked: no git or test command rerun; the 42 inferred rows were not checked one by one.
