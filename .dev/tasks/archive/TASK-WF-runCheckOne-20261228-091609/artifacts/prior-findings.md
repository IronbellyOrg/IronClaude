## In plain words

Background: a check of the plan for part 09 of issue 1672 (freeze and run the "remove the fix and rerun its tests" check), before the plan is run.
What each answer does: No answer needed in this file. Verdict: FAIL, on one point that one added plan step would fix.
Risks: as written, the paid model-reader step can spend more than the 10 US dollar limit if many cases are flagged (about 19 with ties between readers, 25 or more without). The money cannot be taken back.

# Plan review: part 09, issue 1672

Verdict: **FAIL** (2 of 3 reviewers after debate). Run status: partial. Tier 2. Coverage: 16 of 17 requirements of this part fully, 1 partly (waiting for the coordinator's word, see M1).

Short names used below, all under `/home/coder/workspaces/worktrees/IronClaude/`:
- plan: `issue-1672/.dev/tasks/to-do/TASK-WF-runCheckOne-20261228-085849/TASK-WF-runCheckOne-20261228-085849.md`
- source: `issue-1672/.dev/tasks/to-do/TASK-WF-runCheckOne-20261228-085849/source.md`
- spec: `Coordinator/.dev/issues/1672-o1/issue.md`
- code folder: `issue-1672/.dev/eval-workspaces/exp-proof-checks/`

## Blocking

**B1. The dollar limit is not checked ahead of spending.** Grade: Blocking (Decision). Affects the paid `proof.py read --live` step in Task 3.
- The reader code compares money already spent before each call (`readers.py:138`) and adds the new cost afterwards (`readers.py:150`). The step's opening check counts calls but does not estimate their cost (`proof.py:158-162`).
- The plan tells the implementer to stop "If the runner says the ceiling would be passed" (plan:21). For dollars the runner does not forecast that.
- 4.46 dollars is already spent. Full reader calls in the saved replies cost 0.40 to 0.66 dollars (`results/weaker_tests.round1.replies.jsonl:5-12`).
- The overshoot is at most one call. The last acceptance check (plan:72) would then fail after the money is gone.
- Likelihood: low. It needs many flags; the five trial cases raised none (`fix_removed/PLAN.md`, "Pilot").
- Fix: add to Task 3, before the paid step: "Count the flags; if (4 + 3 calls for every 6 flags, rounded up) times 0.66 dollars exceeds what is left of 10 dollars, stop and ask the coordinator." The 3 assumes every batch needs the tie-break reader, because ties are only known after paying.
- Dissent: one reviewer graded this Medium.

## Medium (warnings, they do not fail the plan)

- M1. The coordinator's order is "plan and sha256 first, my approval, then build" (source:8). No plan step waits for that approval. It holds only if the plan is started after approval.
- M2. The results file (plan:65) does not list left-out or broken cases with reasons, or token counts. The whole-issue report needs them (spec:67), and the raw files are not in git.
- M3. An unclear hand-written example can stop all reading (`readers.py:164-167`). The result is first incomplete and the coordinator is asked for a second round (plan:70); it ends as FAIL (not shown) only if that is refused or unaffordable.
- M4. Readers are not shown changed Markdown files outside `tests/` as part of the fix (`fix_removed/check.py:64`), so a test of that text can look unrelated.
- M5. Readers' instructions (`prompts/reader.md`) do not explain a cut diff, and the results do not count cut items.

## Notes

- N1. The plan's figures script text (plan:34) does not say to count only scored rows. No effect today.
- N2. "Broken rows carry no time" (source:19) is not always true. No effect on the figures.
- N3. If all 40 cases were broken there would be no median time.
- N4. A temporary-folder cleanup error in the control runs saves no control rows at all (`fix_removed/check.py:311-315`, `proof.py:101-104`); the run can be repeated.

## Inferred requirements (Pass 2)

The spec has no numbered requirement IDs, so all 17 were read out of its text. Table with quotes and lines: `artifacts/coverage-matrix.md`. 16 matched a plan line fully; the coordinator's word for paid calls (spec:157) only partly. Not counted: the whole-issue reporting lines (spec:66-68), which belong to part 12.

## Grounding gaps

None.

## Limits of this review

- The debate's 30-point scoring of the three reviewer cards was not run; grades are the per-point majority.
- The first-pass card was not separately re-graded; the three reviewer cards scored 0.56, 0.61 and 0.64, held down mainly by missing fixes and short file names.
- The newer review panel was not used (model names go through the gateway); the three-reviewer rotation ran instead.
- The author of the plan is unknown to the tool, so a reviewer may share the author's model. The grader shares a model with one reviewer.
- Nothing was executed: no tests, no `make`, no paid experiment calls.
- The review memory file was not updated, to keep this a review-only run.
