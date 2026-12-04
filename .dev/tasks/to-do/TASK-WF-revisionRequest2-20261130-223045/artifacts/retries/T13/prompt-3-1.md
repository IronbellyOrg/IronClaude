8f678b7c9d86b0bc20f9e375ceedec385c2535ae
Review one task for spec compliance.

Task brief: ## Task 13: Screen gaps 1, 4, 5, 6, 7 and 14 against the changed files and the new sources
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md, lines 208 to 224 (the heading above to the line before the next heading); read it there. Writes: `gap-1`, `gap-4`, `gap-5`, `gap-6`, `gap-7`, `gap-14`, `simplification` (the rows for gaps 1 and 7 only), `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.
Its acceptance criteria, with their ids in source order:
T13.AC1: Each of gaps 1, 4, 5, 6, 7 and 14 has either a correction with a post-baseline citation or a `no change` feed record naming the changed files it was checked against.
T13.AC2: Gap 14's `not at all` is re-supported by a search record with command, limit, count and total, none truncated or denied.
T13.AC3: Any entry that changed has a roll-up equal to the mechanical roll-up of its claim rows.
T13.AC4: The rows of gaps 1 and 7 in the `simplification` section agree with the `simplification` fields of those entries and the gap 7 summary line states its row counts correctly; the rows of gaps 2 and 3 are byte-equal to before.
T13.AC5: Every section other than the six gap sections, `simplification` and `register` is byte-equal to its previous hash line.
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 29 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: 8f678b7c9d86b0bc20f9e375ceedec385c2535ae
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/review-inputs/T13-diff-3-1.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths; untracked files appear as new files). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:954 anchor="`built` needs a merged pull request (number, merge SHA, date) and the behavior present and wired at a commit that was read, with path and line." chk=n,n,n,y family=built-citation fix=In gap 7 (lines 954, 990, 992, 996), give PR #938's merge SHA ec31480aba1b87c169a96b1989e31719ead49844 and merge date 2026-11-29T14:05:22Z, plus one path:line at the pin, as gap 1 line 397 does covers="built needs a merged pull request (number, merge SHA, date)" first=start origin=new: gap 7 says four times that the #698 answers are given and built; it cites only PR #938, S-241 and #698's close time (14:05:24Z); the entry has no merge SHA and no merge date.
F1.4 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md:699 anchor=.dev/issues/761/gap-coverage-761.draft.md:422 chk=n,y,n,n family=feed-accuracy fix=add and the simplification field (part 1d note) to the parenthesis in queue record 699 first=start origin=new: the record says only remaining, cover items and re-check when of gap 1 now say #698 is closed and built; gap 1's simplification field at line 422 also says it, and record 641 logs that change.
F2.1 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md:701 anchor=.dev/issues/761/gap-coverage-761.draft.md:956 chk=n,y,n,n family=feed-accuracy fix=change the sections column of record 701 from "gap-7 (premise state remaining, slot S7, re-check when)" to "gap-7 (state, owner decision S7, re-check when)" first=A2 origin=fix-induced: the repair record says the fix edited the premise and remaining fields of gap 7; the fix changed only draft lines 954 (state), 990 and 992 (owner decision S7) and 996 (re-check when); premise (906 to 920) and remaining (956 to 961) are unchanged and do not mention PR 938.
Saved-probe re-check hit locations (may be empty): 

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
