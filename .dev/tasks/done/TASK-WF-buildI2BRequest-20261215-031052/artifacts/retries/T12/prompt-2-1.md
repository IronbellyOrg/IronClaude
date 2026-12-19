a25316549241b092ab59f9fcd336264f28389557
Review one task for spec compliance.

Task brief: the task text and its AC ids are in the file /tmp/i2b-review/T12/brief.md (Read it first; the AC ids are the bracketed Ti.ACk ids)
Global constraints: the plan's Constraints section is in the file /tmp/i2b-review/T12/constraints.md
Start sha: a25316549241b092ab59f9fcd336264f28389557
Diff against the start snapshot: the complete diff is in the file /tmp/i2b-review/T12/diff-2-1.patch (Read it; it also holds the full contents of new untracked files; the changed files are: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md, tests/skills/test_iteration_plan_protocol.py, src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md, src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md)
Delta diff from the previous reviewed tree (empty on the first review): Delta since the first review: (1) the header row of the file table in SKILL.md is now "Path (skill-relative) | Loaded or used" and the header list of check_file_table in the protocol test equals it; (2) the checkout row of the Term table now says --root names where to look for the project copy of the agent (in a checkout of this project also the shipped copy) and the guard is always the one in the user's own hooks folder; (3) the purpose paragraph now adds the two exceptions (the Iteration a move ruling names, a login an assignee-remove ruling names) to "never writes over a value that is already set". Nothing else changed.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:58 anchor="(`Path (skill-relative) | Loaded or used`" chk=n,n,n,y family=file-table-header fix=rename the header row to the one the task names and change the header list in check_file_table first=A1 origin=new: the task names the file table header Path (skill-relative) | Loaded or used, SKILL.md keeps Files | Used by and the test pins it
F1.2 sev=blocking trigger=B2 ac=T12.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:39 anchor=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:147 chk=n,y,n,n family=term-table-accuracy fix=say --root gives the project copy of the agent (and the shipped copy in a checkout of this project) and the guard is read from the user-level hooks folder first=A1 origin=new: the checkout row says --root tells the driver where to look for the agent copy and the guard but preflight reads the guard from the home folder
F1.3 sev=blocking trigger=B2 ac=T12.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:15 anchor=src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:50 chk=n,y,n,n family=purpose-paragraph-accuracy fix=add the two exceptions to the purpose sentence first=A1 origin=new: the purpose paragraph says the run never writes over a value that is already set while the rules and Will Not Do carry two exceptions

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
