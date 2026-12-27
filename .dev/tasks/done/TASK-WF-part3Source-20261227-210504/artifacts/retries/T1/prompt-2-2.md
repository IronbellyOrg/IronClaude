d815d4a822fba0f9b5463e3bcd90801fe338b5eb
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=298 truncated=no
raw: .dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-2-20261227T211752Z-0aa33db5.log sha256=0aa33db5a2bae83e50b8ba1d6fee00e1340c8db449938476855c0a3777937735 bytes=17151 lines=298 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=cbe8a8c4264825beb5382b873ef5172d4ab33a731e37b538cbc16ee855ef3082 lines=10 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-2-20261227T211752Z-0aa33db5.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a4506d7badc843f222ad4ae7e2134be700043f26349810452bada23d38e6ff6d lines=15 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-2-20261227T211752Z-0aa33db5.log>>
Start sha: <<slot elided: name=start_sha sha256=aecd8b80a84438d9e6086874cd8fa00f28ab7198799945eba9b8f82dda3ffb4c lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-2-20261227T211752Z-0aa33db5.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=980e7c28703373851e2ca82b8799c7474cb58cdd3c7328b1897c5e31608405b7 lines=190 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-2-20261227T211752Z-0aa33db5.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=72a0bc635c5581c4d2c5e88fc96679692923e4d18bd90a49e205cb93ce4eb216 lines=52 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-2-20261227T211752Z-0aa33db5.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=d0b7816665dbaec1ef1f0a3c3b9d95e42eb094d9c5eef58b22340fb15938096a lines=3 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-2-20261227T211752Z-0aa33db5.log>>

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
