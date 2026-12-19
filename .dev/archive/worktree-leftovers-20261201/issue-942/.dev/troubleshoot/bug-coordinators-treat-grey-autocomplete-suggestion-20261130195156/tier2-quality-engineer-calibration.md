# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/tier2-quality-engineer-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T20:02:27Z

## Per-dimension scores

Declared classes: `claim_class: mixed` (doc_contract plus environment_dependent), `evidence_class: runtime_trace`, `verdict_direction: AFFIRM`. All three are declared, so nothing is defaulted.

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | I re-read the contract. The gate wording matches the card at /home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/core/WORKER-CONTRACT.md lines 124, 132, 139, 141, 174, 200, 323 and 324. The captures in tier1-observation.md rows D1, D2, D2real-766, D2real-891, D4, D7 and D8 match E2: `draft` absent in all 7 reads, and the prompt-row and footer text agree. I verified every cited test line (241, 311, 345, 856-859, 1012, 1201, 1241, 3778, 3916 and 4001-4010). The card's note that tier1-observation.md has no D5 row is correct. One small overstatement: ":321 ... repeat it". Line 321 only says "the idle-prompt probe", while 323 and 324 carry the "idle, empty prompt" wording. The causal link to the incident is inferred. That drags other dimensions, not this one. |
| Runtime check | 1.0 | Cross-tab: `mixed` is the minimum of doc_contract x runtime_trace (1.0) and environment_dependent x runtime_trace (1.0), so 1.0. The runtime_trace class holds up because I confirmed the raw reads in tier1-observation.md lines 3-18. Caveat: the traces show what Orca returns, not coordinator behaviour. The card ran nothing itself and the proposed text has no executed test. See the sensitivity note below. |
| Symptom coverage | 0.5 | The cause explains why a suggestion, a placeholder and a draft all read as text after `❯` and so fail the gates. It does not say which gate fired in the incident (card Grounding Gaps). The fix also keeps the hold-back for the suggestion case (Wording risks, "Too strict"). |
| Reproducibility fit | 0.5 | The read shape is deterministic on the observed pair (7 of 7 reads, 2 of 3 post-turn reads showed a suggestion). The incident environment is unknown (execution-locus.md:5, SAME-ENV unknown) and the incident itself was never captured. A strict reading of "environment-dependent" would give 0.0. I scored 0.5 because the captures reproduce the cause mechanism, not the incident. |
| Fix directness | 0.5 | The fix is one inert bullet in WORKER-CONTRACT.md plus new test pins. The wording is concrete and the six gate lines stay unchanged. It still needs test additions and does not restore prompting. The card says so itself, and the launch-setting remedy is out of scope. Fired C4 also caps this at 0.5. |
| Domain coherence | 0.5 | The Files list spans the contract text and its test file. That is the rubric's own two-domain example (logic and tests). The proposal also depends on how Claude Code draws suggestions and how Orca reads them (the card's "Substituted-primitive element"). The card's 1.0 treats wording coherence as domain coherence, which is a different thing. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.67 | (1.0+1.0+0.5+0.5+0.5+0.5)/6 = 0.667. Uses the C-rule-adjusted dimensions; C4 left Fix directness at 0.5 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | non-binding |
| gate_M2: runtime_check + 0.30 | 1.30 | non-binding |
| gated_min | 0.67 | mean binds |
| verdict_cap | none | M3a needs `claim_class: runtime_behavior`. The card declares `mixed`, and runtime_check is 1.0 anyway |
| **calibrated** | 0.67 | no structural cap lower than 0.67 fired |
| spot_check_unverifiable | none | no remote URLs cited |
| structural_flags | no_prereg_falsifier | C4 only. C1, C2, C3, C3b, C5, C6, C7 and C8 did not fire |

## Confidence

