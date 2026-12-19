# Refactoring Plan: Merge into Base (Variant 2)

Paths used below. `D` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/adversarial/`. `TASK` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-063935/TASK-WF-design-20261201-063935.md`. `source.md` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-063935/source.md`. `spec` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md`. `LP` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`. `MATRIX` = `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-design-20261201064502/artifacts/coverage-matrix.md`. Base = `D/variant-2-original.md` (V2). Other card = `D/variant-1-original.md` (V1). Probe = `D/invariant-probe.md`. Line numbers of TASK, spec, LP and MATRIX were re-read for this plan.

## Overview

- Base: Variant 2 (reviewer 2, qa lens, opus class, model claude-gw-tier1a)
- Incorporating strengths from: Variant 1 (F4, two verified no-defect checks), the Round 2 replacement wordings (`D/round-2-advocate-1.md`, `D/round-2-advocate-2.md`), and the invariant probe (`D/invariant-probe.md`, 7 MEDIUM findings)
- Planned changes: 17
- Rejected changes: 11 (see "Changes NOT Being Made")
- Risk level: Medium (overall). The merged card edits no plan file. The risk is a wrong replacement wording that the workflow then applies to TASK; every wording below was checked against TASK for truth at the end of its own task and for balanced backticks.

Shape of the merged card (one final pre-execution review card):

1. Header: `Verdict: FAIL.`, one `finding_counts: {blocking: 4, medium: 8, note: 3}` line, a "Card checks" line (F1 CONFIRMED, F2 CONFIRMED, F3 REFUTED, F4 CONFIRMED, F5 CONFIRMED).
2. One grading scheme, defined in one sentence: Blocking (decision|missing|safety) = correcting the text changes an acceptance check, a required behaviour or a named outcome, or a required deliverable is absent; Medium = a check is missing, weak or fragile but no named outcome fails; Note = wording only. No second severity word anywhere.
3. Findings table (id, grade, claim, evidence, consequence), then a "Replacement wording" section with the exact text for every Blocking finding and for N1, N3, N4, N5, N8 to N12.
4. "What I checked and found no defect in" (V2's walk and pinned-test pass, plus two V1 checks), "Residual risks", "What would make it PASS", `confidence:` line.

Finding ids in the merged card: F1, F2, F3 (Tier 1 card checks), F4 (V1 unique), F5 (V1 F5 and V2 N2, one finding), N1, N3, N4, N5, N6, N7 (V2, id N2 retired into F5), and new N8 to N12. Counts: Blocking F1, F2, F4, F5 = 4; Medium N1, N3, N5, N8, N9, N10, N11, N12 = 8; Note N4, N6, N7 = 3. F3 is REFUTED and is not counted. The residual-risk entry R-1 is a named risk, not a finding, and is not counted.

## Planned Changes

### Change 1: Add finding F4 (from Variant 1)
- **Source**: Variant 1, Deviations table row F4
- **Target**: Base, Findings table, new row after F2 (insert); Card checks line gains "F4 CONFIRMED"
- **Rationale**: Diff point C-007 (V1 wins 95%, both advocates), X-001 (V1 wins 90%), U-001 (value High). Round 1 advocate 2 concession 1 and Round 2 advocate 2 response 1 concede the miss in full. Verified against TASK: line 65 says step 1 of the "rendered" `submit` block equals "the line at `launch-prompt.md` line 39 as committed". LP line 39 holds `<R>` and `<branch>`; `render_prompt` replaces `<R>` (ORCA:889, per C-007 and TASK:116 "Keep the final replacement of `<N>` and `<R>`"). TASK:32 renders with `302` and `Acme/Widgets`. A rendered line cannot equal the committed template line, so the bullet cannot pass as written. Grade Blocking (decision) because correcting it changes an acceptance check (Round 1 grading, both advocates).
- **Integration point**: New row text: claim "Task 3 compares a rendered step 1 with the raw template line"; evidence "TASK:32, :65; LP:39; ORCA:889"; consequence "Task 3 fails its byte-equality check although step 1 is preserved correctly; the plan stalls at Task 3 even after F2 is fixed". Replacement wording for TASK:65, to be quoted in the card:

```text
- The first numbered line of the `submit` block of `launch-prompt.md` equals the first numbered line of the `submit` block of the committed copy (`git show HEAD:src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`; line 39 of that copy), byte for byte; and step 1 of a prompt rendered with `<R>` set to `Acme/Widgets` equals that committed line with `<R>` replaced by `Acme/Widgets`.
```

  Checked against TASK: true at the end of Task 3 (step 1 is unchanged, TASK:24 and :61; no `<N>` in step 1, so replacing `<R>` alone is enough; `<branch>` stays literal in the render); HEAD is the baseline because the run makes no commit (TASK:26); 16 backticks, balanced. Optional companion, not required for PASS: in Task 6 say that T15 builds its expected step 1 from the committed line with `<R>` replaced (Round 2 advocate 2, F4 section).
- **Risk**: Low. Additive row; the fact is verified in three places.

### Change 2: F1 gets exact replacement wording (Round 2 correction)
- **Source**: Round 2 advocate 1, "Fixes for each Blocking finding", F1; shortened per Round 2 advocate 2, F1 section
- **Target**: Base, Findings table row F1, consequence cell (replace "say that T3 and T7 pass at baseline" by the exact text below); add a "Replacement wording" entry
- **Rationale**: C-003 (V2 wins 90%), C-001 (V2 62%), S-006 (V2 90%). Both advocates checked the wording against the files: LP lines 13-77 hold no "Name issue" or `Fixes` text, the result fence at LP:69-75 is three lines, T3 (source.md:178) asserts absence and T7 (source.md:182) asserts three lines, so both pass at baseline; T4 needs the gate step, T5 the force clause, T6 the `Secrets:` line, T17 the skill sentence, all absent. The shorter form avoids the "because" clause, which is a reason and not a check (Round 2 advocate 2). The spec step B2 (source.md:208) has the same flaw; say so in the consequence cell (a rebuild from the spec repeats it), but that spec edit is outside the plan and is not on the PASS list.
- **Integration point**: Replacement for the first bullet of Task 1's acceptance criteria (TASK:39):

```text
- `tests/skills/test_launch_prompt_handoff.py` exists; T2, T4, T5, T6 and T17 fail because the sentence or line is absent (not on an import or loader error); T3, T7 and T18 pass before any edit and must still pass after Task 3.
```

  True at the end of Task 1 (no source edit yet); 2 backticks, balanced.
- **Risk**: Low. One bullet.

### Change 3: F2 gets exact replacement wording and the numeric-order sentence
- **Source**: Round 2 advocate 2, "F2 wording" (better version), with Round 2 advocate 1 F2 as the starting point
- **Target**: Base, row F2 (replace the fix text) and "What would make it PASS" item 2; add a Constraints edit to the Replacement wording section
- **Rationale**: C-004 (BOTH 60%), C-005 (V2 72%), X-004 (V1 60%), A-001 (V1 60%), A-009 (V2 72%), A-010 (BOTH 60%). Verified against TASK: T17 is created in Task 1 (TASK:34) and its sentence is added only in Task 5 (TASK:83); Task 5 says `Depends on: Task 1` only (TASK:81), so F2 holds only if tasks run in numeric order, and the plan never says so. Round 2 advocate 2 shows the wording from Round 2 advocate 1 still carried A-010 (the whole of `tests/skills/` while only five files are baselined, TASK:36) and fixed the order by implication. The user's requirement is met by doing both: add T17 to the expected failures and state the order.
- **Integration point**: Replacement for the last bullet of Task 3's acceptance criteria (TASK:67):

```text
- Among the five baseline files of Task 1 and `tests/skills/test_launch_prompt_handoff.py`, the only failing tests after this task are the two write-verb classification tests of `tests/skills/test_worker_contract.py` (fixed by Task 4) and T17 (fixed by Task 5).
```

  New last bullet of the Constraints section (after TASK:26):

```text
- Run the tasks in numeric order. A `Depends on:` line names only the minimum a task needs, not the order.
```

  Both checked: after Task 3 under numeric order T2 to T5 and T7 pass (T6 since Task 2), T17 fails, and the two tests at `test_worker_contract.py:3639-3648` fail on the renumbered keys; backticks are 4 and 2, balanced. The alternative fix (move Task 5 before Task 3) is rejected, see R4.
- **Risk**: Low. Two sentences; the Constraints sentence also makes N11's stop rule and the F2 wording consistent.

### Change 4: F5 (V1 F5 and V2 N2 merged) gets balanced replacement wording
- **Source**: Variant 1 row F5 and Variant 2 row N2 (one finding); wording from Round 2 advocate 2, "F5 / N2 wording"
- **Target**: Base, row N2 (rename to F5, replace the fix text, drop the "(decision)" duplication); "What would make it PASS" item 4
- **Rationale**: C-008 (BOTH 68%), A-011 (V2 70%). Verified against TASK: the anchor at TASK:95 is the text "Run `/sc:pr-submit`" with a closing backtick right after `pr-submit`; LP:42 and spec fence line 152 read "Run `/sc:pr-submit --monitor 3 --head <branch> ..." inside one code span, so the anchor never occurs; the backticks came from the spec table cell (spec:245); T1 gates Task 8 (TASK:119). Round 2 advocate 2 shows that the Round 1 fix, the anchor without its closing backtick, leaves one unbalanced backtick in the plan's own prose, which breaks the markdown span of TASK. The wording below spells the backtick out so the plan text stays balanced. T1's anchors, counted in TASK:95, make this the eighth anchor, not the ninth.
- **Integration point**: In TASK:95 replace the eighth anchor `"Run `/sc:pr-submit`"` by:

