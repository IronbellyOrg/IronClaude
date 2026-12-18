# Calibration Report

Worker: confidence-calibrator. Persisted by the parent on receipt, 2026-12-18T07:56:40Z.

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-18T07:54:48Z

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | The key citations match on spot-check. `run.jsonl:726` is the final assistant message containing "mark it ready with `gh pr ready 1 --repo clayphi/ic-scratch-1374-prep-test`". Line 727 is the result record with the identical text, so one emission seen twice, as E1 says. `SKILL.md:75`, `:80` and `:118`, `release-prep.md:66`, `stage6-record.md:22`, the three test line ranges, and `run.jsonl:514` and `:533` (template `gh pr ready <N> --repo "$REPO"`, merge-guard.md lines 135-140) all match. Two things are not verified (see Notes): E2's lines 304/306/308, and the card's description of `SKILL.md:75`. |
| Runtime check | 0.5 | The card declares `mixed`, which takes the lower of two cross-tab cells. The `runtime_behavior` part with `log_evidence` scores 0.5. The `static_defect` part with `source_static` inherits Evidence grounding (1.0). The minimum is 0.5. The captured run shows the symptom, but there is no executed reproducer of the fix. A runnable falsification command is named in "Falsification standard", with no output ("Pending, not performed"). |
| Symptom coverage | 0.5 | The card explains why the owner got a command at all (Return contract invites "what the owner does next"; the stream ends held). It does not reconcile `SKILL.md:75`, which already says "it prints no command for a person to run" with no qualifier. It also does not explain why that ban failed. Why the model relayed the command is inferred (card "Grounding Gaps"). |
| Reproducibility fit | 0.5 | There is one captured run and no matrix or reproducer. The behaviour is model-driven and the draft hold depended on the scratch repo having no reviewers and no CI. It is not described as intermittent, so 0.5 rather than 0.0. |
| Fix directness | 0.5 | The fix touches the exact lines named (`SKILL.md` Return contract and Will Not Do, plus the mirrored command bullet). It is small and the test constraints are mapped. But it adds a third prohibition when two general or near-general bans were already ignored in the captured run. The card itself says a script change may be needed instead. The effect on model behaviour is unverified. |
| Domain coherence | 1.0 | One domain: instruction text, its mirror and its pinned tests. The script gap (E5) is named as an out-of-scope follow-up, not part of the cause. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.67 | (1.0 + 0.5 + 0.5 + 0.5 + 0.5 + 1.0) / 6 = 0.6667 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | not binding (mean is lower) |
| gated_min | 0.67 | min(0.67, 1.30, 0.80) |
| verdict_cap | none binding | Card is `mixed` with a `runtime_behavior` part and `runtime_check` < 1.0, so the AFFIRM cap of 0.84 would apply. It is above 0.67, so it does not bind. |
| **calibrated** | 0.67 | final |
| spot_check_unverifiable | none (no remote URLs cited) | |
| structural_flags | none | C1 to C8 evaluated, none fired (see table) |

## Confidence

- **Self-reported (in card)**: 0.60. Read, but not used as input to my score.
- **Calibrated (this report)**: 0.67
- **Formula applied**: `min(0.67, 1.00 + 0.30, 0.50 + 0.30)` = `min(0.67, 1.30, 0.80)` = 0.67. The AFFIRM cap of 0.84 does not bind. No structural cap fired, so the final value is 0.67.
- **Delta**: +0.07. The card self-capped at 0.60 by hand. The mechanical formula gives 0.67 because the card's own per-dimension average is 0.75 and I scored Symptom coverage lower than the card did (0.5 vs 1.0). Both numbers sit well below the 0.85 STOP gate.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: Rule 3, signal-driven escalation: "`confidence < 0.85` → ESCALATE (`escalation_reason: low_confidence`)." No earlier rule matched: no `--no-escalate`, depth is standard, not `deep`. The other signals do not fire: Domain coherence is 1.0, Reproducibility is 0.5 (not 0.0), and `source_only_dynamic_claim` needs `runtime_check` < 0.5 (it is 0.5).
- **Execution restriction**: none (`no_escalate: false`, depth standard).

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | none | none | Headline (card line 1) is not an enum token, and calibrated is 0.67 (not below 0.50). |
| C2 | no | none | none | Card rejects alternatives (reading 2, script at fault) but excludes no enum token (card lines 77-81). |
| C3 | no | none | none | execution-locus.md:12 says one failing arm only, no control arm. The card cites none. |
| C3b | no | none | none | Card line 11 carries `runs-in=nested-model-session:isolated-HOME:scratch-repo`; execution-locus.md:10 agrees. |
| C4 | no | none | none | The card's "Falsification standard" (lines 64-68) states the prediction and outcome mapping. diagnosability-tasklist.md:25-26 has operational verification and rollback. The tasklist has zero measurement rows (line 14), so there are no IDs to link. See Notes. |
| C5 | no | none | none | Timestamp 07:54:27Z against card_mtime 07:54:45Z: earlier, and not `T00:00:00Z`. |
| C6 | no | none | none | No numeric threshold or bracket in the headline. |
| C7 | no | none | none | The headline names no environment property as the cause. The scratch-repo conditions appear only as test set-up in the falsification text. |
| C8 | no | none | none | Card E7 cites row 1. behaviour-definitions.md:5 has row 1 with Status `fetched:local-source`. Its defining text (merge-guard.md:135-140, "again in every held report") matches `run.jsonl:533`. |

