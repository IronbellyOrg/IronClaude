<!-- Merged artifact. Base: Variant 2 (variant-2-original.md). Merge date: 2026-12-04. Plan: refactor-plan.md (7 changes). Incorporated: Variant 1 (variant-1-original.md), Round 2 of debate-transcript.md, invariant-probe.md. -->
persona: qa
model_class: opus
model: claude-gw-tier1a[1m]

# Reviewer 2 (qa) card: plan TASK-WF-design-20261204-054924 against source.md

<!-- Source: Variant 2 base original (title and persona header); verdict paragraph reworked under Change 7 (grades from debate-transcript.md Round 2) -->
**Verdict: FAIL** (blocking findings: F1 and N1). F1: one acceptance check names the wrong test, so no correct implementation can meet it as written. N1: Task 4's mandated text puts a pinned limit into the guarantee paragraph twice, so the mutation test fails. Every other requirement in the spec is covered by a task. The defects of the reflect coverage matrix are listed under Notes as orchestrator notes, not as plan findings.

## Findings

<!-- Source: Variant 2 base original (table shape kept: id, grade, claim, evidence). Grades set under Change 7. -->

| id | grade | claim | evidence |
|---|---|---|---|
| F1 | Blocking (Decision): affected action is Task 4's second acceptance check | Task 4 says `test_route_floor_guarantee_problems_catch_each_mutation` will fail if the new "launch prompt edited by hand" sentence is removed from claim.md. It will not. That test runs `paragraph.replace(limit, "", 1)` and asserts that problems are found. If the sentence is missing from claim.md, the replace changes nothing, `guarantee_problems` still reports the missing limit, and the assert passes. The test that does fail is `test_route_floor_guarantee_paragraph_is_honest`. The source has the same mistake. Fix: name `test_route_floor_guarantee_paragraph_is_honest` in the check. | Grounded: plan `/home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/tasks/to-do/TASK-WF-design-20261204-054924/TASK-WF-design-20261204-054924.md:69`; `/home/coder/workspaces/worktrees/IronClaude/issue-1108/tests/skills/test_issue_protocol.py:2572-2580`, `:2626-2635`; source `/home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/tasks/to-do/TASK-WF-design-20261204-054924/source.md:44` <!-- Source: Variant 2 base original, F1 (grade unchanged: Blocking) --> |
| N1 | Blocking (Decision): affected action is Task 4's mandated text for the guarantee paragraph | Task 4's mandated text (plan:65, source.md:42) puts "(the check reads that line as proof of a typed `--stage`)" into the one-line guarantee paragraph (claim.md:106) that already holds "a typed `--stage`". The mutation test removes only the first copy of each limit (tests/skills/test_issue_protocol.py:2633-2634), so the second copy keeps the limit and `guarantee_problems` (:2575) returns an empty list, and the mutation assert fails. Task 4's own acceptance (plan:69-70) and Task 9's full run cannot pass as written. Fix: reword the parenthetical so each of the six pinned phrases occurs once and no overclaim word appears (for example "the check treats that line as proof that `--stage` was typed"), and say so in Task 4. | Cited in debate-transcript.md, Round 2 (Variant 2 advocate): plan:65, source.md:42, claim.md:106, tests/skills/test_issue_protocol.py:2633-2634, :2575, plan:69-70. Cited in invariant-probe.md (INV-001): tests/skills/test_issue_protocol.py:2633-2634; the overclaim words are at :2553-2557 <!-- Source: Round 2 advocate (Variant 2), debate-transcript.md, "New defect N1"; fix rule from invariant probe INV-001 --> |
| F2 | Medium: | The new cli.py comment in Task 8 lists the refusals that come before the floor check as `input-missing`, `input-unreadable`, `ready-fields-missing` and the `--submit` `bad-level`. It leaves out `issue-dir-mismatch`, which `_check_issue_dir` raises first. That is the same kind of comment-versus-code mismatch that item 4 is meant to fix. Add it to the list, or drop the list. | Grounded: plan `.../TASK-WF-design-20261204-054924.md:100`; `/home/coder/workspaces/worktrees/IronClaude/issue-1108/src/superclaude/cli/issue_pipeline/cli.py:147-150`, `:243` <!-- Source: Variant 2 base original, F2 (grade unchanged: Medium) --> |
| N2 | Medium: | Task 8's comment text (plan:100) lists "an unknown level as `bad-level`" among the refusals after the floor check and says any `handoff.create` fault reports `route-floor`; the code skips the gate for an unknown level (cli.py:264) and the existing test pins `refused:bad-level` (tests/issue_pipeline/test_handoff_cli.py:395-400). Source.md:106 repeats the error. Fix: drop the unknown level from that sentence. | Cited in debate-transcript.md, Round 2 (Variant 2 advocate): plan:100, `if ready and eff_level in handoff.LEVELS` at cli.py:264, test_handoff_cli.py:395-400, source.md:106 <!-- Source: Round 2 advocate (Variant 2), debate-transcript.md, "New defect N2" --> |
| F3 | Note: | Task 9 runs the item 2 regression gate plus `make sync-dev`, `make verify-sync` and `make lint`, but its only dependency is Task 8. If an executor schedules by dependencies instead of phase order, the gate could run before Tasks 2 to 7 finish. It would then miss their edits, and verify-sync would go stale afterwards. Fix: make Task 9 depend on Tasks 1 to 8. | Grounded: plan `.../TASK-WF-design-20261204-054924.md:111`, `:117-118`. [INFERRED] that the executor may ignore phase order. <!-- Source: Variant 2 base original, F3 (regraded Medium to Note under Change 7; debate-transcript.md Round 2 "F3 Note") --> |
| F8 | Note: | Task 3's check runs `test_issue_handoff_agreement.py` and `test_issue_protocol.py` but not `tests/skills/test_worker_contract.py`, which pins H2 text. Today's plan only adds text, so the pinned sentence survives. Adding that file to the run would close the gap. | Grounded: plan `:59`; `/home/coder/workspaces/worktrees/IronClaude/issue-1108/tests/skills/test_worker_contract.py:4789` <!-- Source: Variant 2 base original, F8 (regraded to Note under Change 7; the base grade was already Note) --> |
| F9 | Note: | Enforce tests 3 (held chain is `ok`) and 4 (stage exemption) also pass against today's code, so they do not prove that `enforce` calls the check. Tests 1 and 2 do. Asserting a single `fake_orca.superclaude_calls()` entry, as the launch test does, would make test 4 meaningful. | Grounded: plan `:45`; `/home/coder/workspaces/worktrees/IronClaude/issue-1108/tests/skills/test_issue_orca_worktree.py:3431-3432`, `:3481-3491` <!-- Source: Variant 2 base original, F9 (regraded to Note under Change 7; the base grade was already Note) --> |
| INV-002 | Note: | Task 5's added assertions do not all pin the new step 4a wording. Step 4a already holds `route-floor check --json`, so `"floor" in lines[four_a]` is true on the old and new text; only `result line` absent and `reason` present bite. | Cited in invariant-probe.md (INV-002): claim.md:109; the JSON keys exist (cli.py:982-983) <!-- Source: invariant probe INV-002 (invariant-probe.md, Round 2.5), added as Note under Change 7 --> |
| INV-003 | Note: | The guarantee paragraph must stay one line: `guarantee_paragraph` needs exactly one stripped line that starts `What the check`, so Task 4 must edit claim.md:106 in place. `enforce` starts no agent, so "an agent started outside `launch` and `enforce`" is a wording point only. | Cited in invariant-probe.md (INV-003): tests/skills/test_issue_protocol.py:2564-2568 <!-- Source: invariant probe INV-003 (invariant-probe.md, Round 2.5), added as Note under Change 7 --> |

