# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/tier2-system-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T20:01:14Z

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | I re-read every code and test citation and each one matched. WORKER-CONTRACT.md :124, :132, :139, :141, :173, :174, :200, :321, :323 and :324 contain the quoted text. `install_core.py:28` and `:59` match. `test_worker_contract.py` :19, :241, :3916 and :4007 match. `orca_worktree.py:1826-1829` matches. The plugins/superclaude lines match (`recommend.md:116`, `workflow.md:87,94`, `sc-workflow-protocol/SKILL.md:55,93`, `HOW-WE-WORK.md:361-375`). All of them are path references only, so E5 holds. The unread restatement lines (E6) and the capture-derived facts (E7) are not load-bearing for the placement claim. The card admits these gaps. |
| Runtime check | 0.5 | The cross-tab for `doc_contract` and `source_static` gives 0.5. The card cites existing pins (:241, :3916 and :4007) that were not run ("pre-edit test state is unobserved"). It runs no reproducer. The `log_evidence` is Tier 1 data that was consumed, not executed by this card, so it does not lift the score to 1.0. |
| Symptom coverage | 0.5 | The card explains why a coordinator holds back (an undefined "empty prompt"). It does not show which gate fired in the incident, and the incident screen was never captured. The card also says the fix "does not make coordinators prompt a worker whose box shows a suggestion". |
| Reproducibility fit | 0.5 | Seven captures show the suggestion and the typed draft look identical in that Claude Code and Orca version pair. The incident itself is not reproduced, and SAME-ENV is unknown (execution-locus.md:5). D6 is untested. |
| Fix directness | 0.5 | The fix is one paragraph in the right file, at a known anchor, with test pins. It codifies the hold-back and does not remove it. It also rests on layout assumptions the card lists as unproven (permission dialog, "two rule lines"). The card's own Risks section is inconsistent: it says the definition "must come before the first use at :124", but "right after the table" is after :124 and :132, which sit inside the table (:119-133). |
| Domain coherence | 1.0 | The surface is one contract document and its pin tests, a single specification domain. The capture facts are consumed as data, not a second change surface. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.67 | (1.0+0.5+0.5+0.5+0.5+1.0)/6 = 0.667 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | not binding |
| gated_min | 0.67 | the mean is the minimum |
| verdict_cap | none | M3a does not apply, because the claim_class is `doc_contract`, not `runtime_behavior` |
| **calibrated** | 0.67 | no structural cap fired, so nothing lowers it |
| spot_check_unverifiable | none | the card cites no remote URLs |
| structural_flags | none | C1-C8 evaluated and none fired (see table) |

## Confidence

- **Self-reported (in card)**: 0.60. I read it but did not use it as an input.
- **Calibrated (this report)**: 0.67
- **Formula applied**: `min(0.67, 1.30, 0.80) = 0.67`. No verdict-direction cap and no structural cap applied, and no C-rule adjusted a dimension.
- **Delta**: +0.07. The card under-credited Evidence grounding and Domain coherence is scored the same as the card (1.0). Every code and test citation verified. The source-only runtime evidence and the uncaptured incident still hold the score under 0.85.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: rule 3, "`confidence < 0.85` → ESCALATE (`escalation_reason: low_confidence`)". Rules 1 and 2 did not match, and `no_escalate` is false.
- **Execution restriction**: none. `--no-escalate` is not set and the depth is standard.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | The card's headline is a placement claim, not an enum token, and 0.67 is not below 0.50. |
| C2 | no | — | — | The card excludes no enum. The rejected alternatives are fix options. |
| C3 | no | — | — | The card cites no control arm. E7 cites the D2real and D4 captures as observations (execution-locus.md:8). |
| C3b | no | — | — | The card names runs-in, matching execution-locus.md:8, so it is not unknown. |
| C4 | no | — | — | The card proposes no measurement row or enabling task. It has contract text and pin tests only. diagnosability-tasklist.md rows D1-D8 carry their own predictions. |
| C5 | no | — | — | The card's Timestamp 2026-11-30T20:01:14Z equals card_mtime and is not T00:00:00Z. |
| C6 | no | — | — | The card asserts no numeric threshold. diagnosability-tasklist.md:34 says "Not triggered". |
| C7 | no | — | — | The environment facts (Claude Code 2.1.332, Orca 1.4.245) cite capture IDs and behaviour-definition row 1. No 2x2 artifact was supplied, so I evaluated this against the card text. |
| C8 | no | — | — | Row 1 exists with Status "fetched:context7 ..." (behaviour-definitions.md:5). Row 2 exists with a non-empty Status (:6). |

## Notes

- All inputs were supplied (`assertions_path`, `card_mtime`, `behaviour_definitions_path`, `tasklist_path`, `locus_path`), so no `input_absent` entries and no skipped assertions. `bracket.md` was not read. C6 needed no bracket, since the card asserts no threshold.
- Citation spot-check: no mismatches. Two details are worth surfacing. :132 (S11) does not contain "empty prompt". It is a veto-type gate, and E1 hedges that correctly. The :241 pin is the phrase "an empty prompt" inside the S12 conjunction, as the card says.
- Not verified by me:
  - I did not read the capture files or tier1-observation.md, so the "7 reads, `draft` absent" fact rests on behaviour-definitions.md:18.
  - I did not read the Makefile, so "sync-dev does not cover core" is unchecked.
  - A single Read of `plugins/superclaude/core/WORKER-CONTRACT.md` failed, which is consistent with E2. I had no Glob, so I did not check other locations.
  - The card's "defined nowhere" is a negative claim. I read only :118-202 and :318-325 of the contract.
- Pathology to fix before implementing:
  - The card's placement rationale contradicts itself. The table contains :124 and :132, so a paragraph after the table follows its first use. The "definition before first use" argument needs rewording or a different anchor.
  - The proposed text makes the current hold-back permanent and does not address the reported defect. The card acknowledges this and justifies it by the issue's stated scope.
- The card contains a runtime sub-claim: the read cannot tell a suggestion from a draft. It is supported only by captures from a different session pair. If it were scored as `runtime_behavior` with `log_evidence`, Runtime check would still be 0.5. The calibration does not change, and the `static_defect` misdeclaration exception does not apply.
- The Domain coherence score departs from the literal rubric example "logic + tests = 0.5". The tests here only pin the contract text. If the orchestrator reads that anchor strictly, calibrated drops to 0.58 and the verdict stays ESCALATE (`low_confidence`).

<!-- persisted by the orchestrator on receipt, 2026-11-30T20:04Z; returned by confidence-calibrator -->
