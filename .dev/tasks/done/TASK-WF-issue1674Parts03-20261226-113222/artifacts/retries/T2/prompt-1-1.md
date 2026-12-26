19e570931607ed59b3b010db8a756a50e907b89b
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=765 truncated=no
raw: .dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T120711Z-3db41dc1.log sha256=3db41dc10df8cd3117542b534031df5f2ca24daf4e5a41f86b05741c71b5f2a1 bytes=48036 lines=765 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=5f46bd8cea3edf945c3b09bb93e70877cb3999ab431ee5b3ec9413a0c2cdcfbd lines=27 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T120711Z-3db41dc1.log>>

Global constraints: <<slot elided: name=global_constraints sha256=fcf16ecc7c1c9cb48c9b76b3925ece1e82e9c81810e8b09d3488591ce175a26b lines=17 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T120711Z-3db41dc1.log>>

Start sha: <<slot elided: name=start_sha sha256=fc81cdfd89e6a774f4d8832e8ffd755ed549d6a704f95cba0af2ec2643aa48b1 lines=1 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T120711Z-3db41dc1.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=87d2c1e56729db986755d3af4e80c3f65d06b3e4c5c7a294521bc7836a8a8b67 lines=690 raw=.dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/prompt-1-1-20261226T120711Z-3db41dc1.log>>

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