- **Self-reported (in card)**: 0.55. I read it but did not use it as input.
- **Calibrated (this report)**: 0.67
- **Formula applied**: `min(mean, EG+0.30, RC+0.30)` = min(0.67, 1.30, 1.30) = 0.67. No verdict cap applies (not `runtime_behavior`). The structural caps are not lower (C6 0.3, C7 and C8 0.5 did not fire). The C4 consequence (Fix directness ≤ 0.5) did not change the 0.5 already assigned. Final: 0.67.
- **Delta**: +0.12 against the card. The card scored Evidence grounding and Runtime check at 0.5 where the anchors and cross-tab give 1.0. It scored Domain coherence at 1.0 where the anchor gives 0.5. The card also says "the 0.65 cap applies". The rubric has no such cap for `mixed` claims, so I did not apply one.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: § Escalation decision, rule 3: "`confidence < 0.85` → ESCALATE (`escalation_reason: low_confidence`)." Domain coherence at 0.5 also meets the `multi_domain` signal, but `low_confidence` is listed first. No `split_pending` context was passed, so none is recorded.
- **Execution restriction**: none (`no_escalate: false`, `depth: standard`). Because this is a Tier 2 card, "escalate" means the orchestrator's next step beyond Tier 2 (cluster or adversarial pass). This agent does not decide that.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | The headline names no enum token (tier2-quality-engineer-hypothesis.md:1). Calibrated 0.67 is also not below 0.50 |
| C2 | no | — | — | The card excludes no enum (tier2-quality-engineer-hypothesis.md:7, :127-129). Its rejected alternatives are remedies, not enum causes |
| C3 | no | — | — | The card cites no control arm. execution-locus.md:1-9 names none. D1 is labelled a control only in diagnosability-tasklist.md:21 |
| C3b | no | — | — | runs-in is stated at tier2-quality-engineer-hypothesis.md:11 and execution-locus.md:8 |
| C4 | yes | no_prereg_falsifier | Fix directness ≤ 0.5 (already 0.5, non-binding) | tier2-quality-engineer-hypothesis.md:113-123. Steps 1 and 4-8 record observations with no preregistered true/false prediction or outcome mapping. Steps 2 and 3 have expected values. Line 104 justifies the unknown for the incident mechanism, but not for those steps. The tasklist's enabling Task 1 has verification and rollback at diagnosability-tasklist.md:51-55 |
| C5 | no | — | — | Timestamp 2026-11-30T20:02:27Z equals card_mtime and is not T00:00:00Z |
| C6 | no | — | — | The headline has no numeric threshold or bracket. diagnosability-tasklist.md:34 says "Bracket: Not triggered" |
| C7 | no | — | — | The card ties the version-pair property to D rows and behaviour rows (tier2-quality-engineer-hypothesis.md:22, :24-25; tier1-observation.md:9-18). agent-assertions.md does not define a "2x2 row". I took the D-row IDs as the cited row form |
| C8 | no | — | — | behaviour-definitions.md rows 1 and 2 exist, with Status non-empty (lines 5-6) |

## Notes

- **Sensitivity (Runtime check)**: the 1.0 follows the cross-tab and the declared `runtime_trace` class. The card's headline phrase "makes the hold-back deterministic" is a claim about model conduct, which no trace or test exercises. If the orchestrator reads that as a runtime claim, Runtime check becomes 0.5 and calibrated drops to 0.58 (mean 3.5/6, gate 0.80). The verdict is ESCALATE either way.
- **Citation overstatement**: ":321 and :324 repeat it" is only true of :324. Line 321 says "the idle-prompt probe".
- **Card gloss**: the "Uncertain or stale evidence" row says S11 means "re-read once under L1". WORKER-CONTRACT.md:132 says only "L1, then as the resulting state; no typed input while S11".
- **Test-risk claims that held**:
  - Test line 241 pins the :174 phrase verbatim.
  - Test line 4007 pins the :323 phrase.
  - Test line 3916 requires `_WO_STEP2_NO_SEND` (line 3778) before the first "the idle-prompt probe" in the Wake order bullet.
  - `_check_rule` (lines 856-863) only routes `api-error-` rules into the API-error subsection.
  - Test line 1208 requires `body.count(phrase) == 1`, and only for `api-error-` rules.
  - Lines 1012 and 1241 are parametrized over `RULE_PHRASES`. This confirms the card's inference about line 1012, which it had not read.
- **Not spot-checked**: doc-context.md (the claim that no document defines "empty prompt"), the `:247` phrase, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842`, any size-cap tests, and the raw capture JSON files. I relied on the orchestrator's tier1-observation.md for those reads.
- **Defaults**: none. `now_iso`, `card_mtime`, `assertions_path`, `behaviour_definitions_path`, `tasklist_path` and `locus_path` were all supplied. No rule was skipped.
- **Declaration check**: `claim_class` is `mixed`, not `static_defect`, so the misdeclaration exception does not apply. The card says it ran nothing, yet declares `runtime_trace`. That is accepted because the parent's captures exist and match.

<!-- persisted by the orchestrator on receipt, 2026-11-30T20:06Z; returned by confidence-calibrator -->
