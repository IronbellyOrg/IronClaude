persona: qa
model_class: opus
model: claude-gw-tier1a[1m]

# Reviewer 2 (qa) card: plan TASK-WF-design-20261204-054924 against source.md

**Verdict: FAIL.** One acceptance check names the wrong test, so no correct implementation can meet it as written. Every other requirement in the spec is covered by a task. Most of the findings are gaps in the coverage matrix itself; the plan covers those requirements.

## Findings

| id | grade | claim | evidence |
|---|---|---|---|
| F1 | Blocking (Decision): affected action is Task 4's second acceptance check | Task 4 says `test_route_floor_guarantee_problems_catch_each_mutation` will fail if the new "launch prompt edited by hand" sentence is removed from claim.md. It will not. That test runs `paragraph.replace(limit, "", 1)` and asserts that problems are found. If the sentence is missing from claim.md, the replace changes nothing, `guarantee_problems` still reports the missing limit, and the assert passes. The test that does fail is `test_route_floor_guarantee_paragraph_is_honest`. The source has the same mistake. Fix: name `test_route_floor_guarantee_paragraph_is_honest` in the check. | Grounded: plan `/home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/tasks/to-do/TASK-WF-design-20261204-054924/TASK-WF-design-20261204-054924.md:69`; `/home/coder/workspaces/worktrees/IronClaude/issue-1108/tests/skills/test_issue_protocol.py:2572-2580`, `:2626-2635`; source `/home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/tasks/to-do/TASK-WF-design-20261204-054924/source.md:44` |
| F2 | Medium: | The new cli.py comment in Task 8 lists the refusals that come before the floor check as `input-missing`, `input-unreadable`, `ready-fields-missing` and the `--submit` `bad-level`. It leaves out `issue-dir-mismatch`, which `_check_issue_dir` raises first. That is the same kind of comment-versus-code mismatch that item 4 is meant to fix. Add it to the list, or drop the list. | Grounded: plan `.../TASK-WF-design-20261204-054924.md:100`; `/home/coder/workspaces/worktrees/IronClaude/issue-1108/src/superclaude/cli/issue_pipeline/cli.py:147-150`, `:243` |
| F3 | Medium: | Task 9 runs the item 2 regression gate plus `make sync-dev`, `make verify-sync` and `make lint`, but its only dependency is Task 8. If an executor schedules by dependencies instead of phase order, the gate could run before Tasks 2 to 7 finish. It would then miss their edits, and verify-sync would go stale afterwards. Fix: make Task 9 depend on Tasks 1 to 8. | Grounded: plan `.../TASK-WF-design-20261204-054924.md:111`, `:117-118`. [INFERRED] that the executor may ignore phase order. |
| F4 | Note: | The coverage matrix has no rows for enforce tests 2, 3 and 4 (missing `superclaude`, held chain stays `ok`, stage block exempts). Task 2 covers all three. | Grounded: source `:82-84`; `/home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/reflect/pre-design-20261204055304/artifacts/coverage-matrix.yaml:63-76` (only INF-009 and INF-010); plan `:42` |
| F5 | Note: | INF-009 is enforce test 1, but the matrix maps it to Task 1. The test is written in Task 2. | Grounded: `coverage-matrix.yaml:63-69`; plan `:42` |
| F6 | Note: | Several spec spans have no matrix row, though each is covered in substance by a task or a constraint: the "not checked" refusal (source `:66`, covered by Task 2); the H2 half of the contract change (`:74`, Task 3); "an agent started outside `launch` and `enforce`" (`:75`, Task 4); the bad-`--repo` order test (`:106`, Task 8); the step 4a test pins (`:110`, Task 5); "Stage nothing under `.claude/`" and "no installed primitive gains a `src/superclaude/` path" (`:137`, Constraints and Task 9) | Grounded: source lines as cited; `coverage-matrix.yaml:1-118` |
| F7 | Note: | The tier 1 card says four of the five unmatched rows are covered. In fact all five are: INF-004 by a Constraint (plan `:20`), INF-005 by Task 1, and INF-011, INF-015 and INF-016 by Task 9. | Grounded: plan `:20`, `:30`, `:113-118` |
| F8 | Note: | Task 3's check runs `test_issue_handoff_agreement.py` and `test_issue_protocol.py` but not `tests/skills/test_worker_contract.py`, which pins H2 text. Today's plan only adds text, so the pinned sentence survives. Adding that file to the run would close the gap. | Grounded: plan `:59`; `/home/coder/workspaces/worktrees/IronClaude/issue-1108/tests/skills/test_worker_contract.py:4789` |
| F9 | Note: | Enforce tests 3 (held chain is `ok`) and 4 (stage exemption) also pass against today's code, so they do not prove that `enforce` calls the check. Tests 1 and 2 do. Asserting a single `fake_orca.superclaude_calls()` entry, as the launch test does, would make test 4 meaningful. | Grounded: plan `:45`; `/home/coder/workspaces/worktrees/IronClaude/issue-1108/tests/skills/test_issue_orca_worktree.py:3431-3432`, `:3481-3491` |

## What I checked and found sound

- **Task 1:** `stale_prompt` and `route_floor_refusal` have no callers other than `cmd_enforce` and `cmd_launch` (`orca_worktree.py:2021`, `:2077`, `:2081`), so its first acceptance check is reachable.
- **Existing enforce tests still pass after Task 1:** the default fake `superclaude` exits 0 (`test_issue_orca_worktree.py:3498`).
- **Task 2:** every helper it names exists (`:1436`, `:1474`, `:1492`, `:2097`, `:2760`, `:3406-3418`, `path_without` at `:118`). It also correctly writes the stage line to both prompt copies, so the stale-prompt check does not fire first (see `:3485-3487`).
- **Task 8:** `not-a-repo` fails `_REPO` (`handoff.py:96`, `:158`), so `HELD` gives `bad-repo` and `NO_BRAINSTORM` gives `route-floor`. The "move the gate" mutation check holds.
- **Tasks 5, 6 and 7:** their target text exists as quoted (`claim.md:104`, `:106`, `:109`; `route_floor.py` hunk).
- **No mirrors:** there is no plugin copy of `claim.md`, `orca_worktree.py` or `WORKER-CONTRACT.md` to update.

`reviewer_model_self_report`: claude-gw-tier1a (Claude, Anthropic). Persona qa. Read-only, using Read, Grep and Glob; the codegraph index was stale, so it was not used. Confidence 0.85.

```yaml
calibration:
  calibrator_model_class: sonnet
  calibrator_diversity: full
  C: 0.88
  dimensions: {citation_grounding: 0.93, coverage_completeness: 0.88, deviation_clarity: 0.85, risk_surface: 0.82, actionability: 0.90}
```
