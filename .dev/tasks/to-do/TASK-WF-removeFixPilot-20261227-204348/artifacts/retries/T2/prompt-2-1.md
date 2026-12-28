c1f3584d731976f638131b7b7e7edfbab13eac1a
Review one task for spec compliance.

Task brief: Task T2 of /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-removeFixPilot-20261227-204348/TASK-WF-removeFixPilot-20261227-204348.md (the section "Task 2" with its acceptance criteria bullets, AC ids T2.AC1 onward in order).
Global constraints: The "## Constraints" section of the same plan file.
Start sha: c1f3584d731976f638131b7b7e7edfbab13eac1a
Diff against the start snapshot: since the first review: the helper refusal test, the empty-reason assert, an inherited-test case, and _only_reads treating an absent function as not text-only; fix_removed/plants.json now exists with ten plants
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B1 ac=T2.AC2 at=.dev/eval-workspaces/exp-proof-checks/tests/test_fix_removed.py:308 anchor="or a proving test whose failure is not a failed `assert` of its own, such as an `AssertionError` raised by a helper (M7)" chk=y,n,n,n family=helper-refusal-untested fix=give the helper case an assert both rewrites can change and require both to be refused first=A1 origin=new: the refusal is never reached by the test.
F4.1 sev=blocking trigger=B1 ac=T2.AC4 at=.dev/eval-workspaces/exp-proof-checks/tests/test_fix_removed.py:324 anchor="and not otherwise" chk=y,n,n,n family=text-only-negative-untested fix=assert an empty reason for an ordinary proof first=A1 origin=new: only the positive case is tested.
F4.2 sev=blocking trigger=B4 ac=T2.AC4 at=.dev/eval-workspaces/exp-proof-checks/fix_removed/check.py:237 anchor="A `proved` row's reason is `text_only` when every proving test calls `read_text` in its body." chk=n,n,n,y family=inherited-proof-broken fix=treat a test that is not written in the file as not text-only and add an inherited-test case first=A1 origin=new: an inherited proving test turned a proved row into a broken one.
F6.1 sev=blocking trigger=B1 ac=T2.AC6 at=.dev/eval-workspaces/exp-proof-checks/fix_removed/plants.py:137 anchor="`fix_removed/plants.json` holds exactly ten plants, two for each way." chk=y,n,n,n family=plants-file-missing fix=let the search finish first=A1 origin=new: the file does not exist yet.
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
