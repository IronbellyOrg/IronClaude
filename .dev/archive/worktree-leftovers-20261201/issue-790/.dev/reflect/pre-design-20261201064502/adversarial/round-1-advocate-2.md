# Round 1 advocate, Variant 2 (reviewer card 2, persona qa)

Paths: D = `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/adversarial/`. `TASK.md` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-063935/TASK-WF-design-20261201-063935.md`. `source.md` = same folder. `LP` = `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`. `ORCA` = `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`.

## Position summary

Both cards reach FAIL and agree on the core: F1, F2 and the pr-submit anchor (my N2, their F5) are real, and F3 is refuted. V2 is the better review because it walks the plan task by task and gives one-line wording fixes. V1 found one thing V2 missed (F4). My card holds up, with two corrections. N1 is overstated for Task 6 (T10 is one test and still fails as a whole). I grade F4 Blocking by the stated rule, even though V2 missed it. I keep N3 and N4 as Medium: V2 found them, V1 did not, and both are real gaps. N5 stays Medium on the matrix and the untested "no cap" rule.

## Steelman

V1's strongest argument is F4, and it is correct. TASK.md:65 says step 1 of the *rendered* `submit` block equals "the line at `launch-prompt.md` line 39 as committed". That committed line holds the placeholder `<R>` (LP:39: `gh pr list --repo <R> --head <branch> --state all`). Task 1 renders with `Acme/Widgets` (TASK.md:32), and `render_prompt` replaces `<R>` at the end (ORCA, per the plan's own description at TASK.md:116: "Keep the final replacement of `<N>` and `<R>`"). So the rendered string and the committed line can never be byte-equal as written. V2 read the same bullet and wrote "step 1 is unchanged so `test_pr425` stays green", which is true of the tests but skips the broken acceptance wording. V1 also says plainly that the plan does not require Task 5 before Task 3 (TASK.md:81 says "Depends on: Task 1" only), which is a true point about the dependency graph that V2 does not make. V1 also checks the keep logic (ORCA:893-905 fits a distinct round `--out`) and that no deferred work leaks into the plan. Both are real checks that V2 does not state.

## Strengths claimed

1. **Per-task state walk (C-018, U-011).** V2 states, for tasks 1 to 9, which tests pass or fail after each task. That is how it found F2 and N1. A deviation review that only opens cited ranges (V1) cannot find "this check is false at this task's turn".
2. **F1 traced to its root (U-015).** The plan copied the flaw from spec step B2 (source.md:208, "each fails on the missing text"). T3 asserts absence (source.md:178) and T7 asserts the three-line result block (source.md:182). LP:13-77 has no "Name issue", and LP:69-75 is three lines. Both pass at baseline, so Task 1's AC (TASK.md:39) is unsatisfiable. V2 names the cause, so the fix goes to the spec as well as to the plan.
3. **Concrete fixes (U-013, C-027).** V2 gives wording for F1, F2, N1 and N2. V1's consequence cells say "stop or change the tests" and "change the order or the list", and its own calibration flags them as vague. A fixer can apply V2's four lines without more thought.
4. **Right call on F3 with the reason (U-014).** V2 notes that the card's F3 fix would remove spec check B1 (source.md:207), and it cites the stop-and-report rule (source.md:216).
5. **Gaps that no check would notice (N3, N4, N5).** TASK.md:116 says only "Update the docstring", and TASK.md:107-110 does not test the header-comment update at TASK.md:105. "No upper bound and no cap constant" (TASK.md:116) has no test. V1's "no missing design deliverable" is true about presence but not about checkability.
6. **One grade scale.** Blocking, Medium and Note on one scale. V1 puts "Blocking (decision)" and "MEDIUM" on the same rows, and the calibrator flagged that mix.

## Weaknesses identified in the other card

- **C-002, S-004 (grade labels).** All four V1 rows are "Blocking (decision)" and "MEDIUM" at once. A reader cannot tell whether MEDIUM downgrades the block. V1's calibrated confidence dropped from 0.97 to 0.76 for this reason (C-025).
- **C-003, C-005, C-027, S-006 (no remediation).** V1 offers no wording and no "what would make it PASS" section. For F1 the consequence is "stop or change the tests", and changing the tests is the thing the plan must not allow. This is the opposite of what A-007 (stop, don't bend) needs.
- **C-018, X-001 (no state walk).** V1 says it "opened the cited ... parser ... Their cited definitions and ranges are usable" but never checks what is true at each task's turn. That is why V1 missed the N1 mechanism (X-002). ORCA:2007-2016 has no `--round`, and `build_parser` uses a plain `argparse.ArgumentParser` (ORCA:1994), so an unknown option exits 2 by itself. The "ranges are usable" claim is true and beside the point.
- **C-011, C-012, C-013, C-014, C-015, C-016 (not raised).** V1 does not raise N3 to N7. In particular its claim "No missing design deliverable" sits next to a matrix whose rows D2, D3, E6, T8, T13, T15 and B7 point at wrong tasks (X-003, C-013).
- **X-004 (F2's open-order argument).** V1 says order is open because Task 5 lists only "Depends on: Task 1". That is true, but it weakens nothing: Tasks are numbered 1 to 11 and the plan has no parallel marker, so numeric order is the reading, and under it F2 holds. V1 states both points but its consequence cell hedges ("the task order or the list ... must change").
- **S-007 (adherence summary).** "Drift: 3 task units" counts F1, F2, F5 as drift from the design, but F4 was a fourth row. The summary figure (8 of 11 adherent, 3 drift) does not match its own table of 4 findings. This is a minor inconsistency, not a grading error.

## Concessions

1. **F4 was missed (U-001, X-001).** I read TASK.md:65 and wrote "step 1 is unchanged", without checking that "rendered" versus "committed template line" differ by the `<R>` substitution. That is a genuine miss in a QA persona whose job is acceptance criteria.
2. **N1 is overstated for Task 6 (C-010).** T10 is one test (TASK.md:95). Its direct calls (`ValueError` expected) raise `TypeError` on the unknown keyword `round_no` before Task 8, so T10 as a whole still fails at Task 6. Task 6's AC ("all tests added here fail because the round block, arguments or flags do not exist") holds. What survives is narrower: the exit-2 cases of T10 pass for the wrong reason before Task 9 (source.md:185 says "exit 2 or `failed`, no file"; ORCA:2007-2016 has no `--round`, ORCA:2036 `parse_args` exits 2 on unknown options). So Task 9's AC "the flag part of T10 passes" cannot show the flags exist; T14 and Task 9's third AC still can. That is a weak-test finding, not an unsatisfiable check. I withdraw "Task 6 cannot pass as written".
3. **N5's matrix point rests on `artifacts/coverage-matrix.md`**, which is the plan's output, not the plan text. The wrong rows are real, but they do not change what an executor does.
4. **N6 and N7 add little.** They are Note-grade and have no replacement wording (calibrator note).
5. **I did not give an adherence summary** and did not use the deviation taxonomy. That is a format difference, not a content loss.

## Shared-assumption responses

- **A-001: QUALIFY.** Numeric order is the only workable reading, but TASK.md does not say so; Task 5 lists "Depends on: Task 1" only (TASK.md:81). I assumed it without stating it. Fix: add "run in numeric order" to the Constraints, or add Task 5 to Task 3's dependencies, or list T17 as expected to fail after Task 3.
- **A-002: ACCEPT.** An executor with no one to ask must read each acceptance bullet literally, and this is the right standard for a plan to be judged by. It supports F1, F2, F5/N2 and F4. I applied it to three and failed to apply it to F4.
- **A-004: QUALIFY.** True that neither card ran tests. But Task 1's AC (TASK.md:40) says "zero failures" with no instruction for a red baseline, and the stop rule is only in source.md:216. A red baseline would leave the executor to improvise. Fix: one line in Task 1, "if any baseline file fails, stop and report".
- **A-006: QUALIFY.** Line numbers hold only until an earlier task edits the same file. Task 2 adds a line to `common` after LP:22, so LP:39-42, cited by Task 3 as "lines 39-42", move down; Task 9's ORCA ranges (2007-2016, 892-914) move after Task 8 edits `render_prompt`. This is a hint to find by text, which Task 3 also gives ("Today's step 1"), so it does not break a check. TASK.md:65 uses `git show HEAD:` and so is safe, because the run makes no commit (TASK.md:26).
- **A-007: QUALIFY.** The assumption "an executor stops on an unsatisfiable check" is stated by me only through source.md:216, which TASK.md does not copy into its Constraints. V1 allows "change the tests" and I assumed stopping. Neither is guaranteed. That is why the four unsatisfiable checks are Blocking and why I propose copying the rule into the Constraints.
- **A-009: ACCEPT.** Each task's acceptance bullets must hold when that task ends. TASK.md:67 ("only failures left") is written as a state at Task 3's end, and F2 is a failure of exactly this. Without A-009 there is no F2.
- **A-010: QUALIFY.** TASK.md:67 says "the only failures left in `tests/skills/`" but the plan only baselines five files (TASK.md:36). `tests/skills/` holds other files. If any of them is red at baseline for an unrelated reason, the bullet is false. Fix: scope it to "in the five baseline files and the new file".
- **A-011: QUALIFY.** Spec fenced text (spec:152) and the table anchor (spec:245) disagree about the closing backtick, which is the root of N2/F5. Which of the two is normative is not stated; the plan chose the table and copied it as a literal. The fenced text is the one the constraints name ("Copy the fenced text byte for byte", TASK.md:20), so the anchor should follow it.

## Grading positions

Rule applied: Blocking only when correcting the text would change an acceptance check, a required behaviour or a named outcome, or a required deliverable is absent; wording only is Note.

| finding | my grade | reason |
|---|---|---|
| F1 (T3, T7 fail at baseline) | Blocking | Fixing it changes Task 1's acceptance check (TASK.md:39). V1 adds "MEDIUM" on the same row, which is a mixed label; the grade is Blocking alone. |
| F2 (T17 still fails after Task 3) | Blocking | The fix changes Task 3's acceptance check (TASK.md:67). Holds under numeric order; X-004 does not change the grade, only the choice of fix. |
| F4 (rendered step 1 vs template line) | Blocking | Correcting it changes the acceptance check at TASK.md:65 (compare templates, or substitute `<R>` on both sides). The risk is lower than F1, since a sensible executor would substitute, but the rule is on the text, so it is Blocking. I missed it. |
| F5 / N2 (anchor "Run `/sc:pr-submit`") | Blocking | The fix changes the anchor in T1, and T1 gates Task 8 (TASK.md:119). Both cards agree. |
| N1 (T10 CLI cases pass early) | Medium | After my concession the claim is that T10's exit-2 cases are not discriminating, not that Task 6 or Task 9 cannot pass. Correcting it adds a note or a check; no named outcome fails. V2's original grade of Blocking was too high. |
| N3 (docstring precondition untested) | Medium | The spec requires the sentence (spec:211, :300), but no acceptance check would fail if it is dropped. Adding the check is a new check, not a repair of a broken one, and the behaviour is still delivered by the task text. |
| N4 (header comment untested) | Note | TASK.md:105 says to update it; only the check is missing. The wording in the plan is correct and the result is cosmetic. I would not put it above Note, and I lower my own Medium here. |
| N5 (matrix rows wrong; "no cap" untested) | Medium | The matrix rows are in a derived artifact and do not change a task; the untested "no cap constant" (TASK.md:116) is the same class as N3. |
| X-001 (is Task 3 sound apart from F2?) | V1 right | Task 3 has two defects, F2 and F4. V2's "tests stay green" is true and incomplete. |
| X-002 (parser side usable?) | Both partly right | V1's ranges are usable; V2's mechanism is true; V2's conclusion is overstated (see N1). |
| X-003 (coverage figure trustworthy?) | V2 right, different scope | V1 judges deliverables, V2 judges the matrix; both are true. V2's point is the one that matters for the 0.75 figure. |
| X-004 (order fixed?) | V2's reading, V1's fact | Task 5 does not depend on Task 3 (V1 true); the plan is numbered (V2's reading). The plan should say it. |
| N6, N7 | Note | Wording only, no check changes. |
| F3 | Not a defect | Both cards agree. |
