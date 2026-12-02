# Adversarial Debate Transcript: issue 772 stage flow

## Metadata

- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe). Round 3 does not run at standard depth.
- Convergence achieved: 91.7% (22 of 24 diff points agreed)
- Convergence threshold: 75% (`--convergence 0.75`)
- Focus areas: All
- Advocate count: 3 (opus:architect, sonnet:analyzer, haiku:backend)
- Convergence status: BLOCKED_BY_INVARIANTS (two HIGH-severity unaddressed items, INV-003 and INV-019; see Convergence Assessment)
- Position-bias note: the base-selection scoring was done in one pass in input order. A reverse-order pass was not run (see `base-selection.md`).

## Round 1: Advocate Statements

Full statements are kept on disk. Each followed the steelman protocol and answered A-001 to A-003 (no omissions).

- Variant 1 (opus:architect): `round1-variant-1.md`. Conceded that its own check site (`cmd_prompt`) is skipped for kept prompts and level none, that its relaunch text sounded unconditional, and that the whole test list needs the Variant 2 `already_dispatched` pin.
- Variant 2 (sonnet:analyzer): `round1-variant-2.md`. Conceded that "start a new claim by hand" is wrong at worktree and full (the coordinator continues a live, idle agent, `WORKER-CONTRACT.md:364`) and that level none needs a runtime check.
- Variant 3 (haiku:backend): `round1-variant-3.md`. Conceded that it gave no mechanism for the shared check, no Full Submit definition, no exact Plan-clash text and missed `commands/issue.md:49`.

Shared assumptions after Round 1: A-001 QUALIFY, ACCEPT, QUALIFY (the owner decides); A-002 REJECT, QUALIFY, REJECT (no single site covers every path); A-003 QUALIFY by all three (continuation needs a live, idle agent).

## Round 2: Rebuttals

- Variant 1: `round2-variant-1.md`. Moved the check into a package module (`stage_steps.py`), added a read-only `steps-check` verb, set three call points and wrote one relaunch sentence and one Full sentence.
- Variant 2: `round2-variant-2.md`. Accepted the design, amended five points (M1 repair once then a blocked handoff, M2 explicit `--check-steps` flag, M3 level-none split, M4 relaunch line fixed for level none, M5 Full sentence kept out of `launch-prompt.md`) and rejected five (J1 to J5). It found that `--stage` defaults to `plan`, so inference would check a manual chain against the plan row.
- Variant 3: `round2-variant-3.md`. Withdrew its extra adoption check (the H2 hash comparison makes it redundant for a checked record) but added a same-byte rule (validate and hash one read). Amended M1, M2, M3, M4 and M5, gave exact Plan-clash text and a terminal-chain rule for the plan boundary.

## Round 2.5: Invariant Probe

`invariant-probe.md`: 27 findings, 11 addressed, 16 unaddressed (2 HIGH, 9 MEDIUM, 5 LOW). The orchestrator re-checked INV-016, INV-019, INV-020 and INV-022 against source and confirmed all four.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| S-001 to S-004 | Variant 1 (form) | 80% | Closed identifiers and option tables; merged form follows Variant 1 with Variant 2's fact table |
| C-001 | Variant 2 | 85% | Keep as built; V3 withdrew its test expansion; Variant 2's `already_dispatched` pin kept |
| C-002 | Variant 1 | 90% | Implement stage is the build step; all agree; owner decides |
| C-003 | Variant 2 | 80% | Package location, one read for check and hash; V1 and V3 conceded |
| C-004 | Variant 1 | 75% | Full Submit defined; Variant 2 and 3 amended the sentence (kept out of `launch-prompt.md`) |
| C-005 | Variant 3 | 85% | Continuation only to a live, idle agent; V1 and V2 conceded |
| C-006 | Variant 2 | 90% | Relaunch sentence in four spots (brief, contract, design x2); all three verified |
| C-007 | Variant 1 | 70% | Six places named; probe found more (INV-017) |
| C-008 | Variant 1 | 90% | Stale `commands/issue.md:49` found; V2 and V3 agreed |
| C-009 | Variant 3 | 70% | Plan exception wording needs "stages other than plan and implement" plus a clause for manual claims |
| C-010 | Variant 2 | 65% | Five-file identical-sentence test accepted with limited brittleness |
| C-011 | Variant 1 | 85% | Data table plus coupling test; move to the package module |
| C-012 | Unresolved | 50% | Level-none split of refusal reasons is the owner's judgment |
| C-013 | Variant 1 | 85% | Closed hyphen reasons; V2 repair-once and V3 blocked-record rules added |
| C-014 | Variant 3 | 80% | Operational limits go in as risks only |
| X-001 | Variant 3 | 90% | Watcher starts nothing; coordinator continues a live, idle agent only |
| X-002 | Variant 2 | 80% | Package function; claim, `handoff-create` and level-none adoption call it |
| X-003 | All | 95% | The relaunch sentence is still in `WORKER-CONTRACT.md:331` |
| A-001 | Unresolved | 50% | Owner's decision; recorded as a recommendation |
| A-002 | Rejected | 85% | No single site covers kept prompts, level none and manual claims |
| A-003 | Qualified | 85% | Continuation needs a recorded move, fresh eligibility and a live, idle agent |

## Convergence Assessment

- Points resolved: 22 of 24
- Alignment: 91.7%
- Threshold: 75%
- Taxonomy coverage: L1 surface (S-001 to S-004), L2 structural (C-003, C-011, X-002), L3 state mechanics (X-001, C-005, A-003, and the handoff state rules in M1). All three levels covered.
- Status: BLOCKED_BY_INVARIANTS. The score passes the threshold, but two HIGH-severity unaddressed items remain:
  - INV-003: every call site of the stage check is run by a model following prose, and the record shows no proof the check ran. The check does not yet make the stage claim more than prose.
  - INV-019: the Full sentence says "leaves every change unstaged", but `.dev/tasks/` is always staged by commands inside a Full chain (`sc-implement-protocol/refs/commit-step.md:135`, `sc-implement-protocol/refs/managed-workspace.md:36`).
- Unresolved points: C-012 (level-none refusal split, owner judgment), A-001 (owner's answer to question a)
- Handling: the two HIGH items were not debated. The refactoring plan adds explicit requirements for both, and they are listed in `unaddressed_invariants` of the return contract so the design step and the owner see them.
