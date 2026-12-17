# Diff Analysis: Orca Run policy comparison

## Metadata
- Generated: 2026-12-01T05:56:00Z
- Variants compared: 2 (V1 = one Run per project, sonnet:architect; V2 = many Runs under rules, sonnet:analyzer)
- Shared fact base: analyze-report.md (same folder, one level up)
- Total differences found: structural (2), content (7), contradictions (3), unique (6), shared assumptions (6)

## Structural Differences

| # | Area | V1 | V2 | Severity |
|---|---|---|---|---|
| S-001 | Section set | Position, Strongest arguments, Risks and mitigations, Abandon, Unverified | Same five sections | Low |
| S-002 | Position framing | A hard rule: exactly one, second only by owner decision | A default of one with a conditional allowance (four conditions) | Medium |

## Content Differences

| # | Topic | V1 | V2 | Severity |
|---|---|---|---|---|
| C-001 | Default policy | Exactly one Run per repository | One by default, a second allowed under four conditions and an open-Run cap | High |
| C-002 | Cause of the 755 failure | Structural to many Runs; one Run removes the class | A real risk of many Runs; mitigated by one wait per open Run and a no-worker-without-wait rule | High |
| C-003 | Shared inbox blast radius | Slow handler is a coordinator defect, fix by handling fast; not a reason to split | Stuck batch blocks every worker in the Run; separate Runs cap the damage | High |
| C-004 | `/sc:closeout` | Works unchanged with one Run | Hard precondition: no second Run until closeout passes `--run` or checks the ledger | Medium |
| C-005 | Run growth | Rollover trigger instead of a close procedure | Per-objective Run ends; ledger marks the Run done so the sweep skips it | Medium |
| C-006 | Observation cost | Flat; no code change | Grows with Run count; capped by an open-Run limit; cost unmeasured | Medium |
| C-007 | Enforcement | Contract rule plus phrase-pinned test; launch guard already covers launched agents | Same rule plus a sweep check that reports ledgered Runs not on the coordinator's open list; no mechanical block exists | Medium |

## Contradictions

| # | Point of Conflict | V1 | V2 | Impact |
|---|---|---|---|---|
| X-001 | Can the unread-inbox failure be prevented with several Runs? | No: a terminal binds one Run at a time (analyze-report row 1) | Yes, with one wait per open Run and a wait-before-worker rule, if two bindings can coexist (UNVERIFIED) | High |
| X-002 | Does per-task history need separate Runs? | Task ids and Dispatch ids separate work inside one Run (WORKER-CONTRACT.md:109) | One Run per objective makes a post-mortem a single read | Medium |
| X-003 | Is the whole-batch replay a reason to split? | A slow handler is a defect to fix | Replay makes one stuck handler block all (stated as inference) | Medium |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V1 | Restart means `run-use` rebind to the existing Run, never a new Run | High |
| U-002 | V1 | Rollover trigger defined by condition (a fenced consumer or Run size), not by a close path | Medium |
| U-003 | V1 | Abandon trigger: Orca gains cross-Run message reads | Medium |
| U-004 | V2 | Stray-Run detection in the sweep (ledgered Runs not on the open list) | High |
| U-005 | V2 | Hard preconditions (closeout Run-aware, observer names every Run) before any second Run | High |
| U-006 | V2 | Abandon trigger: one stray Run twice in a month shows the rule is not enforced | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Promoted |
|---|---|---|---|---|
| A-001 | A terminal can be bound to only one Run at a time (the issue's `consumer_fenced` evidence) | Both treat the bound-Run limit as the failure mechanism | STATED (in the issue), not tested in this repo | Yes |
| A-002 | The unit of the policy is the project (repository), not the coordinator session | Both write "per project" | UNSTATED | Yes |
| A-003 | The coordinator is one session with one wait loop | Both reason about "one wait" | UNSTATED | Yes |
| A-004 | Orca has no usable Run close or archive path | Both cite analyze-report finding 6 | STATED, source file (`docs/user-guide/run-ledger.md`) not opened by either | Yes |
| A-005 | The line numbers in analyze-report.md are accurate | Both cite them; V2 says it did not open the files | UNSTATED | Yes |
| A-006 | A rule in `WORKER-CONTRACT.md` is read and obeyed by the coordinator session | Both rest on a contract rule plus a test | UNSTATED (the 2026-11-23 failure happened with no rule, so obedience is untested) | Yes |

## Summary
- Structural: 2. Content: 7. Contradictions: 3. Unique: 6. Shared assumptions surfaced: 6 (UNSTATED: 4, STATED: 2, CONTRADICTED: 0).
- Highest-severity items: C-001, C-002, C-003, X-001.
- Total diff points for convergence: S 2 + C 7 + X 3 + A 6 = 18.
