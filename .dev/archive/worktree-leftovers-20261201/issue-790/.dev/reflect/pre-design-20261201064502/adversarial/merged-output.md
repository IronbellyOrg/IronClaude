<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (reviewer 2, qa lens, opus class, model claude-gw-tier1a) -->
<!-- Merge date: 2026-12-01 -->

<!-- Source: Base (original, modified) - verdict line replaced per Change #17; counts line added per Change #16 -->
**Verdict: FAIL.** Four acceptance checks cannot pass as the plan writes them (F1, F2, F4, F5); each needs a one-line wording fix, listed below.

finding_counts: {blocking: 4, medium: 8, note: 3}

# Pre-execution audit of the issue 790 tasklist (merged review card)

<!-- Source: Base (original, modified) - Card checks line extended with F4 and F5 per Changes #1, #4 and #17 -->
Card checks: **F1 CONFIRMED**, **F2 CONFIRMED**, **F3 REFUTED**, **F4 CONFIRMED**, **F5 CONFIRMED.**

Coverage itself is complete: every spec item lands in a task.

<!-- Source: Base (original, modified) - one grading scheme added per Change #16 -->
Grading scheme (one scale, no other severity word). Blocking (decision|missing|safety) means correcting the text changes an acceptance check, a required behaviour or a named outcome, or a required deliverable is absent. Medium means a check is missing, weak or fragile, but no named outcome fails. Note means wording only. All four Blocking rows are `decision`: the plan needs a wording decision, and nothing is missing or unsafe. F3 is refuted and is not counted. R-1 is a named risk, not a finding, and is not counted.

## Findings

<!-- Source: Base (original) - path key -->
Paths: `TASK` is `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-063935/TASK-WF-design-20261201-063935.md`. `source.md` is `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-063935/source.md`. `spec` is `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md`. `LP` is `/home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`. `ORCA` is `/home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`. `MATRIX` is `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/artifacts/coverage-matrix.md`. A citation such as `TASK:39` means line 39 of that file.

