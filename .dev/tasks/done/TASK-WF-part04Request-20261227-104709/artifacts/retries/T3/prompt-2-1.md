fccd1c2bff4ec0ec9a4550be1fa1d69eb772d998
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=58 truncated=no
raw: .dev/evidence/TASK-WF-part04Request-20261227-104709/prompt-2-1-20261227T110753Z-ae2246a9.log sha256=ae2246a9b90ed417ba6e16c1af4fa1b1dcb2f4116b967a6328f1ef1e3ce70826 bytes=6580 lines=58 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=ae60d83f18ec4184825593ffed463e5606d6947e23a934f034bf0456d853122b lines=1 raw=.dev/evidence/TASK-WF-part04Request-20261227-104709/prompt-2-1-20261227T110753Z-ae2246a9.log>>
Global constraints: <<slot elided: name=global_constraints sha256=dae946b272ad1fdda1020c83e918e08aa4dcd8cd2a3d1e248d5c20aa312309b4 lines=1 raw=.dev/evidence/TASK-WF-part04Request-20261227-104709/prompt-2-1-20261227T110753Z-ae2246a9.log>>
Start sha: <<slot elided: name=start_sha sha256=34210a158fb5b8a7dd3b8ae56c50f861b1acbefaceb4ed9360f095b09ff8962a lines=1 raw=.dev/evidence/TASK-WF-part04Request-20261227-104709/prompt-2-1-20261227T110753Z-ae2246a9.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=b9f68ce69e00c269b2e4c4734638f5fea64530d18e968d897edc8a1d648e2289 lines=3 raw=.dev/evidence/TASK-WF-part04Request-20261227-104709/prompt-2-1-20261227T110753Z-ae2246a9.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=869874ae28e4d027fbc17a8388bf2e9de49f3642bba3d7adb9a1d16a4253cef6 lines=1 raw=.dev/evidence/TASK-WF-part04Request-20261227-104709/prompt-2-1-20261227T110753Z-ae2246a9.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=8dedf3ca3f35cb9c58cb6b92c5390c247c20de10f582c713f8122f4d92fcb9e6 lines=2 raw=.dev/evidence/TASK-WF-part04Request-20261227-104709/prompt-2-1-20261227T110753Z-ae2246a9.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=cb603f0edeb99908e9d6b84ef8dbe69162e8db75c19178263cf15b51b7a9721b lines=25 raw=.dev/evidence/TASK-WF-part04Request-20261227-104709/prompt-2-1-20261227T110753Z-ae2246a9.log>>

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
