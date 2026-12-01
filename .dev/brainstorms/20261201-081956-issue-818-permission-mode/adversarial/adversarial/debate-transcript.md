# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 (Round 1 statements, Round 2 rebuttals) plus Round 2.5 invariant probe
- Convergence achieved: 88.9% (16 of 18 diff points agreed by the Round 2 merge positions)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (V1 opus architect, V2 sonnet refactorer, V3 haiku qa)
- Full statements are kept as separate files in this folder (the debate text is not copied here, so there is one source for each statement):
  - Round 1: `round1-advocate-1.md`, `round1-advocate-2.md`, `round1-advocate-3.md`
  - Round 2: `round2-advocate-1.md`, `round2-advocate-2.md`, `round2-advocate-3.md`
  - Round 2.5: `invariant-probe.md`
- Omission check: every advocate answered A-001 to A-005 in Round 1. No `[OMISSION]` flags.
- Forced taxonomy round: not needed. L1 (S-001, S-002, C-007), L2 and L3 (C-003, X-001, A-002, A-005) were all debated in both rounds.

## Round 1: Advocate Statements

See the three `round1-advocate-N.md` files. Summary of positions:

- V1 (architect): drop the count rule; no code; fix all dependent runbook claims (R13, R18, FU-6 twin, new R19); an enable gate R-11 (later withdrawn).
- V2 (refactorer): drop the rule; zero code; "not yet read" wording; fold the edit into #823.
- V3 (qa): flag the rule with `warning: multiple_approvers_before_fu6`; observation only from the live session; per-session rows; 15-row test matrix.

## Round 2: Rebuttals

See the three `round2-advocate-N.md` files. Movements:

- V1 withdrew the R-11 gate, the `/proc/<pid>/environ` read (M3) and its verdict precedence rule. It kept: a bypass flag on the live argv proves bypass at launch, never `default`.
- V2 conceded thin record fields, the line-627 misreading and the retry count (14, not 13), and adopted V1's runbook fixes and V3's record fields.
- V3 withdrew the warning (C-001). Reasons: it fires on the normal multi-id state, the automatic first-run path never shows it, the name carries a dead deadline, and it would change a golden test.
- New shared finding (advocates 1, 2, 3): the automatic first-run path (`first_run.py`) sets `enabled: true` without reading any live-test record or mode verdict.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| S-001 | Merged table (V1 F-rows + V3 E-rows) | 70% | All three accepted one evidence table; layout is low stakes |
| S-002 | V2 | 80% | Only option table with a debt-cost column; V1 and V3 agreed |
| C-001 | V1 and V2 (DROP) | 92% | V3 conceded in Round 2; count is the wrong axis (#753, #722) |
| C-002 | V1 and V2 (no code) | 95% | V3 withdrew the `cli.py` and golden-test change |
| C-003 | V1 frame with V3 discipline | 82% | Bypass proven at launch by argv; `default` only by in-session observation; conflict and unobserved block. One sub-point open (settings-only bypass) |
| C-004 | V3 | 88% | Session id, timezone timestamp, evidence and acceptance refs, hand-vs-poll label; V1 and V2 adopted |
| C-005 | V1 (union with V2 and V3 lines) | 92% | Only V1 found R13, R18, R19 and the FU-6 twin at `issue-watcher.md:865` |
| C-006 | Merged: no new code enforcement, manual per-session-kind condition, automatic-path gap as owner decision | 80% | V1 withdrew R-11; V2 and V3 agreed on a pointer sentence plus an owner decision |
| C-007 | Unresolved | 50% | V1 owner decision; V2 split route; V3 one coherent edit under #818 |
| C-008 | V1 plus V3 | 85% | `permissions.defaultMode`, Orca command setting, `--settings`; hook fallback and retry argv from V3 |
| X-001 | V3 (config never proves default), V1 (argv proves bypass at launch) | 88% | Merged rule in `round2-advocate-1.md` and `round2-advocate-3.md` |
| X-002 | V3 | 97% | Runbook line 627: since 2026-11-17 the first session is the claim; acceptance covers the first test claim only |
| X-003 | V1 and V2 | 92% | V3 conceded |
| A-001 | QUALIFY (all) | 90% | Live test may slip; no work depends on it except the verdict |
| A-002 | QUALIFY | 85% | Mode observable only if a surface is demonstrated; `unobserved` stays valid |
| A-003 | ACCEPT | 88% | #753, #722 and #823 confirmed open on 2026-12-01 |
| A-004 | ACCEPT | 90% | No test pins the runbook sentences (also INV-019, INV-020) |
| A-005 | REJECT | 92% | Count is not the risk |

## Round 2.5: Invariant Probe

Full table in `invariant-probe.md` (24 findings: HIGH 2, MEDIUM 10, LOW 12). Orchestrator verification of the two HIGH findings, 2026-12-01:

- INV-001 CONFIRMED. `docs/designs/issue-pipeline-fu1.md:151` records an owner-run worker launch on 2026-11-17 with argv `claude --dangerously-skip-permissions --allowedTools=Grep --settings {...}` (permission checks off) and `CCSESSION_PERMISSIONS`, `CC_CLAUDE_FLAGS` not set. So the debate premise "no mode was ever observed" is false for the worker started by `orca ... worker-start`; the claim session launched by `orca agent launch --agent claude` has not been observed.
- INV-002 CONFIRMED. FU-6 (`docs/designs/issue-watcher-setup.md:674`) holds both the approver half and "trace whether Orca applies default agent arguments"; line 628 sends the mode trace to FU-6, while line 585 requires the mode before enabling. Re-keying FU-6 alone would move the mode trace behind #722.

Both HIGH items are resolved by requirements in the refactor plan (RP-01, RP-02), not left open.

## Convergence Assessment

- Points resolved: 16 of 18 (S-001, S-002, C-001, C-002, C-003 frame, C-004, C-005, C-006, C-008, X-001, X-002, X-003, A-001 to A-005 counted with their majority responses; the two unresolved are C-007 and the settings-only sub-point of C-003)
- Alignment: 88.9%
- Threshold: 75%
- Status: CONVERGED, after the invariant gate: 2 HIGH UNADDRESSED findings (INV-001, INV-002) were verified and are addressed by the refactor plan; 10 MEDIUM findings are warnings, each carried into the plan or the open-decision list
- Unresolved points: C-007 (delivery route, owner decision), C-003 sub-point (does a settings-only bypass entry prove bypass: V1 yes, V3 supporting evidence only)