<!-- Source: Base (original, modified) - F1 consequence replaced per Change #2 -->
<!-- Source: Base (original, modified) - F2 fix text replaced per Change #3 -->
<!-- Source: Incorporated from card 1 finding F4 per Change #1 -->
<!-- Source: Base (original, modified) - N2 merged with card 1 finding F5 and renamed F5 per Change #4 -->
<!-- Source: Base (original, modified) - N1 restructured: Blocking changed to Medium, claim narrowed, per Change #5 -->
<!-- Source: Base (original, modified) - N3 gets replacement wording per Change #6 -->
<!-- Source: Base (original, modified) - N4 regraded Medium to Note per Change #7 -->
<!-- Source: Base (original, modified) - N5 row list corrected and no-cap check added per Change #8 -->
<!-- Source: Base (original) - N6 -->
<!-- Source: Base (original) - N7 -->
<!-- Source: Incorporated from invariant probe INV-011 and INV-012 per Change #9, evidence verified against TASK and LP -->
<!-- Source: Incorporated from invariant probe INV-003 per Change #10 -->
<!-- Source: Incorporated from invariant probe INV-004 per Change #11 -->
<!-- Source: Incorporated from invariant probe INV-006 per Change #12 -->
<!-- Source: Incorporated from invariant probe INV-018 per Change #13 -->
| id | grade | claim | evidence (file:line read) | consequence if uncorrected |
|---|---|---|---|---|
| F1 | Blocking (decision) | Task 1 acceptance check. Task 1 says T3 and T7 fail before any edit. Both pass. T3 checks that "Name issue" and "Fixes Acme" are absent without `--submit`, which is already true. T7 checks that the result block has exactly three lines, which is already true. The plan copied this from spec step B2, which has the same flaw. | TASK:39; source.md:178, :182, :208; LP:69-77 (no "Name issue" anywhere in LP:13-77) | Task 1 cannot pass as written, or the executor bends T3 and T7 so that they fail. Fix: replace the first acceptance bullet of Task 1 by the wording under F1 below. A rebuild of the plan from the spec step B2 (source.md:208) repeats the flaw; that spec edit is outside the plan and is not on the PASS list. |
| F2 | Blocking (decision) | Task 3 acceptance check. Task 3 says the only failures left in `tests/skills/` are the two write-verb classification tests. T17 also still fails, because the skill sentence it checks is added only in Task 5, which runs after Task 4. Task 5 says `Depends on: Task 1` only, so the claim holds only when tasks run in numeric order, and the plan never says so. The last bullet also says "the only failures left in `tests/skills/`" while only five files are baselined. | TASK:34, :36, :67, :79-86; test_worker_contract.py:3639-3648 | Task 3 cannot pass as written. Fix: replace the last bullet of Task 3 and add the numeric-order bullet to the Constraints, both quoted under F2 below. |
| F4 | Blocking (decision) | Task 3 compares a rendered step 1 with the raw template line. TASK:65 says step 1 of the rendered `submit` block equals "the line at `launch-prompt.md` line 39 as committed". LP:39 holds `<R>` and `<branch>`, and `render_prompt` replaces `<R>`. TASK:32 renders with `302` and `Acme/Widgets`. A rendered line cannot equal the committed template line. | TASK:32, :61, :65, :116; LP:39; ORCA:889 | Task 3 fails its byte-equality check although step 1 is preserved correctly; the plan stalls at Task 3 even after F2 is fixed. Fix: replace TASK:65 by the wording under F4 below. |
| F5 | Blocking (decision) | Task 6, T1 anchor, checked at Task 8. The eighth T1 anchor is written as the literal text "Run `/sc:pr-submit`", with a closing backtick straight after `pr-submit`. The rendered step reads "Run `/sc:pr-submit --monitor 3 --head <branch> ..." inside one code span, so the anchor text never appears. The backticks were code formatting inside the spec's markdown table, and the plan turned them into a quoted literal. | TASK:61, :95, :119; LP:42; spec:152, :245 | A faithful T1 can never pass, so Task 8's "T1 passes" fails and the run stalls at Task 8. The spec line spec:245 carries the same flaw (outside the plan, not on the PASS list). Fix: replace the eighth anchor in TASK:95 by the wording under F5 below. |
| N1 | Medium | Task 6 and Task 9 check wording. Some T10 command-line cases pass at once, because argparse exits 2 for an unknown option; T10 as a whole still fails until Task 8. Each T10 case that goes through the command line expects exit code 2, and before Task 9 `--round` and `--prior-pr` are unknown options. T10's direct calls raise `TypeError` on the unknown keywords `round_no` and `prior_prs` before Task 8, and `pytest.raises(ValueError)` does not catch that, so T10 fails as one test and Task 6's bullet at TASK:98 holds. Task 9's "the flag part of T10 passes" is weak evidence, because the exit-2 cases pass even if Task 9 adds no flags. T14 and Task 9's third check still catch missing flags. If the executor writes T10 as parametrised cases, the Task 6 bullet at TASK:98 becomes false. | TASK:95, :98, :130; ORCA:1993-2016, :2036 (plain `argparse.ArgumentParser`, no `--round` today) | The check at TASK:130 cannot show that the flags exist. Recommended fix: the Task 6 bullet and the Task 9 clause under N1 below. |
| N3 | Medium | Task 8 says only "Update the docstring." The spec requires the docstring to say that a caller passes round 2 or more only after the person re-approves. The spec lists this sentence as the mitigation for the risk "round block rendered before re-approval". No acceptance check tests it, so a reviewer can drop the sentence and every bullet stays green. | TASK:116, :118-121; spec:211, :300; source.md:156 (E4 says only "docstring") | The executor can drop the precondition and every check still passes. Recommended fix: the Task 8 bullet under N3 below. |
| N4 | Note | Task 7 must update the template's header comment to name the `round` block (spec 4.1). TASK:105 already says so, so nothing required is absent; none of Task 7's acceptance checks tests it. | TASK:105, :107-110; source.md:105; LP:1-11 | If the comment is not updated, nothing notices, and the comment still lists only the old blocks. Recommended fix: the Task 7 bullet under N4 below (shared with N12). |
| N5 | Medium | The coverage matrix only has rows for labelled items (D, E, T, B, C-1 to C-4). Requirement-bearing parts of the spec with no label get no row: the validation and flag rules in 4.2 and 4.3, "no change to the keep logic" (3.2 item 4), the list of tests that must pass unedited, and the answer to each risk in section 9. I checked each one by hand: all land in Tasks 3, 8, 9, 10, 11 or the plan's Constraints. Seven matrix rows point at the wrong task: D2 (row INF-002) says Task 1, the contract line is Task 2; D3 (INF-003) says Task 11, the skill sentence is Task 5; E6 (INF-016) says Task 1, should be Task 2; T8 (INF-030) says Task 7, the test is written in Task 6; T13 (INF-035) says Task 1, should be Task 6; T15 (INF-037) says Task 3, should be Task 6; B7 (INF-047) says Task 1, should be Task 10. Twelve rows show no task at all (D5, C-1 to C-4, T2, T7, T9, T12, B3, B4, B5); matched by hand they land in Tasks 1, 3 to 10. Two rules have no check that would notice if they were dropped: "no upper bound and no cap constant" for rounds (TASK:116 states it, nothing tests it) and N3. The spec's hostile list also has a "numeric string with a space" case that TASK:95 omits. | MATRIX rows INF-002, INF-003, INF-016, INF-030, INF-035, INF-037, INF-047; source.md:124, :134-136, :195; TASK:95, :116; spec:207 | The 0.75 coverage figure (quoted from the reflect run; not re-derived here) is not reliable either way. A cap constant could be added without any test failing. The matrix is a script output of the reflect run, not a file of the plan package, so the correction belongs to this card and not to a plan edit. Recommended fix: the Task 6 sentence under N5 below. |
| N6 | Note | Task 10 checks that dev-copy mirrors do not show as staged by running `git status --short -- src tests`. That command never lists `.claude/` paths, so it cannot see a mirror file either way. The risk is low: `.claude/` is gitignored and `make sync-dev` does not write the tracked `.claude/settings.json`. | TASK:144; source.md:212; Makefile:109-157 | The check proves nothing, but nothing is lost. |
| N7 | Note | The constraint "Edit only files under `src/superclaude/` and `tests/`" conflicts in wording with Tasks 1, 10 and 11, which write files into the task package's `./artifacts/` folder. | TASK:21, :36, :140 | A strict reader may hesitate. No change in behaviour. |
| N8 | Medium | Line numbers cited by later tasks go stale. Task 2 inserts the `Secrets:` line plus its blank separator after line 22 of LP (two lines), so every LP line from 23 down moves by two. Task 3 ("lines 39-42; the opening paragraph at line 37", TASK:61) is the only task that acts on LP numbers after Task 2. After Task 2 the four steps sit at lines 41-44 and the opening paragraph at line 39; replacing "lines 39-42" by number would delete the opening paragraph and leave old steps 3 and 4 doubled. The same defect exists elsewhere: Task 7 adds `"round"` to `LAUNCH_BLOCKS` (lines 295-309), so Task 8's citations of `_render` (line 331) and the stage-refusal test (lines 391-396) are off by one; Task 8 adds lines inside `render_prompt`, so Task 9's citations of `orca_worktree.py` (lines 892-914, 893-905, 912-913, 2007-2016) move. Safe citations: TASK:65 reads the committed copy through `git show HEAD:`; TASK:23 (line 27) and TASK:24 (line 39 "today") describe the file as committed; Task 7's "lines 1-11" (TASK:105) lie above the insertion. | TASK:23, :24, :61, :65, :105; LP:1-11, :22, :39-42 | Stale numbers can mislead Tasks 3, 8 and 9. Every citation also carries a function or test name, so the defect is recoverable and the tests would catch a wrong deletion. Medium because correcting the text changes no acceptance check. Recommended fix: the Constraints bullet under N8 below. |
| N9 | Medium | The Task 1 baseline log cannot support Task 10's comparison. TASK:36 saves only "the summary lines" of `uv run pytest -q` over five files; TASK:40 wants "the result of each of the five files" (one combined run gives one summary); TASK:145 requires that "no test that passed in `./artifacts/t1-baseline.log` fails". `pyproject.toml:112-113` sets `addopts` with `-v`, so `-q` cancels it and no test ids are printed. The validator's re-grep finds skip decorators in `test_closeout_protocol.py` (1) and `test_issue_orca_worktree.py` (3) and a runtime `pytest.skip` call in `test_issue_orca_worktree.py` and `test_issue_protocol.py`, so a passed-to-skipped shift cannot be seen from totals. | TASK:36, :40, :145; pyproject.toml:112-113 | The check is satisfiable only if the executor improvises a per-test log; no named outcome fails. Recommended fix: the two edits under N9 below. |
| N10 | Medium | "Byte-identical to its render before this task" has no reference value. TASK:110 (Task 7) and TASK:120 (Task 8) compare a render with "its render before this task" (TASK:110) and "the text it returned before this task" (TASK:120). `git show HEAD:` is not that state, because Task 2 and Task 3 have already changed the template; nothing in Tasks 1 to 6 saves a render; the only artifact is the summary log (TASK:36). Same class as F4 (a check with no reference value), but satisfiable if the executor snapshots before editing. | TASK:36, :110, :120 | The two byte-identical checks are vacuous unless the executor improvises a snapshot. Recommended fix: the sentence for Tasks 7 and 8 under N10 below. |
| N11 | Medium | The plan has no rule for an unsatisfiable check. A case-insensitive search of TASK for "stop" finds nothing; TASK:140 only says "Report any failure that is not caused by this plan"; there is no stop-and-report sentence in the Constraints (TASK:17-26); the rule exists only at source.md:216. TASK:143 requires `make verify-sync` and `make lint` to exit 0 while TASK:140 says to report failures not caused by the plan and not to fix unrelated files. A red unrelated lint, or a red Task 1 baseline (TASK:40 "zero failures"), leaves "stop or bend the test" open. | TASK:17-26, :40, :140, :143, :151; source.md:216 | Whether a run stalls or bends a test depends on a rule outside the plan. Medium: the fix adds a rule and changes no check. Recommended fix: the Constraints bullet under N11 below. |
| N12 | Medium | The header-comment update can break T16. T16 asserts `<ROUND>` and `<PRS>` occur "in the template only inside `block:round`" (spec:260). Task 7 also rewrites the header comment (TASK:105), and that comment already documents the slots `<N>` and `<R>` (LP:8). TASK:23 allows `<ROUND>` and `<PRS>` "inside the `round` block only". If the update names the new slots in the comment, T16 fails at Task 8, and no bullet says the comment must not hold them. | spec:260; TASK:23, :105; LP:8 | The Constraints sentence already forbids it, so a careful executor avoids it; no named outcome fails by the plan's own text. Recommended fix: the Task 7 bullet under N4 below (shared with N4). |

