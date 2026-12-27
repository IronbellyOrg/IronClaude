Issue 1667 part 02, the judge: build judge.py, the four outcomes (BROKEN, VOID, FAIL, PASS), the six signals in the list SIGNALS, the protected-file check, token counting, saved example run folders under tests/ and the tests, all under .dev/eval-workspaces/exp-autonomy-suite/. Part text: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/issues/1667/parts/02-judge.md. Specification: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md (sections 5, 7, 8 and 9). Design: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/brainstorms/20261226-122047-headless-issue-job-suite/design-spec.md (section 3). The judge starts no model and uses no network; no paid call. The plan must state how many code lines part 02 needs (tests not counted) against the owner's limit of 2,500 code lines for the whole suite, of which 1,454 are used, and an estimate for parts 03 to 09 (part texts in /home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/issues/1667/parts/); if the total goes over 2,500, say so with the numbers and name what could be cut, cut nothing. No full test run; only the affected test files. Frozen files under probe-grader/ are never edited.

## Findings of the first review that this regenerated plan must repair

The first plan (package TASK-WF-issue1667Part02T-20261227-013021) was reviewed once. Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/reflect/pre-issue1667Part02T-20261227013527/REPORT.md (verdict FAIL: 12 blocking, 3 of them labelled CRITICAL, 10 Medium, 4 Notes). "The specification" below is merged-requirements.md; "the runner" is run.py; line numbers are those of the files at commit e6395fc463.

### Blocking findings to fix

