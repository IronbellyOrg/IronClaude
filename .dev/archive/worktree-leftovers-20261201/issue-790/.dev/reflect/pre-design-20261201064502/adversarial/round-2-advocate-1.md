# Round 2 advocate: Variant 1 (reviewer card 1, analyzer lens) - rebuttals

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
