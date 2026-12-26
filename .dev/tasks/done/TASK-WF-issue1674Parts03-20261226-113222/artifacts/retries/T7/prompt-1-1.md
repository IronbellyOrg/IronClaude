7974c957dad551e32506fd921f6005eb16ae8b14
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=928 truncated=no
raw: .dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T131126Z-f9a81d19.log sha256=f9a81d19cb59dc1d352536e6887f16a2dd6d87938a19b256425483a9bece82c3 bytes=65366 lines=928 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=4cf803003a79c83eacceb76773d657523c9af69f6220986fabab2fb0d62fbd59 lines=40 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T131126Z-f9a81d19.log>>

Global constraints: <<slot elided: name=global_constraints sha256=fcf16ecc7c1c9cb48c9b76b3925ece1e82e9c81810e8b09d3488591ce175a26b lines=17 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T131126Z-f9a81d19.log>>

Start sha: <<slot elided: name=start_sha sha256=8128157995e4923f058fe927a60dc91bda1b0d380f5b59a91c8f9839aa7f0552 lines=1 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T131126Z-f9a81d19.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=788bcc486dfec213200268bd4642c9cc0df643b5c979da6c435394b9b6872585 lines=840 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T131126Z-f9a81d19.log>>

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
