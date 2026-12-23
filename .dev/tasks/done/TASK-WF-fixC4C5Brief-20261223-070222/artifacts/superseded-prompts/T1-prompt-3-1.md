ab05727ba1868cb063a23b8b712e8b10597a321e
Review one task for spec compliance.

Task brief: T1 = the section "## Task 1: Settle a Bash ask only on a real answer" of /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-fixC4C5Brief-20261223-070222/TASK-WF-fixC4C5Brief-20261223-070222.md. AC ids in order of its acceptance bullets: T1.AC1 to T1.AC6. Explicit task instructions given with the run (they override the plan text): the coordinator said "If it is a one-line case of Task 1's rule, fix it there instead" about "an 'ask --wait' command which Claude Code moves to the background still loses its question". It was fixed in the rule, so a --wait ask whose result is a background notice now stays open; this replaces the first half of T1.AC3 ("A `--wait` ask with a background notice ... settle it as today") and makes "for a command without `--wait` outside quoted text" moot. The plain answer as the command's own result still settles. The evidence file of T1.AC1 is .dev/tasks/to-do/TASK-WF-fixC4C5Brief-20261223-070222/artifacts/t1-before.log (all of this task's tests run on the unchanged source); .dev/tasks/to-do/TASK-WF-fixC4C5Brief-20261223-070222/artifacts/t1-after.log is the run of tests/sweep, tests/asks and tests/paid after the change.
Global constraints: the "## Constraints" section of the same plan file.
Start sha: ab05727ba1868cb063a23b8b712e8b10597a321e
Diff against the start snapshot: read /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-fixC4C5Brief-20261223-070222/artifacts/t1.diff. Codegraph context: index_state: fresh; checked_at: 2026-12-23T07:11:45Z; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1332; call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: `detect_asks` callers in src/superclaude/cli/sweep/probes.py and src/superclaude/cli/asks/decision_ingest.py (signature unchanged).
Delta diff from the previous reviewed tree (empty on the first review): read /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-fixC4C5Brief-20261223-070222/artifacts/t1-delta.diff.
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/asks/decision_ingest.py:936 anchor="(near line 924, dispatch asks only)" chk=n,n,n,y family=settled-by-file-kind fix=Return any matching result only for selection asks and keep the old error and pending test for every other kind first=A1 origin=new: A question written into a file is now marked settled by any result, a failed write included.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/sweep/asks.py:19 anchor=src/superclaude/cli/sweep/asks.py:448 chk=n,y,n,n family=module-description fix=Take "an error" out of the list and say a refused ask gets no reply covers="Update the module's opening description (lines 9 to 20) to say the same." first=A1 origin=new: The description says a later reply answers after an error result, but a refused ask is never matched to a reply.
F2.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/sweep/asks.py:408 anchor=src/superclaude/cli/sweep/asks.py:444 chk=n,y,n,n family=module-description fix=Write "unless it reports a failure or only says the question is still out" first=A1 origin=late: The description of _bash_answers says the ask's own result answers unless it only says the question is still out; an error or refusal does not answer either.
F2.3 sev=blocking trigger=B1 ac=T1.AC2 at=src/superclaude/cli/sweep/asks.py:452 anchor="a reply that comes before the ask do not settle it" chk=y,n,n,n family=replayed-reply fix=Skip an id already in used, add every new reply id to used before testing whether any ask is open, and add a test with check(reply), sent ask, check(same reply) that stays listed covers="a reply that comes before the ask do not settle it" first=A1 origin=late: A reply first read while no question is open is not remembered, so a later check that shows it again closes a newer question that nobody answered.
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/asks/decision_ingest.py `_settled_by`, src/superclaude/cli/sweep/asks.py module description and `_bash_answers` description

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F3.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
