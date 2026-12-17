persona: qa
model_class: opus
model: claude-gw-tier1a

# Reviewer 2 (QA): pre-execution audit of the issue 790 tasklist

**Verdict: FAIL.** Four acceptance checks cannot pass as the plan writes them: F1, F2 and two of my own (N1, N2). Each needs a one-line wording fix. Coverage itself is complete: every spec item lands in a task.

Card checks: **F1 CONFIRMED**, **F2 CONFIRMED**, **F3 REFUTED**.

## Findings

Paths: `TASK.md` is `.dev/tasks/to-do/TASK-WF-design-20261201-063935/TASK-WF-design-20261201-063935.md`. `source.md` is the `source.md` in the same folder. `spec` is `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md`.

| id | grade | claim | evidence (file:line read) | consequence if uncorrected |
|---|---|---|---|---|
| F1 (card) | Blocking (decision): Task 1 acceptance check | CONFIRMED. Task 1 says T3 and T7 fail before any edit. Both pass. T3 checks that "Name issue" and "Fixes Acme" are absent without `--submit`, which is already true. T7 checks that the result block has exactly three lines, which is already true. The plan copied this from spec step B2, which has the same flaw. | TASK.md:39; source.md:178, :182, :208; launch-prompt.md:69-77 (no "Name issue" anywhere in :13-77) | Task 1 cannot pass as written, or the executor bends T3 and T7 so that they fail. |
| F2 (card) | Blocking (decision): Task 3 acceptance check | CONFIRMED. Task 3 says the only failures left in `tests/skills/` are the two write-verb classification tests. T17 also still fails, because the skill sentence it checks is only added in Task 5, which runs after Task 4. | TASK.md:67, :79-86; test_worker_contract.py:3639-3648 | Task 3 cannot pass as written. |
| F3 (card) | not a defect | REFUTED. Task 1's "zero failures" baseline is exactly the spec's check B1 ("all green before any edit"). The spec also says a step that finds the code different stops and reports. Task 10's "no test that passed in the baseline fails" sits next to "all six test files pass", so the two tasks do not contradict each other. The card's fix ("let Task 1 record the baseline as it is") would remove B1's green-baseline check. | source.md:207, :216; TASK.md:40, :145 | Applying the card's fix would weaken a spec check. Keep Task 1 as it is. |
| N1 | Blocking (decision): Task 6 acceptance check | Task 6 says every new test fails until the round code exists. Some T10 cases pass at once. Each T10 case that goes through the command line expects exit code 2. Before Task 9, `--round` and `--prior-pr` are unknown options, and the argument parser already exits with code 2 for any unknown option. So all the command-line cases pass early, whatever the round value. For the same reason, Task 9's "the flag part of T10 passes" is true even if Task 9 adds no flags. T14 and Task 9's third check still catch missing flags. | TASK.md:95, :98, :130; orca_worktree.py:2007-2016 (no `--round` today), :2034-2036 | Task 6 cannot pass as written. T10's command-line cases cannot detect whether the flags exist. |
| N2 | Blocking (decision): T1 anchor string, checked at Task 8 | One T1 anchor is written as the literal text "Run `/sc:pr-submit`", with a closing backtick straight after `pr-submit`. The rendered step reads "Run `/sc:pr-submit --monitor 3 ...`", so that exact text never appears. The backticks were code formatting inside the spec's markdown table. The plan turns them into a quoted literal string. | TASK.md:95, :119; launch-prompt.md:42; spec:152, :245 | A faithful T1 can never pass, so Task 8's "T1 passes" fails. Under the rule to stop and report rather than improvise, the run stalls at Task 8. |
| N3 | Medium | Task 8 says only "Update the docstring." The spec requires the docstring to say that a caller passes round 2 or more only after the person re-approves. It lists this sentence as the mitigation for the risk "round block rendered before re-approval". No acceptance check tests it. | TASK.md:116; spec:211, :300; source.md:156 (E4 says only "docstring") | The executor can drop the precondition and every check still passes. |
| N4 | Medium | Task 7 must update the template's header comment to name the `round` block (spec 4.1). None of Task 7's acceptance checks tests this. | TASK.md:105, :107-110; source.md:105; launch-prompt.md:1-11 | If the comment is not updated, nothing notices, and the comment still lists only the old blocks. |
| N5 | Medium | The coverage matrix only has rows for labelled items (D, E, T, B, C-1 to C-4). Requirement-bearing parts of the spec that have no label get no row: the validation rules and flag rules in 4.2 and 4.3, "no change to the keep logic" (3.2 item 4), the list of tests that must pass unedited, and the answer to each risk in section 9. I checked each one by hand: all land in Tasks 3, 8, 9, 10, 11 or the plan's Constraints. Two of them have no check that would notice if they were dropped: "no upper bound, no cap constant" for rounds (Task 8 states it but nothing tests it) and N3. Several matrix rows also point at the wrong task (D2 to 1, D3 to 11, E6 to 1, T8 to 7, T13 to 1, T15 to 3, B7 to 1). | source.md:124, :134-136, :195; TASK.md:116 | The 0.75 coverage figure is not reliable either way. A cap constant could be added without any test failing. |
| N6 | Note | Task 10 checks that dev-copy mirrors do not show as staged by running `git status --short -- src tests`. That command never lists `.claude/` paths, so it cannot see a mirror file either way. The risk is low: `.claude/` is gitignored and `make sync-dev` does not write the tracked `.claude/settings.json`. | TASK.md:144; source.md:212; Makefile:109-157 | The check proves nothing, but nothing is lost. |
| N7 | Note | The constraint "Edit only files under `src/superclaude/` and `tests/`" conflicts in wording with Tasks 1, 10 and 11, which write files into the task package's `./artifacts/` folder. | TASK.md:21, :36, :140 | A strict reader may hesitate. No change in behaviour. |