## Notes

- **Card's description of `SKILL.md:75` is inaccurate (affects mechanism, scored under Symptom coverage and Fix directness).** The card says both bans "name other cases ('for the docs or for anything after the merge')". That parenthetical is only on line 118 (and `release-prep.md:66`). Line 75 says, without qualifier: "Prep ends when its one pull request is open, green and clean; it is never run again after the merge, and it prints no command for a person to run." The captured run broke a general ban. The "ban scope too narrow" story holds at most for a held draft, which is arguably not "open, green and clean". The card does not argue that.
- **E2 lines 304/306/308 are unverified.** Each line is over the read cap (about 54k tokens). Lines 305 and 307 are Edit calls on `docs/user-guide/commands.md`. So 304/306/308 look like tool results around that file, not "pr-submit command text and merge-guard.md" as the card describes. The pr-submit command text is at 514 and merge-guard.md at 533, both of which verify. Whether a filled-in `gh pr ready <N>` literal appears before line 726 could not be checked here, because the calibrator has no grep tool.
- **E5 not independently verified.** The "no `draft`/`isDraft`/`merge_guard` match in `scripts/release_prep.py`" claim is grep-based. The calibrator did not read the script. `stage6-record.md:22` does confirm the script's last line says only "merge PR 1 in GitHub".
- **The final message in `run.jsonl:726` breaks the Return contract in other ways.** It has about four sentences against the "at most three plain sentences" limit, and it adds a changelog-gap aside. The model is not following the Return contract's limits in general. This supports the card's own "If I'm wrong" branch: another written ban may be ignored too. It is a reason for Fix directness at 0.5 and for the pending live re-run to be decisive.
- **No dimension was zeroed for a missing section.** The card has all expected sections: claim, evidence, fix, falsification standard, alternatives, grounding gaps.
- **C4 judgement call.** A strict reading could say the enabling task in the tasklist names its measurement in prose, not by row ID. The calibrator treated C4 as not fired because the tasklist records zero rows (nothing to link), the task adds no instrumentation edit, and the card has a stated prediction with outcome mapping. If read strictly, Fix directness is already 0.5, so the score would not change.
- **Claim class check.** The card declares `mixed`, not `static_defect`, so the misdeclaration rule does not apply. The `runtime_behavior` part was scored by the cross-tab.
- **Inputs.** All optional inputs were supplied and read (`card_mtime`, `behaviour_definitions_path`, `tasklist_path`, `locus_path`, `assertions_path`). Nothing was skipped or defaulted. No assertion fired, so there are no `assertion_skipped` or `input_absent` entries.

## Parent receipt check (2026-12-18T07:56:40Z)

Markers present: `# Calibration Report`, `## Per-dimension scores`, `## Confidence`, `## Escalation recommendation`, `**Verdict**` ESCALATE, `**Calibrated (this report)**` 0.67; six justified dimensions, a Stage-2 trace with recomputation (mean 0.6667 matches the six scores), finite final confidence in [0,1], and the nine-row C-rule table (C1 to C8 plus C3b). Valid; no retry needed.

## Parent audit entries

- Wave 2 decision: ESCALATE, `escalation_reason: low_confidence` (rubric rule 3; `--no-escalate` not set; depth standard).
- Parent correction to the Tier 1 card from this report: the Tier 1 card's description of `SKILL.md:75` as narrow is wrong; line 75 is unqualified. Tier 2 briefs carry this correction.