<!-- Source: Base (original, modified) - F3 moved out of the table so that every table row is graded; evidence from both cards per Change #16 -->
### F3: REFUTED (not a defect, not counted)

Task 1's "zero failures" baseline (TASK:40) is exactly spec check B1, "all green before any edit" (source.md:207). The spec also says a step that finds the code different stops and reports (source.md:216). Task 10's "no test that passed in the baseline fails" (TASK:145) sits next to "all six test files pass", so the two tasks do not contradict each other. The card's proposed fix ("let Task 1 record the baseline as it is") would remove check B1's green-baseline requirement. Do not apply it. Keep Task 1 as it is.

## Replacement wording

<!-- Source: Base (original, modified) - replacement wording section added per Changes #1 to #13 -->
Each wording below was checked for truth at the end of its own task and for balanced backticks. Quoted text is exact.

### F1: Task 1, first acceptance bullet (TASK:39), replace by

<!-- Source: Incorporated from Round 2 advocate wording per Change #2 -->
```text
- `tests/skills/test_launch_prompt_handoff.py` exists; T2, T4, T5, T6 and T17 fail because the sentence or line is absent (not on an import or loader error); T3, T7 and T18 pass before any edit and must still pass after Task 3.
```

True at the end of Task 1 (no source edit yet). T4 needs the gate step, T5 the force clause, T6 the `Secrets:` line and T17 the skill sentence, all absent before any edit.

