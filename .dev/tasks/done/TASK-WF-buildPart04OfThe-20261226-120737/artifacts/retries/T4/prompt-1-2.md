6b009f5c46c923e424d53956369357647b1b2132
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=2084 truncated=no
raw: .dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T230358Z-cb544273.log sha256=cb544273d57d4969f97b700a17e0ff4024cc4cb7b0a22408b7d9f033372472c1 bytes=168925 lines=2084 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=b97be189229d1ed5daf2a2105b0e980b770dc4b3cf0ae89e9ceb8269eb164103 lines=41 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T230358Z-cb544273.log>>
Global constraints: <<slot elided: name=global_constraints sha256=39bfe64f40b747c8190c57eb087b34cd90cccafc1d9a3a6a738206c92f7e69be lines=17 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T230358Z-cb544273.log>>
Start sha: <<slot elided: name=start_sha sha256=c032f3415951477f637bc2e8343afe1d8cb4c8d27185a3878c84e2e380981ec2 lines=1 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T230358Z-cb544273.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=fefaeccbdc7aa0e447a57d6bc70d7a4da7b4600b03243bb0a9ce428d1caa6176 lines=1213 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T230358Z-cb544273.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=49bdf730824339b8985bd3d1a76e9d82e3361547bae393572b4c6d86bdb8f809 lines=758 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T230358Z-cb544273.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=d7f6776da7eac2bb19ddbe1ef29f697c4a6382ace34f7f5ae26c04153c3fdc41 lines=5 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T230358Z-cb544273.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=1f54dd07ceb5cde73af121c1d0f875be7544058130c7d430c6e4edd992fd3985 lines=25 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T230358Z-cb544273.log>>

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
