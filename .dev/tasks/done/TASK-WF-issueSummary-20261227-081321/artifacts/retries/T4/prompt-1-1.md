6cf9db93a7fa624c52a3fefe146ac3421bfc10ca
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=172 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-081321/prompt-1-1-20261227T094356Z-b6d8eeac.log sha256=b6d8eeac90181fc1a7562271e5a1a8d1c9ffc07f303ef58f3e0ed028bd0eeae0 bytes=13105 lines=172 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=23a65c788b613efd104d3c22ce81601a6fb8e4c80f873b844b3b25cce0ea0190 lines=19 raw=.dev/evidence/TASK-WF-issueSummary-20261227-081321/prompt-1-1-20261227T094356Z-b6d8eeac.log>>
Global constraints: <<slot elided: name=global_constraints sha256=8e8e247a8bc90ec302d2b5159e9e8f17c8fcc51d3ad59d667e5a7dc3c7e50b07 lines=6 raw=.dev/evidence/TASK-WF-issueSummary-20261227-081321/prompt-1-1-20261227T094356Z-b6d8eeac.log>>
Start sha: <<slot elided: name=start_sha sha256=c6d7e5179d999261ffbb8976a9ff6a47e35d0cd3c72e47c84d63b18112650099 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-081321/prompt-1-1-20261227T094356Z-b6d8eeac.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=09bafd0f8fc3f81ca7268c71fb9a46431e016947836f7dfc90dcb3accb7d6970 lines=119 raw=.dev/evidence/TASK-WF-issueSummary-20261227-081321/prompt-1-1-20261227T094356Z-b6d8eeac.log>>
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
