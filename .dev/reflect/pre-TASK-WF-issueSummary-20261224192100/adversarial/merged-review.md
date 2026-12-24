# Merged plan review: worker questions around background task notices (issue 1700)

<!-- Source: Base (card B, opus:qa, variant-2-original.md), restructured per refactor-plan.md -->

**Verdict: FAIL** (6 Blocking, 4 Medium in the plan, 1 follow-up). No tests were run.

File names used under Evidence (all under `/home/coder/workspaces/worktrees/IronClaude/issue-1700/`):

- `plan`: `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-191500/TASK-WF-issueSummary-20261224-191500.md`
- `source`: `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-191500/source.md`
- `sweep` (lists open questions): `src/superclaude/cli/sweep/asks.py`
- `ingest` (saves them to the question record): `src/superclaude/cli/asks/decision_ingest.py`

## Findings

| id | grade | claim | evidence | fix |
|---|---|---|---|---|
| R-01 | Blocking (Decision) | Late output from an `ask` or a resumed question counts as an answer too widely: naming the output file is enough, so a partial read of a send receipt closes an unanswered question. | plan:60,64,83; sweep:358-362,455-458; `tests/sweep/test_asks.py`:462 | Accept late text only from a whole-file `Read` (no offset, no limit), a plain `cat <path>`, or JSON with a non-empty `result.answer`. The read must not be an error, and an empty-file or unchanged-file placeholder answers nothing. Test `tail -n 2`, `ls -l` and an offset `Read` of a receipt-only file. <!-- Source: B-F1, A#2, INV-001 --> |
| R-02 | Blocking (Missing) | One question read in two separate passes over the saved records is recorded twice: the shell `ask` in one, its printed copy in the next. | source:31; plan:45,50; ingest:816-817,915-922 | Do not record a printed copy of a pending shell `ask` again, using the same copy rule the open-question list uses (sweep:864-886). <!-- Source: A#1, B-F4, debate X-001, INV-003 --> |
| R-03 | Blocking (Decision) | Output that is empty after cleanup settles a question. | plan:60,71,83 | Require non-empty text after cleanup before plain text settles anything. The keep-alive-only test includes a successful exit line. <!-- Source: A#3 --> |
| R-04 | Blocking (Decision) | A job notice still drops a question file written before it, so the question returns under a second id. | plan:15,29; sweep:610-613; ingest:399-407 | Use the plan's new person-reply check in `_file_asks` too, and test this order. <!-- Source: B-F3, raised to Blocking in round 2 --> |
| R-05 | Blocking (Decision) | A plain answer such as `1` parses as JSON and can be rejected. | plan:83,90; sweep:455-458 | Apply the JSON rule only to an object with a `result` object; judge everything else as plain text. Test the answer `1`. <!-- Source: B-F5, raised to Blocking in round 2 --> |
| R-06 | Blocking (Missing) | No combined check with issue 1685 (letting Decide answer workers), which shares the question-recording code. | source:13,46; plan:19 | The plan says whichever change merges second runs both issues' tests, and this task states whether 1685 is in its base. <!-- Source: B-F6, raised to Blocking in round 2 --> |
| R-07 | Medium | The plan does not say which questions a late check reply may answer when no job completion notice is seen. | plan:62,69-71 | Use the questions waiting when the check command's own result arrived. <!-- Source: B-F2 --> |
| R-08 | Medium | A background command that checks for replies and then asks can let an older reply close the new question. | sweep:450-454; plan:62 | Split its late text at the send receipt, as for its own result, and test it. <!-- Source: INV-004 --> |
| R-09 | Medium | A reply already returned by `ask --resume` may show again in a later check and close a second question (unverified). | sweep:462-468 | Treat a reply whose text equals an answer already returned by resume as used; test with two open questions. <!-- Source: INV-005 --> |
| R-10 | Medium | The planned tests may not match the record shapes real session transcripts use (no real transcript was inspected). | plan:60-64,69; sweep:72-78 | Build tests on observed record shapes, from a captured transcript of a background ask and check (no paid run). <!-- Source: INV-006 --> |
| R-11 | Medium (follow-up candidate) | A printed `DECISION NEEDED:` question is already dropped today by a later background notice. This is outside the issue's three cases. | sweep:89-98,114; plan:20 | None in this plan, which keeps the behaviour on purpose. Consider a follow-up issue. <!-- Source: INV-002 --> |

## Checked and found sound

<!-- Source: Base (card B), finding references renumbered; not re-run during the merge -->

- Coverage: both numbered requirements and all seven inferred rows have a home in a task or constraint. The missing spans are those in R-02 and R-06.
- Task 1: the before-test fails on today's code (`sweep`:692), and the random reference-loop test can pass unchanged.
- Task 2: the before-test gives two recorded questions today and one after the change; dropping the notice is necessary.
- Tasks 3 and 4: each main before-test case fails today, since neither a file read nor a resume is tracked.
- Callers: `probes.py`:1110 is the only production caller of `detect_asks` outside `sweep` and `ingest`; `_settled_by` picks up Tasks 3 and 4 without an edit.
