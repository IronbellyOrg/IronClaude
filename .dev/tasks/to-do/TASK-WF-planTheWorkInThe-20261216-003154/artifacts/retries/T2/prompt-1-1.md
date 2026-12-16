8133f2b6e04adc54c9f6ab6dbd62993e4e8c75dd
Review one task for spec compliance.

Task brief: ## Task 2: Move William's stories and themes to their new owners in the plan inputs

Depends on: Task 1

Append rows to `plan/person-overrides.tsv` (format: issue, tab, person, tab, reason) with the reason "owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)". A later row of the file wins over an earlier row (the awk of `scripts/split4.sh` assigns in file order), so earlier rows are not edited. One row per William story of Iteration 4, 24 in all, closed ones included: Clay for 313, 465, 603, 618, 825, 869, 920, 939, 955, 971, 973, 993, 994, 995, 1082, 1141, 1157, 1215 (18 rows) and Ryan for 956, 958, 961, 1153, 1162, 1163 (6 rows). Add two rows for the Coder stories key 10569 and key 10505 (Clay to Ryan, with the reason "owner ruling 15 Dec 2026: Clay's two open Coder stories moved to Ryan (Clay approved the William plan on 15 Dec 2026)"; key 10505 already has an earlier Clay row). Change rows 6 and 9 of `plan/theme-owner.tsv` from William to Clay (the bucket column stays).

Acceptance criteria:
T2.AC1: `plan/person-overrides.tsv` ends with 26 new rows whose issue keys are exactly the 24 William stories plus 10569 and 10505, with Clay on 18 keys and Ryan on 8 (the 6 above and the two Coder keys); the earlier lines are byte for byte equal to the snapshot copy.
T2.AC2: Every one of the 24 keys is a story of `plan/SPLIT-ALL.tsv` with person William in the baseline of Task 1, shown by a loop that prints any key not found.
T2.AC3: The agreement with `william-removal/reassign-rows.tsv` is stated exactly: that file has 23 rows (18 clayphi, 5 ironbelly); 21 of them are among the 24 stories and match the new owner; rows 376 and 1261 are not William plan stories (#376 is already Clay's in the plan, #1261 is not a plan story); #313, #825 and #1163 are among the 24 but not in the file (Clay, Clay, Ryan by the William plan). A loop over the 21 rows prints no mismatch.
T2.AC4: `plan/theme-owner.tsv` rows 6 and 9 read Clay, no other row changed and no William remains in the file.
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: 8133f2b6e04adc54c9f6ab6dbd62993e4e8c75dd
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T00:44:24Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== diff -u snapshot/plan/person-overrides.tsv live/plan/person-overrides.tsv ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/plan/person-overrides.tsv	2026-12-06 17:29:02.933422456 +0000
+++ plan/person-overrides.tsv	2026-12-16 00:43:54.399271097 +0000
@@ -61,3 +61,29 @@
 995	William	owner ruling 6 Dec 2026 (about 9:50 to 11:20 AM Central): moved from Clay to William; small work that does not shape the design (993 to 995 start only after 991 has built and measured the baseline)
 825	William	owner ruling 6 Dec 2026 (about 9:50 to 11:20 AM Central): moved from Clay to William; small work that does not shape the design (993 to 995 start only after 991 has built and measured the baseline)
 1150	Clay	owner ruling 6 Dec 2026 applied to the review of 6 Dec (B4): William takes small work that does not shape the design; this issue is a design study of a hook-plus-checker guard with four open questions about what Claude Code hooks can do, so it goes to Clay
+313	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+465	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+603	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+618	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+825	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+869	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+920	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+939	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+955	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+971	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+973	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+993	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+994	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+995	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+1082	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+1141	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+1157	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+1215	Clay	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+956	Ryan	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+958	Ryan	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+961	Ryan	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+1153	Ryan	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+1162	Ryan	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+1163	Ryan	owner ruling 15 Dec 2026: William's work was reassigned (Clay approved the William plan on 15 Dec 2026)
+10569	Ryan	owner ruling 15 Dec 2026: Clay's two open Coder stories moved to Ryan (Clay approved the William plan on 15 Dec 2026)
+10505	Ryan	owner ruling 15 Dec 2026: Clay's two open Coder stories moved to Ryan (Clay approved the William plan on 15 Dec 2026)

== diff -u snapshot/plan/theme-owner.tsv live/plan/theme-owner.tsv ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/plan/theme-owner.tsv	2026-12-06 16:41:53.146242568 +0000
+++ plan/theme-owner.tsv	2026-12-16 00:43:54.401271141 +0000
@@ -3,10 +3,10 @@
 3	Clay
 4	Clay
 5	Ryan
-6	William
+6	Clay
 7	Clay
 8	Clay
-9	William
+9	Clay
 10	Clay
 11	Ryan
 12	Clay

== tool trace and check output ==
checks run after the edit:
first 63 lines of plan/person-overrides.tsv byte equal to the snapshot copy: yes (cmp printed nothing)
new rows: 26; Clay 18, Ryan 8
loop: every one of the 24 keys has person William in the snapshot's plan/SPLIT-ALL.tsv: loop printed no 'NOT WILLIAM' line
Coder keys 10569 and 10505 have person Clay in the snapshot SPLIT-ALL.tsv
reassign-rows.tsv: 23 rows; the loop over them printed 'matching rows: 21', 'not among the 24 (+2 Coder): 376' and '1261', no MISMATCH; 313, 825 and 1163 are not in the file
plan/theme-owner.tsv: rows 6 and 9 now Clay; grep -c -i william = 0
the 23-row agreement statement of T2.AC3 is written in R/william-removal/result-handoff-rebuild.md, section "What changed per file", third bullet

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
