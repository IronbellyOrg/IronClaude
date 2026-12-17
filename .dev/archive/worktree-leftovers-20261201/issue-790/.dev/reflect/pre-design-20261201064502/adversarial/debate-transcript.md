# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 (Round 1 statements, Round 2 rebuttals), plus Round 2.5 invariant probe
- Convergence achieved: 96.3% (52 of 54 points; both advocates name the same card or BOTH)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (card 1, analyzer lens; card 2, qa lens; both on the sonnet class in Mode A)
- Source files below are copied unchanged from the round files in this directory.


## Round 1: Advocate 1 Statement


Paths: `TASK.md` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-063935/TASK-WF-design-20261201-063935.md`. `LP` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`. All line numbers below were read in this run.

## Position summary

Card 1 is a FAIL verdict with four findings (F1, F2, F4, F5). All four are true on the files. Each one is a place where an acceptance check, as written, cannot be satisfied by a faithful executor, so each is Blocking under the rule. Card 2 shares F1, F2 and F5 (its N2). It adds useful material (order walk, N3, N4, N5, concrete fixes). It misses F4, and its N1 overstates. Card 2 wins on fix wording and on breadth. Card 1 wins on F4 and on keeping the verdict focused on checks that cannot pass. I concede that my grade labels were muddled (Blocking plus MEDIUM).

## Steelman

Card 2's strongest argument is its task-by-task state walk and its "What would make it PASS" section. The walk shows that, outside four defects, every other check holds at its turn. For example, the Task 2 contract line sits in an unindented text fence, so T6 can equal the prompt line. The walk also shows that `test_r23_*`, `test_st12` and `test_pr425` stay green after Task 3. It also gives the executor four one-line fixes, so a reader can act on the verdict. It correctly refuses my card's F3 fix: the Task 1 zero-failure baseline is spec check B1 (source.md:207), and TASK.md:40 matches it. Card 2 also spots that the plan states "no upper bound, no cap constant" (TASK.md:116) with no check, and that "Update the docstring" (TASK.md:116) drops the re-approval precondition. Those are real gaps that card 1 did not look for. Its N1 mechanism is also real: argparse exits 2 on an unknown option, so exit-2 CLI cases of T10 pass before Task 9.

## Strengths claimed

1. F4 is a true, checkable defect that card 2 missed. TASK.md:65 says the step 1 of the "rendered" submit block must equal "the line at `launch-prompt.md` line 39 as committed". LP:39 holds `<R>` and `<branch>`. Rendering replaces `<R>` (and `<N>`) with `Acme/Widgets`, so a byte comparison against the template text cannot pass. This is a check that fails even when the edit is right. That is exactly the "cannot pass as written" class.
2. F1 is grounded in three places. TASK.md:39 demands T3 and T7 fail. LP has no "Name issue" text, and the result block at LP:69-75 is already three lines. So both tests pass today.
3. F2 is grounded in order and file state. TASK.md:34 puts T17 in Task 1. TASK.md:83 puts the SKILL sentence in Task 5. TASK.md:67 says only two classification failures remain after Task 3.
4. F5 is grounded in a literal anchor. TASK.md:95 gives the anchor with a closing backtick right after `pr-submit`; LP:42 reads `/sc:pr-submit --monitor 3 ...` inside one code span. Task 8 requires T1 to pass (TASK.md:119).
5. I opened and cleared the coverage side. The verdict does not drown the four real defects in notes.
6. U-002: a distinct round `--out` fits the keep check, which I checked in the cited code range.

## Weaknesses identified in the other card

- [X-001, C-007, U-001] Card 2 reports "Task 3 ... step 1 is unchanged so `test_pr425` stays green" and never checks the Task 3 acceptance bullet at TASK.md:65. Its claim about tests is true. Its verdict on the plan's checks is incomplete, and its "four wording fixes" list would leave F4 in place. A plan fixed per card 2 would still stall at Task 3.
- [C-010, X-002] N1's headline, "Task 6 cannot pass", is overstated. T10 is one test (TASK.md:95). Its direct-call cases call `render_prompt` with `round_no` and `prior_prs` keywords before Task 8 exists. That raises `TypeError`, which `pytest.raises(ValueError)` does not catch, so T10 fails as a whole at Task 6. The AC at TASK.md:98 says "all tests added here fail because the round block, the arguments or the flags do not exist". That holds at test level. Only the claim at TASK.md:130 ("the flag part of T10 passes") is weak evidence, since it would pass without flags. That is a real but smaller point than "cannot pass".
- [C-018 vs scope] The state walk covers Tasks 1 to 9 but treats "step 1 is unchanged" as byte-equality of the AC. It did not test the AC literally, which is what A-002 requires of a pre-execution audit.
- [S-004] Card 2's grades are cleaner, but N3 to N5 as "Medium" with no rule for what Medium means shows no more principle than my own mixed labels.
- [C-013, X-003] N5's wrong matrix rows are in an artifacts file, not in the plan the cards review. They are useful, but they are not a failure of any acceptance check in TASK.md.
- [N6, N7] Both are Note-level and correctly so; nothing to dispute except that they pad the table beside real defects.
- [C-026] "Under stop-and-report the run stalls at Task 8" depends on a rule found only in source.md:216, not in the TASK.md Constraints (lines 17-26). So the stall claim depends on A-007, which the plan does not state.

## Concessions

1. My grade column mixes "Blocking (decision)" with a separate MEDIUM severity (the calibrator flagged this). The labels should be one scale.
2. My fixes for F1, F2 and F5 are vague ("stop or change the tests"; "change the order or the list"). Card 2's one-line fixes are better and I adopt them: say T3 and T7 pass at baseline; add T17 to the Task 3 expected failures; drop the closing backtick of the anchor.
3. I missed N3 (docstring precondition, TASK.md:116), N4 (header comment has no check, TASK.md:105 versus :107-110), the argparse mechanism of N1, and the no-cap constant being untested.
4. I did no per-task state walk. My "no defect" list is by area, not by turn.
5. My self-reported confidence 0.97 was too high (calibrated 0.76).
6. My F2 wording ("dependency list does not require Task 5 before Task 3") argues order is open; card 2 reads the order as numeric (X-004). The plan itself is silent (TASK.md:81 "Depends on: Task 1" only), so my point holds only as a plan gap, not as a defect.

## Shared-assumption responses