```text
the eighth anchor (the word Run, a space, one backtick character, then `/sc:pr-submit --monitor 3`, with no closing backtick after the 3)
```

  Checked: the substring occurs once in a `full` + `submit` + `plan` + round 2 render (the `round` block holds no `/sc:pr-submit`, TASK:105; `common` and `full` do not hold it; the `worktree` block is not rendered at level full); it is longer than the Round 1 form, so it also pins the argument; one code span, balanced. Mention in the consequence cell that spec:245 carries the same flaw (outside the plan, not on the PASS list).
- **Risk**: Low. One anchor in one bullet.

### Change 5: Correct N1 (conclusion overstated), keep Medium
- **Source**: Base row N1; Round 1 advocate 1 and 2 (grading), Round 2 advocate 1 "N1 settled by reading the code", Round 2 advocate 2 response 2
- **Target**: Base, row N1 (restructure: grade, claim, consequence); add wording to the Replacement wording section
- **Rationale**: C-009 (V2 85%, mechanism true), C-010 (V1 80%, conclusion overstated), X-002 (BOTH 55%). Both advocates withdrew "Task 6 cannot pass": T10 is one test (TASK:95), its direct calls raise `TypeError` on the unknown keywords `round_no` and `prior_prs` before Task 8, and `pytest.raises(ValueError)` does not catch that, so T10 fails as a whole at Task 6 and Task 6's bullet at TASK:98 holds. What survives, verified at ORCA:1993-2016 and :2036: `build_parser` is a plain `argparse.ArgumentParser`, the `prompt` subparser has no `--round` or `--prior-pr`, and `parse_args` exits 2 on an unknown option, so T10's exit-2 command-line cases pass early. Only those cases pass early; T10 as a test still fails until Task 8. TASK:130 ("the flag part of T10 passes") is therefore weak evidence; T14 and Task 9's third bullet are the checks that show the flags exist. If the executor writes T10 as parametrised cases, the Task 6 bullet at TASK:98 becomes false, which is why the wording fixes T10 as one function. Grade Medium (Round 1 grading, both advocates).
- **Integration point**: New claim text: "Some T10 command-line cases pass at once, because argparse exits 2 for an unknown option; T10 as a whole still fails until Task 8." Remove "Task 6 cannot pass as written" and the Blocking grade. Replacement wording, a new last bullet of Task 6's acceptance criteria (after TASK:99):