### F2: Task 3, last acceptance bullet (TASK:67), replace by

<!-- Source: Incorporated from Round 2 advocate wording per Change #3 -->
```text
- Among the five baseline files of Task 1 and `tests/skills/test_launch_prompt_handoff.py`, the only failing tests after this task are the two write-verb classification tests of `tests/skills/test_worker_contract.py` (fixed by Task 4) and T17 (fixed by Task 5).
```

New last bullet of the Constraints section (after TASK:26):

```text
- Run the tasks in numeric order. A `Depends on:` line names only the minimum a task needs, not the order.
```

Checked: after Task 3 under numeric order T2 to T5 and T7 pass (T6 since Task 2), T17 fails, and the two tests at `test_worker_contract.py:3639-3648` fail on the renumbered keys. The alternative of moving Task 5 before Task 3 changes the plan's shape for no gain and is not applied.

### F4: Task 3, second acceptance bullet (TASK:65), replace by

<!-- Source: Incorporated from card 1 finding F4 per Change #1 -->
```text
- The first numbered line of the `submit` block of `launch-prompt.md` equals the first numbered line of the `submit` block of the committed copy (`git show HEAD:src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`; line 39 of that copy), byte for byte; and step 1 of a prompt rendered with `<R>` set to `Acme/Widgets` equals that committed line with `<R>` replaced by `Acme/Widgets`.
```

