---
mode: pre
tier: 1
depth: quick
status: success
verdict: FAIL
input_sha256:
  tasklist: 65b603c0ab2c6138a2934e596e38ce2ddf9f8b70d692a775bf629223d578fdad
  spec: 6a915d1c419322995713d3cf3d0e1048a3ee86f29722bfb944ffddce2e141c88
---

# Pre-execution review: apply the coordinator order to the Jev trial (issue 1728)

## In plain words

Background: a small plan changes how the trial asks Jev and closes a gap in the secret check.
What each answer does: No answer needed; the plan is repaired and reviewed again before anything is built.
Risks: built as written, the plan's own sync check would fail.

## Coverage

All six points of the order, the no-real-call rule, the issue text and the final review map to Tasks 1 to 3 or to the executor. Coverage of point 6 is incomplete (F3).

## Gap registry

Files: `J` = `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, `T` = `tests/skills/test_issue_jev_trial.py`, `P` = `.dev/tasks/to-do/TASK-WF-applyTheCoordina-20261224-054203/TASK-WF-applyTheCoordina-20261224-054203.md`, `S` = `source.md` beside it.

- F1 Blocking (Missing): `P:53` requires `make verify-sync` to pass, but no task runs `make sync-dev` and `P:19` allows four files only; the check compares the dev copy of the skill with the source (`Makefile:203`), so editing `J` makes it fail.
- F2 Medium: `T:965` makes only the second request oversized with a 100,000-character title; with four copies that request passes the 60,000 limit too, so the per-filing and per-question cases no longer test their own limit.
- F3 Medium: `P:61` does not list requirement 16 (`existing_issues` in the shared state, `.dev/brainstorms/20261224-jev-duplicate-check-trial/merged-requirements.md:59`) among the overridden rules; the pointer wording, the request-shape test line and the size figures of that file go stale too.
- F4 Medium: `S:50` says the saved score limit is never read back, which is false: `J:796` prints it in the report.
- F5 Note: `P:64` says "three overridden rules" while `P:61` names four items.
- F6 Note: `P:29` asks to update report-sentence expectations, but no test checks that sentence.
- F7 Note: `P:44` says "in place of the check there"; the filing's check of the new description (`J:941`) must stay.
- F8 Note: `S:48` should say a reply with no declared length and not chunked.
- F9 Note: the issue text gets no Priority line, which the parked-work template asks for.

## Counts

blocking 1, medium 3, note 5.

## Secret gap and limits

The two named cases are held back: the assignment pattern matches a backticked value in the whole body, and the whole body holds the full token that the 500-character cut shortens. The whole new description is checked (`J:941`); the switch-on check's new issue comes only from an issue that passed the check. The patterns miss some layouts, such as `password:` with the value as a list item on the next line. The limits fit today's figures.

## Not checked

The tests and the sync check were not run.