```text
- T10 is written as one test function, so it fails as a whole at this task: its direct calls raise `TypeError` on the unknown keywords. Its exit-2 command-line cases already pass, because argparse rejects the unknown `--round` and `--prior-pr`; T14 is the check that shows the flags exist.
```

  and a clause appended to Task 9's first bullet (TASK:130): "(the exit-2 part already passes before this task; the refusal part and T14 are what show that the flags exist)". Backticks 6 and 0, balanced.
- **Risk**: Low. Narrower claim, lower grade; the mechanism is verified in code.

### Change 6: N3 stays Medium and gets wording; fold in the docstring part of INV-021
- **Source**: Base row N3; Round 2 advocate 2 "Wording for my own medium findings"; Probe INV-021
- **Target**: Base, row N3 (add replacement wording, add the probe evidence)
- **Rationale**: C-011 (V2 85%). Verified: TASK:116 says only "Update the docstring"; the spec requires that the docstring state that a caller passes `round_no >= 2` only after the person's re-approval (spec:211, the "Re-approval" paragraph); no bullet at TASK:118-121 tests it. INV-021 confirms: a reviewer can drop the sentence and every bullet stays green. Medium by the Round 1 agreement: the behaviour is still required by the spec, which the plan calls normative (TASK:20); only a check is missing, so no named outcome fails.
- **Integration point**: New bullet for Task 8's acceptance criteria (after TASK:121):

