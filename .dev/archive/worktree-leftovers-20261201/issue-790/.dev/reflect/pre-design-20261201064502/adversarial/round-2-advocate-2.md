# Round 2 advocate: Variant 2 (reviewer card 2, qa lens) - rebuttals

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