Checked: true at the end of Task 3 (step 1 is unchanged, TASK:24 and :61; no `<N>` in step 1, so replacing `<R>` alone is enough; `<branch>` stays literal in the render). HEAD is the baseline because the run makes no commit (TASK:26). Optional, not required for PASS: in Task 6 say that T15 builds its expected step 1 from the committed line with `<R>` replaced.

### F5: Task 6, eighth T1 anchor (TASK:95), replace the anchor by

<!-- Source: Base (original, modified) - N2 wording replaced by balanced form per Change #4 -->
```text
the eighth anchor (the word Run, a space, one backtick character, then `/sc:pr-submit --monitor 3`, with no closing backtick after the 3)
```

Checked: the substring occurs once in a `full` + `submit` + `plan` + round 2 render (the `round` block holds no `/sc:pr-submit`, TASK:105; the `common` and `full` blocks do not hold it; the `worktree` block is not rendered at level full). It pins the argument as well as the command. Spelling the backtick out keeps the plan's own markdown code spans balanced; the simpler form "Run `/sc:pr-submit" with no closing backtick would leave one backtick unbalanced.

### N1: new last bullet of Task 6's acceptance criteria (after TASK:99)

<!-- Source: Incorporated from Round 2 advocate wording per Change #5 -->
```text
- T10 is written as one test function, so it fails as a whole at this task: its direct calls raise `TypeError` on the unknown keywords. Its exit-2 command-line cases already pass, because argparse rejects the unknown `--round` and `--prior-pr`; T14 is the check that shows the flags exist.
```

Clause appended to Task 9's first bullet (TASK:130): "(the exit-2 part already passes before this task; the refusal part and T14 are what show that the flags exist)".

### N3: new bullet for Task 8's acceptance criteria (after TASK:121)

<!-- Source: Incorporated from Round 2 advocate wording per Change #6 -->
```text
- The docstring of `render_prompt` states that a caller passes `round_no` of 2 or more only after the person has re-approved (the "Re-approval" paragraph of the spec).
```

The section number is not cited, because line 211 of the spec sits under the round-block section and is cited inconsistently as 4.2 and 6.

### N4 and N12: new bullet for Task 7's acceptance criteria

<!-- Source: Base (original, modified) - N4 wording shared with N12 per Changes #7 and #13 -->
```text
- The header comment of `launch-prompt.md` names the `round` block and holds neither `<ROUND>` nor `<PRS>`.
```

### N5: one added sentence in Task 6, in the T11 clause of TASK:95

<!-- Source: Incorporated from Round 2 advocate wording per Change #8 -->
```text
T11 also renders `--round 50` with prior pull requests 21 and 15, so that a hidden cap constant fails a test.
```

Optional, same row: add the space case to T10's list. Neither edit is on the PASS list.

### N8: new Constraints bullet

<!-- Source: Incorporated from Round 2 advocate wording per Change #9 -->
```text
- Every line number in this plan is a line of the file as it is committed before Task 1. Once an earlier task has edited the same file, find the text, not the number: Task 2 moves the lines of `launch-prompt.md` below line 22 down by two, Task 7 moves the lines of `tests/skills/test_issue_protocol.py` below line 309 down by one, and Task 8 moves the lines of `orca_worktree.py` below line 853.
```

### N9: replace the sentence of Task 1's text that starts "Before any source edit" (TASK:36), and edit TASK:145

<!-- Source: Incorporated from invariant probe INV-003 per Change #10 -->
```text
Before any source edit, run `uv run pytest -q -rA` on each of those five files separately, and save for each file the list of test ids with their outcome (passed or skipped) to `./artifacts/t1-baseline.log`.
```

In TASK:145, "no test that passed in `./artifacts/t1-baseline.log` fails" becomes "no test id that passed in `./artifacts/t1-baseline.log` fails or is skipped". `-rA` is a standard pytest option; the executor confirms with `uv run pytest --help` before relying on it.

### N10: one sentence at the start of Task 7's text and of Task 8's text

<!-- Source: Incorporated from invariant probe INV-004 per Change #11 -->
```text
Before editing, render the prompts of the Task 2 matrix (levels `worktree` and `full`, with and without `--submit`, no stage and each stage in `STAGES`) and save them to `./artifacts/t7-before-render.txt`; the last bullet compares against that file.
```

In Task 8 use `./artifacts/t8-before-render.txt` and "the second bullet".

### N11: new Constraints bullet

