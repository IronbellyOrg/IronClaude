04cc1f9432f1c4a6247abca0577efef78a6a8634
Review one task for spec compliance.

Task brief: ## Task 2: Read the moved paths and the new sources at pin 2 and write the evidence for the gap tasks
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md, lines 47 to 60 (the heading above to the line before the next heading); read it there. Writes: `register`, `./artifacts/evidence-moved.md`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.
Its acceptance criteria, with their ids in source order:
T2.AC1: `./artifacts/evidence-moved.md` has a hunk list and a `git blame` map for every row of `moved-cited-paths.md`, a record for each source named above, #774's four answers quoted, and the gap-by-sub-claim table covering every line of the draft that cites a moved path, by its full path, by its bare file name or by its register ID (MC-03, N1).
T2.AC2: The register has a row for every new source (from `S-255`), none has two rows, every edited row's read-time column covers the read times the evidence states.
T2.AC3: Every section the gap-by-sub-claim table names for a changed row is either in the Writes of a task from 3 to 8, or is named in a `queue` record `unowned: <section>` for Task 10 (MC-01).
T2.AC4: Every section other than `register` is byte-equal to its `D1` hash.
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 32 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: 04cc1f9432f1c4a6247abca0577efef78a6a8634
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/review-inputs/T2-diff-3-2.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths; untracked files appear as new files). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761 The diff file holds the change since the task's start tree: the draft (the `register` section only is expected to differ), the feed's appended records, the hash file's `D2` line and the task's new scripts and logs under `artifacts/` (`readlog.py`, `read-log.tsv`, `readtime-cover.sh`, `readtime-cover.py`, `readtime-cover.txt`, `verify-*.py`, `make-feed.py`, `register-d1-rows.txt`). The file `/home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md` (about 3220 lines) is left out of the diff file because of its size: read it directly (lines 1 to 2163 are Part 1 hunks/blame/new text per moved path and Part 2 GitHub reads; the gap-by-sub-claim table starts after line 2163). This is the third attempt of the task: attempt 2's work was reverted and rebuilt from a brief. The branch was already at pin 2 (`6cc2e8291258e25d6fce531a72137ee8a7b0002e`, at the top of `artifacts/moved-cited-paths.md`) at the task start. The hash script is `artifacts/section-hashes.sh <draft>`; the hash lines are `artifacts/draft-hashes.txt` (`D1` is the line before `D2`). Read-only git, `gh api` GET calls (repository forms the plan's Constraints allow), `diff`, `cmp`, `grep`, `wc`, `uv run python` for reading or counting, and the hash script are fine for checking.
Delta diff from the previous reviewed tree (empty on the first review): the delta diff (the previous reviewed tree cb0916b0c7f81185f81996fe06a8b86423cb865b to the reviewed tree 9242b5dbff4185c6bebeabac48f5fc30c60151ea, produced by the repair, for the draft, change-feed.md, draft-hashes.txt and evidence-moved.md) is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/review-inputs/T2-delta-3-2.txt (line 1: the two trees). Read it.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2635 anchor=src/superclaude/core/WORKER-CONTRACT.md:323 (pin 2; git blame 26825b5a9 = PR #965) chk=n,y,n,n family=pr965-scope fix=say #965 changed the contract at :149 (S13 row) and :323 (sweep sentence), and the test at :223-235 plus 128 lines added after old :1250; correct rows :2635, :2639, :2644, :2658 and the S-248 note (draft :277); keep "not the L4 row or the Never line" first=A1 origin=new: rows say #965 changes the contract "only at :149" and tell Task 3 to write only the S13 row; the evidence's own blame map gives :323 to #965 (a sentence about stall proof)
F1.2 sev=blocking trigger=B1 ac=T2.AC2 at=.dev/issues/761/gap-coverage-761.draft.md:89 anchor="every edited row's read-time column covers the read times the evidence states" chk=y,n,n,n family=readtime-cover fix=add "2026-12-01T08:34:54Z to 08:34:58Z (closeout comment)" to the S-60 read-time column, as S-103, S-247 and S-248 already have first=A1 origin=new: the S-60 note quotes closeout comment 7304005301 read at 08:34:54Z to 08:34:58Z (evidence-moved.md:1993, :2108) but the column lacks that time
F1.3 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2174 anchor=.dev/issues/761/gap-coverage-761.draft.md:366 chk=n,y,n,n family=line-basis fix=state in the table head and in the queue records that line numbers are those of the D1 draft (sha256 687b1e91..., 2406 lines) and that every section after the register is 11 lines later in the current draft first=A1 origin=new: the table head and the queue records say the line numbers are "as it stands now: 2406 lines"; after the register rows S-255 to S-265 the draft has 2417 lines, so every number after the register is 11 too low
F2.1 sev=blocking trigger=B1 ac=T2.AC2 at=.dev/issues/761/gap-coverage-761.draft.md:154 anchor="every edited row's read-time column covers the read times the evidence states" chk=y,n,n,n family=readtime-cover fix=add "2026-12-01T09:01:25Z (grep of the two new comment bodies)" to the S-125 read-time column and name that read in its Task 2 note text first=A1 origin=late: Task 2 edited row S-125 (#816), but its read-time column stops at 08:48:21Z to 08:48:24Z; the evidence lists "grep of the #816 bodies 2026-12-01T09:01:25Z" in the read-time cell of its read list (evidence-moved.md:2845), and its gap-15 rows (:2898, :2924) tell Task 6 to cite that time for #816, which defect check (c) would then fail against S-125
F3.1 sev=blocking trigger=B2 ac=T2.AC1 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2606 anchor=src/superclaude/core/WORKER-CONTRACT.md:348 (pin 2; git blame c19649a42 = PR #968; the evidence's own blame map at evidence-moved.md:595 agrees) chk=n,y,n,n family=runrule-348-credit fix=credit :348 (the Run rule bullet of the Handoff duty) to PR #968 only, and give :86-:95 and :97-:99 to #977 and :96 to #988 in separate clauses, in rows :2606 and :2399, the "Later task" text of :2291, the fact cell of :2312, and the context rows :2583 and :2631 first=A1 origin=late: Task 3 is told (gap-11 re-check when) that "PRs #977 and #988 added the Run rule (:86-:99, :348)"; Task 5 is told the same for gap-4 (:2291), gap-5 (:2312) and gap-7 (:2399); at pin 2 line :348 was added by #968, not by #977 or #988
Saved-probe re-check hit locations (may be empty): runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:644
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2216
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2291
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2292
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2312
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2375
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2399
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2490
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2583
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2604
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2606
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2631
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2639
runrule-348-credit: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2936
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:620
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:1072
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2635
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2639
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2644
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2658
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2767
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2773
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2812
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:3023
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:3068
pr965-scope: .dev/issues/761/gap-coverage-761.draft.md:277
pr965-scope: .dev/issues/761/gap-coverage-761.draft.md:284
pr965-scope: .dev/issues/761/gap-coverage-761.draft.md:1492
pr965-scope: .dev/issues/761/gap-coverage-761.draft.md:1991
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:247
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:700
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:745
pr965-scope: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:749
readtime-cover: draft line 89
readtime-cover: draft line 154
line-basis: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2088
line-basis: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2167
line-basis: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2174
line-basis: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2382
line-basis: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md:2832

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
