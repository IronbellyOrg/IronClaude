bac7b139cb3012ad27e06ba395a0b37d7f5f542d
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=800 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-081321/prompt-1-1-20261227T094355Z-9a86b6d6.log sha256=9a86b6d65be2b87daa11d275e64660cd7159fcb51db8926cbd4e1cc3d1a90b96 bytes=33557 lines=800 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=e0aaa4006dab55287dbfdc20db1a3014901c2a27fe87a2c10cc3dfaa93c8064b lines=21 raw=.dev/evidence/TASK-WF-issueSummary-20261227-081321/prompt-1-1-20261227T094355Z-9a86b6d6.log>>
Global constraints: <<slot elided: name=global_constraints sha256=8e8e247a8bc90ec302d2b5159e9e8f17c8fcc51d3ad59d667e5a7dc3c7e50b07 lines=6 raw=.dev/evidence/TASK-WF-issueSummary-20261227-081321/prompt-1-1-20261227T094355Z-9a86b6d6.log>>
Start sha: <<slot elided: name=start_sha sha256=9c6bf43597c015b5bc899d87b43cdaaa8439c1498e77dbc01e7408942def464f lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-081321/prompt-1-1-20261227T094355Z-9a86b6d6.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=1e6fbd79ed756fb405b0a69d8c058b9676e4753fb19f1db420187347e04a5a84 lines=745 raw=.dev/evidence/TASK-WF-issueSummary-20261227-081321/prompt-1-1-20261227T094355Z-9a86b6d6.log>>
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
