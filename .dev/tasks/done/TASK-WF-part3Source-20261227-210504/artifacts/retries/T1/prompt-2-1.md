d815d4a822fba0f9b5463e3bcd90801fe338b5eb
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=267 truncated=no
raw: .dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-1-20261227T211605Z-02cf794d.log sha256=02cf794d8f2de645f85d72b28f7375b9bc0e911d534551481ce9a19a3feec361 bytes=15753 lines=267 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=cbe8a8c4264825beb5382b873ef5172d4ab33a731e37b538cbc16ee855ef3082 lines=10 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-1-20261227T211605Z-02cf794d.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a4506d7badc843f222ad4ae7e2134be700043f26349810452bada23d38e6ff6d lines=15 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-1-20261227T211605Z-02cf794d.log>>
Start sha: <<slot elided: name=start_sha sha256=aecd8b80a84438d9e6086874cd8fa00f28ab7198799945eba9b8f82dda3ffb4c lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-1-20261227T211605Z-02cf794d.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=eecea698846644ab2bbaa023373eab865c73cb526e0d6fbe9f3528a44b8e45a7 lines=186 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-1-20261227T211605Z-02cf794d.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=ec92a1a416f91bfd9d2a8fcd3c15e98b07e2b541d6d600fe1b12741a31de6d6e lines=26 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-1-20261227T211605Z-02cf794d.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=499e5c9e4d36cdae9c3064925c51da27bb35ec24abba7bd808b811d9abbfa9d7 lines=2 raw=.dev/evidence/TASK-WF-part3Source-20261227-210504/prompt-2-1-20261227T211605Z-02cf794d.log>>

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