```text
- The docstring of `render_prompt` states that a caller passes `round_no` of 2 or more only after the person has re-approved (the "Re-approval" paragraph of the spec).
```

  2 backticks per span, balanced. The section number is not cited, because line 211 of the spec sits under the round-block section and the transcripts cite it as 4.2 and 6 inconsistently.
- **Risk**: Low.

### Change 7: N4 is regraded to Note and gets wording
- **Source**: Base row N4; Round 1 advocate 1 and 2 grading tables; Round 2 advocate 2 response 5
- **Target**: Base, row N4 (grade Medium to Note)
- **Rationale**: C-012 (V2 70%). Both advocates graded N4 Note in Round 1: TASK:105 already says to update the header comment, so nothing required is absent and only a check is missing. Verified: Task 7's bullets at TASK:107-110 do not test it; LP:1-11 lists only the old blocks. Note: the grading rule says a wording-only gap is Note. N12 (below) is the Medium companion that carries the one real hazard of the header comment.
- **Integration point**: Row N4 text kept; the check wording is shared with Change 13, in one Task 7 bullet:

```text
- The header comment of `launch-prompt.md` names the `round` block and holds neither `<ROUND>` nor `<PRS>`.
```

- **Risk**: Low.

### Change 8: N5 stays Medium, rows corrected, the untested "no cap" rule gets a check
- **Source**: Base row N5; Round 2 advocate 2 "N5 / no cap"; Probe INV-015 and INV-021
- **Target**: Base, row N5 (replace the list of wrong rows by the checked list; add the wording)
- **Rationale**: C-013 (V2 80%), C-014 (V2 80%), X-003 (V2 65%). Verified in MATRIX: seven rows point at the wrong task: D2 (row INF-002) says Task 1, the contract line is Task 2; D3 (INF-003) says Task 11, the skill sentence is Task 5; E6 (INF-016) says Task 1, should be Task 2; T8 (INF-030) says Task 7, the test is written in Task 6; T13 (INF-035) says Task 1, should be Task 6; T15 (INF-037) says Task 3, should be Task 6; B7 (INF-047) says Task 1, should be Task 10. Twelve rows show no task at all (D5, C-1 to C-4, T2, T7, T9, T12, B3, B4, B5), which V2 matched by hand to Tasks 1, 3 to 10. MATRIX is a script output of the reflect run, not a file of the plan package (the plan's `artifacts/` folder holds only `codegraph-grounding.md`), so the correction belongs to the card text, not to a plan edit. TASK:116 says "no upper bound and no cap constant" and nothing tests it (INV-015); the spec's hostile list also has a "numeric string with a space" case that TASK:95 omits (spec:207). Medium by the Round 1 agreement (matrix is a derived artifact; same class as N3).
- **Integration point**: Row N5 keeps its claim, the verified row list above, and the 0.75 figure marked "not reliable" (figure quoted from diff point C-013; not re-derived here). Replacement wording, one added sentence in Task 6, in the T11 clause of TASK:95:

```text
T11 also renders `--round 50` with prior pull requests 21 and 15, so that a hidden cap constant fails a test.
```

  Optional, same row: add the space case to T10's list. Neither edit is on the PASS list.
- **Risk**: Low.

### Change 9: New finding N8, line numbers cited by later tasks go stale (Medium)
- **Source**: Round 2 advocate 2, F4 section "New, not in the transcripts"; A-006 (BOTH 70%); Probe INV-011 (MEDIUM) and INV-012 (LOW, folded here)
- **Target**: Base, Findings table, new row after N7 (insert); Replacement wording entry
- **Rationale**: Verified against TASK and LP. Task 2 inserts the `Secrets:` line plus its blank separator after line 22 of LP (two lines), so every LP line from 23 down moves by two. Tasks that cite LP line numbers and run after Task 2: Task 3 ("lines 39-42; the opening paragraph at line 37", TASK:61) is the only one that acts on them. After Task 2 the four steps sit at lines 41-44 and the opening paragraph at line 39; replacing "lines 39-42" by number would delete the opening paragraph and leave old steps 3 and 4 doubled. Other LP citations are safe: TASK:65 reads the committed copy through `git show HEAD:`; TASK:23 (line 27) and TASK:24 (line 39 "today") describe the file as committed; Task 7's "lines 1-11" (TASK:105) lie above the insertion. The same defect in other files: Task 7 adds `"round"` to `LAUNCH_BLOCKS` (lines 295-309), so Task 8's citations of `_render` (line 331) and the stage-refusal test (lines 391-396) are off by one; Task 8 adds lines inside `render_prompt`, so Task 9's citations of `orca_worktree.py` (lines 892-914, 893-905, 912-913, 2007-2016) move. Every citation also carries a function or test name, so the defect is recoverable and the tests would catch a wrong deletion. Grade by the rule: Medium, because correcting the text changes no acceptance check (the one bullet that names a template line number, TASK:65, already reads the committed copy).
- **Integration point**: One Constraints bullet fixes all three tasks at once:

```text
- Every line number in this plan is a line of the file as it is committed before Task 1. Once an earlier task has edited the same file, find the text, not the number: Task 2 moves the lines of `launch-prompt.md` below line 22 down by two, Task 7 moves the lines of `tests/skills/test_issue_protocol.py` below line 309 down by one, and Task 8 moves the lines of `orca_worktree.py` below line 853.
```

  6 backticks, balanced.
- **Risk**: Low.

### Change 10: New finding N9, the Task 1 baseline log cannot support Task 10's comparison (Medium)
- **Source**: Probe INV-003 (MEDIUM, UNADDRESSED)
- **Target**: Base, Findings table, new row after N8 (insert); Replacement wording entry
- **Rationale**: Verified: TASK:36 saves only "the summary lines" of `uv run pytest -q` over five files; TASK:40 wants "the result of each of the five files" (one combined run gives one summary); TASK:145 requires that "no test that passed in `./artifacts/t1-baseline.log` fails". `pyproject.toml:112-113` sets `addopts` with `-v`, so `-q` cancels it and no test ids are printed. The probe reports skip marks in `test_closeout_protocol.py`, `test_issue_orca_worktree.py` and `test_issue_protocol.py`; my re-grep of the decorator forms finds at least one in each of those three files (1, 4, 1), so a passed-to-skipped shift cannot be seen from totals (the probe's exact counts were not re-verified). Medium: the check is satisfiable if the executor improvises a per-test log; no named outcome fails.
- **Integration point**: Replacement for the last paragraph of Task 1's text (TASK:36, the sentence that starts "Before any source edit") and a clause in Task 10's last bullet (TASK:145):

```text
Before any source edit, run `uv run pytest -q -rA` on each of those five files separately, and save for each file the list of test ids with their outcome (passed or skipped) to `./artifacts/t1-baseline.log`.
```

  and in TASK:145 "no test that passed in `./artifacts/t1-baseline.log` fails" becomes "no test id that passed in `./artifacts/t1-baseline.log` fails or is skipped". Balanced.
- **Risk**: Low. `-rA` is a standard pytest option; the executor confirms with `uv run pytest --help` before relying on it.

### Change 11: New finding N10, "byte-identical to its render before this task" has no reference value (Medium)
- **Source**: Probe INV-004 (MEDIUM, UNADDRESSED)
- **Target**: Base, Findings table, new row after N9 (insert); Replacement wording entry
- **Rationale**: Verified: TASK:110 (Task 7) and TASK:120 (Task 8) compare a render with "its render before this task". `git show HEAD:` is not that state, because Task 2 and Task 3 have already changed the template; nothing in Tasks 1 to 6 saves a render; the only artifact is the summary log (TASK:36). Same class as F4 (a check with no reference value), but satisfiable if the executor snapshots before editing, so Medium; no named outcome fails.
- **Integration point**: Add one sentence at the start of Task 7's text and of Task 8's text:

```text
Before editing, render the prompts of the Task 2 matrix (levels `worktree` and `full`, with and without `--submit`, no stage and each stage in `STAGES`) and save them to `./artifacts/t7-before-render.txt`; the last bullet compares against that file.
```

  (in Task 8 use `./artifacts/t8-before-render.txt` and "the second bullet"). Balanced.
- **Risk**: Low.

### Change 12: New finding N11, no rule for an unsatisfiable check (Medium)
- **Source**: Probe INV-006 (MEDIUM, UNADDRESSED); diff points A-004 (BOTH 65%), A-007 (V2 60%), C-026 (unresolved, 50%)
- **Target**: Base, Findings table, new row after N10 (insert); Replacement wording entry
- **Rationale**: Verified: a case-insensitive search of TASK for "stop" finds only the verb inside TASK:140 and :151 ("Report any failure that is not caused by this plan" and the PR-body text); there is no stop-and-report sentence in the Constraints (TASK:17-26); the rule exists only at source.md:216. TASK:143 requires `make verify-sync` and `make lint` to exit 0 while TASK:140 says to report failures not caused by the plan and not fix unrelated files; a red unrelated lint, or a red Task 1 baseline (TASK:40 "zero failures"), leaves "stop or bend the test" open. This also resolves the unresolved debate point C-026: with the rule in the plan, the question whether a run stalls or bends no longer depends on a rule outside the plan. Medium: it adds a rule and changes no check.
- **Integration point**: New Constraints bullet:

```text
- If an acceptance check cannot be met without changing what a test asserts, or a baseline file or `make lint` is already red for a reason this plan did not cause, stop and report it in `./artifacts/`; never weaken a test to make a check pass.
```

  Balanced (2 backticks).
- **Risk**: Low.

### Change 13: New finding N12, the header-comment update can break T16 (Medium)
- **Source**: Probe INV-018 (MEDIUM, UNADDRESSED)
- **Target**: Base, Findings table, new row after N11 (insert); shares its wording with Change 7
- **Rationale**: Verified: T16 asserts `<ROUND>` and `<PRS>` occur "in the template only inside `block:round`" (spec:260); Task 7 also rewrites the header comment (TASK:105); that comment already documents the slots `<N>` and `<R>` (LP:8); TASK:23 allows `<ROUND>` and `<PRS>` "inside the `round` block only". If the update names the new slots in the comment, T16 fails at Task 8 and no bullet says the comment must not hold them. Medium: the Constraints sentence already forbids it, so a careful executor avoids it; no named outcome fails by the plan's own text.
- **Integration point**: The Task 7 bullet quoted in Change 7 ("names the `round` block and holds neither `<ROUND>` nor `<PRS>`").
- **Risk**: Low.

### Change 14: New named risk R-1 for the claim "the Blocking rewordings make the plan executable" (from INV-022)
- **Source**: Probe INV-022 (MEDIUM, UNADDRESSED) and INV-021 (coverage claim part, already in Changes 6 and 8)
- **Target**: Base, new section "Residual risks" after "What I checked" (insert)
- **Rationale**: The probe lists four falsifiers that remain after the Blocking rewordings: N10 (no reference render), N11 (no stop rule; TASK:140 against :143), N9 (TASK:145 cannot be evaluated from summary lines), N12 (T16 against the header comment). Each is now a finding with its own wording (Changes 10 to 13), so the risk entry names them and states the limit: after the five PASS edits the plan runs, but an executor must improvise around N9 to N12 and around the untested rules of N3 and N5. The card must not claim "executable after these wording fixes" without that sentence. Not counted in `finding_counts` (a named risk, per the instruction). Probe rows INV-001, 002, 005, 010, 013, 019, 020, 023 are ADDRESSED and are cited only in the checked list.
- **Integration point**: New section, three lines: the four ids, the sentence above, and the pointer "Eight LOW findings of the probe (INV-007, 008, 009, 012, 014, 015, 016, 017) are listed in `D/invariant-probe.md`; INV-012 is folded into N8 and INV-015 into N5; the other six are not folded (see R10)".
- **Risk**: Low.

### Change 15: Append two verified no-defect checks from Variant 1
- **Source**: Variant 1, "What I checked and found no defect in", bullets 5 and 6; diff points C-021 (V1 70%), C-022 (BOTH 60%), U-002, U-004
- **Target**: Base, "What I checked and found no defect in", after the pinned-tests paragraph (append two sentences)
- **Rationale**: Verified in the plan text: the keep logic of `cmd_prompt` checks the `--out` file (`Path(args.out).is_file()` at ORCA:903, cited by the spec, spec:214), so a distinct `--out` per round fits it without a change; TASK:25 leaves the keep logic untouched. The deferred items (round-launch loop, cap, gate field, brief head, closeout audit) appear only in Task 11's PR body (TASK:151), not as work. Both are low value but true and V1 won the first at 70%.
- **Integration point**: Two sentences added to the third paragraph of the checked section.
- **Risk**: Low.

### Change 16: One grading scheme, `finding_counts`, F3 kept with both sets of evidence, N6 and N7 kept
- **Source**: Base grade column; diff points S-004 (V2 82%), C-002 (V2 75%), C-024 (unresolved, 50%); Base rows F3, N6, N7; V1 section "T1 finding F3: REFUTED"
- **Target**: Base, header and Findings table (restructure the grade column; keep rows)
- **Rationale**: One scale, no severity word: V1's "MEDIUM" column is dropped (S-004: the calibrator flagged the mix); "Drift" is dropped (C-024 unresolved, but the single-scheme requirement decides it). Grade vocabulary: Blocking (decision|missing|safety), Medium, Note. All four Blocking rows are `decision` (the plan needs a wording decision; nothing is missing or unsafe). F3 stays REFUTED, with the union of the evidence from both cards: TASK:40 ("zero failures" at Task 1) is exactly spec check B1 (source.md:207, "all green before any edit"); TASK:145 says "All six test files pass, and no test that passed in the baseline fails", which sits beside it without contradiction; the stop-and-report rule (source.md:216) covers a red baseline; the Tier 1 card's fix ("let Task 1 record the baseline as it is") would delete check B1, so it is not applied (R5). N6 (`git status --short -- src tests` cannot list `.claude/` mirrors, TASK:144, Makefile:109-157) and N7 (the Constraints say "Edit only files under `src/superclaude/` and `tests/`", TASK:21, while Tasks 1, 10, 11 write into `./artifacts/`, TASK:36, :140, :151) stay Note and keep their base text; neither has wording and neither needs it.
- **Integration point**: Header gets `finding_counts: {blocking: 4, medium: 8, note: 3}` and the one-sentence grading rule (Overview, item 2). The `confidence:` line is recomputed: neither self-reported value is carried (V1 0.97, calibrated 0.76; V2 0.86, which Round 2 advocate 2 puts near 0.7 after the F4 miss); leave the value to the calibration step.
- **Risk**: Low.

### Change 17: Verdict line, Card checks line and "What would make it PASS"
- **Source**: Base header and "What would make it PASS"; Round 2 advocate 1 and 2 wordings; Changes 1 to 4 and 12
- **Target**: Base, header lines and last section (replace)
- **Rationale**: Base says "Four acceptance checks cannot pass: F1, F2, N1, N2". After the debate the four are F1, F2, F4, F5 (C-023, V1 wins 75%; N1 is Medium). Verdict stays FAIL. The minimal list of plan text edits that turns it into PASS (no Blocking left) is five edits:
  1. Task 1, first acceptance bullet (TASK:39): the wording of Change 2 (F1).
  2. Task 3, last acceptance bullet (TASK:67): the wording of Change 3 (F2).
  3. Constraints: add the numeric-order bullet of Change 3 (F2 holds only under that order).
  4. Task 3, second acceptance bullet (TASK:65): the wording of Change 1 (F4).
  5. Task 6, eighth T1 anchor (TASK:95): the wording of Change 4 (F5).

  Everything else (N1, N3, N5, N8 to N12 and the Notes) is Medium or Note and does not block; the card lists the Medium wordings as recommended, in the order N11, N8, N9, N10, N12, N1, N3, N5, N4. Do not apply the Tier 1 card's F3 fix.
- **Integration point**: Replace the header sentence by "Verdict: FAIL. Four acceptance checks cannot pass as the plan writes them (F1, F2, F4, F5); each needs a one-line wording fix, listed below." Card checks line: "F1 CONFIRMED, F2 CONFIRMED, F3 REFUTED, F4 CONFIRMED, F5 CONFIRMED." Replace "What would make it PASS" by the list above.
- **Risk**: Low. A wrong edit list would send the workflow to repair the wrong text, so each item names its TASK line and its Change.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| R1: S-004, C-002, C-024 | V1 gives each finding a second column, "Category: Drift", and a separate "Severity: MEDIUM" beside "Blocking (decision)". | Both advocates conceded the mix (Round 1 advocate 1 concession 1; Round 2 advocate 1 response 1); the calibrator flagged it; V2 wins S-004 at 82%. The single grading scheme requires one scale. C-024 is unresolved in the matrix (50%), "Drift" is a post-execution taxonomy and fits a plan defect badly (Round 2 advocate 2 response 6). |
| R2: S-002 | V1's eight-column findings table. | V2's five columns win at 60% (both advocates, Round 2); the extra columns are exactly R1. The merged card adds one thing only: a "replacement wording" section. |
| R3: C-003, C-027, S-006 | V1's fix text "stop or change the tests" (F1) and "change the order or the list" (F2, F5): consequence cells with no wording. | V2 wins C-003 at 90% and C-027 at 85%; advocate 1 conceded in Round 1 (concession 2) and adopted V2's wording; "change the tests" is the thing the plan must not allow (Round 1 advocate 2). Replaced by the exact wordings of Changes 2 to 4. |
| R4: C-005, X-004 | V1's alternative for F2: move Task 5 before Task 3, or add Task 5 to Task 3's dependencies. | Round 2 advocate 2 shows it changes the plan's shape for no gain; adding T17 to the expected failures plus a stated numeric order is smaller and keeps each Depends-on line minimal (TASK:81). V1's point stands as a plan gap and is recorded as the order sentence (Change 3). |
| R5: C-006, F3 | The Tier 1 card's F3 fix: let Task 1 record the baseline as it is, and the claimed inconsistency between "zero failures" (TASK:40) and Task 10 (TASK:145). | Both cards REFUTE F3 (C-006, V2 68%). TASK:40 is spec check B1 (source.md:207); the spec's stop rule is source.md:216; applying the fix would drop a spec check. Kept as REFUTED in the card (Change 16). |
| R6: S-007, U-003 | V1's adherence summary (11 units, 8 adherent, 3 Drift). | The debate gave S-007 to V1 at 60% and found the arithmetic sound (task units, not findings; Round 2 advocate 2 response 6), but it uses the Drift taxonomy (R1), adds no information that the findings table does not carry, and the single-scheme requirement removes the category it counts. Value Low (U-003). |
| R7: C-017, X-003 | V1's claim "No missing design deliverable" without the matrix caveat. | True for deliverables, but V2's point is the one that matters for the 0.75 coverage figure (X-003, V2 65%; C-013, V2 80%; verified in MATRIX rows INF-002, 003, 016, 030, 035, 037, 047). Kept in N5 with the caveat. |
| R8: C-010 | V2's grade Blocking for N1 and the sentence "Task 6 cannot pass as written". | Overstated: T10 fails as a whole at Task 6 (C-010, V1 80%); V2 withdrew it in Round 1 (concession 2) and Round 2 (response 2). Replaced by Change 5 (Medium, narrower claim). |
| R9: U-013, C-023 | V2's "What would make it PASS" as the complete list (four fixes: F1, F2, N1, N2) and the verdict sentence "Four checks cannot pass: F1, F2, N1, N2". | Missing F4 (X-001, V1 90%) and carrying N1 as Blocking (R8); Round 2 advocate 2 says a plan fixed only with that list "would still stall at Task 3". Replaced by the five-edit list of Change 17. |
| R10: probe LOW findings | Folding all eight LOW probe findings (INV-007, 008, 009, 012, 014, 015, 016, 017) into the card. | The instruction asks for the seven MEDIUM only. INV-012 is folded into N8 and INV-015 into N5 because they share evidence; INV-007 (`ruff format` remedy), INV-008 (`.claude/` guard in the executor session), INV-009 (rename rule), INV-014 (step number in the skill sentence), INV-016 (three other files load `orca_worktree.py`) and INV-017 (T13 needs level full) stay in `D/invariant-probe.md` as LOW, referenced by the R-1 pointer and not counted. |
| R11: S-009, C-025 | Carrying either self-reported confidence (V1 0.97, calibrated 0.76; V2 0.86). | Both overshoot (Round 2 advocate 1 response 9, advocate 2 response 10); the merged card's confidence is left to the calibration step (Change 16). |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | F4 missing again, so a plan fixed from the card still stalls at Task 3 | Remove the F4 row; restore base verdict text |
| 2 | Low | Task 1 stays unsatisfiable (T3 and T7 pass at baseline) | Revert to base F1 row |
| 3 | Low | Task 3 stays false (T17), or the wording is false if tasks do not run in order | Revert to base F2 row; drop the Constraints bullet |
| 4 | Low | T1 anchor never matches; the run stalls at Task 8 | Revert to the Round 1 wording (no closing backtick) with the backtick imbalance noted |
| 5 | Low | N1 overstated again (Blocking) or understated | Revert to base N1 row |
| 6 | Low | Docstring sentence stays unchecked | Remove the added bullet |
| 7 | Low | N4 grade disputed; cosmetic only | Restore Medium |
| 8 | Low | Matrix row list copied wrong into the card | Re-read MATRIX rows INF-002, 003, 016, 030, 035, 037, 047 |
| 9 | Low | Stale line numbers keep misleading Task 3, 8, 9 | Remove the Constraints bullet and the N8 row |
| 10 | Low | Task 10's baseline comparison has no data | Revert N9 row and the two edits |
| 11 | Low | "Byte-identical" checks vacuous | Revert N10 row |
| 12 | Low | Executor bends a test to pass a check | Revert N11 row and the Constraints bullet |
| 13 | Low | T16 fails at Task 8 over the header comment | Revert N12 row; Task 7 bullet shared with Change 7 |
| 14 | Low | The card overclaims that the plan is executable after the PASS edits | Remove section "Residual risks" |
| 15 | Low | None (additive, true) | Remove two sentences |
| 16 | Low | A second severity word or wrong counts survive, so the workflow misreads the grade | Recount rows: Blocking F1, F2, F4, F5; Medium N1, N3, N5, N8 to N12; Note N4, N6, N7 |
| 17 | Low | Workflow repairs the wrong lines of TASK, or reads PASS for a plan that still has a Blocking row | Revert to the base verdict and PASS list; re-derive the five edits from Changes 1 to 4 |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-01
