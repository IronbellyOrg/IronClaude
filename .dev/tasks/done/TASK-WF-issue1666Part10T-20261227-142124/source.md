Issue 1666 part 10, the result file (.dev/issues/1666/parts/10-result.md). Coordinator order 2026-12-27: 'The owner approved going with /sc:decide: issue 1666 stays open, parts 03 to 09 are not built, and part 10 (the result file reporting each saving as not run) is what is left.' Build result.md by a script from the frozen studies (.dev/tasks/done/TASK-WF-ruleCheck-20261227-080425 and TASK-WF-recorderWalk-20261227-103651, and the private frozen copies), nothing typed by hand: every case with token counts, wall time and spread; every failed or left-out run with its reason; every line of every pass rule, measured or marked not run with a reason; the recorder FAIL and each of the five savings as not run; a check that the hashes saved at each freeze still match; the limits of the experiment in plain sentences; files kept out of git with their sha256; tests first. Work only in .dev/eval-workspaces/exp-cost-recording/ and .dev/tasks/. No rescoring, no change to any frozen file, no paid model call, no full local test run, no follow-up issues.

## Part 10 of issue 1666 (copied from .dev/issues/1666/parts/10-result.md)

What it delivers:

- `result.md`, built by a script from the frozen studies. It lists every case, side, token count, time and spread; every failed or left-out run with its reason; every line of every pass rule; and one outcome per tested part: PASS, FAIL, or "not run" with the reason.
- A check that the hashes saved at each freeze still match.
- The limits of the experiment in plain sentences: small tasks may misstate savings on long work; 24 pairs come from only 8 tasks; the cheap-check shares come from two different places; what side A of the shared test limit was.
- A list of files kept out of git (session copies, logs over 1000 lines) with their sha256.

If the recorder failed in part 02, this part reports every saving as "not run" and is the only part after 02.

Acceptance checks (the five criteria of the issue):

- Plan, cases, versions, scorer and pass rule were hashed before scoring and still match.
- The result file shows every number, the spread, and every failed or left-out run.
- One PASS or FAIL per tested part; nothing live changed.
- Every pass-rule line is measured and reported.
- The runner's own tests pass.

Also: the full test suite, the style check and the check that source and local copies agree all pass (one full run, started only on the coordinator's word); only files under `.dev/eval-workspaces/exp-cost-recording/` and `.dev/tasks/` changed against `origin/integration`.

Tests written first:

- A missing verdict or a missing pass-rule line makes the script fail.
- A saving marked "not run" without a reason makes the script fail.
- A hash that no longer matches makes the script fail.

## Revision 1

- Replaces package: TASK-WF-issue1666Part10T-20261227-141600 (archived under .dev/tasks/archive/TASK-WF-issue1666Part10T-20261227-141600/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/reflect/pre-issue1666Part10-20261227141700/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issue1666Part10T-20261227-141834 (archived under .dev/tasks/archive/TASK-WF-issue1666Part10T-20261227-141834/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/reflect/rereview-issue1666Part10-20261227142100/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