## What I checked and found no defect in

Coverage: every labelled item lands in at least one task (D1 to D6 in Tasks 1 to 3 and 5 to 10; E1 to E12 one-to-one onto Tasks 2 to 10; T1 to T18 all named in Tasks 1 and 6; B1 to B8 in Tasks 1 to 11; C-1 to C-4 in Tasks 1, 6 and 7; owner answers R2 and R7 in the Constraints; deferred items named in Task 11).

Order walk, outside F1, F2, N1, N2: after Task 1, T2, T4, T5, T6 and T17 fail because the text is missing and T18 passes. After Task 2, T6 passes; the contract line sits inside an unindented text fence so it can equal the prompt line exactly. After Task 3, the new submit text contains none of `gh issue`, `gh api`, `--fix`, so `test_r23_*` and `test_st12` stay green; step 1 is unchanged so `test_pr425` stays green. After Task 4, no new line matches the write-verb pattern beyond steps 4 and 5. After Task 7, prompts without round arguments stay byte-identical and the block list goes from 13 to 14. After Tasks 8 and 9, the six positional arguments of `_render` and the stage-refusal test still work; T14 has the fixtures it needs.

Pinned tests (part c): only two existing pins break, and both are updated (the classification table in Task 4 and the block list in Task 7). Other readers of `launch-prompt.md` read text that does not change. No plugin mirror of `launch-prompt.md` exists.

Not checked, because I run nothing: whether the five baseline files and `make lint` are green today.

## What would make it PASS

Four wording fixes in the tasklist, then run the plan: (1) Task 1: say that T3 and T7 pass at baseline (F1). (2) Task 3: add T17 to the failures expected after Task 3 (F2). (3) Task 6: say that T10's command-line cases pass early, and leave T14 to prove the flags exist (N1). (4) T1 anchor: write it as "Run `/sc:pr-submit" with no closing backtick (N2). Do not apply the card's F3 fix. N3 and N4 are worth a one-line acceptance check each, but they do not block.

confidence: 0.86

## Calibration (blind, Wave 3C)

```yaml
calibration:
  calibrator_model_class: sonnet
  calibrator_diversity: full
  dimensions: {citation_grounding: 0.93, coverage_completeness: 0.85, classification_clarity: 0.85, risk_surface: 0.85, actionability: 0.80}
  calibrated_confidence: 0.86
  self_reported_confidence: 0.86
  note: citations resolve; four concrete wording fixes; N5, N6, N7 have no replacement wording
```
