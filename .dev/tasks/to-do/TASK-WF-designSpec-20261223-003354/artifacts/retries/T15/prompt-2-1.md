47bb70e57cab2866a171ebff26bd5d2936ee66ee
Review one task for spec compliance.

Task brief: Task 15 "Add the engine adapter for one review round" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 15:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T15.AC1 (stub end-to-end reaches manifest state `published` for rounds 1 and 2 with the shared ledger.json, citations rooted at the run folder, role `artifact`; `collected` refused until every attempt is recorded; a failed attempt recorded and a new one allowed; round 2 resolves `re-review`; project_v1 output passes findings.parse_block; a line with a disallowed key is rejected), T15.AC2 (the exclusion tests), T15.AC3 (clean-review tests: three empty blocks with the read line give no blocking ids; an empty block without the read line, or with a Read: line naming no L<a>-<b> range, is not complete; a blocking finding without an anchor is invalid), T15.AC4 (fewer than 2 complete reviewers give DEGRADED with no subprocess), T15.AC5 (the cards folder holds only <reviewer_id>.md), T15.AC6 (no change to any reused file). The task body says: a reply with an empty block counts as complete only when it also carries one line outside the block that starts `Read:` and names at least one `frozen.jsonl` range `L<a>-<b>` (F5).
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: 47bb70e57cab2866a171ebff26bd5d2936ee66ee
Diff against the start snapshot: /tmp/review-issue1402/T15-diff-r2-1.patch; read the live files it names (src/superclaude/cli/review/handoff/engine.py, tests/review/test_review_handoff_engine.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree: /tmp/review-issue1402/T15-delta-r2-1.patch (a fix pass: a range counts only when it is written after the file name `frozen.jsonl` on the `Read:` line; two rejected cases and one accepted-case test added).
Earlier blocking findings of this start:
F15.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/handoff/engine.py:275 anchor="names at least one `frozen.jsonl` range `L<a>-<b>`" chk=n,y,n,y family=read-line-file-not-checked fix=accept a range only when the Read: line ties it to frozen.jsonl, and add a test that an empty block with Read: draft-1.md L1-5 is invalid covers="names at least one `frozen.jsonl` range" first=A1 origin=new: the check accepted any L<a>-<b> on a Read: line and never looked at the file name, so a reviewer who named only the draft counted as a clean review and could carry the round to PASS
Saved-probe re-check hit locations: every place in engine.py that decides whether an empty-block reply is complete (family read-line-file-not-checked).

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
