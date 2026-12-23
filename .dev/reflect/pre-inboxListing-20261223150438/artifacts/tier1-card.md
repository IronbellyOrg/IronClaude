# Tier 1 card: pre-execution review of TASK-WF-inboxListing-20261223-150208

Inputs (repo root `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2`):
- Spec: `.dev/tasks/to-do/TASK-WF-inboxListing-20261223-150208/source.md`
- Plan: `.dev/tasks/to-do/TASK-WF-inboxListing-20261223-150208/TASK-WF-inboxListing-20261223-150208.md`

## Coverage (requirements have no ids, so all are inferred)

| Spec requirement | Spec lines | Plan |
|---|---|---|
| One allowed argv, limit in one place, everything else refused | source.md:23 | Task 1, plan lines 30 and 51 |
| Unread rows only, own wake and ask relay left out | source.md:24 | Task 1, plan lines 35 and 52 |
| No second wake, shown by a test | source.md:25 | Task 1, plan lines 41 and 53 |
| Dated runbook line, record kept | source.md:26 | Task 2, plan lines 61-72 |
| Six named files | source.md:28-32 | Tasks 1 and 2 |
| Out of scope held | source.md:34-38 | Constraints, plan lines 19-22 |
| pytest passes, changed tests fail first, make lint | source.md:42-43 | plan lines 50 and 54 |

## Candidate findings

F1 (graded Blocking, Decision): the acceptance line at plan line 50 says "the new and changed tests fail against the old source". Plan line 38 also changes the failure and integration tests. Failure and budget tests such as `tests/sweep/test_inbox_source.py:383` (orca missing) and `tests/sweep/test_inbox_source.py:737` (hung call) assert an unscanned or in-budget result that the old source also gives, so they pass on both. The line cannot be met as written, and /sc:implement grades a task against its acceptance lines.

F2 (Note): the runbook's `Inbox source` row keeps "peek only" and "Not fixed by this change" (`docs/developer-guide/sweep-engine-runbook.md:39`) beside the new dated text. Readable as a dated record; wording only.

## Checked, no finding
- Test call-site check: `tests/engine/callsites.py:78` resolves only a file's own constants, so plan line 45's two changes are needed and sufficient.
- `tests/engine/test_callsite_static.py:253-344` pins the old argv; the plan names lines 269, 284 and 344.
- Module allowlist splice `src/superclaude/cli/sweep/module.py:414` follows the new template with no edit.
- Add-only rule `src/superclaude/cli/coord_watch/changes.py:452` drops a row that left the list and announces nothing.
- Sender field: a real read earlier in this session counted rows with `.from` equal to `coord-watch` or `ask-relay` (243 of the newest 500), so the exclusion matches and the watcher's own wake cannot re-wake it. That reading is in the session transcript, not in a repo file.
- `tests/engine/test_runbook.py:400` still passes when text is only appended.
