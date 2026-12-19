# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/tier2-quality-engineer-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T13:08:31Z
(Persisted by the parent from the confidence-calibrator's returned report.)

The card declares `claim_class: mixed` (doc_contract + runtime_behavior), `evidence_class: source_static`, `verdict_direction: AFFIRM`, as inline bold lines (no frontmatter block); read as declared; no misdeclaration.

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 0.5 | Contract and test citations verify (see Notes). The symptom path (Orca printing the pointer) is not cited at `file:line`; it leans on behaviour rows 1 and 6 "taken from the Tier 1 card and not re-fetched" and on Tier 1's `log_evidence`, which it "was not re-read"; no transcripts read; a few supporting statements are overstated or inaccurate (Notes 2 to 4). |
| Runtime check | 0.0 | Cross-tab: `mixed` takes the minimum of (doc_contract, source_static) = 0.5 and (runtime_behavior, source_static) = 0.0, so 0.0. No runnable command with captured output; the shim test is only described; the existing pins check prose, not coordinator behaviour. |
| Symptom coverage | 0.5 | The card says Clause A does nothing for the per-heartbeat wake channel and that wakes and printed output have no baseline; only the pointer-prompt part is addressed and measurable. |
| Reproducibility fit | 0.0 | Producer in the Orca runtime outside this repo (execution-locus.md:4-8: SAME-ENV no, artifact-file only, re-run permitted unknown); no reproducer; the falsification test needs a live coordinator transcript. |
| Fix directness | 1.0 | New bullets after `WORKER-CONTRACT.md:110` plus a `RULE_PHRASES` entry; small and localised; avoids splicing into the lines pinned at test_worker_contract.py:206-209. |
| Domain coherence | 0.5 | Card self-scored 1.0; spans contract prose, test pins and Orca producer behaviour; the `mixed` class names two domains. |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.42 | (0.5+0.0+0.5+0.0+1.0+0.5)/6 = 0.4167 |
| gate_M1: evidence_grounding + 0.30 | 0.80 | |
| gate_M2: runtime_check + 0.30 | 0.30 | M2 is binding |
| gated_min | 0.30 | |
| verdict_cap | 0.84 | M3a applies (class includes runtime_behavior, runtime_check < 1.0, AFFIRM); not binding |
| **calibrated** | 0.30 | after structural caps (C7 at 0.5 not binding) |
| spot_check_unverifiable | none | |
| structural_flags | `uncited` (C7) | cap 0.5 is above 0.30 so it changes nothing |

## Confidence

- Self-reported (in card): 0.45 (not used)
- **Calibrated (this report)**: 0.30
- Formula applied: min(0.42, 0.80, 0.30) = 0.30; the 0.84 AFFIRM cap and the C7 cap are above it. Dimension adjustment: Domain coherence 1.0 to 0.5. No C-rule adjusted a dimension.
- Delta: -0.15. The card's own Runtime check of 0.0 already implies a 0.30 gate, which its 0.45 does not apply.

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: low_confidence
- **Rubric rule fired**: rule 3, confidence < 0.85. Also matching: multi_domain, not_reproducible, source_only_dynamic_claim. C1 did not fire.
- **Execution restriction**: none.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline is a conditional design claim with no definite enum token |
| C2 | no | none | none | "Alternatives considered" reject a clause and a script fix; no enum excluded |
| C3 | no | none | none | no control arm cited |
| C3b | no | none | none | card line 11 and execution-locus.md:8 give a known runs-in |
| C4 | no | none | none | falsification standard gives a refute threshold and outcome; tasklist Task 1 links M1 and M2 with verification and rollback; the card adds no collector |
| C5 | no | none | none | card Timestamp 13:06:30Z earlier than card_mtime 13:07:01Z + 5 min, not T00:00:00Z |
| C6 | no | none | none | no numeric threshold or bracket in the headline; bracket not triggered |
| C7 | yes | uncited | calibrated <= 0.5 cap (non-binding at 0.30) | the card names environment properties (`jq` needed, installed `~/.claude/WORKER-CONTRACT.md` from `superclaude install`, Orca FIFO delivery) with no discriminator row (M1 or M2); it cites only rows 1 and 6 |
| C8 | no | none | none | rows 1 and 6 exist with non-empty Status |

## Notes

1. Baseline arithmetic: 2026-11-23T22:45Z to 2026-11-25T01:01Z is 26h16m; 139 / 26.27 = 5.29 per hour, so the card's figure is right (tasklist gives the span; tier1-observation.md gives the session window, about 66h, 139 prompts and the peak of 44). Caveat: the span is chosen by first and last prompt, so it overstates the rate against the 66h window (about 2.1 per hour); no baseline worker count was captured.
2. Contract citations: lines 106-110 match; line 111 does not fully match E2: a `status` naming a report path or saying the work is complete sets S9 when the brief has no later `Command:` line; the fix bullet still works because any `status` counts as non-heartbeat. Line 113 sweep; lines 115-116 match; the S6 text is at line 127.
3. Overstatement: "the sweep is the only place the S-state triggers run": S5 (an open `question`) and S10 (`worker_done` received) are tied to message handling at line 111; the core claim (skipping the sweep starves S6-type detection) holds.
4. Dropped qualifier: E4 states "The stored `reply` type is `status`" as fact; line 215 labels it "UNVERIFIED ... Lead".
5. Test citations verified: `CONTRACT_PATH` line 19; `liveness-wait` pins 206-209; `_check_rule` 856-867 (`phrase in text`); `_contract()` through `_THIS` (852-853); `_patched_copy` at 1172 (monkeypatch 1175); phrase deletion at 1245 inside `test_rule_check_fails_when_rule_removed` (1241-1248, parametrized over every `RULE_PHRASES` key), so a new rule entry gets the all-phrases negative test automatically and only the per-phrase granularity is new. The "25-567" range was not read in full.
6. `_check_repo_setup_gated` verified (918-933; trigger flags `--setup run`, `--run-hooks`, `--setup inherit` at 902; code-span regex 903-908). The card's advice to avoid any `--setup` is broader than needed (`--setup skip` allowed, 909) but safe; the proposed bullets use `--ack`, `--peek` and `worker-list`, none matching.
7. Makefile verified: `verify-sync` at line 166 compares skills, agents, commands, hooks, templates and installer registration (168-320), no core-doc section; read to about line 320.
8. `wait-actionable.sh`: waits on `worker_done,escalation,question` only (line 8); logs non-heartbeat bodies (line 14); acks a delivery with no actionable message (17-18); prints `{"timeout":true}` on deadline (line 20): the card's behaviour description matches. The "gap" claim is reachable only for replayed or unfiltered deliveries (a batch holding an actionable type is printed, not acked); not established by the card. Git tracking and "no other file references it" unverified.
9. Tier 1 reliance: the claim that keeping an all-nine wait armed lowers pointer prompts rests on tasklist row M2, observed-consistent only (no heartbeat arrival recorded; sessions from different projects and dates); behaviour rows come from a local Orca checkout older than the installed build. Hence Evidence grounding 0.5.
10. Inputs: none absent; no assertion skipped; `bracket.md` not read.
