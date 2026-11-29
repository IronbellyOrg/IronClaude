# Calibration Report

**Card under calibration:** reviewer-2.md
**Rubric:** /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md
**Card tier:** 2
**Calibrator diversity:** degraded (all alias classes used by reviewers; actual backend unknown)

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.90 | F1 and story citations match; supporting INF inventory and pre-start [] lack citations on card. |
| Coverage completeness | 0.85 | 21/22 substantive units claimed but no row-by-row mapping. |
| Deviation-classification clarity | 0.90 | One Drift finding, with independent Blocking Missing grade and rationale. |
| Risk surface coverage | 0.65 | Main omitted-check risk named, downstream consumer consequence shallow. |
| Recommendation actionability | 0.85 | Task1 target and observed-or-unverified result check concrete; coverage matrix target less clear. |

## Stage-2 trace

Mean (0.90+0.85+0.90+0.65+0.85)/5 = 0.83. No troubleshoot gated-minimum/caps; no structural assertions supplied. ESCALATE weighting, already Tier2. F1 grounded: source24 assigns gateway acceptance for model outside allowed tiers to probe; plan21 only preserves proxy forwarding, Task1 and Task3 never require this question or explicit inability. Generic launch limitations do not clearly cover it. Story50 confirms lead start check, story59 later PR step. No grade reassessment or runtime evidence claimed.

## Recommendation

Carry F1 into Wave4 as grounded. Calibrator did not inspect INF inventory outside cited plan/source/story; coverage score partly relies on card count. Parent persisted returned read-only calibration.
