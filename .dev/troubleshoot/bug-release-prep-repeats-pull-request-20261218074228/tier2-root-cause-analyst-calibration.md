# Calibration Report

Worker: confidence-calibrator. Persisted by the parent on receipt, 2026-12-18T08:03:10Z. Justifications are shortened from the returned report; every score, the trace, the recommendation and the nine-row table are as returned.

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/tier2-root-cause-analyst-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-18T08:00:57Z

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Every repo citation matched: `SKILL.md:75` (trailing ban), `:66` ("Read back only `status` and `report_path`"), `:80` ("what the owner does next"); `merge-guard.md:135-140` and `:297-309`; `pr-submit.md:91-95`; pr-submit `SKILL.md:283`; `run.jsonl:726` matches E1's quote. Only E2 (the 8-line grep count) could not be re-checked. |
| Runtime check | 0.5 | `mixed` with `log_evidence` backed by `source_static`: the static half inherits Evidence grounding (1.0), the runtime half has only an outcome log (0.5); the card states "Runtime check performed?: no". |
| Symptom coverage | 0.5 | Explains why the command was relayed and where its text came from; does not explain the four-sentence final message against the three-sentence limit (counted at `run.jsonl:726`); the model's motive is inferred. |
| Reproducibility fit | 0.5 | One captured run, no matrix or reproducer; the trigger is clear (pr-submit ends held) but whether a model run repeats the copy is unknown. |
| Fix directness | 0.5 | One small insertion next to `SKILL.md:75`, right file, pinned tests accounted for; it leaves the overrun alone, adds a rule where earlier bans failed, and the card's own "If I'm wrong" says a script change may be the real fix. |
| Domain coherence | 1.0 | Instruction text in one skill plus its pinned test. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.67 | (1.0 + 0.5 + 0.5 + 0.5 + 0.5 + 1.0) / 6 = 0.6667 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 0.80 | does not bind |
| gated_min | 0.67 | the mean is the lowest |
| verdict_cap | none binding | the 0.84 AFFIRM cap would apply to a mixed card with a runtime half; 0.67 is below it |
| **calibrated** | 0.67 | final; no structural cap fired |
| spot_check_unverifiable | none | no remote URLs; E2 not re-countable (no grep tool) |
| structural_flags | none | C1-C8 evaluated; none fired |

## Confidence

- **Self-reported (in card)**: 0.58 (self-capped at 0.65); read, not used as input.
- **Calibrated (this report)**: 0.67
- **Formula applied**: `min(0.67, 1.30, 0.80)` = 0.67. No structural cap fired.
- **Delta**: +0.09. The dimension scores match the card's own self-assessment (mean 0.67); the card then discounted itself further with a 0.65 self-cap, a judgement the rubric does not make.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: "`confidence < 0.85` -> ESCALATE (`escalation_reason: low_confidence`)." Rules 1 and 2 did not apply (no `--no-escalate`; depth standard). No other signal fired: `runtime_check` is 0.5 (not below), Domain coherence 1.0, Reproducibility 0.5, symptom not intermittent, type `bug`, no competing cluster.
- **Execution restriction**: none. This is a Tier 2 card, so whether a further tier exists is the orchestrator's call.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | none | none | Headline has no enum token; calibrated 0.67 is not below 0.50. |
| C2 | no | none | none | The card excludes no enum. |
| C3 | no | none | none | No control arm cited; `execution-locus.md:12`: one failing arm only. |
| C3b | no | none | none | Card has `runs-in=nested-model-session:isolated-HOME:scratch-repo`, matching `execution-locus.md:10`. |
| C4 | no | none | none | Falsification standard maps both outcomes (command still present means wrong; no command but no draft mention means incomplete); tasklist Task 1 has a stated prediction, operational verification and rollback. Borderline: zero measurement rows, so no row IDs to link; Task 1 treated as the measurement itself. |
| C5 | no | none | none | Card timestamp 07:59:30Z is before card_mtime 07:59:38Z, not T00:00:00Z. |
| C6 | no | none | none | No numeric threshold or bracket in the headline. |
| C7 | no | none | none | The card asserts an instruction-text gap, not an environment property; tasklist has zero discriminator rows. |
| C8 | no | none | none | Row 1 exists with Status `fetched:local-source`; its cited text verified at `merge-guard.md:135-140`, `:297` and `pr-submit.md:91-95`. |

## Notes (from the report)

- All repo citations verified. E1 also verified: `run.jsonl:726` was readable with a narrow Read; the quote matches and the script line reads `next: merge PR 1 in GitHub (the Merge commit button)`, which the card calls false for a draft.
- E2 (the filled command appears only at lines 726 and 727) not independently checked.
- The card's contrast (`SKILL.md:66` limits the read-back, `:75` does not) is real in the text, but nothing shows the `:66`-style read-back worked in a held-draft run: the claim that a read-back whitelist stops the copy is untested (the card's risks section says so).
- The card calls the Tier 1 added Will Not bullet a "third prohibition", but the Will Not Do section already has the pinned bullet (`test_release_prep_runs_post_release.py:128-131`) whose scope may not cover a held draft; the card does not discuss it.
- No claim_class misdeclaration. All inputs supplied.

## Parent receipt check (2026-12-18T08:03:10Z)

Markers present, six dimensions justified, trace recomputes (mean 0.667), final confidence 0.67 finite, recommendation and nine-row table present. Valid; no retry needed.
