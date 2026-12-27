31150b91d96b08fb9a05ccd7573f38d9dbb4cf63
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=25 of=31 truncated=no
raw: .dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-2-2-20261227T222333Z-18cefeab.log sha256=18cefeab498938d0f155fcdbd53c0cda63e71d851b28096342fbaefb43520591 bytes=4827 lines=31 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=7c5306832a8ff42940e69907e43b2cc216d7cfb73f2a33a8cbe5462f523f2040 lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-2-2-20261227T222333Z-18cefeab.log>>
Global constraints: <<slot elided: name=global_constraints sha256=f7d1340f1dfa220cd4295ad276e4204cc78996b27b78d0cdb7e37047ab524beb lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-2-2-20261227T222333Z-18cefeab.log>>
Start sha: <<slot elided: name=start_sha sha256=3801be82d8150b1af627e71f893d97ae0942173bd12fbd8cac705a20d1d7bd73 lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-2-2-20261227T222333Z-18cefeab.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=d9a3179c3616326e3f8677b4a84c0fb647e47e0b94040ff5e77826a2c9b69347 lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-2-2-20261227T222333Z-18cefeab.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=3d341a69ea4fc987058c6deb398e5615412cad71eb92571d27245a2e10ea90f2 lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-2-2-20261227T222333Z-18cefeab.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=fddab0d325d9625a634b3e82cb8d1364593e99d28d99352bd63947f2c36a49cf lines=1 raw=.dev/evidence/TASK-WF-part3Source-20261227-215403/prompt-2-2-20261227T222333Z-18cefeab.log>>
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
