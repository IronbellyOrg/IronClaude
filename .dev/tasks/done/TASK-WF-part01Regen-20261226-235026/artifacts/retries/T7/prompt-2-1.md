99a55ba220355d744cfb345c1d772a581d474dfd
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=1264 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T021018Z-d14e3557.log sha256=d14e3557fe84c201713fb7aba179c85e1867c01353e574b085fefb3b5a55fad2 bytes=60663 lines=1264 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=a9bb9b4f9cc941c6981761d01fe0c0d896fec4e7769ee49a1a50c54febcc8220 lines=39 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T021018Z-d14e3557.log>>

Global constraints: <<slot elided: name=global_constraints sha256=b6e534c313f5e71890341a63e8388e205418d3e10a9a85953bb914340a10ae00 lines=21 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T021018Z-d14e3557.log>>

Start sha: <<slot elided: name=start_sha sha256=eec25eb3326287220eb56e6b0737741a90180c2aaa67031017c4b8a24f2912a3 lines=1 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T021018Z-d14e3557.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=2973e91aecf7e88780a7fd95250c728aee683477cf6989d6ffbd5a916b01c0df lines=1066 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T021018Z-d14e3557.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=3ad2b30112f0e067b260906ba9bdccd960ca25649ab0948b09446dc9423af682 lines=94 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T021018Z-d14e3557.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=131127c01294ae814c5e8ddd9a9d4482dd80707a92576f70d500b4fe976d61de lines=3 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T021018Z-d14e3557.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=afd98bba28abc8a613b37228c8a82c178e3862d80a4581c210820b8273263aec lines=10 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T021018Z-d14e3557.log>>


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
