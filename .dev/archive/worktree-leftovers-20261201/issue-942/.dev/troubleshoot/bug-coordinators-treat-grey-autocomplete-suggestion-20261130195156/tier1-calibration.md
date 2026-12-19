# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-11-30T19:56:58Z

Declared in the card frontmatter: `claim_class: mixed`, `evidence_class: runtime_trace`, `verdict_direction: AFFIRM`. The card has no static-defect misdeclaration. Its claim is explicitly dynamic, and the card already admits it.

## Per-dimension scores

These are the six adjusted dimensions. No C-rule changed any dimension (see Structural assertions).

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 0.5 | Every citation I re-read matches. The contract lines (:124, :132, :139, :141, :173, :174, :200, :321-324) say what the card says. Capture D2real-891 line 82 reads `❯ Close issue 891` and D4 line 19 reads `❯ MARKER-942-DRAFT`. Neither has a `draft` key and `tailRows` holds only `wrapped` and `trailingSpaces`. D7 lines 17, 21 and 23 show the spinner, an empty `❯` and `esc to interrupt`. The test assert at `test_worker_contract.py:4007` matches. The link from these artifacts to the incident is inferred (card :15, :99), so the 1.0 anchor ("exhibits the symptom") is not met. |
| Runtime check | 0.5 | The cross-tab for (mixed, runtime_trace) gives 1.0. The 1.0 anchor needs a captured reproducer "that reproduces the symptom", and these captures don't. They show the read shape from other sessions, not a coordinator holding back. The card says it ran nothing (:89) and D6 is untested (:52). I scored the anchor, not the cross-tab: runtime captures exist, but they are a proxy for the incident. |
| Symptom coverage | 0.5 | It explains why a coordinator holds back when text follows `❯`. It doesn't show which gate fired in the incident (card :53), and the original screen text is absent (:99). |
| Reproducibility fit | 0.5 | The read shape is deterministic in the captured pair, but the incident was not reproduced. D6 and a true permission dialog are untested (tasklist :26, observation "Not observed"). |
| Fix directness | 0.5 | The fix targets the exact file and lines, and the change is small. It only makes the hold-back deterministic and reported, and the card says so (:46). Restoring prompting is outside it. The better root remedy, disabling suggestions at launch, sits outside the scoped file (:94). |
| Domain coherence | 1.0 | One mechanism: how a coordinator judges "empty prompt" from a read. The fix is one contract file plus its pin test. A strict reader could call "doc_contract plus read shape" two related domains (0.5). That would not change the verdict. |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.58 | (0.5+0.5+0.5+0.5+0.5+1.0)/6 = 0.5833 |
| gate_M1: evidence_grounding + 0.30 | 0.80 | |
| gate_M2: runtime_check + 0.30 | 0.80 | |
| gated_min | 0.58 | |
| verdict_cap | none | M3a is bound to `claim_class: runtime_behavior`; the card is `mixed`. An AFFIRM cap of 0.84 would not bind anyway. |
| **calibrated** | 0.58 | |
| spot_check_unverifiable | none | No remote URLs cited |
| structural_flags | none | No C-rule fired; no structural cap applied |

## Confidence

