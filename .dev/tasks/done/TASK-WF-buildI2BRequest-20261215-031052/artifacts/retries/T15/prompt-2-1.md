e5018468b514a6cb13e01b310be92db407a0cfb7
Review one task for spec compliance.

Task brief: the task text and its AC ids are in the file /tmp/i2b-review/T15/brief.md (Read it first; the AC ids are the bracketed Ti.ACk ids)
Global constraints: the plan's Constraints section is in the file /tmp/i2b-review/T15/constraints.md
Start sha: e5018468b514a6cb13e01b310be92db407a0cfb7
Diff against the start snapshot: the complete diff is in the file /tmp/i2b-review/T15/diff-2-1.patch (Read it; it also holds the full contents of new untracked files; the changed files are: src/superclaude/commands/iteration-plan.md)
Delta diff from the previous reviewed tree (empty on the first review): Delta since the first review, in src/superclaude/commands/iteration-plan.md: the --resume row now also says that no rule is stated for finding, from the run id alone, a run started with a team file whose run_root differs; the --status row now says the run folder is found as for --resume. Nothing else changed.

Earlier blocking findings of this start (empty on the first review): e5018468b514a6cb13e01b310be92db407a0cfb7 tree=ba599cbb3c59a471ee378dbb858a1dbf27eadd84
T15.AC1 met ./src/superclaude/commands/iteration-plan.md:30-52; T15.AC2 met ./src/superclaude/commands/iteration-plan.md:30-52; T15.AC3 met ./artifacts/t15-notes.md:4
F1.1 sev=blocking trigger=B1 ac=scope at=src/superclaude/commands/iteration-plan.md:36 anchor="state how a run folder is found on `--resume` and `--status` as the code does it, or say plainly that no rule exists for a run started with another team file" chk=n,n,n,y family=run-folder-lookup fix=state that the run id is the run folder name under the run_root of the team file the run started with, that no rule is stated for finding a run started with a team file whose run_root differs, and that --status finds the folder the same way first=A1 origin=new: the --resume row says where a start creates the folder but neither how --resume finds it nor that no rule exists; the --status row says nothing about finding the folder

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