<!-- Source: Incorporated from invariant probe INV-006 per Change #12 -->
```text
- If an acceptance check cannot be met without changing what a test asserts, or a baseline file or `make lint` is already red for a reason this plan did not cause, stop and report it in `./artifacts/`; never weaken a test to make a check pass.
```

## What I checked and found no defect in

<!-- Source: Base (original, modified) - two verified checks appended per Change #15 -->
Coverage: every labelled item lands in at least one task (D1 to D6 in Tasks 1 to 3 and 5 to 10; E1 to E12 one-to-one onto Tasks 2 to 10; T1 to T18 all named in Tasks 1 and 6; B1 to B8 in Tasks 1 to 11; C-1 to C-4 in Tasks 1, 6 and 7; owner answers R2 and R7 in the Constraints; deferred items named in Task 11).

Order walk, outside F1, F2, F4, F5 and N1: after Task 1, T2, T4, T5, T6 and T17 fail because the text is missing and T18 passes. After Task 2, T6 passes; the contract line sits inside an unindented text fence so it can equal the prompt line exactly. After Task 3, the new submit text contains none of `gh issue`, `gh api`, `--fix`, so `test_r23_*` and `test_st12` stay green; step 1 is unchanged so `test_pr425` stays green. After Task 4, no new line matches the write-verb pattern beyond steps 4 and 5. After Task 7, prompts without round arguments stay byte-identical and the block list goes from 13 to 14. After Tasks 8 and 9, the six positional arguments of `_render` and the stage-refusal test still work; T14 has the fixtures it needs.

Pinned tests (part c): only two existing pins break, and both are updated (the classification table in Task 4 and the block list in Task 7). Other readers of `launch-prompt.md` read text that does not change. No plugin mirror of `launch-prompt.md` exists. The keep logic of `cmd_prompt` checks the `--out` file (`Path(args.out).is_file()` at ORCA:903, cited by the spec at spec:214), so a distinct `--out` per round fits it with no change; TASK:25 leaves the keep logic untouched. The deferred items (round-launch loop, cap, gate field, brief head, closeout audit) appear only in Task 11's PR body (TASK:151), not as work.

Not checked, because I run nothing: whether the five baseline files and `make lint` are green today.

## Residual risks

<!-- Source: Incorporated from invariant probe INV-022 per Change #14 -->
- **R-1 (named risk, not counted).** The claim "the Blocking rewordings make the plan executable" has four falsifiers left: N10 (no reference render), N11 (no stop rule; TASK:140 against :143), N9 (TASK:145 cannot be evaluated from summary lines) and N12 (T16 against the header comment). After the five PASS edits the plan runs, but an executor must improvise around N9 to N12 and around the untested rules of N3 and N5.
- Eight lower-severity findings of the invariant probe are listed in the probe file (see Evidence). Two are folded in here (the stale line numbers into N8, the no-cap rule into N5); the other six are not folded.

## What would make it PASS

<!-- Source: Base (original, modified) - list replaced by the five-edit list per Change #17 -->
Five edits to the plan text remove every Blocking row. Then run the plan.

1. Task 1, first acceptance bullet (TASK:39): the wording under F1 (finding F1).
2. Task 3, last acceptance bullet (TASK:67): the wording under F2 (finding F2).
3. Constraints: add the numeric-order bullet under F2 (finding F2; the F2 wording holds only under that order).
4. Task 3, second acceptance bullet (TASK:65): the wording under F4 (finding F4).
5. Task 6, eighth T1 anchor (TASK:95): the wording under F5 (finding F5).

Everything else (N1, N3, N5, N8 to N12 and the Notes) is Medium or Note and does not block. The Medium wordings are recommended, in the order N11, N8, N9, N10, N12, N1, N3, N5, N4. Do not apply the F3 fix.

<!-- Source: Base (original, modified) - confidence value left to the calibration step per Change #16 -->
confidence: to be set by the calibration step (neither earlier self-reported value is carried)

## Evidence

<!-- Source: Base (original, modified) - evidence list added; the only place that names the source cards and debate files -->
- Base card (reviewer 2, qa lens): `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/adversarial/variant-2-original.md`
- Other card (reviewer 1, analyzer lens; source of F4 and the F5 wording): `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/adversarial/variant-1-original.md`
- Debate files: `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/adversarial/round-2-advocate-1.md` and `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/adversarial/round-2-advocate-2.md` (replacement wordings, grading)
- Invariant probe (source of N8 to N12, R-1): `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/adversarial/invariant-probe.md`
- Diff analysis: `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/adversarial/diff-analysis.md`
- Refactoring plan: `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/adversarial/refactor-plan.md`
