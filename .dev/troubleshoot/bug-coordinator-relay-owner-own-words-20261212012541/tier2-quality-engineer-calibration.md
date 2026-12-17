# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1078/.dev/troubleshoot/bug-coordinator-relay-owner-own-words-20261212012541/tier2-quality-engineer-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-12T01:36:31Z

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Every `file:line` read matched the card's quote: `WORKER-CONTRACT.md:12,59,60,62,64,66,67,79,387-396,467-468`, `ledger.md:68` and `:208`, `qa.md:254,256`, and every test line the card cites in `test_confirmation_channels.py` (constants at 22-62, tests at 95-259). Two small slips, neither material: "line 240" for the `_LEDGER` read is the function `def`, the loop is at 241; `:468` mentions a send but the literal `orca terminal send` is at `:467`. |
| Runtime check | 0.5 | Cross-tab cell `doc_contract` x `source_static` = 0.5. The card says nothing was run. The only executed output is the parent's `11 passed` (`tier1-observation.md` obs. 1), which does not exercise the date or owner claims. |
| Symptom coverage | 0.5 | Explains why the 2026-12-02 refusal cannot recur (option b); leaves rows 12 and 13 open. |
| Reproducibility fit | 0.5 | Deterministic rule text, but no reproducer was attempted; the original refusal is not reproducible (`tier1-observation.md` "Reproduction"). |
| Fix directness | 0.5 | Right place but six files plus pinned strings that must change (`CHANNELS[2]`, `CLAUSE_C_DEFINITION`); row 12 deferred to the owner. |
| Domain coherence | 0.5 | Rule text plus its pin test: two related domains. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.58 | (1.0+0.5+0.5+0.5+0.5+0.5)/6 = 0.5833 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | not binding |
| gated_min | 0.58 | the mean is the lowest of the three |
| verdict_cap | none | `claim_class` is `doc_contract`, not `runtime_behavior`, so M3a does not apply |
| **calibrated** | 0.58 | final, no structural cap fired |
| spot_check_unverifiable | none | no remote URLs cited |
| structural_flags | none | C1 to C8 and C3b evaluated; C6 and C8 skipped for missing inputs |

## Confidence

- **Self-reported (in card)**: 0.60 (read, not used)
- **Calibrated (this report)**: 0.58
- **Formula applied**: `min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30)` = min(0.58, 1.30, 0.80) = 0.58. No dimension was adjusted by a structural rule. The M3a cap does not apply. Final value: 0.58.
- **Delta**: -0.02 (rounding only).

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: Escalation decision, rule 3: `confidence < 0.85` -> ESCALATE. 0.58 < 0.85. Domain coherence 0.5 would also trigger `multi_domain`; the first matching rule wins.
- **Execution restriction**: none (`no_escalate: false`, `depth: standard`). This card is Tier 2; what escalation means beyond it is the orchestrator's call.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | Headline has no definite enum token. Calibrated 0.58 is not below 0.50. |
| C2 | no | — | — | The card excludes no enum; `producers.md` has 0 rows. |
| C3 | no | — | — | No control arm cited; `execution-locus.md:3-7` lists none. |
| C3b | no | — | — | The card declares `runs-in=worker Claude session`, matching `execution-locus.md:4`. Judgement call: if read as unknown, the cap (Runtime check <= 0.5) changes nothing, because Runtime check is already 0.5. |
| C4 | no | — | — | No measurement row and no enabling task. |
| C5 | no | — | — | Card timestamp 2026-12-12T01:34:00Z is before `card_mtime` 01:36:27Z and not T00:00:00Z. |
| C6 | skipped | — | — | input absent: tasklist_path. |
| C7 | no | — | — | No environment property named beyond the locus declaration. Judgement call: if `runs-in` is treated as an environment property needing a 2x2 row, a 0.5 cap would apply and calibrated would drop from 0.58 to 0.50. |
| C8 | skipped | — | — | input absent: behaviour_definitions_path. |

## Notes

- **Spot-check result.** The line-level citations all hold. WC-18 (`:387-396`) governs a coordinator asking another project's coordinator, which matches the card's correction of the Tier 1 note. Test-file line numbers all match (`CHANNELS[2]` 28-31, `CLAUSE_C_DEFINITION` 60-62, `NEGATORS` line 57, exact-list assert 162, `_ruling_paragraph` 196-203).
- **Not verified by the calibrator.** The grep claim that "unattended" appears in the Ruling context only at `SKILL.md:75` and `commit-step.md:89,98`; the `relay` counts in the plugin mirrors (3 in `ledger.md`, 4 in `qa.md`); the grep over `WORKER-CONTRACT.md` matching only lines 59, 64 and 469 (line 469 does say the coordinator "records the Ruling line").
- **Weakest link.** Row 3 ("quote and scope, no date: accepted today") rests on reading `ledger.md:68` and `qa.md:256` in isolation. `ledger.md:68` defers to WC-3 for the three channels; `WORKER-CONTRACT.md:60` already requires the relay record to carry "the time" and `:64` says "and the date". So option (a) is stronger than the card admits for the date half; the owner-limit half (row 6) is better supported (`doc-context.md:37`). The calibrator did not read the issue summary, whose "Decided for this work" block (decisions 2 and 3) does require quote, scope and date in `<what>`; the parent confirmed this in `/home/coder/workspaces/worktrees/IronClaude/issue-1078/.dev/issues/1078/issue-summary.md`.
- **Inputs.** `input_absent: tasklist_path`, `input_absent: behaviour_definitions_path`; `assertion_skipped: C6`, `assertion_skipped: C8`. No defaults used.
- **Not checked.** The SUPERVISED-ORCHESTRATION architecture reference and the 2026-12-02 issue-1009 transcript were not read; no tests were run.
