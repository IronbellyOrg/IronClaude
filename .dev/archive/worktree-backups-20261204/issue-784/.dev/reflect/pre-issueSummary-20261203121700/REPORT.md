```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.86
citations_total: 7
citations_revalidated: 7
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: null
```

# Reflect pre-execution review: plan for issue 784 (coordinator return contract)

Verdict: PASS (no blocking finding). Status is `partial` only because two protocol steps ran inline: calibration (`calibration: inline-fallback`, no separate calibrator agent) and the evidence re-read (done by the orchestrator, `evidence_validator_ran: false`). Nothing was dropped.

Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-121501/source.md
Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-121501/TASK-WF-issueSummary-20261203-121501.md

## Coverage

Every requirement of the spec maps to a task or constraint (coverage_pct 1.0, parsed rows sparse, so read by hand):
- Final YAML block at workflow end and on early stop: Tasks 1, 2, 3.
- Closeout style, five fields, existing status words: Tasks 1, 2.
- Separate from FR-26 JSON and from the worker-side contract: Constraints, Task 2.
- No `round` or `Run id`: Constraints, Task 1 acceptance, Task 5 mutation case.
- Fixture test parses all five fields, normal and early stop: Tasks 4, 5.
- Dependency on 782 (open pull request 1124) and 783: Constraints (stop with DECISION NEEDED if the ref slot is absent).

## Findings

### M1 (Medium): Task 4 lacks a dependency on Task 2
Task 4 says the early-stop fixture's `stop` is "a STOP code named in the ref of Task 2" but it declares `Depends on: Task 1` only (plan file, Task 4). An executor that reorders by dependency could write the fixture before the ref names any code. Consequence: wrong or invented stop code in the fixture. Fix: `Depends on: Task 1, Task 2`. Not blocking: the plan's default order is 1 to 5.

### M2 (Medium): Task 3 may add a second final wave
Pull request 1124 already plans a `refs/return-contract.md` slot as the last step of the skill (issue summary, cheatsheet row 2). Task 3 says "add the last wave". If 1124's SKILL.md already has that wave, adding another duplicates it. Fix: say "edit the existing final wave if present, else add one".

### N1 (Note): closeout status words mean something narrower
`docs/designs/sc-closeout.md:216` defines `partial` as "at least one item escalated" and `stopped` as "verdict not MERGED or a STOP code fired". Task 2 gives the coordinator its own mapping and says so, which matches the spec ("explicit mapping, not a false identical-schema claim"). No change needed.

## Grounding checks (re-read this run)
- Closeout stub and status words: src/superclaude/skills/sc-closeout-protocol/templates/result.md and docs/designs/sc-closeout.md:191-216.
- Startup test walks the whole skill directory and needs gapless wave numbers: tests/skills/test_coordinator_startup_contract.py (`_skill_files`, `check_ordering`).
- Provisional stop code `E-COORD-NO-GUIDE`: src/superclaude/skills/sc-coordinator-protocol/refs/wave-0-load-guide.md:3.
- `make sync-dev`, `make verify-sync`, `make lint` exist: Makefile lines 1, 109, 166.
- [INFERRED] pull request 1124's SKILL.md already contains a final return-contract wave (file list shows the ref, not the SKILL.md text).

## Follow-up candidates (Medium)
M1 and M2 above. Neither fails the review.
