# Issue 706: agent next-step plan (written 2026-12-08)

Checked today against origin/integration (branch ironbelly/issue-706-join, 199aa3860), the issue body, all comments and PRs 1126, 1137, 1151, 1178.

## What is already true (verified on disk, not taken from the closeout comments)

| Done-when line | State today | Evidence |
|---|---|---|
| Item 1, same facts as the sweep | Built. Reader (PR 1151), `latest.json`, join, collapsible items (PR 1178). `JOIN_ENABLED` is True. | `src/superclaude/cli/observe/view.py:147`; `.dev/tasks/done/TASK-WF-designSpec-20261203-154733/artifacts/v8-code-check.md` (code check only; its last line says a runtime check by a person with Orca access is still advised) |
| Item 5, open a session | Disclosed in the view: "open session: cannot open sessions from here". Opening for real moved to #1174. | `view.py:162` |
| Items 2 to 4 | Ruled moved to #1173 by the owner, recorded in the 2026-12-03 ruling comment on #706. | issue comment, table row in the #409 closing comment |
| Rulings for items 1, 5, 7 | Recorded in the 2026-12-03 ruling comment on #706. | issue comment |
| Item 6, scale tests | `tests/observe/test_scale_grid.py` (5/8/10 Runs by 50/80/100 sessions, widths, NO_COLOR, ASCII). `uv run pytest tests/observe -q`: 1722 passed. | run today |
| Three guide fixes from #708 | In the guides today: parallel-experiment case (`orchestrator-mode.md:24`), frozen marker is fixture-only (`observer.md:47`), same-second export overwrite (`observer.md:104`, `:124`). | grep today |
| Question text on screen only | Pinned by `tests/observe/test_export.py` (distinctive question text kept out of record and snapshot). | grep today |
| #409 closed with a link | #409 is CLOSED; its closing comment has the table that points here. | `gh issue view 409` |

## What is really still open

A. Guide line "synthetic Run counts are not real capacity" (ruling D9, moved to #706 by the #409 closing comment). `grep -i capacity docs/user-guide/observer.md` finds nothing.
B. V-8 runtime check: that a live observer dispatch id and the sweep's `orca:<dispatch>` have the same text. Only the code-side check was done. The join is already switched on, so this is the check that justifies it.
C. The 10-minute `superclaude sweep run` schedule (owner answer Q4) is not installed. The host crontab is "managed: rewritten on every boot" (Coder-generated), so a hand edit is lost. This is outside this repo and is not mine to do.
D. The issue still has no single comment that lists, for each of items 1 to 7, built / moved / dropped with the PR or issue. The coordinator is the only writer on the issue.

## Steps

1. **A: guide line.** Edit `docs/user-guide/observer.md` (fixtures section) to say the 5/8/10 Run and 50/80/100 session grids are synthetic and show how the screens behave at that size, not what an orchestrator can really carry. Show it: `grep -n -i "real capacity" docs/user-guide/observer.md` hits; if a guide test exists under `tests/observe/` or `tests/docs/`, it still passes (`uv run pytest tests/observe -q`).
2. **B: V-8 runtime check, read only.** Run `superclaude sweep run --output <tmp dir>` (so no change to the real sweep folder) and the observer's own collection once against live Orca, then compare dispatch ids of the rows that appear on both sides. Show it: write `.dev/issues/706/v8-runtime-check.md` with the ids compared (first 12 characters only, no payload text), counts equal / different, and the command lines. If no live worker row has a dispatch id, say so and leave the check marked "not possible today". If any plain id differs, stop and send the coordinator "DECISION NEEDED:" because `JOIN_ENABLED` would have to go False. No Orca write, no approve or dispatch.
3. **Tests.** Only if step 2 finds a difference in text form: add a regression case to `tests/observe/test_sweep_join.py`. Otherwise no new test is needed for steps 1 and 2.
4. **PR.** Stage `.dev/issues/706` and `.dev/tasks` (not `.claude/`), commit on this branch, open with `/sc:pr-submit --monitor 3 --head ironbelly/issue-706-join` against IronbellyOrg/IronClaude, base integration. Report the PR number to COORD-IronClaude. Do not merge, do not close the issue.

## For the coordinator (not mine to do)

- C: get the 10-minute sweep schedule into what Coder generates (or tell the owner it waits for the Coder change).
- D: after the PR merges, write the closeout disposition comment (items 1 to 7) and run the closeout.
- Whether steps A and B alone are enough for the owner to call #706 done, or whether C must be installed first, is the owner's call.
