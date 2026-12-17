1960047448e75f9cab2e32d2b61844bdf0ead02b
Review one task for spec compliance.

Task brief: the task text and its AC ids are in the file /tmp/i2b-review/T9/brief.md (Read it first; the AC ids are the bracketed Ti.ACk ids)
Global constraints: the plan's Constraints section is in the file /tmp/i2b-review/T9/constraints.md
Start sha: 1960047448e75f9cab2e32d2b61844bdf0ead02b
Diff against the start snapshot: the complete diff is in the file /tmp/i2b-review/T9/diff-2-1.patch (Read it; it also holds the full contents of new untracked files; the changed files are: src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md)
Delta diff from the previous reviewed tree (empty on the first review): Delta since the first review, in src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md: (1) the write bullet of the three row kinds now says the removal of a ruled assignee is always a write; (2) the sentence about a switched-off kind now says a switched-off Pipeline or Status keeps the approved row out when the issue holds another value for it, and a switched-off assignee add keeps it out when the issue is not assigned to its owner alone. Nothing else changed.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md:21 anchor=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py:300 chk=n,y,n,n family=row-kinds fix=add that a removal row is always a write first=A1 origin=new: the ref says each row is one of three things and defines a write as an empty current value, but an assignee-remove row holds the login as its current value and is always a write (classify, writeplan.py:193-197)
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md:17 anchor=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py:263 chk=n,y,n,n family=switched-off fix=limit the sentence to Pipeline, Status and the assignee add first=A1 origin=new: the ref says a value a switched-off kind leaves keeps the approved row out, which holds only for Pipeline, Status and the assignee-add check; a switched-off Iteration never keeps it out and the sentence contradicts line 23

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