- **Self-reported (in card)**: 0.60. I read it but did not use it as input.
- **Calibrated (this report)**: 0.58
- **Formula applied**: `min(mean=0.58, EG+0.30=0.80, RC+0.30=0.80)` = 0.58. The verdict cap does not apply. No structural cap fired, so the final value stays at 0.58.
- **Delta**: -0.02. The card's self-grade of 0.5 on five dimensions matches mine. The card's own 0.65 voluntary cap is not used.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: § Escalation decision, rule 3, "`confidence < 0.85` → ESCALATE (`escalation_reason: low_confidence`)". Rule 1 does not suppress it (see the restriction line below). Rule 2 does not apply. No other signal fired: reproducibility is 0.5 (not 0.0), domain coherence is 1.0, runtime check is 0.5 (not below 0.5), and there is no intermittency or security flag.
- **Execution restriction**: none. `no_escalate` is false and depth is standard. `split_pending` does not apply, because a single Tier 1 card cannot establish a competing cluster.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | Calibrated 0.58, not below 0.50. The headline is a specification-gap statement (tier1-hypothesis.md:1). |
| C2 | no | — | — | The card excludes no enum. Its alternatives (tier1-hypothesis.md:94-95) are remedies, not enum exclusions. |
| C3 | no | — | — | The card disclaims any control: "not a same-session control" (tier1-hypothesis.md:76). It cites no control arm, so CONTROL-PROOF is not required. The outcome would not change anyway, because Symptom coverage is already 0.5. |
| C3b | no | — | — | `runs-in=coordinator-claude-session reading orca terminal output` is named (tier1-hypothesis.md:11; execution-locus.md:8). |
| C4 | no | — | — | The falsification table maps true and false to outcomes for both hypotheses (tier1-hypothesis.md:78-83). The card adds no instrumentation or enabling task. The tasklist's Task 1 has operational verification and rollback (diagnosability-tasklist.md:55-63). |
| C5 | no | — | — | Timestamp 2026-11-30T19:56:58Z equals card_mtime and is not T00:00:00Z (tier1-hypothesis.md:5). |
| C6 | no | — | — | The headline asserts no numeric threshold or bracket (tier1-hypothesis.md:1). The tasklist says "Bracket: Not triggered" (diagnosability-tasklist.md:32-34). I did not need to read bracket.md. |
| C7 | no | — | — | Judgement call. The card's environment claim ("Claude Code 2.1.332 and Orca 1.4.245 only", tier1-hypothesis.md:7) is tied to named capture rows (E2 to E4, observation D1 to D8). The assertions file does not define "2x2 row", so I found no provable violation. If a stricter reading fires C7, the cap would be 0.50, which is not below 0.50, so C1 would still not fire. The verdict stays ESCALATE either way. |
| C8 | no | — | — | behaviour-definitions.md:5 (row 1, Status `fetched:context7 ...`) and :6 (row 2, Status `recalled, not load-bearing: ...`) both exist with non-empty Status. The card's quote of row 1 matches the row text. |

## Notes

- **Verified citations**
  - All the contract lines I read match. The card says it did not re-Read :132, :173, :200 and :321. I did, and the claims hold.
  - :321 names "the idle-prompt probe" but does not itself say "empty prompt". The card's statement that :321 "repeats" the empty-prompt gate is a slight overstatement. :323 and :324 do say it.
  - The card's "six gates" count includes the vetoes :132 and :141. They forbid typing and do not themselves say "empty prompt". This is minor.
- **Partial verification**
  - I read D2real-891 only to line 100 of about 399. I read D4 and D7 in full. I did not open the D1, D2real-766 and D8 captures. I relied on tier1-observation.md rows for those, which the orchestrator derived from the raw files.
- **Structural pathology**
  - The card's P1 to P6 labels differ from the contract's own labels (S3, A3, S12 and the continuation bullets). This does not affect scoring.
  - The card's falsifier says reference-context value `false` comes from D5, a cross-session comparison. It is explicitly not a control.
- **Inputs**
  - `now_iso`, `card_mtime`, `assertions_path`, `behaviour_definitions_path`, `tasklist_path` and `locus_path` were all supplied.
  - `assertion_skipped` entries: none. I evaluated all nine rules.
  - Defaults: none needed.
- **What would raise the score**
  - D6 and a true permission dialog.
  - The incident's own screen text and versions.
  - A coordinator-level run showing which gate fires. Those would lift Runtime check, Evidence grounding and Reproducibility toward 1.0.

<!-- persisted by the orchestrator on receipt, 2026-11-30T19:58Z; returned by confidence-calibrator -->
