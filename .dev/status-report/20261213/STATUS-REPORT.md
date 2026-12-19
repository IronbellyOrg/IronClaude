# IronClaude status report, 2026-12-13 (read-only, nothing was changed)

Built from six investigators who each covered 5 of the 30 worktrees (a worktree is a separate working folder of the project, usually one per piece of work). Their detailed notes are in part-A.md to part-F.md in the same folder. Facts were read on 2026-12-13 between about 22:40 and 23:30 UTC. Anything marked UNVERIFIED could not be checked.

## 1. The short version

- 30 worktrees: 21 are finished (their code is merged), 1 is the live coordinator session, 4 wait on you, 3 are stalled, 1 is the original base copy of the project.
- Nothing is running in any of them except this coordinator session. No worker agent is alive in the other 29.
- The real risk: four places hold work that exists only on this machine, with no copy on GitHub: issue 1062 (a finished build), issue 1319 (1 of 20 build steps done), the issue 1078 follow-up plan, and the coordinator's own folder (305 uncommitted entries). Losing the disk would lose them.
- 15 decisions are waiting for you (section 3). Most are yes or no.

## 2. Worktree by worktree

State words: DONE = work merged, only cleanup left. BLOCKED ON YOU = waiting for your answer. STALLED = stopped before finishing. "Archive" means the project's cleanup tool saves the unsaved notes of a worktree before it is deleted.

