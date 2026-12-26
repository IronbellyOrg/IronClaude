b3b41e33cc73d73d11ad15b8579107053eefec11
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=216 truncated=no
raw: .dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-1-20261226T032226Z-8d28ddbf.log sha256=8d28ddbf612f3b445474c9204da3f65d1b6f7e7d1f926ba8aded59d3b869479c bytes=23024 lines=216 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=c7e4b580bd09d952d9e7c9c82102ce4fc04a2377f29549362bef9b782946f604 lines=17 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-1-20261226T032226Z-8d28ddbf.log>>
Global constraints: <<slot elided: name=global_constraints sha256=d08b04fd99b153d9e7fc6af837faa7907dbb22b70a920e73e90095a52bbe879e lines=14 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-1-20261226T032226Z-8d28ddbf.log>>
Start sha: <<slot elided: name=start_sha sha256=cbd452be084c26e28f2ecc58884ed7b84bd7a74d40b832cfa315fc0765090aa7 lines=1 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-1-20261226T032226Z-8d28ddbf.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=674f88783943b8179423d78a9ccf425afee343fdf87ae291c03f1bf80c9b6390 lines=156 raw=.dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/prompt-1-1-20261226T032226Z-8d28ddbf.log>>

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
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
