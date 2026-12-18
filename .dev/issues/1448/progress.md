# Progress: issue 1448 (release prep repeats the pull request tool's `gh pr ready` command)

Brief: /home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/22-fix-1448-prep-repeats-gh-pr-ready.md
Branch: clayphi/fix-1448-prep-no-relayed-command (worktree /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command)

| Step | State | Evidence |
|---|---|---|
| 1. `/sc:issue --claim 1448 --pipeline none` | DONE 2026-12-18 | Assigned to clayphi; accuracy-check comment https://github.com/IronbellyOrg/IronClaude/issues/1448#issuecomment-7833810967; claim comment https://github.com/IronbellyOrg/IronClaude/issues/1448#issuecomment-7833811373; ClickUp skipped (no workspace) |
| 2. `/sc:troubleshoot` (confirm where the text comes from, fix the root cause once) | DONE 2026-12-18 | Report `.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/REPORT.md` (status success, Tier 2, confidence 0.67). Root cause: Wave 3 of the prep skill has no read-back rule for pr-submit's result, the Return contract has no held-draft sentence, and the existing bans do not name text taken from another skill's output. The command text comes from pr-submit's own held report (`merge-guard.md:135-139`, `pr-submit.md:94`), which stays unchanged. Merged fix from a three-way debate: `.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/adversarial/merged-output.md` |
| 3. `/sc:workflow` (quick) then `/sc:implement`, with a test that fails first on today's text | DONE 2026-12-18 | Plan `.dev/tasks/done/TASK-WF-remediationSourc-20261218-082959/` (quick depth, 4 tasks; reflect review `.dev/reflect/pre-remediationsourc-20261218083312/REPORT.md`: 0 blocking, 0 medium, 2 notes). Red run first: `artifacts/t1-red.log` (3 new cases fail, the pin and 13 older cases pass). After the change: 8 test files, 1831 passed (`artifacts/t4-test.log`); `make sync-dev`, `make verify-sync`, `make lint` clean. Four per-task reviews and a fresh FINAL: all pass, no findings. Package archived to `done/` |
| 4. One pull request into `integration` through `/sc:pr-submit --monitor 3`; fresh reader on the final head; print `READY TO MERGE: <link>` | IN PROGRESS: no open pull request touches these files (3 open); branch equals `origin/integration`; committing next | |
| 5. Plain-English report | NOT STARTED | |

Open facts to carry: the effect of the new wording on a real model run is unobserved (a live run costs about 18 US dollars and was not performed); the fields `merge_guard`, `merge_guard_live` and `status` were not verified at the Skill-tool boundary; follow-ups outside this issue are listed in the report (lines 467, 484 and 486 of `docs/user-guide/commands.md`; a draft word on the script's `PREP_PR_OPEN` line; other skills that call pr-submit).
baseline_ref=b675d633f9edfbd5ac6509b80d6f02174538a872
