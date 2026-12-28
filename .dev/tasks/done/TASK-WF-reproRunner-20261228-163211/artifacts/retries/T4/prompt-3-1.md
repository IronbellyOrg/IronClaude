1e69c83c1abd4532f86b71e466d8468cd3c93353
Review one task for spec compliance.

Task brief: Task T4 of /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/TASK-WF-reproRunner-20261228-163211.md (the section "Task 4" with its acceptance criteria bullets, AC ids T4.AC1 onward in order).
Global constraints: The "## Constraints" section of the same plan file.
Start sha: 1e69c83c1abd4532f86b71e466d8468cd3c93353
Diff against the start snapshot: You have no shell: read the files under .dev/eval-workspaces/exp-proof-checks/: repro_first/check.py (run and the class _Bug), tests/test_repro_first.py, and proof.py, common.py and score.py which call it. Test run: the package artifacts t4-test-3.md.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
F4.2 ac=T4.AC4 at=.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:221 anchor="if self.place in scored and not any(line[\"type\"] == \"session\" and line[\"case\"] == case for line in self.lines()):" chk=y,n,n,n family=three-wrong-stop fix=Keep scoring bugs whose sessions are all finished, but make the 3-wrong check just before any new session starts (in `one`), and add a test that resumes a half-run bug after 3 wrong results covers="After 3 wrong B reproductions ... run raises `SystemExit` with no new session": Blocking (Decision). This affects resumed runs, which can start new paid sessions after the run should have stopped. The stop is skipped for any bug with at least one recorded session, including a failed one or only one of its two versions. Example: version B of bug 1 finishes, setting up version A raises an error, and the run moves on (`proof.py:120`). Three later bugs are then wrong. Running bug 1 again starts version A. If its one recorded session had failed instead, it would retry, and could replace the bug and run more sessions. The new test covers only a bug whose sessions had all finished (`test_repro_first.py:698-716`).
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
