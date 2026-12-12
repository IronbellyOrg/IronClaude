# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1078/.dev/troubleshoot/bug-coordinator-relay-owner-own-words-20261212012541/tier2-system-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-12T01:36:31Z

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Every `file:line` in the Evidence section was read and matches: the guard (`launch-level-guard.sh:639-679`) denies `--to`, `--run`, `--environment` and `--pairing-code`; `approval_record.py:43` holds `CHANNELS = ("label", "comment", "reply")`; WC-3 lines 59-64, WC-17 at 67, WC-18 at 393 and 410, WC:135, 453 and 471, `ledger.md:68` and 208, `qa.md:217`, 248, 254 and 256, `SKILL.md:42`, `archive_workspace.py:54`, `retry.md:504`, `commit-step.md:122`, `HOW-WE-WORK.md:114` and technical reference lines 719, 720, 725 and 888; the pin test at `test_confirmation_channels.py:22-32` and 240-248. Two interpretive mis-attributions appear in the Claim and the Proposed Fix, not in the Evidence section (see Notes), and are priced into Fix directness. |
| Runtime check | 0.5 | `doc_contract` x `source_static` = 0.5. The Test section names runnable commands with no captured output, and the card says "nothing was run". |
| Symptom coverage | 0.5 | The original refusal is already fixed (clause (c) exists), so the card covers only the undecided residue. Claim (1), "Nothing limits the relay to the owning coordinator", is overstated: the card's own evidence shows WC-17 binds plan-approval relays to the worker's own coordinator, and WC-18 at 393 and 410 says a peer message never counts as approval. |
| Reproducibility fit | 0.5 | Deterministic static text, no reproducer attempted; the original refusal cannot be reproduced at HEAD. |
| Fix directness | 0.5 | Localised to rule text but reaches about 8 files. The proposed bullet cross-references "the route of WC-17 (the brief…, the reply…, or its own `check` batch)", but WC-17 at line 67 defines only the reply to its own `ask`; the cross-reference does not match its target. The bullet also rests on unobserved Orca inbound-delivery behaviour (Risks 1 and 2). |
| Domain coherence | 0.5 | The card scores itself 1.0. The fix spans rule text across contract, skill refs and architecture docs, plus pin-test changes, plus a claim about Orca inbound-message routing that the card says is unobserved: two related domains = 0.5. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.58 | (1.0+0.5+0.5+0.5+0.5+0.5)/6 = 0.583 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 0.80 | does not bind |
| gated_min | 0.58 | mean is the lowest of the three |
| verdict_cap | none | M3a applies only to `claim_class: runtime_behavior`; this card is `doc_contract` |
| **calibrated** | 0.50 | 0.58 from the formula, then C7 cap <= 0.5 |
| spot_check_unverifiable | none | no remote URLs cited |
| structural_flags | `uncited` (C7) | cap 0.5 applied after the formula. C1, C2, C3, C3b, C4, C5 did not fire. C6 and C8 skipped for absent inputs. |

## Confidence

- **Self-reported (in card)**: 0.62 (read, not used)
- **Calibrated (this report)**: 0.50
- **Formula applied**: `min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30)` = min(0.58, 1.30, 0.80) = 0.58. No verdict-direction cap applies. The C7 cap (<= 0.5) then gives min(0.58, 0.50) = **0.50**. If C7 were judged not to fire, the final would be 0.58.
- **Delta**: -0.12.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: Escalation decision rule 3, `confidence < 0.85` -> ESCALATE. Calibrated is 0.50. Rule 3 also matches multi-domain, but the confidence rule comes first. C1 did not force this verdict: it needs a definite enum token in the headline and calibrated < 0.50, and calibrated is exactly 0.50. No `split_pending` context was passed.
- **Execution restriction**: none (`no_escalate` false, `depth` standard).

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | The headline names no enum token; calibrated 0.50 is not below 0.50. |
| C2 | no | — | — | The card excludes no enum token; the rejected alternatives are design options. |
| C3 | no | — | — | `execution-locus.md` lists no control arm and the card cites none. |
| C3b | no | — | — (moot: Runtime check is already 0.5) | The card declares `runs-in=worker Claude session`; the locus has `RUN-SITE: unknown @ the worker's Claude session` and `SAME-ENV: unknown` (`execution-locus.md:4,5`). The card's concrete declaration governs. |
| C4 | no | — | — | No measurement row or enabling task; `tasklist_path` is null, so the card text only. |
| C5 | no | — | — | Card Timestamp 2026-12-12T01:34:00Z is not later than `card_mtime` 01:36:01Z + 5 min, and is not T00:00:00Z. |
| C6 | skipped | — | — | input absent: tasklist_path. |
| C7 | yes | `uncited` | calibrated capped at <= 0.5 (0.58 -> 0.50) | The card names Orca properties without citing a 2x2 row: "Orca's default is the owning Run mailbox", "the only fact a worker can check is the route", and the unobserved sender display on a `check` batch. Borderline: the card flags the Orca delivery property as unobserved, but claim (3) rests on it. The cap does not change the verdict. |
| C8 | skipped | — | — | input absent: behaviour_definitions_path. |

