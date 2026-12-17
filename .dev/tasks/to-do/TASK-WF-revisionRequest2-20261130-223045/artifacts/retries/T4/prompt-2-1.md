d0ee057ddb1fe8b8e5ade0a7fa0184a67452bbe8
Review one task for spec compliance.

Task brief: ## Task 4: Read pull requests 944 and 946 at the pin and check each criterion of issue 891 against the code
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md, lines 74 to 87 (the heading above to the line before the next heading); read it there. Writes: `register`, `./artifacts/evidence-891.md`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.
Its acceptance criteria, with their ids in source order:
T4.AC1: `./artifacts/evidence-891.md` lists every acceptance criterion of #891 verbatim, each marked `built` with `path:line` at the pin, partial with the missing part, `not built` or `UNVERIFIED`, and answers each question above with a `path:line` or `UNVERIFIED`.
T4.AC2: The register has rows for #944, #946 and #943 with state, merge SHA and date, and no source has two rows.
T4.AC3: The feed names every gap entry that #891, #944, #946 or #943 changes, with the sub-claim IDs.
T4.AC4: Every gap-N section is byte-equal to its `T1` hash.
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 29 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: d0ee057ddb1fe8b8e5ade0a7fa0184a67452bbe8
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/review-inputs/T4-diff-1-2.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths; untracked files appear as new files). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md b/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md
index d79b5b520..1dca938fe 100644
--- a/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md
+++ b/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md
@@ -217,3 +217,6 @@ queue | T4 | ./artifacts/evidence-891.md line 101 (E-9) | gap-15 (draft lines af
 queue | T4 | ./artifacts/evidence-891.md line 100 (E-8) | gap-17 (draft lines after T4): G17.c1 (1818, 1825): the re-arm mover check of PR #946 (S-245) uses the approver list without `approval_excluded_ids` (`cycle.py:1053` to `:1057` against `:967` to `:969`; Q3 at 70 to 72), so the opt-in exclusion of the watcher route does not reach a re-arm | none | 2026-11-30T23:46:08Z
 queue | T4 | ./artifacts/evidence-891.md lines 99 (E-7) and 102 (E-10) | gap-18 (draft lines after T4): G18.c3 (1900, 1909, 1933): "Full implements" is now true for a watcher claim at level full whose stage is spec, plan or implement and not for research or debug, and `issue.md:16` and `SKILL.md:17` keep the sentence (E-7); no existing sub-claim: `issue-watcher.md:15` and `issue-watcher-setup.md:181` say a person's move re-arms, without the approver rule of PR #946 (S-245; E-10; Q7 at 89) | none | 2026-11-30T23:46:08Z
 queue | T4 | ./artifacts/evidence-891.md line 96 (E-4) | conflicts K-3 (draft line 2033 after T4): #891's side is now merged code (PR #944, PR #946), built in part, while #772 (a) and (b) have no answer (Q5 at 77 to 80) | none | 2026-11-30T23:46:08Z
+queue | T4 | ./artifacts/evidence-891.md line 96 (E-4) | gap-1 (draft lines after T4): the #891 neighbour row (394, S-43) says OPEN and Status Plan, and cover items (413) say #891 'does not cover' because its acceptance gives no Backlog to Research move; #891 is CLOSED completed 2026-11-30T19:28:33Z (S-43 Re-read note) and its chain is merged code at the pin built in part (E-4); no gap 1 sub-claim names #891, so the entry changes the row state and the 'does not cover' sentence, to be re-checked against evidence-891.md AC-1 to AC-9 | none | 2026-11-30T23:58Z
+queue | T4 | ./artifacts/evidence-891.md line 96 (E-4) | gap-5 (draft line 736 after T4): sub-claim G5.c3 result-comment table row 'IronClaude #891 | OPEN | 2026-11-26T19:22:35Z' (S-43) is out of date, #891 is CLOSED completed 2026-11-30T19:28:33Z; the closing comment is read in the S-43 Re-read note | none | 2026-11-30T23:58Z
+queue | T4 | ./artifacts/evidence-891.md line 96 (E-4) | gap-7 (draft lines after T4: 914 and 978): the line saying the same stale premise is recorded under K-3 for #772 and #891 and the conflicts line for gap 7; K-3 now rests on E-4 (the chain is merged code at the pin, built in part), so gap 7's K-3 sentence is to be checked in Task 13, no gap 7 sub-claim changes | none | 2026-11-30T23:58Z
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): probe feed-891-entry-coverage hits of the saved command over the draft (line numbers): 70,230,270,291,292,305,312,334,340,381,382,384,394,413,544,548,549,557,561,562,563,564,566,569,572,579,580,583,584,587,590,594,596,597,601,605,609,611,613,615,618,620,621,622,625,626,629,736,914,978,1089,1109,1112,1114,1115,1122,1127,1129,1135,1140,1145,1157,1167,1176,1187,1191,1192,1193,1195,1198,1201,1203,1210,1212,1217,1220,1222,1225,1227,1228,1229,1230,1233,1239,1240,1244,1246,1247,1250,1251,1254,1658,2000,2033,2047,2096,2098,2100,2101,2103,2175,2307,2316,2317,2327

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
