| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Plan the work in the brief /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/william-handoff-rebuild.md (read it in full; it names every input, step and rule). | source.md:1 | none (best Task 15, 0.3913) |
| INF-002 | rebuild the Iteration 4 handoff after William's stories moved to Clay and Ryan, then publish it by pull request | source.md:1 | containment Task 15 (0.8571) |
| INF-003 | All edits to scripts and plan files are in the IronFlow planning folder /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/ | source.md:1 | none (best Task 12, 0.4286) |
| INF-004 | absolute paths | source.md:1 | none (best Task 1, 0.5) |
| INF-005 | run its scripts from that folder | source.md:1 | containment Task 1 (1.0) |
| INF-006 | never rewrite history files | source.md:1 | containment Task 10 (0.75) |
| INF-007 | append dated entries to PROCESS.md and apply-log.md | source.md:1 | containment Task 14 (1.0) |
| INF-008 | The publish step runs in the IronClaude worktree /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild on a branch from origin/integration | source.md:1 | containment Task 15 (0.6) |
| INF-009 | copying the rebuilt .dev/iterations/iteration-4/ the way PR 1221 and its repair PR did (see handoff-pr-body.md and handoff-fix-pr-body.md in the planning folder) | source.md:1 | containment Task 15 (0.7647) |
| INF-010 | the plan must compare the rebuilt output with the currently published files and keep those repairs, using scripts/check-handoff-regressions.py | source.md:1 | containment Task 12 (0.8) |
| INF-011 | the plan must decide from how split4.sh and mapinputs.sh model iteration membership whether they leave the Iteration 4 handoff | source.md:1 | containment Task 4 (0.7692) |
| INF-012 | record exactly what was done and why | source.md:1 | containment Task 12 (1.0) |
| INF-013 | the independent review of the rebuilt files needs a fresh reviewer that has not seen the builder's notes, up to two rounds | source.md:1 | containment Task 13 (0.7692) |
| INF-014 | the final result file william-removal/result-handoff-rebuild.md is created as a stub first | source.md:1 | containment Task 13 (0.9091) |
| INF-015 | no GitHub issue, assignee, label, board or ClickUp write | source.md:1 | containment Task 15 (1.0) |
| INF-016 | never merge | source.md:1 | containment Task 15 (1.0) |
| INF-017 | Write no size number as a limit anywhere | source.md:1 | none (best Task 3, 0.4) |
| INF-018 | use no em dashes | source.md:1 | none (best Task 14, 0.3333) |
| INF-019 | rebuild and republish the Iteration 4 handoff files after William's work moved (workflow, then implement) | source.md:7 | containment Task 15 (0.8462) |
| INF-020 | rebuild the handoff files so they no longer name William, then publish them by pull request | source.md:9 | containment Task 15 (0.7273) |
| INF-021 | read them from the live state, do not redo the writes | source.md:11 | none (best Task 3, 0.5) |
| INF-022 | Coder #583 is closed; left alone | source.md:12 | containment Task 3 (0.6) |
| INF-023 | IronClaude #825 and #1163 are closed and stay in history. | source.md:12 | containment Task 3 (0.6667) |
| INF-024 | Decide from how the scripts model iteration membership whether they leave the Iteration 4 handoff | source.md:13 | containment Task 4 (0.7) |
| INF-025 | report exactly what you did and why | source.md:13 | none (best Task 13, 0.3333) |
| INF-026 | read section 4.1, 4.2 and step 5 of section 5 | source.md:14 | containment Task 1 (0.8571) |
| INF-027 | What to do (planning folder `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/`) | source.md:16 | none (best Task 11, 0.3) |
| INF-028 | Add one row per William story (the 24 of epic E4, closed ones included so counts stay whole) to `plan/person-overrides.tsv` as "owner ruling 15 Dec 2026" with the new owner from `reassign-rows.tsv` | source.md:17 | containment Task 2 (0.8077) |
| INF-029 | add the two Coder stories (Clay to Ryan) | source.md:17 | containment Task 2 (1.0) |
| INF-030 | Change `plan/theme-owner.tsv` rows 6 and 9 from William to Clay. | source.md:17 | containment Task 2 (1.0) |
| INF-031 | Make `scripts/split4.sh` stop giving William a share (its `WILLIAM_SHARE` light-work rule and the William name table) | source.md:18 | containment Task 5 (0.7692) |
| INF-032 | update the William checks in `scripts/check-workmap.py` (15 mentions) | source.md:18 | containment Task 7 (1.0) |
| INF-033 | the single William mentions in `scripts/epic-files4.py`, `scripts/by-owner-table.py` and `scripts/work-map.sh` | source.md:18 | containment Task 9 (0.9167) |
| INF-034 | Edit, do not just run. | source.md:18 | containment Task 5 (0.6667) |
| INF-035 | Re-run in the 6 Dec order: `split4.sh`, `mapinputs.sh`, `apply-xlink.sh`, `work-map.sh`, `overview.sh`, `epic-files4.py`, `by-owner-table.py`, then `check-workmap.py` | source.md:19 | containment Task 11 (0.95) |
| INF-036 | until it prints ALL PASS (its check 12 is known to fail on the first run and pass on the second) | source.md:19 | containment Task 12 (1.0) |
| INF-037 | Delete the six William rows of `plan/assignee-exceptions.tsv` (each says to delete once GitHub shows the planned owner). | source.md:19 | containment Task 12 (0.7857) |
| INF-038 | Append a dated entry to `PROCESS.md` and `apply-log.md` | source.md:19 | containment Task 14 (1.0) |
| INF-039 | never rewrite history files | source.md:19 | containment Task 10 (0.75) |
| INF-040 | Expected: no epic E4 and no `E4*` feature files; William 0. | source.md:19 | containment Task 12 (0.7143) |
| INF-041 | State the real counts you get (the plan expected Clay 78, Ryan 51 before the Iteration 5 and Coder moves) and why any differ. | source.md:19 | none (best Task 12, 0.5882) |
| INF-042 | An independent review of the rebuilt files: a fresh reviewer who has not seen your notes | source.md:20 | containment Task 13 (0.7778) |
| INF-043 | checks the counts | source.md:20 | containment Task 1 (1.0) |
| INF-044 | the lane row E2-L13 | source.md:20 | containment Task 12 (1.0) |
| INF-045 | that no story lost its owner | source.md:20 | containment Task 13 (1.0) |
| INF-046 | that a search of the new handoff finds William only in one deliberate history sentence | source.md:20 | containment Task 12 (0.7778) |
| INF-047 | Two rounds were needed for Leandro; allow it. | source.md:20 | containment Task 13 (0.6) |
| INF-048 | Publish: in the IronClaude worktree you were launched in (branch from `origin/integration`) | source.md:21 | containment Task 15 (0.75) |
| INF-049 | copy the rebuilt `.dev/iterations/iteration-4/` handoff in the way the 6 and 7 Dec publish did (pull request 1221 and its repair are the precedent) | source.md:21 | containment Task 15 (0.7647) |
| INF-050 | run `make` checks the repo needs for `.dev` content if any | source.md:21 | containment Task 15 (0.8571) |
| INF-051 | commit, push, and open the pull request with `/sc:pr-submit --monitor 3 --head <branch> --base integration` | source.md:21 | containment Task 15 (1.0) |
| INF-052 | (repo `IronbellyOrg/IronClaude` only) | source.md:21 | containment Task 15 (1.0) |
| INF-053 | Never merge; a person merges. | source.md:21 | none (best Task 15, 0.5) |
| INF-054 | Task file for the work: `/sc:workflow ... --depth standard --handoff none` | source.md:24 | none (best Task 9, 0.5556) |
| INF-055 | read its review, then `/sc:implement` | source.md:24 | containment Task 15 (0.75) |
| INF-056 | Stub-first result file | source.md:24 | containment Task 13 (1.0) |
| INF-057 | plain English | source.md:24 | containment Task 14 (1.0) |
| INF-058 | no em dashes | source.md:24 | none (best Task 14, 0.5) |
| INF-059 | no size number as a limit anywhere | source.md:24 | none (best Task 1, 0.25) |
| INF-060 | You write no GitHub issue, assignee, label or board field, and nothing in ClickUp. | source.md:25 | containment Task 15 (0.9) |
| INF-061 | Result file (stub first): `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/william-removal/result-handoff-rebuild.md` | source.md:26 | none (best Task 1, 0.5) |
| INF-062 | what changed per file | source.md:26 | containment Task 1 (1.0) |
| INF-063 | the counts before and after | source.md:26 | containment Task 1 (1.0) |
| INF-064 | the check output | source.md:26 | containment Task 1 (1.0) |
| INF-065 | the review rounds | source.md:26 | containment Task 1 (1.0) |
| INF-066 | the pull request link | source.md:26 | containment Task 15 (1.0) |
| INF-067 | what you could not verify | source.md:26 | none (best Task 1, 0.5) |
| INF-068 | Revision 1: findings of the first plan review that the new plan must fix | source.md:29 | containment Task 13 (0.75) |
| INF-069 | The new plan must repair every blocking finding in its tasks and acceptance checks | source.md:31 | containment Task 13 (0.875) |
| INF-070 | must not repeat the wrong statements quoted here | source.md:31 | none (best Task 12, 0.5) |
| INF-071 | File paths without a prefix are in the IronFlow planning folder. | source.md:31 | containment Task 15 (0.7143) |
| INF-072 | closed stories are KEPT in the plan | source.md:33 | containment Task 7 (1.0) |
| INF-073 | a closed story keeps its closing assignee, as the William plan says | source.md:33 | containment Task 7 (1.0) |
| INF-074 | check 2 of `scripts/check-workmap.py` must accept a story that is CLOSED | source.md:33 | containment Task 1 (0.875) |
| INF-075 | check 11 must accept the swill-ib closing assignee of a CLOSED issue | source.md:33 | containment Task 7 (0.7778) |
| INF-076 | A story the login cannot read at all (the two GFxAI keys 95079 and 95080 answer "Could not resolve") is reported as not verifiable and does not fail the check, with a note naming it. | source.md:33 | containment Task 7 (0.7647) |
| INF-077 | Blocking findings to fix: | source.md:35 | containment Task 13 (1.0) |
| INF-078 | Check 2 (`scripts/check-workmap.py` lines 60 to 83) fails every story whose GitHub state is not OPEN: 34 of 208 today | source.md:37 | containment Task 7 (0.8125) |
| INF-079 | A task must change check 2 as decided above. | source.md:37 | containment Task 2 (0.6667) |
| INF-080 | The script prints "ALL CHECKS PASS" (not "ALL PASS"). | source.md:37 | containment Task 7 (0.75) |
| INF-081 | Other checks that need care: check 5 (see INV-005 below), check 11, check 12 (fails on the first run, passes on the second). | source.md:37 | none (best Task 12, 0.5294) |
| INF-082 | A task changes the assertion to the number of distinct owners in `stories.json` and the message to match | source.md:38 | containment Task 8 (0.8) |
| INF-083 | keeping every other required-phrase check | source.md:38 | containment Task 8 (0.8) |
| INF-084 | `open-issues-raw.json` holds swill-ib in two author fields (lines 10955 and 10989) that must stay unchanged | source.md:39 | containment Task 3 (0.9333) |
| INF-085 | a whole-file `grep -c swill-ib` can never print 0 | source.md:39 | containment Task 7 (0.6667) |
| INF-086 | Closed #672, #825 and #1163 are still swill-ib on GitHub and stay so. | source.md:39 | containment Task 3 (0.8889) |
| INF-087 | the assignee refresh touches only issues that are OPEN on GitHub today | source.md:39 | containment Task 3 (0.7143) |
| INF-088 | the zero check is a `jq` test over `.assignees[].login` of entries whose live state is OPEN | source.md:39 | containment Task 3 (0.8) |
| INF-089 | entries of closed issues are left untouched and listed in the result file | source.md:39 | containment Task 3 (0.875) |
| INF-090 | `william-removal/reassign-rows.tsv` has 23 rows (18 clayphi, 5 ironbelly), not 22. | source.md:40 | containment Task 2 (0.9091) |
| INF-091 | Rows 376 and 1261 are not among the 24 William plan stories (#376 is already Clay's in `plan/SPLIT-ALL.tsv`; #1261 is not a plan story). | source.md:40 | containment Task 2 (1.0) |
| INF-092 | #313, #825 and #1163 are among the 24 but not in the file. | source.md:40 | containment Task 2 (1.0) |
| INF-093 | The agreement check says exactly this. | source.md:40 | containment Task 7 (0.75) |
| INF-094 | The Clay keys of the 24 are 18 (313, 465, 603, 618, 825, 869, 920, 939, 955, 971, 973, 993, 994, 995, 1082, 1141, 1157, 1215). | source.md:41 | containment Task 2 (1.0) |
| INF-095 | After the five Iteration 5 moves (869, 971, 993, 994, 995) 13 stay in Iteration 4, one of them closed (#825). | source.md:41 | containment Task 2 (0.7059) |
| INF-096 | Any loop over them uses 18 and 13, never 17. | source.md:41 | none (best Task 11, 0.5714) |
| INF-097 | After the planned edit `scripts/split4.sh` still names swill-ib in the ignored-assignee filter (line 25) and William in comments (lines 27 and 31). | source.md:42 | containment Task 5 (0.7) |
| INF-098 | The acceptance check names the exact allowed hits instead of "only the header sentence". | source.md:42 | containment Task 7 (0.6667) |
| INF-099 | `scripts/check-workmap.py` check 10 must still reject William by name. | source.md:43 | containment Task 7 (0.8889) |
| INF-100 | The acceptance check names its allowed hits (check 10's line, the new handoff-text check and its message, one comment). | source.md:43 | containment Task 7 (0.7143) |
| INF-101 | The snapshot must hold every file the later steps read or rewrite, among them `PROCESS.md`, `apply-log.md`, `plan/DEPENDENCIES.md`, `overlap/OVERLAP-REPORT.md`, `overlap/pairs.tsv`, `plan/xlink-same-owner.tsv`, `plan/xlink-adjustments.tsv`, `plan/min50/` generated files and `open-issues-raw.json`. | source.md:44 | containment Task 1 (0.7667) |
| INF-102 | The simplest complete form is one copy of the folders `plan/`, `xlink/`, `overlap/`, `scripts/` and `templates/` plus the root `*.md`, `*.tsv` and `*.json` files and `ITERATION-4.html`. | source.md:44 | containment Task 1 (0.8) |
| INF-103 | The existing `snapshots/before-william-removal-15dec/` is flat and holds no `plan/` folder, no `open-issues-raw.json` and no handoff folder. | source.md:44 | containment Task 1 (0.9333) |
| INF-104 | Medium findings (the new plan must not repeat them) | source.md:46 | none (best Task 2, 0.5) |
| INF-105 | F11 the owner table reads `snapshots/before-william-removal-15dec/iteration-4-files/stories.json`, which does not exist (name one path, the copy inside the new snapshot) | source.md:46 | containment Task 1 (0.7727) |
| INF-106 | F12 the xlink rewrite task needs the split task first | source.md:46 | containment Task 10 (0.7143) |
| INF-107 | F13 the lane id E2-L13 is numbered by order of first appearance and can change (locate the lane that holds #991 and record the old and new row) | source.md:46 | containment Task 12 (0.7059) |
| INF-108 | F14 the independent reviewer must be given the new snapshot, not the 15 Dec snapshot | source.md:46 | containment Task 7 (0.625) |
| INF-109 | F16 the first review's coverage matrix missed source lines 1, 19, 21, 24 and 26 (keep the published repairs, remove the E4 files, copy and run the repository checks, never merge, the writing rules, the result-file contents) | source.md:46 | none (best Task 12, 0.4194) |
| INF-110 | Findings found only by the invariant probe, to be handled in the tasks they belong to | source.md:48 | none (best Task 2, 0.125) |
| INF-111 | INV-005 `plan/work-map/start-waits.tsv` still holds #869 and check 5 fails once #869 is Later (delete that row in the Iteration 5 task) | source.md:48 | containment Task 4 (0.85) |
| INF-112 | INV-007 `/sc:pr-submit --monitor 3` replies to and resolves review comments and may push fixes, so the Constraints and the last task's acceptance must say that the monitor's replies, resolutions and fix pushes on the pull request are the only writes besides the branch push and the pull request creation | source.md:48 | containment Task 15 (0.6071) |
| INF-113 | nothing is written to any issue, board field or ClickUp | source.md:48 | containment Task 15 (1.0) |
| INF-114 | INV-012 rebuilt pages carry a build stamp (`scripts/epic-files4.py` line 19, the templates' line 3, `scripts/work-map.sh` line 140) so the comparison with the published copy needs a sixth class, "build stamp only" | source.md:48 | none (best Task 12, 0.48) |
| INF-115 | INV-002 `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder, so the plan names that rule once in the Constraints | source.md:48 | none (best Task 15, 0.5294) |
| INF-116 | Notes (do not repair, avoid repeating) | source.md:50 | none (best Task 13, 0.5) |
| INF-117 | F5 the number of issues with a swill-ib assignee in the raw file is five (927, 672, 956, 961, 973) | source.md:50 | containment Task 3 (0.9286) |
| INF-118 | F15 `/sc:pr-submit` takes `--body` and has no `--body-file` | source.md:50 | containment Task 15 (0.8571) |
| INF-119 | `check-workmap.py` has 16 lines matching william | source.md:50 | containment Task 10 (0.8571) |