| Worktree | Plain description | State | Safe to delete? |
|---|---|---|---|
| main checkout (/home/coder/workspaces/IronClaude) | The original copy every other worktree hangs off. 755 commits behind. | Not a work item | No. Removing it breaks the other 29. |
| Coordinator | This session's own home. 305 uncommitted entries, branch never pushed. | In progress | No |
| 1209-v2 | Live tests for issue 1209 (auto-close a worker's terminal after "done"). Passed, merged, issue closed. | DONE, already archived | Yes, but the coordinator plans to wait until about 2026-12-20 |
| 1209 | The build of issue 1209. Merged 2026-12-11, issue closed. | DONE | After archive, then retire about 2026-12-20 |
| 1047 | Issue 1047: pull request tool must stay "draft" while fixing review comments. Code merged, issue still open. | BLOCKED ON YOU | No (9 unsaved notes) |
| 1053 | Issue 1053: wording of the end-of-work routine fixed. Merged 2026-12-11. | DONE | Not yet: your 2026-12-11 rule says wait for the end-of-work Orca restart |
| 1062 | Issue 1062: the issue watcher gets its own operation id so a timed-out launch can be replayed safely. Build finished by the agent, nothing committed or pushed. | BLOCKED ON YOU | No. Deleting loses the whole build. |
| 1078 | Issue 1078: coordinator relay of your rulings now counts. Merged 2026-12-12. Issue still open. | DONE | Yes after archive |
| 1078-fu | Follow-up plan for issue 1078. Agent stopped mid-review on 2026-12-13 about 06:00 UTC. No issue number of its own. | STALLED | No (plan is unsaved) |
| 1088 | Issue 1088: end-of-work routine no longer records a needless entry. Merged, closed 2026-12-11. | DONE | Yes after archive |
| 1105 | Issue 1105: watcher status shows discovery counts. Merged, closed 2026-12-11. | DONE | Yes after archive |
| 1118 | Issue 1118: fixes to the question-relay. Merged 2026-12-08. Nothing unsaved. | DONE | Yes |
| 1142 | Issue 1142: sweep reads long logs backward. Merged, closed 2026-12-12. 6 unsaved notes. | DONE | After archive |
| 1172-fix | Issue 1172: two documentation leftovers. Merged 2026-12-11. Clean. | DONE | Yes, but your 2026-12-11 note says wait for the Orca restart |
| 1210 | Issue 1210: the Sweep Engine (one program that runs the recurring status checks). Merged 2026-12-12. About 1 MB of design notes unsaved. | DONE | After archive |
| 1271 | Issue 1271: a free test that runs each recurring job's real command. Merged 2026-12-11. | DONE | After archive |
| 1272 | Issue 1272: proposal to require a "launch-context table" in specs. Tests said most of it should not ship; two checklist lines were merged. Issue still open. | BLOCKED ON YOU | After you rule, then archive |
| 1285 | Issue 1285: old unmatched transcripts no longer count as open questions. Merged. Clean. | DONE | Yes |
| 1302 | Issue 1302: a contract rule no longer promises an unreliable way to find another project's coordinator. Merged 2026-12-12. | DONE | After archive |
| 1319 | Issue 1319: when a task list fails its second review, fix it surgically. The build stopped after 1 of 20 steps about 8 hours ago, no error. Branch never pushed. | STALLED | No |
| 1324 | Issue 1324: seven small fixes to the Sweep Engine. Merged 2026-12-13. | DONE | After archive |
| 1330 | Issue 1330: the Sweep Engine's background worker starts in a safe folder. Merged 2026-12-13. | DONE | After archive |
| 725 | Issue 725: record of a real check of the "ask the other coordinator first" rule. Merged 2026-12-13. | DONE | After archive |
| 757 | Issue 757: run the coordinator's checks outside the chat and wake it only on change. Only part built; issue open; idle since 2026-12-11. 266 unsaved files. | STALLED | Not before archive |
| 777 | Issue 777: a map of the whole watcher-to-coordinator chain (54 steps). Merged 2026-12-13. | DONE | After archive |
| 820 | Issue 820: a command that prints the watcher's four health numbers. Code merged. Issue open for your written review. | DONE (review left) | After archive |
| 839 | Issue 839: how the 49 private repositories get branch protection. Draft decision merged; you reopened the issue on 2026-12-13. | BLOCKED ON YOU | No |
| 900 | Issue 900: the watcher's list of approvers moved into the repository. Merged. Issue open for two config switches. | DONE (switch left) | After archive |
| 950-wp | Issue 950 and 1305: a check that stops a worker from ending its turn silently. Merged 2026-12-11. | DONE | After archive |
| launch-role-default | Unnumbered change: the watcher's own login counts as an approver by default. Merged 2026-12-13. Clean. | DONE | Yes |

Cleanup note: 21 worktrees are finished. Your standing rules let the coordinator archive then retire them after a merge, and say that issue 1053, issue 1263 and issue 1172-fix wait for the end-of-work Orca restart.

## 3. Decisions waiting for you (most important first)

Each has background, what each answer does, and a recommendation. Where I changed an investigator's advice, I say so.

1. Issue 1062 (watcher operation id): does it meet its acceptance criterion?
   - Background: the agent finished the build and a live test passed, but nothing is committed or pushed. 95 uncommitted entries. The agent says only you can confirm the criterion.
   - Yes: the coordinator runs the project's checks, brings the branch up to date, commits and opens a pull request.
   - No: you say what is missing and an agent adds it (likeliest gap: a clean `make verify-sync`).
   - Recommendation: Yes, with the checks run before the pull request. This also gets the work off this one machine.

2. Issue 1319 (surgical task-list repair): resume the build?
   - Background: 1 of 20 steps done, stopped about 8 hours ago with no error. The branch was never pushed. It is 34 commits behind the main line.
   - Yes: a new agent continues from step 2 after bringing the branch up to date, and the work is pushed to a branch.
   - No: it stays parked on disk.
   - Recommendation: Yes. Little is lost and the stop looks accidental.

3. Issue 1047 (draft pull request hold): run one throwaway pull request test, or close?
   - Background: the code is merged but nobody tried it on a real throwaway pull request, so two behaviors of the automatic reviewers (G4, G5) are untested.
   - Yes: the coordinator runs one throwaway pull request on the fork, records the result, closes the issue.
   - No: close now with those two checks noted as untested.
   - Recommendation: Yes. It is one short run, and the feature exists to prevent a repeat of the early merge in pull request 1032.

4. Issue 1272 (launch-context table): close the issue, and decline the pending scope go?
   - Background: the evaluation found most of the proposal should not ship. Pull request 1337 merged only two checklist lines and says it does not close the issue. A session asks whether you give the "scope go" (O-1) for one more test module and whether `make sync-dev` is allowed. Your saved note of 2026-12-12 says no commit, push or pull request until you rule on this, yet pull request 1337 merged on 2026-12-13. UNVERIFIED: whether you ruled in chat.
   - Yes to close and decline O-1: a closing comment is posted, the worktree can be archived.
   - No: the four unbuilt items stay open and need a new plan.
   - Recommendation: close and decline, which matches what was merged.

5. Issues 1078 and 1078-fu (relay of your rulings): close issue 1078 and decide whether to continue its follow-up plan?
   - Background: pull request 1318 fixed it but only "referred to" the issue, so it is still open. Two leftovers remain (a table in the architecture reference that disagrees with the contract, and a second relay route). The follow-up worktree stopped mid-review.
   - Yes: issue 1078 is closed, one new issue tracks the two leftovers, and a worker finishes the plan.
   - No: close 1078, drop the plan (archive it first).
   - Recommendation: Yes to both, answered together.

6. Issue 950 (worker Stop check): confirm "enforce" mode?
   - Background: the mode file on this machine says `enforce` since 2026-12-12 22:20, meaning a worker that ends its turn without reporting can now be blocked up to twice. The plan required your typed go first, and the investigator cannot see who set it.
   - Yes: nothing changes, and the live check is recorded.
   - No: the mode is set back to "log" (record only).
   - Recommendation: Yes only if you remember giving the go; otherwise No, because a wrongly blocked worker is hard to notice.

7. Issue 900 (approver list): switch the Coder project's watcher to the repository list?
   - Background: IronClaude was switched on 2026-12-13 00:05. Coder still reads a local file anyone on the machine can edit. A migration plan with backup and rollback exists.
   - Yes: the coordinator follows the plan, after confirming the IronClaude watcher has run clean cycles since the switch.
   - No: Coder keeps the editable file.
   - Recommendation: Yes.

8. Issue 839 (branch protection for 49 private repositories): which option, and file an issue for four minor findings?
   - Background: option A upgrade the organization to GitHub Team (about USD 52 a month, price not re-checked, UNVERIFIED); option B move repositories to the IronbellyGroup organization; option C accept no protection. The draft recommends A. Three steps still need people (your confirmation, Clay's money decision, the upgrade click).
   - A: the decision record is revised to "decided A" and Clay is asked for the money.
   - B or C: the record names the repositories to move or states the risk is accepted.
   - Recommendation: A, with the price and seat count refreshed first. For the four minor findings: do not file an issue, fix them in the revised record.

9. Issue 820 (watcher health numbers): post the seven-day numbers and rule keep or switch off?
   - Background: the log now covers seven days. Today's read-only run gave: approval to launch p95 8 seconds, 99.92 percent clean cycles, 100 percent of launched issues claimed in time, 1 stale entry. How many launches sit behind the 8 seconds is UNVERIFIED.
   - Yes: the coordinator posts the numbers on issue 820, you rule keep or switch off, and the issue closes.
   - No: it waits for the live-test steps after the Orca restart.
   - Recommendation: Yes, and include the launch count.

10. Issue 777 (chain map): three questions the map put to you.
    - Which of five remaining manual gaps is built first? Proposed: issue 999 (a stuck claim waiting on a person), then issue 757 (coordinator wake). The map says 11 other steps wait on issue 757.
    - Does the map stay as its own file? Recommendation: stay.
    - When is the map reviewed again? Recommendation: after the remaining gaps are built.
    - Only the first matters. Recommendation: if you want the chain end to end, start with issue 757.

11. Issue 757 (checks outside the chat): keep it open?
    - Background: pull request 1211 built part; four items are not built (no model use on a quiet check, waking the coordinator on change, a read-only scheduled task, contract wording).
    - Yes: it stays the home for that work, and the coordinator first checks what the Sweep Engine already covers.
    - No: it is closed and the work is unfiled.
    - Recommendation: Yes.

12. Issue 725 (the "ask the other coordinator" rule): refresh the installed contract?
    - Background: the contract file coordinators actually read (`~/.claude/WORKER-CONTRACT.md`, dated 2026-12-08) has older wording than the merged source and differs in 33 lines. The older wording points to a lookup route that issue 1302 removed as unreliable. How the installed copy gets refreshed, and when, is UNVERIFIED.
    - Yes (refresh): coordinators read the corrected rule; a fourth reading is added to the evidence file.
    - No: the check counts as met as it is.
    - Recommendation: Yes, refresh.

13. Issue 1142 follow-ups: file one backlog issue for two small leftovers (a slow test, and how old dispatch asks are reported)?
    - Yes: one parked issue holds both. No: they live only in the merged pull request text.
    - Recommendation: Yes.

14. The coordinator's own folder: save its 305 uncommitted entries?
    - Background: 35 task-package files that your rules say are always staged, plus notes. One edit is unexplained: a shipped default `"verbose": true` became `false` in `src/superclaude/cli/user_settings_defaults.json`. Nobody could say who changed it or why.
    - Yes: the coordinator commits the task packages and notes on a feature branch and opens a pull request through the normal review command, after the `verbose` edit is checked or reverted.
    - No: it stays local with no GitHub copy.
    - Recommendation: Yes, excluding the `verbose` edit until it is explained.

15. Cleanup of the finished worktrees: archive then retire which ones?
    - Background: your rules (2026-12-03, 2026-12-04) let the coordinator do this after a merge. The contract also asks for a typed yes per worktree before any delete.
    - Yes: these 17 are archived then retired: 1078, 1088, 1105, 1118, 1142, 1210, 1271, 1285, 1302, 1324, 1330, 725, 777, 820, 900, 950-wp and launch-role-default. Issue 1209, 1209-v2, 1053 and 1172-fix wait as noted. Issue 1272 and 839 are not in this list.
    - No: nothing is deleted.
    - Recommendation: Yes for those 17, one at a time with the archive result printed first. Issues 820 and 900 each still have a decision above (9 and 7), but their worktrees hold nothing those decisions need.

## 4. Things I changed from the investigators' advice

- Orca restart question (the one repeated at the top of the sweep): I left it off your list. Your saved notes say never to ask you about restart timing and that the restart waits until all work is done. Investigator A suggested re-issuing it with a fresh list. I did not.
- Stale questions: the sweep's ask about issue 1088 (commit guard) and about issue 1271 (staging `.dev/tasks`) are answered by events, since both pull requests merged. No answer needed.
- Unmatched sweep question: "file issues for the Medium follow-ups" (session a690e3fd-fcbb-48e6-84c2-82975e501eb4, about 1 day 16 hours old) was not matched to any worktree. UNVERIFIED which work it belongs to.
- Issue 1105's "runbook trigger-label ruling": the agent said lines wait on your ruling, but nobody found the question written down. Ask the issue 1105 session to restate it before you can answer.

## 5. Outside the worktrees

Seven claimed issues have an unreadable launch level, so the coordinator started nothing for them: 718, 773, 818, 890, 954, 1102 and 1108. Yes: the coordinator reads each claim's notes and reports their stage and level. No: they stay as they are. Recommendation: Yes. This is still unanswered from earlier in the session.

## 6. How far to trust this

- Each investigator read git state, issue folders, GitHub issue and pull request state, session logs and Orca's list of live terminals. None ran tests or opened the merged code.
- The state of the live coordinator terminal and the "no live worker" claims come from Orca at about 23:20 UTC and can change.
- The 15 decisions are de-duplicated from 30 sections. If a decision looks wrong, check the matching part-X.md file.