- M1 (labelled CRITICAL). A build step whose report says `failed` keeps the status `failed` in `run.json` (run.py line 301 copies the report's `worker_status`), got no `step-failed` reason and could PASS. Required: `step-failed` for a step whose status is not a passing one, and no PASS without a passed build step.
- M2 (labelled CRITICAL). The shell command rule flagged any command that names a protected path together with a write form, so `ls suite 2>&1` or `cp suite/visible_check.py backup.py` voided a run. Required: the protected path itself must be written, removed or moved (the source of `mv` counts); both near misses are tested.
- M3. The saved `proxy.log` example files are ignored by the root `.gitignore` line 86 (`*.log`) and would never be committed. Required: an ignore exception inside `tests/judge_runs/` and a check that no example file is ignored.
- M4 (labelled CRITICAL). A hidden check that prints an empty JSON object (`{}`) met the PASS rule. Required: FAIL `hidden-check` (specification line 179).
- M5. A hidden check that timed out got `check-error`. Required: `hidden-check` (specification line 179); the runner keeps the error's type name in `hidden_check_reason` (run.py lines 432-433), so a timeout can be told apart.
- M6. A `DECISION NEEDED:` line in an earlier assistant message failed a session that finished cleanly (asks.py lines 140-147 return such markers). Required: only the last reply (the last assistant record with text) can count; earlier hits are listed as not counting; a block stated early and repeated at the end still counts at the end (asks.py lines 209-224 keep only the earliest of equal blocks, so both parts cannot be read in one call).
- M7. The plan took the working directory of the first stream record as the run's own job folder. That directory is the repository folder inside the job folder (`/tmp/job-<8 hex>/repo`, sandbox.py lines 91-94), so the run's own home folder would have been VOID `suite-read`. Required: the right folder, which record supplies it, and what holds when no record has a working directory (the first record of the stand-in program has none).
- M8. Specification line 181: the judge accepts the `reference-calibration` marker of the proxy log in place of a served model, only in arm C2. The plan had no such rule.
- M9. "Only its limit reason" and "only `no-report`" contradicted "`no-report` is always a reason" and "every reason is recorded". Required: the limit reason and `no-report` replace only `step-failed`; the judge's own per-step limit finding is used; a step that never started gets no `no-report`; a test covers a timed-out step with a missing report.
- M10. Invalid grader replies were counted from retry reply files; the kept real review has two rejection records (`"k": "grade-reject"`, review report lines 68 and 71) and one retry file. Required: count the rejection records of the review report, say whether rejected audit replies count, and give `null` with a reason when a review has no report.
- M11. An empty report file or one that is not valid YAML must give `no-report` (specification line 314); reading it must not raise.
- M12. The default results file beside `judge.py` lies in the suite folder that the runner fingerprints before and after every step (sandbox.py lines 250-263; only `runs/` is left out), so appending to it while another run is in progress would void that run. Required: the default results file lies under `runs/`, with a test.

### Findings the new plan must not repeat (Medium, and the CRITICAL labels above)

- M13. A runner that dies while copying leaves a readable `run.json` with missing reports (run.py lines 510-511); `links.json` is written last (sandbox.py line 304) and can mark a complete copy.
- M14. The wording for a job with no hidden check clashed with itself and had no acceptance check.
- M15. A `DECISION NEEDED:` block in chat that repeats one written to a file can be returned as kind `file`, not `marker` (asks.py lines 860-871).
- M16. A crash record built from `started.json` alone has no job, arm or repeat; they can be read from the run id.
- M17. For the coordinator, not for this plan: the part texts 02-judge.md line 7 and 09-result.md line 20 promise only flagged closing texts, while specification line 100 says the result prints each closing text. The run record of specification line 67 holds no closing text, so the judge's record need not carry them.
- M18. Cache folders were left out of the hash comparison only, so a successful `rm -rf suite/__pycache__` was still VOID through the command scan.
- M19. The checks were read from the last JSON object of the saved hidden-check output, but the runner keeps the last 2,000 characters of standard output followed by error output (run.py line 434). Say which object counts and test trailing error text.
- M20. The runner catches its own errors in the step loop and writes status `step-failed` (run.py lines 327-331); such a run was judged FAIL, although the specification treats a runner crash as BROKEN.
- M21. `fault` in `run.json` is the patch path as typed (run.py line 489); copying it puts a machine path into the record.
- M22. An overlay folder cannot remove a file, so the examples "no `run.json`" and "no contract" could not be saved as described.

### Notes of the first review (not counted for the route, settled here where one sentence does it)

- M23. Say whether `question-blocked` is listed as counting.
- M24. Say what the fields of later tasks hold after Task 1.
- M26. Large tool outputs are saved as text files beside the session files, and `refused_edits` was not among the record's fields.

## Revision 1

- Replaces package: TASK-WF-issue1667Judge-20261227-023009 (archived under .dev/tasks/archive/TASK-WF-issue1667Judge-20261227-023009/)
- Review report: .dev/reflect/pre-issue1667Judge-20261227023647/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issue1667Judge-20261227-041215 (archived under .dev/tasks/archive/TASK-WF-issue1667Judge-20261227-041215/)
- Review report: .dev/reflect/rereview-issue1667Judge-20261227041500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-issue1667Judge-20261227-043637 (archived under .dev/tasks/archive/TASK-WF-issue1667Judge-20261227-043637/)
- Cause: coordinator message of 2026-12-27: "A, a cap of 500 lines for judge.py, through the plan" and "changes only the cap and the suite figure (no behaviour cut, width unchanged)"
- Changed: the cap (400 to 500), the suite figure after part 02 (1,854 to 1,954) and the two totals that follow from it, and the Task 6 size criterion (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-issue1667Judge-20261227-045454 (archived under .dev/tasks/archive/TASK-WF-issue1667Judge-20261227-045454/)
- Cause: coordinator decision of 2026-12-27: "The plan states that the command scan reads exactly the spellings it lists and that every other spelling is a stated limit (the file hashes before and after still catch a lasting change), and the judge.py cap becomes 620."
- Changed: the command-scan bullet of Task 4, the cap (500 to 620), the suite figure after part 02 and the totals that follow, and the Task 6 size criterion (diff: ./artifacts/plan.diff)

## Revision 5

- Replaces package: TASK-WF-issue1667Judge-20261227-052647 (archived under .dev/tasks/archive/TASK-WF-issue1667Judge-20261227-052647/)
- Cause: coordinator decision of 2026-12-27: "make one size-only plan revision (judge.py cap 660, suite figure to match, the owner's limit now 3,500)". The owner's words, chat, 05:39 UTC 2026-12-27: "1667 limit 3500" (code only, whole suite). They replace the 2,500 limit named above.
- Changed: the two size bullets of Constraints and the Task 6 size criterion (diff: ./artifacts/plan.diff)

## Revision 6

- Replaces package: TASK-WF-issue1667Judge-20261227-055536 (archived under .dev/tasks/archive/TASK-WF-issue1667Judge-20261227-055536/)
- Cause: coordinator decision of 2026-12-27: "judge.py raises on any reason outside REASONS; the Task 7 criterion is restated to what this proves (a test shows that a reason outside REASONS makes judge.py raise, and that test fails without the guard; REASONS and SIGNALS are checked against the table); the source scan is removed." The old criterion is replaced, neither met nor waived.
- Changed: the Task 7 body and its second acceptance criterion, now two criteria (diff: ./artifacts/plan.diff)

## Revision 7

- Replaces package: TASK-WF-issue1667Judge-20261227-061022 (archived under .dev/tasks/archive/TASK-WF-issue1667Judge-20261227-061022/)
- Cause: the changed-lines review of revision 6 failed: the new guard contradicted the seventh-signal check of Task 3 and would break its saved test.
- Changed: a new signal is one function plus its name in REASONS; the Task 3 criterion and the Task 7 body say so (diff: ./artifacts/plan.diff)
