Build sub-issue 1887 (part 2 of 8 of the experiment of issue 1670): the two counting functions of the experiment, size.py with added_lines(start, final, exclude) and counter.py with same_place(reviews, trees) and due(counts), their tests tests/test_size.py and tests/test_counter.py, and a command in run.py that prints a table of both counts over the usable past cases. Everything stays under .dev/eval-workspaces/exp-subtract-first/, reuses cases.py and run.py that part 1 delivered there, makes no model call, and changes no file under src/. Rules and signatures: .dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md sections 5.6 and 5.8 and requirement FR-12, and .dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md section 4. The tests listed under 'Tests that must fail first' are written and seen failing before the code. Sub-issue text: @.dev/issues/1670/sub-issues/02-size-and-same-place-counters.md

## Findings of the first plan review that this plan must fix

The first plan for this request (package TASK-WF-buildSubIssue188-20261225-194525) was reviewed and failed with eight blocking findings. The review report is .dev/reflect/pre-buildSubIssue188-20261225194955/REPORT.md. The new plan must not repeat any of the points below.

Blocking findings to fix:

- M1: the counts table covered the 22 drawn cases of frozen/cases.json. It must cover the 42 usable past cases listed in .dev/eval-workspaces/exp-subtract-first/frozen/snapshot-list.tsv; a row whose snapshot is the word none prints missing and unknown.
- M2: the plan did not say at which moment the counter answers. A past case is replayed at its third attempt, which sees attempts 1 and 2 only (cases.py lines 214-215). The plan must name the files that are earlier fixes at that moment, say what due returns, say what the due column and the summary line print, and must not read review rounds sent after the replayed moment.
- M3: counting one fix per place per file counted a repair that passed twice (the repair file and the review of the same round both hold the finding line). The plan must state one counting rule that does not depend on matching finding ids, and test it with a failed repair, a repair that passed and two findings in one review.
- M4: the table passed only the review files it found, so a missing earlier review gave a number. The caller must always pass the expected review paths, present or not, and a table test must cover a missing earlier review.
- M5: past cases were counted with an empty exclude list, so the building run's own ledger and retry files counted as added lines. The plan must name one closed exclude list for past cases and say how delivered files under .dev/ are kept. Briefs sit beside the retries folder (artifacts/retries/T<n>_brief-<k>.md).
- M6: acceptance check 3 of the sub-issue (neither function writes a file or starts a process) cannot hold word for word for added_lines, which starts the git comparison the specification defines the count by. The plan must carry a named step that puts this conflict before the coordinator and records the answer. The git comparison stays.
- M7: no step measured the code against the limit of 1,300 lines. The design (design-spec.md line 184) says to count code files only against the limit, to report both counts, and to stop and ask when code alone passes 1,300. The last task must do that.
- M8: the no-write tests compared path listings. They must compare contents as well as paths over the whole temporary area and say whether a throwaway repository's .git folder is inside the compared area.

Medium findings and notes the new plan must not repeat:

- M9: the missing-family test must say "another place in the same file".
- M10: say how a status-only line such as "F1.1 open" is treated.
- M11: state the input format of the case list, the mark for drawn cases, the exit code when the list is absent, and where review files are read (three task folders exist: done, to-do and archive).
- M12: the failed snapshot is the state after the failed second attempt, not "the failed third attempt". Label it so.
- M13: do not claim a test shows the order of review files when it asserts nothing that depends on order.
- M14: the line-count list must include conftest.py.
- M16: the file-only count must follow the same counting rule as the main count.

## Revision 1

- Replaces package: TASK-WF-buildSubIssue188-20261225-203536 (archived under .dev/tasks/archive/TASK-WF-buildSubIssue188-20261225-203536/)
- Review report: .dev/reflect/pre-buildSubIssue188-20261225204219/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-buildSubIssue188-20261225-212851 (archived under .dev/tasks/archive/TASK-WF-buildSubIssue188-20261225-212851/)
- Review report: .dev/reflect/rereview-buildSubIssue188-20261225213500/rereview-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
