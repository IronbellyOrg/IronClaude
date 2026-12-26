71565a9fdefd79721bf004b521dfb692adc2ef4e
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=32 truncated=no
raw: .dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T123740Z-097033e3.log sha256=097033e39709e0b96fa4423850a1deffb2216164643f8ac89f646bb581eb556b bytes=6795 lines=32 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=762fbc6ddde1fe770688bbf38e010b8ac900dc9a29295f9d75292dc0c1dff4bd lines=1 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T123740Z-097033e3.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a4f9e8fbe3e703ab30f7de52400d523d7273961a1c76d359f071b68f2a78150f lines=1 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T123740Z-097033e3.log>>
Start sha: <<slot elided: name=start_sha sha256=5741a2e356e60fe17c1360b908f2747782a7045ca4b5587547e99c12064f74c9 lines=1 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T123740Z-097033e3.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=c29c708aa95c5324dde4ab9f8b78d06082577d9108def7eb942cfc3446d8d634 lines=2 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T123740Z-097033e3.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=c9b66500868c72709042bb676d5e075372ddadca79145b56274453a95f01d5d4 lines=1 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T123740Z-097033e3.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=d42c41d581eb7cfe5bfa9b301c60345494231a577535f9179d2a198bb06e0e7d lines=1 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T123740Z-097033e3.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=009dc193fcaa38b21a5e3e84aad3781a593f6a4730bcbc2dfd2c3832b7ea5faa lines=1 raw=.dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/prompt-2-1-20261226T123740Z-097033e3.log>>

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
