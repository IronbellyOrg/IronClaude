# Calibration Report

Worker: confidence-calibrator. Persisted by the parent on receipt, 2026-12-18T08:03:40Z. Justifications are shortened from the returned report; every score, the trace, the recommendation and the nine-row table are as returned.

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/tier2-quality-engineer-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-18T08:00:57Z

Frontmatter as declared: `claim_class: mixed`, `evidence_class: source_static` plus `log_evidence` via the parent's observation card, `verdict_direction: AFFIRM`. The `mixed` declaration was kept; no misdeclaration.

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Cited repo lines match: `SKILL.md:66`, `:75`, `:80`, `:118`; `release-prep.md:40`, `:66`; `scripts/release_prep.py:434-444`; `merge-guard.md:121`, `:139`, `:293-299`, `:308-311`; `pr-submit.md:94`, `:98`; pr-submit `SKILL.md:269`, `:276`, `:283-284`; `set-draft-state.sh:165`, `:167`. One neighbouring test cite is wrong (see Notes); it does not touch the core path. |
| Runtime check | 0.5 | `mixed`: static half inherits Evidence grounding (1.0); runtime half is `runtime_behavior` with `log_evidence` (0.5); minimum 0.5. No reproducer or test run; the log shows only the original symptom, not that the wording stops it. |
| Symptom coverage | 0.5 | Explains the observed relay (`stage6-record.md:26`); why the unqualified ban at `SKILL.md:75` and `:118` failed is inferred ("Nothing records why the model copied the command"). |
| Reproducibility fit | 0.5 | One captured run, no matrix, no reproducer; the trigger (a held draft) is deterministic but the outcome is a model choice. |
| Fix directness | 0.5 | Edits are in the right places (Return contract, Will Not Do, the command's Outputs and Will Not block, plus tests) but span two source files and one test file; effect on model behaviour unverified; the script's `PREP_PR_OPEN` line, which ignores a draft, is left alone. |
| Domain coherence | 1.0 | All prep instruction text and its text tests; scored on the cause and symptom domain (skill prose), as the card did. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.67 | (1.0 + 0.5 + 0.5 + 0.5 + 0.5 + 1.0) / 6 = 4.0 / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 0.80 | does not bind |
| gated_min | 0.67 | the mean is the lowest of the three |
| verdict_cap | 0.84 (AFFIRM) | applies (runtime half, runtime_check < 1.0); not binding because 0.67 < 0.84 |
| **calibrated** | 0.67 | final |
| spot_check_unverifiable | none | no remote URLs cited |
| structural_flags | none | C1 to C8 evaluated, none fired |

## Confidence

- **Self-reported (in card)**: 0.58 (read, not used as input).
- **Calibrated (this report)**: 0.67
- **Formula applied**: `min(mean 0.67, EG+0.30 = 1.30, RC+0.30 = 0.80)` = 0.67. The AFFIRM cap of 0.84 is not binding. No structural cap fired.
- **Delta**: +0.09. The card's own six self-scores average 0.67, so its 0.58 headline is lower than its own dimensions; the 0.65 cap it stated is not required by the rubric for a `mixed` claim.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: Rubric, Escalation decision, rule 3: "`confidence < 0.85` -> ESCALATE (`escalation_reason: low_confidence`)" (0.67 < 0.85). Rules 1 and 2 do not apply. `source_only_dynamic_claim`, `multi_domain` and `not_reproducible` do not fire.
- **Execution restriction**: none. This is a Tier 2 card, so the orchestrator decides what ESCALATE means at the top tier; the practical action is the pending live re-run.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | none | none | Headline is not a definite enum token; calibrated 0.67 is not below 0.50. |
| C2 | no | none | none | The card excludes no enum; its edge-case table only maps cases to wording. |
| C3 | no | none | none | No control arm cited; `execution-locus.md:12`: one failing arm only. |
| C3b | no | none | none | Runs-in label known: card line 11 and `execution-locus.md:10`. |
| C4 | no | none | none | Falsification standard gives a prediction and an outcome mapping; tasklist Task 1 has operational verification and rollback; no measurement IDs to link (tasklist records zero rows). Borderline: if read strictly Fix directness stays 0.5, so the value would not change. |
| C5 | no | none | none | Card timestamp 08:01:00Z, card_mtime 08:00:55Z, within 5 minutes; not T00:00:00Z. |
| C6 | no | none | none | No numeric threshold or bracket in the headline. |
| C7 | no | none | none | The card names no environment property as a cause. |
| C8 | no | none | none | The card cites "behaviour-definition: row 1"; row 1 exists with Status `fetched:local-source` (`behaviour-definitions.md:5`). |

## Notes (from the report)

- **Falsifier claim is wrong for one test.** The card says all three new test cases "fail on today's text". The third ("nothing copyable": skill and command lack `pr ready`, `--merge-guard`, `--resume`) already passes: the calibrator read `SKILL.md` 1-124 and `release-prep.md` 1-87 and found none of the three strings, and `test_release_prep_protocol.py:166` already bans `gh pr` and `gh api`. That case is a regression pin, not a failing-first test.
- **Wrong test cite.** The card cites `test_release_prep_recovery.py:78-81` for the pinned first `git add` and `git commit`; the pin is at `tests/docs/test_release_procedure.py:280-281` (which the card also cites). `test_release_prep_recovery.py:127-129` matches; `:112-113` is off by one (the template regex is at 112-114). The pinned constraint itself is real.
- **Paths.** `release_prep.py` is at `scripts/release_prep.py`; `test_release_prep_command.py` is under `tests/commands/`.
- **Blanket-ban risk.** The paragraph says "write no command, flag or code snippet for a person"; prep's own stop sentences, pinned verbatim at `test_release_prep_runs_post_release.py:107-120`, contain `/sc:release-prep X.Y.Z` rerun commands. The card's test discussion scopes the rule to text taken from other skills' output, but the paragraph wording alone is ambiguous (`SKILL.md:118` has the same ambiguity).
- **Read-back limit** limits what the model writes, not what is in its context (pr-submit's report still holds the command); untested bet, as the card admits.
- **Tension with `SKILL.md:75`:** a held draft is "open, green and clean" only loosely.
- **Unverified field names:** `status`, `merge_guard`, `merge_guard_live` come from pr-submit's output contract; not checked that a Skill-tool result block carries them under those names.
- **Observation corroborated** from `stage6-record.md:22` and `:26`; `run.jsonl` not read by this calibrator.
- `input_absent`: none. `assertion_skipped`: none.

## Parent receipt check (2026-12-18T08:03:40Z)

Markers present, six dimensions justified, trace recomputes (mean 0.667), final confidence 0.67 finite, recommendation and nine-row table present. Valid; no retry needed.