- A-001: QUALIFY - Numeric order is how an executor reads a numbered list, so F2 is real under it. But TASK.md:81 allows Task 5 right after Task 1, so the plan should state the order. F2's fix can be either "add T17 to expected failures" or "make Task 3 depend on Task 5".
- A-002: ACCEPT - A per-task check must be read literally; an executor cannot know which wording was loose. F4 and F5 depend on this, and it is the right standard for a pre-execution audit.
- A-004: QUALIFY - Neither card ran tests, so green is unproven. But Task 1 (TASK.md:36, :40) is itself the check, and the spec says to stop and report if the code differs (source.md:216). So the unknown is handled by the plan once the stop rule is applied.
- A-006: ACCEPT - Line numbers shift. Task 2 adds a line to the `common` block (before LP:39-42), so "line 39" and "lines 39-42" in Task 3 (TASK.md:61, :65) are off by one after Task 2. Task 8 edits `render_prompt` (lines 853-889), which moves `build_parser` (lines 2007-2016) used in Task 9. Task 3's own comparison against `git show HEAD:` is safe because nothing is committed. The text citations are therefore anchored by text, and the line numbers are hints only.
- A-007: QUALIFY - The stop rule exists in the spec (source.md:216) but not in the plan's Constraints. Card 2 assumes it applies. I did not assume bending the tests is allowed; I said the executor "must either stop or change the tests", which describes the two choices an unsatisfiable AC leaves. Adding the stop rule to Constraints is a cheap fix.
- A-009: ACCEPT - Task acceptance is stated per task (Task 3: "the only failures left"), so each bullet is read at the end of its own task. Otherwise F2 would not be a defect.
- A-010: QUALIFY - TASK.md:67 says "the only failures left in `tests/skills/`". Task 1 records a baseline for only five files, so other failures in the folder are not excluded. The AC is true only if the folder has no other red test. Fix with "in the five baseline files plus the new file".
- A-011: ACCEPT - Spec fenced text and spec table anchors can differ in formatting (the diff analysis reads spec:152 as one code span; the plan's anchor at TASK.md:95 cuts it at the closing backtick). That is the origin of F5. Checking each anchor against the fenced text is the right fix.

## Grading positions

Rule used: Blocking only when correcting the text would change an acceptance check, a required behaviour or a named outcome, or a required deliverable is absent; wording only is Note.

| finding | my grade | reason |
|---|---|---|
| F1 | Blocking | Correction changes the Task 1 acceptance check (TASK.md:39: T3 and T7 move from "fail" to "pass"). Both cards agree. My extra MEDIUM label should go. |
| F2 | Blocking | Correction changes the Task 3 acceptance check at TASK.md:67 (expected failures include T17) or the order. Both cards agree. |
| F4 | Blocking | Correction changes the Task 3 acceptance check at TASK.md:65 (compare template to template, or substitute both). Card 2 never raised it, so the disagreement is an omission. It would stall Task 3 under a literal reading. If one reads the AC loosely, a careful executor would apply the substitution, but the plan cannot rely on that (A-002). |
| F5 (= N2) | Blocking | Correction changes the T1 anchor text in Task 6 (TASK.md:95), which is an acceptance input for Task 8 (TASK.md:119). Both cards agree. |
| N1 | Medium | The mechanism is true (argparse exit 2 for unknown options), but T10 as a whole still fails at Task 6 because direct calls raise `TypeError`. The AC at TASK.md:98 therefore holds at test level. Only TASK.md:130 is weak. A wording fix to Task 9's AC is useful but the check is not unsatisfiable. Card 2's "Blocking" is too high. |
| N3 | Medium | The spec requires the re-approval sentence in the docstring (spec:211, :300 per card 2). A required content item is in the spec, which the plan says is normative, so the executor is bound. The plan omission lacks a check, not the deliverable. |
| N4 | Note | The header-comment update is stated in TASK.md:105. The missing check is a wording or verification gap, and nothing required is absent. |
| N5 | Medium | The no-cap rule is stated (TASK.md:116) but nothing tests it, and the matrix rows are in an artifact, not the plan. This is a coverage-confidence point, not a failing check. |

X-positions:

- X-001: Card 1 is right. F4 is a true acceptance-check defect; card 2's "tests stay green" does not address it. Net: card 2's PASS-fix list is incomplete without F4.
- X-002: Both partly right. Ranges I called usable are usable. N1's mechanism is true but its "cannot pass" conclusion is overstated (C-010). Grade Medium.
- X-003: Not a real contradiction. I judged deliverables; card 2 judged the matrix. Card 2 is right that matrix rows are wrong (C-013); I am right that no design deliverable is missing.
- X-004: Card 2 is right that F2 holds under numeric order. I am right that the plan does not fix the order (TASK.md:81). The honest statement is that the plan has an unstated order assumption (A-001), and the finding stands either way.

## Round 1: Advocate 2 Statement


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

## Round 2: Advocate 1 Rebuttal


Paths: `TASK.md` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-063935/TASK-WF-design-20261201-063935.md`. `LP` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`. `ORCA` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`. `spec` = `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md`. Lines below were read in this run.

## Responses to criticisms

1. Mixed grade labels (S-004, C-002, C-025). Conceded. "Blocking (decision)" plus "MEDIUM" on one row is two scales. The grade is Blocking alone. This costs my card clarity, not correctness: the four facts are true.
2. No remediation wording (S-006, C-003, C-005, C-027). Conceded in form. My consequence cells name the choices ("change the order or the list") but give no replacement text. Card 2's fixes are better. In "New evidence" I supply exact wording for every Blocking finding, including F4, which card 2's list leaves unfixed.
3. "Stop or change the tests" invites bending the tests. Partly conceded. It describes the two options an unsatisfiable check leaves; it does not endorse bending. But the stop rule lives only in source.md:216, and TASK.md Constraints (lines 17-26) do not copy it, so card 2's own "the run stalls under stop-and-report" (C-026) rests on a rule the executor may not see. Both cards need A-007 fixed in the plan.
4. No per-task state walk (C-018). Conceded. Card 2 is clearly better here. A walk is what finds F2. Counter: a walk that reads acceptance bullets by their effect and not by their letter missed F4 (TASK.md:65). A literal read of each bullet (A-002) found F4. The two methods are complementary.
5. Missed N3, N4, N5, N6, N7 and the argparse mechanism. Conceded. N3 (TASK.md:116 "Update the docstring", spec:211, :300) and the untested "no cap constant" are real gaps.
6. "No missing design deliverable" contradicts the wrong matrix rows (X-003). Not a contradiction. The matrix is `artifacts/coverage-matrix.md`, a derived file; I judged whether each deliverable lands in a task. Card 2 itself writes "Coverage itself is complete". The matrix defect is real but changes no task text.
7. Adherence summary does not match four rows (S-007). Rebutted. The summary counts task units, not findings. F1 is Task 1, F2 and F4 are both Task 3, F5 is Task 6. That is 3 Drift units out of 11 tasks (TASK.md has Tasks 1 to 11), 8 adherent. It matches the table.
8. F2 hedges on order (X-004). Partly conceded. Under numeric order F2 holds; TASK.md:81 gives Task 5 only "Depends on: Task 1", so the plan has an unstated order. The finding stands under both readings, and the plan should say which.
9. Confidence 0.97 too high (S-009, C-025). Conceded. Calibrated 0.76.

## Updated assessment of the other card

Card 2 is the stronger document. It has the state walk, concrete fixes, N3, N4, N5 and the correct reason F3 is refuted. Its two weaknesses are real and material: it missed F4 (a Blocking defect in Task 3, TASK.md:65) and its fix list would leave a plan that still stalls at Task 3; and N1 as Blocking was an overstatement, which card 2 itself withdrew in Round 1. Its "four checks cannot pass" count therefore is three real plus one overstated. N6 and N7 are true and harmless. Net: card 2 wins on remediation and breadth; card 1 wins on the single defect card 2 missed and on not over-grading.

## New evidence

### Fixes for each Blocking finding (both cards)

Whether a per-task check would fail means: whether executing the task as written, and then running its own acceptance bullet, gives a false bullet.

- F1 (Task 1, TASK.md:39). Replace the first bullet with: "`tests/skills/test_launch_prompt_handoff.py` exists; T2, T4, T5, T6 and T17 fail because the sentence or line is absent (not on an import or loader error); T3, T7 and T18 pass, because the behaviour they pin exists today." Check on the original text: FAILS. LP has no "Name issue" or "Fixes" (grep of LP returned nothing), and the result block at LP:69-75 holds exactly `outcome`, `artifacts`, `pull_request`. T3 (source.md:178) asserts absence, T7 (source.md:182) asserts three lines; both pass at baseline.
- F2 (Task 3, TASK.md:67). Replace the last bullet with: "The only failures left in `tests/skills/` are the two write-verb classification tests of `tests/skills/test_worker_contract.py` (fixed by Task 4) and T17 (fixed by Task 5)." Check on the original: FAILS under numeric order. T17 is created in Task 1 (TASK.md:34) and the sentence is added in Task 5 (TASK.md:83); Task 5 depends on Task 1 only (TASK.md:81), so moving Task 5 before Task 3 is the alternative fix. Optional second edit for A-010: say "in the five baseline files and the new file".
- F4 (Task 3, TASK.md:65). Replace with: "Step 1 of the `submit` block in `launch-prompt.md` equals line 39 of `git show HEAD:src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` byte for byte, and step 1 of a rendered `submit` prompt equals that line with `<R>` replaced by `Acme/Widgets`." Check on the original: FAILS if read literally. LP:39 holds `<R>` and `<branch>`; ORCA:889 replaces `<R>`. A rendered line cannot equal the committed template line. A tolerant executor might substitute, but the bullet does not say so, and card 2's fix list does not touch it.
- F5 / N2 (Task 6 anchor, TASK.md:95). Replace the anchor `"Run `/sc:pr-submit`"` with `"Run `/sc:pr-submit"` (no closing backtick). Check on the original: FAILS at Task 8. LP:42 reads ``Run `/sc:pr-submit --monitor 3 --head ...` `` inside one code span, so the substring with a closing backtick after `pr-submit` never occurs. Root cause is in the spec itself: spec:152 (fenced text) versus spec:245 (table anchor, same closing backtick). The spec table needs the same edit so a future build does not repeat it.
- Optional, closes A-007 for both cards: add to Constraints: "If an acceptance check cannot be met without changing a test's meaning, stop and report; do not weaken the test." (source.md:216 holds the rule today; TASK.md:17-26 does not.)

### N1 settled by reading the code

- ORCA:1993-2016: `build_parser` returns a plain `argparse.ArgumentParser`; the `prompt` subparser (ORCA:2007-2016) has `--template --level --submit --stage --number --repo --source --out`, no `--round`, no `--prior-pr`. `main` calls `parser.parse_args(argv)` (ORCA:2036). argparse puts an unrecognised option into the leftover list and `parse_args` then calls `error("unrecognized arguments: ...")`, which exits 2. `--round` and `--prior-pr` are not prefixes of any existing option (`--repo` and `--prior-pr`/`--round` share no prefix), so abbreviation matching does not rescue them.
- Before Task 8 (Tasks 6 and 7): direct calls of `render_prompt` with `round_no=` or `prior_prs=` raise `TypeError` (unexpected keyword), which `pytest.raises(ValueError)` does not catch, so the direct-call part of T10 fails. CLI cases that expect exit 2 pass for the wrong reason. If T10 is a single test function (TASK.md:95 names it once), T10 fails as a whole and Task 6's bullet at TASK.md:98 holds. If the executor writes T10 as parametrised cases, the CLI-only cases pass at Task 6 and the bullet "all tests added here fail" becomes false. So N1's Task 6 failure depends on a choice the plan leaves open. Conclusion: not unsatisfiable, but one sentence would close it.
- After Task 8, before Task 9: the direct-call part passes (matching TASK.md:119, which asks only for that part). The CLI exit-2 cases still pass by the same mechanism. Any CLI case expecting the `failed` JSON (source.md:185 allows "exit 2 or failed") fails until Task 9.
- After Task 9: the flags exist, exit-2 cases now pass for the right reason; TASK.md:130's "flag part of T10 passes" was already true before Task 9, so it proves nothing. T14 (`--round 2 --prior-pr 15`, TASK.md:95) and Task 9's third bullet are the discriminating checks: before Task 9 the CLI would exit 2 on them.
- Grade: Medium. Suggested wording for Task 6: "T10's direct-call cases fail on `TypeError`; its exit-2 command-line cases pass today because argparse rejects the unknown flags, and T14 is the check that proves the flags exist." Per-task check fails on the original: only if T10 is split into parametrised cases; as a single test it holds.

### Other facts checked

- LP:39-42 are the four submit steps; step 1 ends `--state all`; step 4 is the `/sc:pr-submit` line. Task 3 preserves step 1 byte-identical (TASK.md:24, :61) while its own bullet at :65 compares the wrong pair.
- cmd_prompt (ORCA:892-914) returns `failed` JSON on `ValueError` and exit via `emit`; keep check at :903 tests `Path(args.out).is_file()`, so a distinct `--out` passes it (my U-002 stands; card 2 did not state it).

## Per-point positions

| point ID | V1, V2 or BOTH | confidence | one-line reason |
|---|---|---|---|
| S-001 | BOTH | 60 | Different headers; card 2's check line is handy, card 1's metadata is harmless. |
| S-002 | V2 | 60 | Five clean columns beat eight columns with a muddled Severity. |
| S-003 | BOTH | 55 | Own F3 section versus a table row; both state it is not a defect. |
| S-004 | V2 | 80 | One grade scale; card 1 mixes Blocking with MEDIUM. |
| S-005 | V2 | 70 | Order walk and part (c) say more than six area bullets. |
| S-006 | V2 | 90 | A "what would make it PASS" section is plainly useful. |
| S-007 | V1 | 60 | Adherence summary is consistent (3 units, 4 findings) and fits the reflect format; low value. |
| S-008 | BOTH | 60 | Legend is tidier, full paths are unambiguous. |
| S-009 | V2 | 75 | Self and calibrated confidence agree; card 1's 0.97 was inflated. |
| S-010 | BOTH | 60 | Both disclose read-only limits. |
| S-011 | V2 | 60 | Tagging "(card)" versus own N-ids is clearer than skipping F3. |
| C-001 | V2 | 60 | Same finding; card 2 adds root cause in spec B2 (source.md:208). |
| C-002 | V2 | 75 | Blocking alone is the correct grade. |
| C-003 | V2 | 90 | "Say T3 and T7 pass at baseline" is a fix; "stop or change the tests" is not. |
| C-004 | BOTH | 60 | Both confirm F2; card 1 notes the Depends-on gap, card 2 cites the failing test lines. |
| C-005 | V2 | 75 | "Add T17 to the expected failures" is concrete; card 1 offers a choice without wording. |
| C-006 | V2 | 65 | Both refute F3; card 2 adds that the card's fix would weaken check B1. |
| C-007 | V1 | 95 | F4 is a real acceptance defect (TASK.md:65 against LP:39); card 2 missed it. |
| C-008 | BOTH | 65 | Same defect found by both; card 2 traces it to the spec table, card 1 to Task 3's preservation. |
| C-009 | V2 | 85 | argparse exit 2 on unknown options is true; only card 2 found it. |
| C-010 | V1 | 80 | "Task 6 cannot pass" is overstated; card 1's Medium is right. |
| C-011 | V2 | 85 | Docstring precondition has no check; only card 2 saw it. |
| C-012 | V2 | 70 | Header-comment update unchecked; true, Note-level. |
| C-013 | V2 | 80 | Wrong matrix rows verified in the artifact. |
| C-014 | V2 | 80 | "No cap constant" untested (TASK.md:116). |
| C-015 | V2 | 60 | The `git status` path filter cannot show `.claude/`; true, low risk. |
| C-016 | V2 | 55 | Constraint wording versus the artifacts folder; true, trivial. |
| C-017 | V2 | 60 | Same verdict with the matrix caveat. |
| C-018 | V2 | 95 | Task-by-task walk is the stronger method for pre-execution checks. |
| C-019 | V2 | 65 | Confirms only two pins break and no plugin mirror exists. |
| C-020 | BOTH | 70 | Both state 13 to 14. |
| C-021 | V1 | 70 | Only card 1 checks that a distinct `--out` fits the keep logic (ORCA:903). |
| C-022 | BOTH | 60 | Both note the deferred work stays out. |
| C-023 | V1 | 75 | Card 1's four are all real Blocking; card 2's set misses F4 and includes an overstated N1. |
| C-024 | V2 | 65 | "Drift" is an odd label for plan-internal defects; one scale is cleaner. |
| C-025 | V2 | 75 | Card 2's confidence matches its calibration. |
| C-026 | BOTH | 55 | Stall claim is plausible but rests on a rule not in TASK.md Constraints. |
| C-027 | V2 | 85 | Concrete one-line wording for four findings. |
| C-028 | BOTH | 60 | Both state their limits honestly. |
| X-001 | V1 | 90 | Task 3 has a second defect (F4) that card 2 missed. |
| X-002 | BOTH | 55 | Card 1's ranges are usable and Medium is right; card 2's mechanism is true but conclusion overstated. |
| X-003 | V2 | 60 | The matrix rows are wrong; card 1's deliverable claim is also true, different scope. |
| X-004 | V1 | 60 | Card 1 states the order is not fixed by Depends-on (TASK.md:81); card 2 assumes numeric. |
| A-001 | V1 | 60 | Card 1 flags the unstated order; card 2 uses it silently. |
| A-002 | V1 | 70 | Card 1 applied literal reading to F4; card 2 applied it to three and not F4. |
| A-003 | BOTH | 80 | Stated in the plan; both agree. |
| A-004 | BOTH | 60 | Both disclose that baselines were not run. |
| A-005 | BOTH | 80 | Spec table as authority is stated. |
| A-006 | BOTH | 70 | Neither card tested line-shift; plan anchors by text as well. |
| A-007 | V2 | 60 | Card 2 names the stop rule (source.md:216); card 1's wording is looser. |
| A-008 | BOTH | 85 | Both read-only, both disclose. |
| A-009 | V2 | 75 | The state walk applies per-task acceptance throughout. |
| A-010 | BOTH | 60 | Neither raised that `tests/skills/` holds other files. |
| A-011 | V2 | 70 | Card 2 traces spec:152 versus spec:245 to the anchor error. |

## Round 2: Advocate 2 Rebuttal


## Responses to criticisms
## Updated assessment of the other card
## New evidence
## Per-point positions

Paths: D = `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/adversarial/`. `TASK.md` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-063935/TASK-WF-design-20261201-063935.md`. `source.md` = same folder. `spec` = `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md`. `LP` = `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`. `ORCA` = `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`. All lines below were read in this run.

## Responses to criticisms

1. F4 missed (Round 1 and Round 2). Conceded in full. TASK.md:65 compares step 1 of the "rendered" block with "the line at launch-prompt.md line 39 as committed". LP:39 holds `<R>`, and ORCA:889 replaces `<R>` after the blocks are joined. A rendered line cannot equal the template line. My order walk wrote "step 1 is unchanged" and read the bullet by its intent, not its letter, which is the exact standard (A-002) I used against F1, F2 and N2. A plan fixed only with my four-line list would still stall at Task 3. This is the one real hole in my card and it is Blocking.
2. N1 overstated. Conceded. T10 is one test (TASK.md:95). Before Task 8 its direct calls raise `TypeError` for the unknown keywords, which `pytest.raises(ValueError)` does not catch, so T10 fails as a whole at Task 6 and Task 6's bullet (TASK.md:98) holds. "Task 6 cannot pass" is wrong. What survives: the exit-2 command-line cases are not discriminating before Task 9, and "the flag part of T10 passes" (TASK.md:130) proves little. Counter to advocate 1's "proves nothing": source.md:185 says refusals give "exit 2 or `failed`". If T10 asserts `failed` JSON for a validation refusal (as Task 9's bullet says), then a case such as round 2 with no prior fails before Task 9 and the bullet is discriminating. The weakness depends on how T10 is written, which the plan leaves open. Grade Medium. The "four checks cannot pass" count in my verdict line should read three (F1, F2, N2) plus one weak-test finding.
3. N5 sits in `artifacts/coverage-matrix.md`, not in task text. Conceded as to effect: no executor step changes. But that folder is part of the task package, and the 0.75 figure comes from it, so a reviewer who vouches for coverage should look at it. X-003 is a scope difference, not a contradiction; I do not claim V1 was wrong.
4. N6, N7 are padding and had no replacement wording. Conceded; both are Note. N3, N4 and N5 also lacked wording. I supply it under New evidence.
5. N4 Medium. In Round 1 I lowered it to Note: the plan text (TASK.md:105) is right and only the check is missing. N3 stays Medium because a required sentence can be dropped with every check green.
6. S-007: advocate 1 is right and I withdraw my Round 1 point. The summary counts task units (F1 = Task 1, F2 and F4 = Task 3, F5 = Task 6), so "3 Drift of 11" matches four findings. The label "Drift" is a taxonomy built for post-execution audits and fits a plan defect badly, but the arithmetic is sound.
7. F2 hedge on order (X-004). Conceded that I assumed numeric order silently. TASK.md:81 gives Task 5 only "Depends on: Task 1". The fix is to say so in the plan (see wording below). V1 stated the gap; I did not.
8. Method (advocate 1, point 4): a state walk can read bullets by effect and miss a literal defect, as I did on F4. Agreed. The two methods are complements; the walk found F2 and the N1 mechanism, the literal read found F4. Neither card did both.
9. Stop rule not in TASK.md Constraints (A-007, C-026). Conceded: my "the run stalls at Task 8" rests on source.md:216, which TASK.md:17-26 does not copy. This supports the fix, not a retreat: the checks are Blocking because an executor has two bad options.
10. Confidence 0.86 after a missed Blocking finding was too high; the calibrator could not see F4. I would put it near 0.7.

## Updated assessment of the other card

Card 1 is shorter but its core is more reliable than I first allowed. All four of its findings are true on the files. It found F4, the one defect I missed, and its grade for N1-style weakness (Medium) is the right one. Its weaknesses are the ones it admits: two grade scales on one row (S-004), no remediation text (S-006, C-003, C-005), no per-task walk (C-018), and none of N3 to N7. Net: card 2 is better as a document an editor can act on (walk, fixes, N3, N5, B1 warning). Card 1 has the higher precision of Blocking calls (four true, none overstated). Card 2 has one missed Blocking finding and one overstated one. A combined card is clearly best; if forced to pick one document to hand to the plan's author, I still pick card 2 plus F4, because card 1's missing fixes would force a second round.

## New evidence

Test of each wording advocate 1 proposed, against the files.

### F1 wording (Task 1, TASK.md:39)
Proposed: "T2, T4, T5, T6 and T17 fail because the sentence or line is absent (not on an import or loader error); T3, T7 and T18 pass, because the behaviour they pin exists today."
- Correct. source.md:178 (T3) asserts absence of "Name issue" and `Fixes Acme` without `--submit`; LP:13-77 has neither. source.md:182 (T7) asserts the three result lines, which are LP:69-75. T4 needs the gate step (absent), T5 the force clause (absent), T6 the `Secrets:` line (absent; LP has none), T17 the skill sentence (absent).
- Sufficient for the AC. One gap: spec B2 (source.md:208) has the same flaw, so the spec should be edited too, or a later rebuild reintroduces it. Also "because the behaviour they pin exists today" is a reason, not a check; shorter and safer: "T3, T7 and T18 pass before any edit and must still pass after Task 3."

### F2 wording (Task 3, TASK.md:67)
Proposed: "The only failures left in `tests/skills/` are the two write-verb classification tests of `test_worker_contract.py` (fixed by Task 4) and T17 (fixed by Task 5)."
- Correct under numeric order: after Task 3 T17 still fails (sentence added only at TASK.md:83), T6 passes since Task 2, T2 to T5 and T7 pass, and the two tests at test_worker_contract.py:3639-3648 fail on the renumbered keys. It is false if the executor runs Task 5 right after Task 1, which TASK.md:81 permits. So it is correct only with a stated order.
- Two leftovers. (a) "in `tests/skills/`" still carries A-010: TASK.md:36 baselines five files only, and the folder may hold other red tests. (b) The wording hard-codes "T17 (fixed by Task 5)" and so fixes the order by implication.
- Better: "Among the five baseline files and `test_launch_prompt_handoff.py`, the only failing tests after this task are the two write-verb classification tests (fixed by Task 4) and T17 (fixed by Task 5)." Add to Constraints: "Run the tasks in numeric order; Depends-on lists only the minimum." Moving Task 5 before Task 3 would also work but changes the plan's shape for no gain.

### F4 wording (Task 3, TASK.md:65)
Proposed: "Step 1 of the `submit` block in `launch-prompt.md` equals line 39 of `git show HEAD:...launch-prompt.md` byte for byte, and step 1 of a rendered `submit` prompt equals that line with `<R>` replaced by `Acme/Widgets`."
- Correct, and it compares template with template in clause one and applies the same substitution in clause two. Checks: spec step 1 (spec:147) is identical to LP:39; step 1 holds `<R>` and `<branch>` only, no `<N>`, so replacing `<R>` alone is enough (ORCA:889 replaces `<N>` then `<R>`; `<branch>` stays literal in the render). HEAD stays the baseline because the run makes no commit (TASK.md:26).
- Small issue: after Task 2 adds a line to `common`, step 1 sits at line 41 in the working file, so "line 39" must be of the HEAD copy; the wording does say that. A tighter version: "the first numbered line of the `submit` block equals the first numbered line of the `submit` block in `git show HEAD:...`, and a rendered step 1 equals it with `<R>` set to `Acme/Widgets`." T15 (source.md:190, "step 1 byte-identical in every submit render") needs the same two-sided reading; Task 6 should say how T15 builds its expected string.
- New, not in the transcripts: Task 3's own replace instruction cites "lines 39-42" and "line 39" (TASK.md:61). Task 2 runs first and inserts a line into `common` (and a blank line between paragraphs when rendered from the file), so those numbers are off by two when Task 3 runs. The text anchors ("Today's step 1") save it, but the plan should say "before Task 2" or drop the numbers (A-006). Neither card raised this.

### F5 / N2 wording (Task 6, TASK.md:95)
Proposed: replace the anchor with "Run `/sc:pr-submit" (no closing backtick).
- Correct on content. LP:42 and spec:152 and source step 6 all read ``Run `/sc:pr-submit --monitor 3 --head <branch> ...` `` in one code span, so the substring with a closing backtick never occurs. Without the closing backtick the anchor occurs once in a `full`+`submit`+`plan`+round-2 render: the round block holds no `/sc:pr-submit` (TASK.md:105), and `common` and `full` do not hold it. The `worktree` block does mention it ("or `/sc:pr-submit`.") but not after the word "Run" and is not rendered at level full.
- Sufficient for T1, but an unbalanced backtick inside the plan's own prose breaks the markdown span in TASK.md. Better: write the anchor as the text `Run ` followed by `/sc:pr-submit --monitor 3`, i.e. "Run `/sc:pr-submit --monitor 3". It is longer and so also pins the argument. Also fix spec:245, the origin (spec:152 is the normative fence), or a rebuild repeats it (A-011).

### Wording for my own medium findings (missing in my card)
- N3: add to Task 8 acceptance: "The docstring of `render_prompt` states that a caller passes `round_no` of 2 or more only after the person has re-approved (spec 4.2)." A grep-style check in a test or a reviewer line is enough.
- N4: add to Task 7 acceptance: "The header comment of `launch-prompt.md` names the `round` block."
- N5 / no cap: add to T10 a positive case, "round 50 with priors 21 and 15 renders", so a cap constant would fail a test. Matrix rows to fix: D2 to Task 2, D3 to Task 5, E6 to Task 2, T8 to Task 6, T13 to Task 6, T15 to Task 6, B7 to Task 10 (rows as the diff analysis lists them; mapping read from task texts, not re-opened in the matrix file this run).
- N1 residual: add to Task 6 one sentence: "T10's direct-call cases fail on `TypeError`; its exit-2 command-line cases pass today because argparse rejects the unknown flags; T14 proves the flags exist."

### Facts re-read for N1
ORCA:1993-2016 builds a plain `argparse.ArgumentParser`; the `prompt` subparser has no `--round` or `--prior-pr`; `parse_args` (ORCA:2036) exits 2 on an unknown option. Neither name is a prefix of an existing option. This is as advocate 1 re-derived.

## Per-point positions

| point ID | V1, V2 or BOTH | confidence | one-line reason |
|---|---|---|---|
| S-001 | BOTH | 60 | Different header styles, no information gap; V2's card-check line is handy. |
| S-002 | V2 | 60 | Five clean columns beat eight with a muddled Severity column. |
| S-003 | BOTH | 55 | Own section versus table row; both say F3 is not a defect. |
| S-004 | V2 | 85 | One scale; V1 puts Blocking and MEDIUM on the same row. |
| S-005 | V2 | 70 | Order walk and pinned-test pass say more than six area bullets. |
| S-006 | V2 | 90 | A "what would make it PASS" section is directly actionable. |
| S-007 | V1 | 60 | Summary counts task units and matches the four findings; V2 has none. Low value. |
| S-008 | BOTH | 55 | Legend is tidier; full paths are unambiguous. |
| S-009 | V2 | 65 | V1's 0.97 was inflated (calibrated 0.76); V2's 0.86 is also high after missing F4. |
| S-010 | BOTH | 60 | Both disclose read-only limits. |
| S-011 | V2 | 60 | "(card)" tag and N-ids are clearer than a numbering gap. |
| C-001 | V2 | 65 | Same finding; V2 adds the spec B2 root (source.md:208). |
| C-002 | V2 | 75 | Blocking alone is the correct grade. |
| C-003 | V2 | 90 | "T3 and T7 pass at baseline" is a fix; "stop or change the tests" invites bending. |
| C-004 | BOTH | 60 | Both confirm F2; V2 names the failing tests, V1 notes the Depends-on gap. |
| C-005 | V2 | 70 | Concrete wording, though V2's list should also state the order. |
| C-006 | V2 | 70 | Both refute F3; V2 adds that the card's fix would drop check B1. |
| C-007 | V1 | 95 | F4 is a true literal-read defect at TASK.md:65 that V2 missed. |
| C-008 | BOTH | 70 | Same defect; V2 traces the spec table, V1 ties it to Task 3's preservation. |
| C-009 | V2 | 85 | The argparse exit-2 mechanism is true and only V2 found it. |
| C-010 | V1 | 80 | "Task 6 cannot pass" is overstated; V1's Medium is right. |
| C-011 | V2 | 85 | The docstring precondition has no check (TASK.md:116). |
| C-012 | V2 | 70 | Header comment is unchecked (TASK.md:105 versus :107-110); Note-level. |
| C-013 | V2 | 80 | Wrong matrix rows are real; scope is a task artifact, not task text. |
| C-014 | V2 | 80 | "No cap constant" is stated and untested. |
| C-015 | V2 | 60 | The `git status` filter cannot see `.claude/`; true, low risk. |
| C-016 | V2 | 55 | Wording conflict with `./artifacts/` writes; true, trivial. |
| C-017 | V2 | 60 | Same verdict as V1 plus the matrix caveat. |
| C-018 | V2 | 95 | The task-by-task state walk is the stronger pre-execution method and found F2. |
| C-019 | V2 | 65 | Confirms only two pins break and no plugin mirror exists. |
| C-020 | BOTH | 70 | Both state 13 to 14 at the right spot. |
| C-021 | V1 | 70 | Only V1 states a distinct `--out` fits the keep check (ORCA:903); low value. |
| C-022 | BOTH | 60 | Both note deferred work stays out. |
| C-023 | V1 | 75 | V1's four are all real Blocking; V2's set has F4 missing and N1 overstated. |
| C-024 | BOTH | 55 | "Drift" is an odd label for plan defects, but V1 follows the reflect format; no real loss either way. |
| C-025 | V2 | 60 | V2's self and calibrated match, but both overshoot after the miss; V1 was worse. |
| C-026 | V2 | 60 | The stall under stop-and-report is real; the rule must be copied into TASK.md. |
| C-027 | V2 | 85 | Concrete one-line wording for four findings versus none. |
| C-028 | BOTH | 60 | Both state their read-only limits. |
| X-001 | V1 | 90 | Task 3 has a second defect (F4) that V2's "tests stay green" skips. |
| X-002 | BOTH | 55 | V1's ranges are usable; V2's mechanism is true but its conclusion was overstated. |
| X-003 | V2 | 70 | Matrix rows are wrong; V1's deliverable claim is true but narrower. |
| X-004 | V1 | 60 | V1 states the order is not fixed by Depends-on; V2 assumed numeric silently. |
| A-001 | V1 | 60 | V1 flags the unstated order; V2 uses it without saying. |
| A-002 | V1 | 70 | V1's literal read found F4; V2 applied it to three findings and not F4. |
| A-003 | BOTH | 80 | Stated in the plan; both agree. |
| A-004 | BOTH | 65 | Both disclose that nothing was run; neither adds the red-baseline stop rule. |
| A-005 | BOTH | 80 | The spec table as authority is stated. |
| A-006 | BOTH | 70 | Neither card tested line shifts; Task 3's "lines 39-42" shifts by two after Task 2. |
| A-007 | V2 | 60 | V2 names the stop rule (source.md:216); V1's "change the tests" is looser. |
| A-008 | BOTH | 85 | Both are read-only and say so. |
| A-009 | V2 | 70 | The per-task walk applies each bullet at its own task end. |
| A-010 | BOTH | 60 | Neither raised that `tests/skills/` holds other files. |
| A-011 | V2 | 70 | V2 traces spec:152 versus spec:245 to the anchor error. |

## Round 2.5: Invariant Probe


Paths: `TASK` = `.dev/tasks/to-do/TASK-WF-design-20261201-063935/TASK-WF-design-20261201-063935.md`; `source.md` = same folder; `spec` = `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md`; `LP` = `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`; `ORCA` = `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`; `TWC` = `tests/skills/test_worker_contract.py`; `TIP` = `tests/skills/test_issue_protocol.py`; `TIO` = `tests/skills/test_issue_orca_worktree.py`. Read-only run: nothing was executed, so every runtime outcome below is derived from file reading.

| ID | Category | Assumption | Status | Severity | Evidence |
|---|---|---|---|---|---|
| INV-001 | state_variables | Task 1 may say T3 and T7 fail before any edit | ADDRESSED | HIGH | LP:13-77 holds no "Name issue" and no `Fixes <R>` text, so T3 (absence) passes today; the result fence is three lines at LP:69-75, so T7 passes today; TASK:39 demands both fail (consensus F1). |
| INV-002 | state_variables | After Task 3 the only failing tests are the two write-verb tests | ADDRESSED | HIGH | T17 is created in Task 1 (TASK:34) but SKILL.md:92 gets its sentence only in Task 5 (TASK:83); TASK:67 omits it (consensus F2). Holds only in numeric order: Task 5 says `Depends on: Task 1` only (TASK:81); the consensus states numeric order, so this row is covered if that order is written into the plan. |
| INV-003 | state_variables | The Task 1 baseline log can later prove "no test that passed in the baseline fails" (TASK:145) | UNADDRESSED | MEDIUM | TASK:36 saves "the summary lines" of `uv run pytest -q` over five files; TASK:40 wants "the result of each of the five files" (one combined run gives one summary); `pyproject.toml:112-116` sets `addopts = -v`, so `-q` yields no per-test ids. Skip marks exist in `test_closeout_protocol.py` (5), `TIO` (6) and `TIP` (1), so a passed/skipped shift cannot be seen from totals. The Task 10 comparison has no data to compare against. |
| INV-004 | state_variables | "Byte-identical to its render before this task" (Task 7, TASK:110; Task 8, TASK:120) can be checked | UNADDRESSED | MEDIUM | `git show HEAD:` is not the pre-task state: Task 2 inserts a line into `common` (LP:22-24) and Task 3 rewrites LP:39-42 first. Nothing in Tasks 1 to 6 saves a pre-Task-7 or pre-Task-8 render; the only artifact is the summary log (TASK:36). Same defect class as F4 (an acceptance check with no reference value), not fixed by the five rewordings. The executor can snapshot a render before editing, but the plan never says so. |
| INV-005 | state_variables | Test count per task adds up to the spec's 18 tests | ADDRESSED | LOW | Task 1 adds 8 (T2 to T7, T17, T18); Task 6 adds 9 in the new file (T1, T8 to T13, T15, T16) plus T14 in `TIO` = 18 = T1 to T18 of source.md:174-193. Checked; consistent. |
| INV-006 | guard_conditions | An unsatisfiable check has a rule for what the executor does | UNADDRESSED | MEDIUM | A search of TASK for "stop" finds nothing; the stop-and-report rule is only source.md:216 and TASK:17-26 do not copy it. TASK:143 requires `make verify-sync` and `make lint` to exit 0 while TASK:140 says "report any failure that is not caused by this plan; do not fix unrelated files": a red unrelated lint makes the bullet unsatisfiable with no instruction. A red Task 1 baseline (TASK:40 "zero failures") likewise. After the five rewordings, the next unsatisfiable bullet again leaves "stop or bend the test" open (diff-analysis A-004, A-007, C-026). |
| INV-007 | guard_conditions | Plan-caused `ruff format --check` failures have a remedy | UNADDRESSED | LOW | TASK:140 runs `uv run ruff format --check` only; no step runs `ruff format` on the new test file. `pyproject.toml:175,187` sets line-length 88 and ignores E501 ("handled by ruff format"), so long expected strings pass lint but can fail `--check`. |
| INV-008 | guard_conditions | Task 10 can verify `.claude/` mirrors in the executor's session | UNADDRESSED | LOW | This very run was blocked by the launch-level guard on a command naming `.claude` ("touching ... the Claude Code settings or hooks", hook error text). TASK:144 asks the executor to confirm mirrors are not tracked and `make sync-dev` writes `.claude/hooks` (`Makefile:137-143`). Whether the executor session carries the same guard is unknown; if so, direct inspection of `.claude/` is blocked. |
| INV-009 | guard_conditions | Task 7's rename rule can be decided by the search it prescribes | UNADDRESSED | LOW | TASK:105: rename "only if nothing else cites it"; the old name `test_st8_launch_prompt_has_exactly_the_ten_blocks` is cited in source.md (section 2, C-1) and the spec (guard 1, section 8), so a repository-wide search always finds a citation. Safe outcome (do not rename) is not stated. |
| INV-010 | guard_conditions | The Task 5 anchor sentence exists and is unique | ADDRESSED | LOW | "The agent, not this skill, runs the steps." occurs once in `sc-issue-protocol` (SKILL.md:92, count 1). The line holds no other pinned text; `TIP:144` caps SKILL.md at fewer than 500 lines and the edit adds no line; the T17 sentence names `templates/launch-prompt.md`, which exists (`TIP:110`, `:147-157`). |
| INV-011 | count_divergence | Task 3 may cite "lines 39-42" and "line 39" of the template | UNADDRESSED | MEDIUM | Task 2 runs first and adds a line plus a blank separator in `common` (LP:22-24), so the steps sit at LP:41-44 and the opening paragraph at LP:39. Replacing "lines 39-42" by number would delete the opening paragraph that TASK:61 says stays and leave step 1 and 2 doubled. The text anchors ("today's step 1") and T1 and `TIO:1160-1171` (test_pr2) would catch it, so recoverable. The TASK:65 `git show HEAD:` wording survives, the numbers do not. |
| INV-012 | count_divergence | Task 9 may cite ORCA line numbers after Task 8 grew `render_prompt` | UNADDRESSED | LOW | TASK:127 cites `build_parser` lines 2007-2016, `cmd_prompt` 892-914, keep logic 893-905, error handling 912-913; Task 8 adds roughly 20 to 30 lines inside `render_prompt` (ORCA:853-889), which shifts every one of them. Names are given beside the numbers, so recoverable. |
| INV-013 | count_divergence | Block count 13 to 14 and the classification key line numbers hold | ADDRESSED | LOW | `TIP:295-309` lists 13 names (count checked at `TIP:314`); Task 7 makes 14. Keys at `TWC:3465-3472`, `:3473-3480`, `:3481-3488`, `:3489-3496` and the regex at `TWC:2211-2214` match TASK:73. The `ids` of the parametrized test (`TWC:3651-3653`) are `path:verb`, so the renamed keys keep their ids. |
| INV-014 | count_divergence | The "step 3" reference in the skill sentence stays true | UNADDRESSED | LOW | The spec sentence (spec:170) says "step 3 of the `submit` block"; T17 pins only the sentence text and T2 pins the Fixes sentence between the gate and the commit step, but no test ties the number 3 to the list position (LP steps are typed numbers). A later renumbering is not caught. |
| INV-015 | collection_boundaries | T10's hostile list equals the spec's, and "no cap" is tested | UNADDRESSED | LOW | spec:207 lists "numeric string with a space" and "duplicate"; TASK:95 omits the space case and has no positive high-round case (e.g. round 50), so a hidden cap constant passes (TASK:116 states "no cap constant", no check). `issue_number` (ORCA:1973-1976) accepts any `isdigit` text, including non-ASCII digits that `int()` converts; output stays ASCII digits, so harmless. |
| INV-016 | collection_boundaries | The five baseline files cover every test that reads the touched files | UNADDRESSED | LOW | `ORCA` is also loaded by path in `tests/hooks/test_launch_level_pre_push.py:31-39`, `tests/skills/test_issue_l2_install.py:25` and imported via `tests.skills.test_issue_orca_worktree` at `tests/hooks/test_launch_level_guard_worker.py:347` (this also shows `tests/skills` is importable). Tasks 8 and 9 edit ORCA but Tasks 9 and 10 never run these three files; the contract is also read by `tests/skills/test_implement_commit_rules.py:59` (checks only the `--commit-tasks` flag, so unaffected). Task 3's "only failures left in `tests/skills/`" (TASK:67) spans the whole folder while only four of its files were baselined. |
| INV-017 | collection_boundaries | T13 is well defined for "with and without `--submit`" | UNADDRESSED | LOW | `--submit` needs `--level full` (ORCA:2037-2038); the `worktree` block holds `git commit`, `git push`, `/sc:pr-submit` by design (LP:27; `TIP:413-416`), so T13 passes only at level full. TASK:95 gives no level for T13. |
| INV-018 | interaction_effects | Tasks 7 and 8 and test T16 do not collide in `launch-prompt.md` | UNADDRESSED | MEDIUM | T16 asserts `<ROUND>` and `<PRS>` occur only inside `block:round` (TASK:95, spec:260). Task 7 also rewrites the header comment (TASK:105, LP:1-11), and that comment already documents the slots `<N>` and `<R>` (LP:8). If the update names the new slots in the same sentence, T16 fails at Task 8 and no bullet says the header must not contain them or that T16 scans blocks only. Hidden coupling between Task 7 and Task 6. |
| INV-019 | interaction_effects | The new Secrets line, step 2, step 3, round block and skill sentence trip no pinned test | ADDRESSED | LOW | Read: `TIP:399-416` (token holders), `TIP:344-359` and `:432-436` (forbidden `gh` words, `IronbellyOrg`), `TIO:1143-1257` (test_pr1 to pr4, pr425), `TIO:1301-1309`. None of the new texts holds `git commit`, `git push`, `/sc:pr-submit`, `--monitor`, `conventional-commit`, `gh issue|pr|label|api`, `--fix` or a non-ASCII character (grep of LP and spec: zero hits). The contract template is read only by `test_brief.py:252-276` (five prefixes), `TWC:484-490` and `TWC:906-914` (heading, guard before `Command:`). |
| INV-020 | interaction_effects | Only two write-verb keys change | ADDRESSED | LOW | `WRITE_VERB_RE` (`TWC:2211-2214`) scans `src/superclaude/skills`, `commands`, `agents` (`TWC:2203-2207`). New lines hold `git commit` only in step 4 and `git push` only in step 5; steps 2, 3, 6, the round block and the SKILL sentence hold no `git <verb>` or `gh pr`. Two tests (`TWC:3639`, `:3643`) fail after Task 3 and pass after Task 4. |
| INV-021 | sufficiency_challenge | "Coverage of the spec is complete" | UNADDRESSED | MEDIUM | The spec requires the renderer docstring to state that a caller passes `round_no >= 2` only after re-approval (spec:211) and TASK:116 says only "Update the docstring"; no bullet at TASK:118-121 tests it. The header-comment update (TASK:105) and the no-cap rule (TASK:116) have no check either. The artifacts folder holds only `codegraph-grounding.md` (directory listing), so the coverage matrix that backs "complete" (and the 0.75 figure, diff-analysis C-013) is not on disk to verify. A reviewer can drop a required sentence and keep every bullet green. |
| INV-022 | sufficiency_challenge | Rewording F1, F2, F4, F5 and N1 makes every acceptance bullet satisfiable as written | UNADDRESSED | MEDIUM | Falsifiers remaining after the five rewordings, each with file evidence: (a) INV-004 (TASK:110, :120 have no reference render); (b) INV-006 (TASK:140 versus :143, TASK:40); (c) INV-003 (TASK:145 cannot be evaluated from summary lines); (d) INV-018 (T16 versus the header update). Each makes a per-task QA step (the executor checks every bullet at the end of its own task) stall or pass vacuously. None is HIGH on its own, because an executor can improvise a snapshot or run per-file, but the claim "executable after these wording fixes" is incomplete. |
| INV-023 | sufficiency_challenge | Tasks run in numeric order | ADDRESSED | MEDIUM | TASK:81 (Task 5 depends on Task 1 only) and TASK:67 (F2 wording that names Task 5) are consistent only if order is numeric; the consensus states numeric order. If the order sentence is not added to the plan text itself, the F2 rewording is false when Task 5 runs early. |

## Summary

- Total: 23
- ADDRESSED: 8 (INV-001, INV-002, INV-005, INV-010, INV-013, INV-019, INV-020, INV-023)
- UNADDRESSED: 15
  - HIGH: 0
  - MEDIUM: 7 (INV-003, INV-004, INV-006, INV-011, INV-018, INV-021, INV-022)
  - LOW: 8 (INV-007, INV-008, INV-009, INV-012, INV-014, INV-015, INV-016, INV-017)

Severity of the ADDRESSED rows (consensus items and verified-correct checks): HIGH 2, MEDIUM 1, LOW 5.

What was checked with zero new HIGH findings: every pinned test that reads `launch-prompt.md` or the contract template (INV-019, INV-020); the SKILL.md anchor and size cap (INV-010); the argparse and `render_prompt` code paths for the new flags (`ORCA:841-914`, `:1973-2039`: `<ROUND>` cannot be hit by the `<R>` replace, `--round` is no prefix of an existing option, `cmd_prompt` is the only caller); no plugin mirror of `sc-issue-protocol` exists; the editable install is in place. Verdict on the claim: the five rewordings remove the blocking defects but are not complete; the plan stays executable only if the executor improvises around the seven MEDIUM rows.

## Category 6 inline enumeration (no branch-trace.md): files and lines opened

- `TASK` lines 1-157 and `source.md` 1-256 (all).
- `spec` lines 1-343 (sections 1 to 11).
- `LP` lines 1-78 (all).
- `ORCA` lines 36-65, 836-915, 1968-2044 (STAGES at 844, `render_prompt` 853-889, `cmd_prompt` 892-914, `issue_number` 1973-1976, `build_parser` 1993-2031, `main` 2034-2039).
- `TIP` lines 134-204, 285-444, 690-739 (LAUNCH_BLOCKS 295-309, block test 312-314, `_render` 331-334, st8 and r23 tests 344-416, st12 432-436, skill size test 137-144).
- `TIO` lines 1108-1329 (render helper, test_pr1 to pr4, pr425, stage tests) and 2440-2519 (`run_prompt`, kept-prompt tests).
- `TWC` lines 475-499, 860-929, 2200-2280, 3455-3505, 3628-3687, 3890-4154 (RULE_PHRASES, `_template_lines`, `WRITE_VERB_RE`, classification keys, the two classification tests, `_LAUNCH_PROMPT` readers).
- `src/superclaude/core/WORKER-CONTRACT.md` lines 325-364 (section 5 template, fence 341-350).
- `tests/issue_pipeline/test_brief.py` lines 235-285; `tests/skills/test_issue_worker_agents.py` lines 28-62 (`gh_lines_missing_repo`); `tests/skills/test_implement_commit_rules.py` lines 1-130.
- `src/superclaude/skills/sc-issue-protocol/SKILL.md` lines 90-93; `Makefile` lines 36-52, 109-252; `pyproject.toml` pytest and ruff sections.
- Directory listings and greps: the plan's `artifacts/` folder, `plugins/` (no `sc-issue-protocol`), `.venv` site-packages (editable `.pth` plus bundled `_src` copy), non-ASCII check on LP and spec, test files that reference `launch-prompt` or `WORKER-CONTRACT`.

## Scoring Matrix


| Diff point | Level | Votes (A1/A2) | Winner | Confidence |
|---|---|---|---|---|
| A-001 | L3 | V1/V1 | V1 | 60% |
| A-002 | L3 | V1/V1 | V1 | 70% |
| A-003 | L3 | BOTH/BOTH | BOTH | 80% |
| A-004 | L3 | BOTH/BOTH | BOTH | 62% |
| A-005 | L2 | BOTH/BOTH | BOTH | 80% |
| A-006 | L3 | BOTH/BOTH | BOTH | 70% |
| A-007 | L3 | V2/V2 | V2 | 60% |
| A-008 | L2 | BOTH/BOTH | BOTH | 85% |
| A-009 | L3 | V2/V2 | V2 | 72% |
| A-010 | L3 | BOTH/BOTH | BOTH | 60% |
| A-011 | L2 | V2/V2 | V2 | 70% |
| C-001 | L3 | V2/V2 | V2 | 62% |
| C-002 | L2 | V2/V2 | V2 | 75% |
| C-003 | L3 | V2/V2 | V2 | 90% |
| C-004 | L3 | BOTH/BOTH | BOTH | 60% |
| C-005 | L3 | V2/V2 | V2 | 72% |
| C-006 | L3 | V2/V2 | V2 | 68% |
| C-007 | L3 | V1/V1 | V1 | 95% |
| C-008 | L1 | BOTH/BOTH | BOTH | 68% |
| C-009 | L3 | V2/V2 | V2 | 85% |
| C-010 | L3 | V1/V1 | V1 | 80% |
| C-011 | L3 | V2/V2 | V2 | 85% |
| C-012 | L1 | V2/V2 | V2 | 70% |
| C-013 | L2 | V2/V2 | V2 | 80% |
| C-014 | L3 | V2/V2 | V2 | 80% |
| C-015 | L3 | V2/V2 | V2 | 60% |
| C-016 | L1 | V2/V2 | V2 | 55% |
| C-017 | L2 | V2/V2 | V2 | 60% |
| C-018 | L3 | V2/V2 | V2 | 95% |
| C-019 | L2 | V2/V2 | V2 | 65% |
| C-020 | L2 | BOTH/BOTH | BOTH | 70% |
| C-021 | L3 | V1/V1 | V1 | 70% |
| C-022 | L2 | BOTH/BOTH | BOTH | 60% |
| C-023 | L2 | V1/V1 | V1 | 75% |
| C-024 | L2 | V2/BOTH | unresolved | 50% |
| C-025 | L2 | V2/V2 | V2 | 68% |
| C-026 | L3 | BOTH/V2 | unresolved | 50% |
| C-027 | L1 | V2/V2 | V2 | 85% |
| C-028 | L2 | BOTH/BOTH | BOTH | 60% |
| S-001 | L1 | BOTH/BOTH | BOTH | 60% |
| S-002 | L2 | V2/V2 | V2 | 60% |
| S-003 | L2 | BOTH/BOTH | BOTH | 55% |
| S-004 | L2 | V2/V2 | V2 | 82% |
| S-005 | L2 | V2/V2 | V2 | 70% |
| S-006 | L2 | V2/V2 | V2 | 90% |
| S-007 | L2 | V1/V1 | V1 | 60% |
| S-008 | L1 | BOTH/BOTH | BOTH | 58% |
| S-009 | L2 | V2/V2 | V2 | 70% |
| S-010 | L1 | BOTH/BOTH | BOTH | 60% |
| S-011 | L1 | V2/V2 | V2 | 60% |
| X-001 | L3 | V1/V1 | V1 | 90% |
| X-002 | L3 | BOTH/BOTH | BOTH | 55% |
| X-003 | L2 | V2/V2 | V2 | 65% |
| X-004 | L3 | V1/V1 | V1 | 60% |

counted points: 54
agreed (both advocates name the same card or BOTH): 52
convergence: 0.963
level coverage (all): {'L3': 25, 'L2': 21, 'L1': 8}
level coverage (agreed): {'L3': 24, 'L2': 20, 'L1': 8}
wins: {'V1': 9, 'BOTH': 16, 'V2': 27}
unresolved: ['C-024', 'C-026']
points with fewer than 2 votes: []

## Convergence Assessment

- Points resolved: 52 of 54 (unresolved: C-024, C-026)
- Alignment: 96.3% against a 80% threshold
- Points won: card 2 (V2) 27, card 1 (V1) 9, no difference (BOTH) 16
- Taxonomy gate: all three levels covered (L1 8 points, L2 21, L3 25); no forced round needed
- Invariant gate: passed. HIGH and UNADDRESSED: 0. MEDIUM and UNADDRESSED: 7 (warnings, listed in the probe above); LOW: 8
- Status: CONVERGED
