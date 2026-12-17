# Round 1 advocate: Variant 1 (reviewer card 1, analyzer lens)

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