## Notes

- **Mis-attribution 1 (load-bearing in the fix).** The Claim says the "Run mailbox route that WC-17 already names (the brief of its own Task, the reply to its own `ask`, or its own `check` batch)". The proposed bullet repeats it as "the route of WC-17". `WORKER-CONTRACT.md:67` names only the reply to the worker's own `ask`, plus Orca's default owning-Run mailbox. The brief of a new Task is WC-6 and the `check` batch is WC-12 (line 70). Written as drafted, the bullet points at a rule that does not list those routes. The card's own Risk 2 also notes the conflict with WC-3:59, where a Ruling halt is never asked.
- **Mis-attribution 2.** The bullet ends "a peer coordinator's message, a file and text typed into the terminal by another session never count (WC-18)". WC-18 (lines 387-412) covers peer-coordinator questions and says a peer message never counts (393, 410). A file is already covered by WC-3:62. Terminal-typed text is covered by neither. The card does not consider that the owning coordinator may deliver a legitimate relay by typing into the worker terminal; route-only wording would then exclude it. Unobserved, not shown.
- **Claim (1) is overstated by the card's own evidence.** WC-17 (67) and the guard (639-679) already tie a bound worker's messages to its own coordinator Run; WC-18 (393, 410) already says a peer message never counts. The residual gap is that WC-3 does not point to those rules and states no owner limit itself: a pointer and wording gap, not "nothing limits".
- **Unflagged alignment problem.** WC-3 line 60 clause (c) requires the relay to be recorded with "the time"; line 64 says "the date". The proposed bullet and `<what>` edits say "the date". The card does not say whether date or time is the target.
- **Confirmed**: `ledger.md:68`, `qa.md:256` and `ledger.md:208` have no date. `HOW-WE-WORK.md:114` has no owner limit or date. Technical reference lines 719, 725 and 888 carry the old or limit-free wording. The plugin mirror `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md:68` matches the source line.
- **Pin-test detail (minor).** `RELAY` at `test_confirmation_channels.py:56` also matches "relay of a message", not only "coordinator's relay" and "coordinator's reply". `NEGATORS` is `never`, `not acceptance`, `is not`, `not count` (line 57). The proposed bullet text does not match `RELAY`, so Risk 3 stands. The `CHANNELS` tuple closes at line 32, not 31.
- **Claim class.** `doc_contract` is not `static_defect`, so no misdeclaration. Claim (3), route-only checkability, depends on dynamic Orca delivery behaviour; unobserved, which the card admits; not re-classified.
- **Defaults and absent inputs.** None defaulted. `input_absent: tasklist_path`, `input_absent: behaviour_definitions_path`; `assertion_skipped: C6`, `assertion_skipped: C8`.
- **Not verified by the calibrator.** `doc-context.md`, `tier1-observation.md` and `producers.md` were not read; "producers.md has 0 rows" and "no WORKER-CONTRACT plugin mirror" are unchecked by it (the parent checked both: producers.md was written with 0 rows, and `find plugins -name 'WORKER-CONTRACT*'` found nothing per the accuracy check). Mirror byte-equality for `qa.md` and files other than `ledger.md:68` was not checked by it; the parent's `cmp` in `tier1-observation.md` obs. 3 covers them.
