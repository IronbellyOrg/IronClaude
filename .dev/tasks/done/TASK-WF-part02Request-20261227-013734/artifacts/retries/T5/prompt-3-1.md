035e839118a5c84199f94026f1b9fc0e315ee75c
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=45 truncated=no
raw: .dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T031252Z-f09e9a79.log sha256=f09e9a792e85ae95cd65ac48c78cc1a395d6bd87b0215d9ea646927ff73e2638 bytes=10171 lines=45 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=f33393e4ee0dac97ecdd0195d9b62cb2e641ed05bf4c3ed0480f108e7cdf2ec2 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T031252Z-f09e9a79.log>>
Global constraints: <<slot elided: name=global_constraints sha256=cd536d8689179ab79cc94f6abcfeb3318e73ac5fe03e015e4d01caf480c65825 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T031252Z-f09e9a79.log>>
Start sha: <<slot elided: name=start_sha sha256=3bf540fd8a29f978b66ea0f6dc06817b8ce108d5cefb8684f628a5d46769cb32 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T031252Z-f09e9a79.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=1d5c8e4c0ecc8f7082769495c0d669b4a78adfe6773aba711f4dfafa06308f99 lines=4 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T031252Z-f09e9a79.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=f5850dc9542da7a9dbd428c6e277d14570a50c74e8634ae3f8e473c15c7dafe2 lines=1 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T031252Z-f09e9a79.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=0ee07bb691f6da97f069b726ba7c785c960132623b6fa9bdd8597631ee0e7692 lines=8 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T031252Z-f09e9a79.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=4780cdbad752c325e1335d3c08df88d2bd16fc7af1341b60a1f22ff5e02d6c01 lines=5 raw=.dev/evidence/TASK-WF-part02Request-20261227-013734/prompt-3-1-20261227T031252Z-f09e9a79.log>>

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
