a419ac2aaa676f3056a1c05c52d79a262014b996
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=32 truncated=no
raw: .dev/evidence/TASK-WF-plan02StopGuardN-20261226-202000/prompt-2-1-20261226T210738Z-89dda888.log sha256=89dda88827df04614ed7a582ea828828d3fa677ddc9b2bf9d6d29b3fcb6cb1ee bytes=6524 lines=32 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=ced07dc9465cda5520e011e26ed90b215601365b9ec488186cece5e400ab2a4e lines=1 raw=.dev/evidence/TASK-WF-plan02StopGuardN-20261226-202000/prompt-2-1-20261226T210738Z-89dda888.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a4f9e8fbe3e703ab30f7de52400d523d7273961a1c76d359f071b68f2a78150f lines=1 raw=.dev/evidence/TASK-WF-plan02StopGuardN-20261226-202000/prompt-2-1-20261226T210738Z-89dda888.log>>
Start sha: <<slot elided: name=start_sha sha256=dc47bc5c28ac50335a5c8e83361d7b725381ed030c671ae95bab0f369cb89cf3 lines=1 raw=.dev/evidence/TASK-WF-plan02StopGuardN-20261226-202000/prompt-2-1-20261226T210738Z-89dda888.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=f0360a92e9a352653298f5d0b3d1685e4963322aa7307e550b4cd35b1ce8d876 lines=2 raw=.dev/evidence/TASK-WF-plan02StopGuardN-20261226-202000/prompt-2-1-20261226T210738Z-89dda888.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=4a9c9d10168f3f5a2265b4bd93a5096e497af2acaaa893d665bbf78afcd1f3d6 lines=1 raw=.dev/evidence/TASK-WF-plan02StopGuardN-20261226-202000/prompt-2-1-20261226T210738Z-89dda888.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=5096add4842308d7e0da119c820c4d6aeabbf0b2af6d63d4e9a2a039ce1d7631 lines=1 raw=.dev/evidence/TASK-WF-plan02StopGuardN-20261226-202000/prompt-2-1-20261226T210738Z-89dda888.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=9543adada35d3c7f5cefb5df9660f460a50b82816e5570afd38765653b5e41d5 lines=1 raw=.dev/evidence/TASK-WF-plan02StopGuardN-20261226-202000/prompt-2-1-20261226T210738Z-89dda888.log>>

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
