# Calibration Report
**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/Issuecleanup/.dev/issues/597/worker-debug-2/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-11-24T12:02:07Z
## Per-dimension scores
Independent calibrator returned adjusted dimensions below. Only C3b changed a cross-tab score.
| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | Cited ranges verified: core CLAUDE22-26, RULES192-195, deep-research5-19 and41-43, current observation. Whole-document absence only partly independently checked; retained limitation below. |
| Runtime check | 0.5 | doc_contract/doc_static starts1.0; C3b locus_unknown caps0.5. Not proof of runtime repair. |
| Symptom coverage | 0.5 | Candidate text gap does not explain historical mechanism. |
| Reproducibility fit | 0.5 | Deterministic text claim inspectable; no text assertion or delegated reproducer executed. |
| Fix directness | 0.5 | One localized conditional rule; effective-exposure interpretation and efficacy unmeasured. |
| Domain coherence | 1.0 | One core-instruction domain; loading/exposure only unresolved alternatives. |
## Stage-2 trace (REQUIRED)
| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.6666666667 | (1+0.5+0.5+0.5+0.5+1)/6=4/6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | unconditional |
| gate_M2: runtime_check + 0.30 | 0.80 | after C3b |
| gated_min | 0.6666666667 | min(mean,1.30,0.80) |
| verdict_cap | none | doc_contract, not runtime_behavior |
| calibrated | 0.67 | rounded to2 decimals, no other numeric structural caps fired |
| spot_check_unverifiable | none | no remote-URL evidence |
| structural_flags | locus_unknown | C3b only |
| retained_score_bound | 0.67 | first independent score, no retry/fallback has raised it |
## Confidence
- **Self-reported (in card)**: 0.50, not used as scoring input.
- **Calibrated (this report)**: 0.67
- **Formula applied**: min(4/6,1+0.30,0.5+0.30)=0.6666666667, rounded0.67; C3b already applied before recomputation, no verdict cap.
- **Delta**: +0.17. Card's self-scored Runtime0 differs from doc_contract cross-tab; its own headline0.50 does not follow its listed dimensions. Independent score remains below0.85.
## Escalation recommendation
- **Verdict**: STOP
- **Reason**: none
- **Rubric rule fired**: first matching hard stop: `--depth quick set -> STOP at Tier1`.
- **Execution restriction**: quick depth forbids actual Tier2 fan-out regardless of confidence.
- **Provenance normalization**: raw calibrator described ESCALATE/low_confidence "on the merits" but explicitly said actual outcome STOP by quick depth. Parent applied the rubric's first-match order to the effective recommendation without changing any dimension, score or C-rule. Raw advisory0.67<0.85 does not authorize escalation. C1 did not fire.
## Structural assertions
| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | final0.67 >=0.50; textual headline not a definite enum |
| C2 | no | none | none | no producer/enum excluded; menu empty |
| C3 | no | none | none | card explicitly calls samples not delegated controls; CONTROL-PROOF unknown |
| C3b | yes | locus_unknown | Runtime check capped0.5 | tier1-hypothesis.md runs-in=unknown; execution-locus.md RUN-SITE unknown |
| C4 | no | none | none | M1 justified unknown predictions and consistent/refuted/inconclusive mapping; no enabling task |
| C5 | no | none | none | timestamp11:49:47Z before supplied mtime12:01:52Z+5min, not midnight |
| C6 | no | none | none | no threshold/bracket claimed; bracket not read |
| C7 | no | none | none | loading/tool exposure mentioned as UNVERIFIED alternatives, not asserted environment properties |
| C8 | skipped | none | none | input absent: behaviour_definitions_path=null, no primitive behavior assertion |
## Notes
Independent agent verified cited snippets but only a bounded slice of core CLAUDE, not the full-document omission; formation analyst had read complete document. Keep absence claim scoped or independently check remaining document before publication.
C7 sensitivity noted by calibrator: asserting actual environment properties would cap0.50. Current card makes no such assertion, so no such cap fired; do not promote alternatives to facts.
C8 skipped, no defaulted required inputs. No commands, experiments, file writes or additional model sessions performed by calibrator.
No independent runtime repair evidence exists. This score rates a textual hypothesis, not probability the issue is fixed.
