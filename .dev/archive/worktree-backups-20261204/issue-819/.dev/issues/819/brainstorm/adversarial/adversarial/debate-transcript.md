# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 (Round 1 parallel statements, Round 2 sequential rebuttals) plus Round 2.5 (invariant probe)
- Convergence achieved: 96% (25 of 26 diff points agreed by at least 2 of 3 advocates after Round 2; C-010 had no majority and is settled by the orchestrator's definition below)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (opus:architect, sonnet:refactorer, haiku:qa)
- Taxonomy coverage: L1 (S-001, S-002, S-005, C-013), L2 (S-003, S-004, C-003, C-009, C-011, C-012), L3 (all others). Every level has debated points, so the forced-round gate did not fire.
- Invariant gate: BLOCKED. 3 HIGH-severity UNADDRESSED invariants (INV-016, INV-030, INV-031). No third round exists at depth standard; the merge converts them into requirements and gates (see `refactor-plan.md`), and the return contract lists those the merge cannot close.
- Full statements are kept in the files named in each round below (not re-copied here). All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/brainstorm/adversarial/adversarial/`.

## Round 1: Advocate Statements

- `debate-r1-advocate-1.md` (opus:architect): argues V1 is the base (gate constant, explicit `retry_at`, transition table, `retry_due`, correct reading of the id-path defect). Concedes V3's retained-entry recovery pass, per-cycle cap, hostile-reply rules, legacy rule, marker-failure rule and test matrices. A-002 QUALIFY, A-003 QUALIFY, A-004 REJECT.
- `debate-r1-advocate-2.md` (sonnet:refactorer): argues for the smallest diff. Concedes `last_reason` is too weak, the detail guard cannot be built (the entry stores no `detail`), no master switch, no id check. A-002 QUALIFY, A-003 QUALIFY, A-004 REJECT.
- `debate-r1-advocate-3.md` (haiku:qa): argues V3 is the strongest acceptance foundation. Concedes V3 storage is too big, no transition table, `abandoned` clearer for a proven original failure, id-path wording imprecise. A-002 REJECT, A-003 QUALIFY, A-004 REJECT.

Steelman was given for every opposing variant in all three statements; no omission of A-002, A-003 or A-004 occurred (`[OMISSION]` count: 0).

## Round 2: Rebuttals

- `debate-r2-advocate-1.md`, `debate-r2-advocate-2.md`, `debate-r2-advocate-3.md`. Positions on four open questions:
  - Q-A storage: all three choose one nullable `retry_at`; none needs a saved host or request identity on a single-host store.
  - Q-B reach: advocates 1 and 3 want a bounded pass over retained `unknown` entries with fresh checks; advocate 2 says no replay for undiscovered issues, show a status line instead.
  - Q-C a watcher-made first-launch id: all three call it feasible on the Orca source read, unverified in operation, and a separate follow-up that changes the first-launch path; the owner decides.
  - Q-D end states: all three agree a successful replay goes to `launched` with a fresh 60-minute lease, then `claimed` by a marker or `abandoned claim_not_observed` by the sweep.
- Still disputed after Round 2: Q-B (2 to 1), the legacy-entry rule (three different answers), and the end state after a refused replay (`abandoned` against spent `unknown`).

## Round 2.5: Invariant Probe

`invariant-probe.md`: 34 findings, 11 ADDRESSED, 23 UNADDRESSED (HIGH 3, MEDIUM 11, LOW 9). Category 6 (sufficiency) falsifiers: INV-030, INV-031, INV-032.

## Scoring Matrix

Winner after Round 2 and the orchestrator's check against the probe. Confidence is calibrated, not 100 anywhere.

| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| S-001 | V1 | 65 | numbered sections make FR and table references citable |
| S-002 | V1, add absolute paths from V3 | 65 | V1 gives line ranges; V3 gives absolute paths; a merge needs both |
| S-003 | V1 | 90 | only V1 gives T-14 and T-15 as table rows (design 7.4 style) |
| S-004 | V1 | 75 | 8 rows with settle step and unfavourable answer |
| S-005 | none | 55 | no effect on content |
| C-001 | V1 (`retry_at`) | 90 | unanimous after Round 2; `record.py:189` exact key set and `record.py:240-242` |
| C-002 | hybrid, see X-002 | 65 | probe INV-025 and INV-032 weaken `abandoned`; majority of advocates still said `abandoned` |
| C-003 | V1 | 90 | `launch.py:49-62` gate pattern; unanimous |
| C-004 | V1 list, minus the settle wait, age limit 24 h | 75 | probe INV-009: Orca admits a new id up to 24 h (`agent-session-host-authority.js:32-33`) |
| C-005 | V3 (bounded recovery pass) | 70 | 2 of 3 advocates; `cycle.py:854-858` |
| C-006 | V3 | 90 | unanimous; `cycle.py:874-875` |
| C-007 | V3 | 75 | id and envelope must match; only a marker gives `claimed` |
| C-008 | V3 | 90 | unanimous; probe INV-026 ADDRESSED |
| C-009 | hybrid | 70 | V1 reason text plus V3 deferred state |
| C-010 | none, settled by definition | 55 | three answers; see convergence assessment |
| C-011 | V1 | 60 | decide after FU-1 tries both forms |
| C-012 | V3 plus V1 named cases | 85 | matrices test the guarantee, not examples |
| C-013 | hybrid (union) | 70 | all three now say union |
| C-014 | V1 | 95 | `launch.py:352-373`, `399-401` |
| X-001 | V1 | 95 | the retry never fires today; the danger is a partial fix |
| X-002 | hybrid: only a same-id success changes state | 65 | `stale` covers `unknown` only (`cycle.py:1509-1517`) |
| X-003 | V1 | 90 | explicit field; unanimous after Round 2 |
| X-004 | V3 | 70 | 2 of 3; every current check must pass |
| A-002 | V3 | 90 | marker absence is not proof; marker read only skips a pointless replay |
| A-003 | none, QUALIFY | 75 | fails safe; watcher kill prints no id; add a test |
| A-004 | V3 | 90 | REJECT; undiscovered entries are not examined today |

## Convergence Assessment

- Points resolved: 25 of 26 by advocate majority; 1 (C-010) settled by orchestrator definition
- Alignment: 96%
- Threshold: 75%
- Status: BLOCKED_BY_INVARIANTS (score above threshold, taxonomy covered, but 3 HIGH UNADDRESSED invariants)
- Unresolved points: C-010 (legacy `unknown` entries). Orchestrator rule used in the merge: the migration stamps `retry_at` on every existing `unknown` entry and `retry_at` is defined as "retry allowance closed at", never "replayed at"; `status` says "closed", not "replayed". This joins V1's stamp, V3's inspection-only rule and the V2 objection (a stamp must not claim a replay that did not happen).
- Where the merge departs from the advocate majority: X-002. Two advocates wanted `abandoned retry_refused`; the probe shows a refused replay proves nothing about the original launch (INV-025) and `abandoned` entries are in no status list (INV-032). The merge keeps `unknown` for every reply except a same-id success. The owner may revisit.
