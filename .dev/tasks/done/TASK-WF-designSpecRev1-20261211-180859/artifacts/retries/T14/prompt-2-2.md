68d7153961a79ea41322771e018526a8c929b890
Review one task for spec compliance.

Task brief: ## Task 14: Write the pull request notes with the live-check procedure and the owner questions

Depends on: Task 2, Task 13

Covers: REQ-1209005, REQ-1209001

Write `./artifacts/pr-notes.md` in this package, from sections 10 and 11 of `./source.md`: the exact procedure of live check V-1 (the four remaining steps) and V-2 (one end-to-end done closeout on a test Run with `--dispatch` and `--handback-clear`, recording the archive refusal on `.claude/scheduled_tasks.lock` before, `TERMINAL released`, whether the agent process and the lock file are gone after, and the archive and retire results with rules 5 and 6 reported separately); the statement that the pull request says `Refs #1209` and that the archive and retire criterion and the live release are not yet shown on a real Run; the three owner questions OI-1, OI-2 and OI-3 with their recommendations and what each answer does; the owner decision OI-8 (what to do if the `dispatch=` value becomes `completed` only through closeout's own write); the follow-up OI-10 (a Run past 100 rows makes the unpaged `cmd_task` lookup keep the terminal); the acceptance requirement that no send ever targets a released terminal, stated as the check for whatever resolves OI-1; and the instruction to the pull request step to re-check the neighbouring work #869 and #881 before the final push. The owner's decided block is copied into the pull request body by the pull request step, not here.

Acceptance criteria (ids added by the orchestrator in source order):
T14.AC1: The file lists V-1 and V-2 with the commands to run and the values to record, and says that acceptance is never faked by deleting or whitelisting the lock file.
T14.AC2: The file asks each owner question with one line per answer saying what that answer would do.
T14.AC3: The file states that the archive and retire steps of `scripts/worktree_cleanup.py` passing without the lock-file refusal is checked live by V-2 and is not changed by this work.
T14.AC4: The file names OI-8, OI-10, the no-send acceptance requirement and the re-check of #869 and #881 before the final push.
Global constraints: 
- Edit only under `src/superclaude/`, `tests/` and `docs/`, the package's own `./artifacts/`, and the byte copies of the closeout skill and command into `plugins/superclaude/` that Task 5 and Task 13 make with `cp -p` (`make build-plugin` writes only `dist/` and never updates `plugins/`, so those copies are made with `cp` and checked with `cmp`, and are never edited in place). Never stage or edit anything under `.claude/` or `.dev/issues/`. Run `make sync-dev` after the last edit under `src/superclaude/`.
- The design in `./source.md` is the authority. Its decisions DD-1 to DD-13 and its F1 to F10 facts are taken as given. Its section 13 lists corrections from the plan review and wins wherever it disagrees with sections 1 to 12. Line numbers in it are current at the time of writing; re-read each file before editing, because #869 and #881 edit neighbouring text.
- Orca's `worker-release` is the only release verb. Never use the terminal close command, `worker-stop`, `worker-abandon`, `worker-start` or a message to a worker. The verb `worker-release` appears once in `settle.sh`, inside `cmd_terminal`, and not in its header comments.
- `scripts/worktree_cleanup.py` is not changed, and `.claude/scheduled_tasks.lock` is never whitelisted or deleted (#881).
- `check` keeps reading only the `ISSUE` and `TASK` items; `cmd_task` output does not change.
- Every phrase pinned by `tests/skills/test_worker_contract.py` stays word for word, and the Terminal settlement lines keep exactly the 13 backticked hyphenated tokens of `_SETTLEMENT_TOKENS`.
- A comment in `settle.sh` or a line in a Markdown file of the skill or the command that names a `gh issue` or `gh pr` command carries `--repo "$GH_REPO"` (or the repository name), or does not name the command, because two scans in `tests/skills/test_closeout_protocol.py` fail on it.
- Plain English in all skill, command and contract text, with no em or en dashes.
- This work cannot run the live checks V-1 and V-2 (it is not bound to an Orca Run), so the pull request says `Refs #1209` and carries the live-check procedure.
- Where `./source.md` (section 8, section 9.3 or Correction 4 of section 13) writes the O9 pin as `` `/sc:closeout` itself ends ``, the pin of Task 12, `` `/sc:closeout` itself `` without "ends", wins (finding M-1 of the review), because the longer pin overlaps the retained key phrase; and where `./source.md` is silent, the STOP-rule edit of Task 5 wins (finding M-2).
Start sha: 68d7153961a79ea41322771e018526a8c929b890
Diff against the start snapshot: the unified diff is saved at /tmp/impl1209/T14-diff-2-2.patch (Read it in full; untracked files appear as new-file diffs)
Delta diff from the previous reviewed tree (empty on the first review): the hunks changed since the previous reviewed tree (diff -u):
--- a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-180859/artifacts/pr-notes.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-180859/artifacts/pr-notes.md
@@ -39,7 +39,7 @@
 
 ### OI-1. Which decision changes: D2 or the Not-done result duty?
 
-Context: the owner's decision D2 has the coordinator release a kept terminal before a hand-back round. The Not-done result duty (`WORKER-CONTRACT.md` line 459) sends the hand-back instruction to the agent that is still in that terminal, and starts no worker. Releasing first removes the agent the instruction goes to. This pull request edits neither D2's wording nor line 459 and adds the acceptance requirement of section 7.
+Context: the owner's decision D2 has the coordinator release a kept terminal before a hand-back round. The Not-done result duty (`WORKER-CONTRACT.md` line 459) sends the hand-back instruction to the agent that is still in that terminal, and starts no worker. Releasing first removes the agent the instruction goes to. This pull request edits neither D2's wording nor line 459 and adds the acceptance requirement of section 4.
 
 - Answer A (recommended): keep the terminal until the hand-back instruction is sent and the round's result is read, then release it. This edits line 459 and D2's wording together, in a separate pull request.
 - Answer B: release first, as D2 says. The hand-back instruction then cannot go to the released terminal, so line 459 must change to start a new worker for it; this is a bigger change and a separate pull request.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-180859/artifacts/pr-notes.md:8-9 anchor=the statement that the pull request says `Refs #1209` and that the archive and retire criterion and the live release are not yet shown on a real Run chk=n,n,n,y family=statement-gap fix=in section 1 add one line that says REQ-1209005 is not yet shown on a real Run either, and tell the pull request step to put that statement in the body covers="the archive and retire criterion and the live release are not yet shown on a real Run" first=A1 origin=new: line 8 says REQ-1209001 is not yet shown on a real Run, line 9 only says REQ-1209005 is checked live by V-2; the notes never state that the criterion is unshown and do not tell the pull request step to say so in the body
F2.1 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-180859/artifacts/pr-notes.md:42 anchor=.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-180859/artifacts/pr-notes.md:74 chk=n,y,n,n family=cross-reference fix=change "the acceptance requirement of section 7" to "section 4" on line 42 first=A1 origin=late: the sentence points a reader to a section 7 that does not exist; the notes have sections 1 to 6 and the requirement it means is section 4 (heading at line 74)
Saved-probe re-check hit locations (may be empty): hit locations of the re-run probes: grep -n -E "not yet shown" and grep -n -i -E "section [0-9]" on pr-notes.md
8:- REQ-1209001 (closeout closes the terminal and reports it) is shown by tests with a fake Orca. It is not yet shown on
9:- REQ-1209005 (the archive and retire steps of `scripts/worktree_cleanup.py` run on that worktree without the lock-fil
10:- The pull request step puts this statement in the pull request body: the archive and retire criterion and the live r
17:The read-only part is done: the field names and value sets were read from a real `worker-list` answer (facts F1 to F1
42:Context: the owner's decision D2 has the coordinator release a kept terminal before a hand-back round. The Not-done r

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
