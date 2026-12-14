# Sessions started 2026-12-14 02:49 to 02:55 UTC (by the coordinator, on the owner's yes)

These are normal Claude Code sessions in Orca terminals, not supervised workers. Each has a launch brief in /tmp/launch-prompts/. Read one with `orca-ide terminal read --terminal <handle> --json`.

| Worktree | Terminal handle | Brief | What it does | Stops at |
|---|---|---|---|---|
| issue-1319 | term_3b0549cc-c55a-46b2-8b9a-6118d81d2f7a | p1319.txt | /sc:implement of plan TASK-WF-designSpecRegen1-20261213-082215 from Task 2 | no push, no PR; coordinator opens the PR |
| issue-1078-fu | term_0227491e-12af-4f55-a13e-cbfcea374de1 | p1078.txt | finish the plan review of TASK-WF-followUpOfIssue1-20261213-054337 (issue 1346) | no /sc:implement; coordinator sends it if the review passes (standing order O1) |
| issue-1047 | term_a388a1ae-857a-494b-80fb-70b0eedc2935 | p1047.txt | write .dev/issues/1047/probe-procedure.md (throwaway pull request test, G4 and G5) | writes no outward action; coordinator runs the probe |
| issue-734 (new, ironbelly/issue-734) | term_96cdbc0a-accd-42d6-8540-a4f0e8ead1ab | p734.txt | plan for the unattended plan review loop | plan and check only |
| issue-733 (new, ironbelly/issue-733) | term_b24cdf1a-2752-49fe-9cd3-7cefe3a84780 | p733.txt | plan for the unattended /sc:implement mode | plan and check only; states owner approval-gate decisions |
| issue-1347 (new, ironbelly/issue-1347) | term_2ccef6e3-5594-458c-bc64-2d3d2b0670ac | p1347.txt | plan for Sweep Engine stage 2 | plan and check only; live checks and cron install are owner gates |

Not started: issue 999 (the stuck-claim fix, "a" in the owner's order), which goes last, after 734, 733 and 1347 are planned. Worktree issue-1339 is finished (pull request 1344 merged, issue closed), so nothing was resumed there.