## Coverage of the source items

<!-- Source: Variant 1 section "Adherence summary", variant-1-original.md:23 and :27 (evidence line :29); inserted under Change 1. The PASS verdict, "Fully adherent: 7" (:24) and "independently checked" (:33) are not carried. -->
- Spec units audited: **7** numbered source items, including their subsidiary instructions and constraints.

**Grounded:** All seven source items have corresponding tasks. The hand-edit disclaimer and docstring changes reach Tasks 4 and 7; the replacement regression command reaches Task 9; the missing wording checks reach Tasks 5 and 6; refusal ordering reaches Task 8; the network-test assertion reaches Task 9; and the shared start check, four tests and contract changes reach Tasks 1–4.

Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/tasks/to-do/TASK-WF-design-20261204-054924/source.md:9-17` and `/home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/tasks/to-do/TASK-WF-design-20261204-054924/TASK-WF-design-20261204-054924.md:28-119`.

## What I checked and found sound

<!-- Source: Variant 2 base original (section), with the Task 8 bullet extended by Variant 1 line 34 (Change 3) -->
- **Task 1:** `stale_prompt` and `route_floor_refusal` have no callers other than `cmd_enforce` and `cmd_launch` (`orca_worktree.py:2021`, `:2077`, `:2081`), so its first acceptance check is reachable.
- **Existing enforce tests still pass after Task 1:** the default fake `superclaude` exits 0 (`test_issue_orca_worktree.py:3498`).
- **Task 2:** every helper it names exists (`:1436`, `:1474`, `:1492`, `:2097`, `:2760`, `:3406-3418`, `path_without` at `:118`). It also correctly writes the stage line to both prompt copies, so the stale-prompt check does not fire first (see `:3485-3487`).
- **Task 8:** `not-a-repo` fails `_REPO` (`handoff.py:96`, `:158`), so `HELD` gives `bad-repo` and `NO_BRAINSTORM` gives `route-floor`. The "move the gate" mutation check holds. <!-- Source: Variant 1 variant-1-original.md:34 --> The invalid repository value chosen for the ordering test does not satisfy the repository pattern.
- **Tasks 5, 6 and 7:** their target text exists as quoted (`claim.md:104`, `:106`, `:109`; `route_floor.py` hunk).
- **No mirrors:** there is no plugin copy of `claim.md`, `orca_worktree.py` or `WORKER-CONTRACT.md` to update.

## Notes

<!-- Source: Variant 2 base original findings F4 to F7, moved out of the findings table under Change 6 (debate consensus C-004: defects of the reflect coverage matrix, not of the plan; debate-transcript.md Round 2) -->
- **Orchestrator notes on the coverage matrix** (not plan findings):
  - F4: The coverage matrix has no rows for enforce tests 2, 3 and 4 (missing `superclaude`, held chain stays `ok`, stage block exempts). Task 2 covers all three. Grounded: source `:82-84`; `/home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/reflect/pre-design-20261204055304/artifacts/coverage-matrix.yaml:63-76` (only INF-009 and INF-010); plan `:42`
  - F5: INF-009 is enforce test 1, but the matrix maps it to Task 1. The test is written in Task 2. Grounded: `coverage-matrix.yaml:63-69`; plan `:42`
  - F6: Several spec spans have no matrix row, though each is covered in substance by a task or a constraint: the "not checked" refusal (source `:66`, covered by Task 2); the H2 half of the contract change (`:74`, Task 3); "an agent started outside `launch` and `enforce`" (`:75`, Task 4); the bad-`--repo` order test (`:106`, Task 8); the step 4a test pins (`:110`, Task 5); "Stage nothing under `.claude/`" and "no installed primitive gains a `src/superclaude/` path" (`:137`, Constraints and Task 9). Grounded: source lines as cited; `coverage-matrix.yaml:1-118`
  - F7: The tier 1 card says four of the five unmatched rows are covered. In fact all five are: INF-004 by a Constraint (plan `:20`), INF-005 by Task 1, and INF-011, INF-015 and INF-016 by Task 9. Grounded: plan `:20`, `:30`, `:113-118`

<!-- Source: Variant 1 variant-1-original.md:36 (static-review scope statement), appended at the end of the card under Change 2 -->
This was a static plan review. No commands or tests were run, no files were changed, and no implementation or runtime PASS is claimed.

<!-- Source: Variant 2 base original (self-report) -->
`reviewer_model_self_report`: claude-gw-tier1a (Claude, Anthropic). Persona qa. Read-only, using Read, Grep and Glob; the codegraph index was stale, so it was not used. Confidence 0.85.

<!-- Source: Variant 2 base original (calibration block of the base card; not recalculated for the merged card) -->
```yaml
calibration:
  calibrator_model_class: sonnet
  calibrator_diversity: full
  C: 0.88
  dimensions: {citation_grounding: 0.93, coverage_completeness: 0.88, deviation_clarity: 0.85, risk_surface: 0.82, actionability: 0.90}
```
