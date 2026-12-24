27ecd4061811c5e0cf4b5be367dd3997958249ef
Review one task for spec compliance.

Task brief: Task 4, the text of `## Task 4: Name every adversarial reference file and delete the old registration block` in /home/coder/workspaces/worktrees/IronClaude/issue-1689/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/TASK-WF-issueSummary-20261224-192405.md lines 70-82. Its AC ids are T4.AC1 to T4.AC5: the bullets under 'Acceptance criteria:' in order.
Global constraints: the `## Constraints` section of /home/coder/workspaces/worktrees/IronClaude/issue-1689/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/TASK-WF-issueSummary-20261224-192405.md lines 17-28.
Start sha: 27ecd4061811c5e0cf4b5be367dd3997958249ef
Diff against the start snapshot: the file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/diffs/t4.diff (read it in full); the repository root is /home/coder/workspaces/worktrees/IronClaude/issue-1689.
Delta diff from the previous reviewed tree (empty on the first review): the file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/diffs/t4-delta.diff (read it in full).
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/t4-ref-compare.md:6 anchor="list in `./artifacts/t4-ref-compare.md` any statement in a reference that contradicts `SKILL.md`" chk=n,n,n,y family=ref-compare-incomplete fix=Add two numbered items to the comparison file: (a) `refs/debate-protocol.md:152` against `SKILL.md:188` and `SKILL.md:1444-1447`; (b) `refs/debate-protocol.md:295-297` against `SKILL.md:321` and `SKILL.md:1989`. covers="list in `./artifacts/t4-ref-compare.md` any statement in a reference that contradicts `SKILL.md`" first=A1 origin=new: The list of contradictions is incomplete. (a) The reference says a deep debate checks agreement after each round and stops if the threshold is met. `SKILL.md` always runs the second round at deep depth, and stops on a majority only when it holds for two rounds in a row. (b) The reference says tagging the source of each section is not enough for documents that contain requirements, and each requirement needs its own tag. `SKILL.md` asks only for tags on each section or significant block. This second one matters because the new line 81 sends the reader to the reference for "requirement-level provenance" and also says `SKILL.md` wins where the two differ.
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/t4-ref-compare.md:10 anchor="list in `./artifacts/t4-ref-compare.md` any statement in a reference that contradicts `SKILL.md`" chk=n,n,n,y family=ref-compare-incomplete fix=Extend item 2 to say that `refs/debate-protocol.md:150` also says `quick` depth has no convergence check, while `SKILL.md:1482-1485` says convergence at `quick` depth still uses the diff-point and taxonomy gates. covers="list in `./artifacts/t4-ref-compare.md` any statement in a reference that contradicts `SKILL.md`" first=A1 origin=late: The list misses one contradiction. The reference's table row for `quick` depth says "No convergence check". `SKILL.md` says that at `--depth quick` only the invariant check (the search for unhandled assumptions) is dropped, and convergence (whether the debating agents agree enough) is still judged on agreement and topic coverage. Item 2 cites the same row but reports only the conflict about the number of rounds.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/t4-ref-compare.md:16, :37, :74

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
