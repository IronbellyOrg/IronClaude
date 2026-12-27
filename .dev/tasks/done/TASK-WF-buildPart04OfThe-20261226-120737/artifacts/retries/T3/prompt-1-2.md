56232d7a9cb7f78f052aeb2e2bfd04a53b0b120f
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=1612 truncated=no
raw: .dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T223918Z-5c03aead.log sha256=5c03aeada161ea9cc8571eaaa82ddc69edd697d0db73f6643943ae3cf3f03b93 bytes=141623 lines=1612 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=fe7fffae18b58b5f17164dfa06fbae4738f8f9b5acbf29afa3745be22a1864b9 lines=43 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T223918Z-5c03aead.log>>
Global constraints: <<slot elided: name=global_constraints sha256=39bfe64f40b747c8190c57eb087b34cd90cccafc1d9a3a6a738206c92f7e69be lines=17 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T223918Z-5c03aead.log>>
Start sha: <<slot elided: name=start_sha sha256=865d5e30a039e75766766707ec770eec38e7d1af97626b57e24958fe02cf39e5 lines=1 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T223918Z-5c03aead.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=cb76e628193224e209658d35da8b1d9b0f4dd1d3eb971c43320c677fe3141882 lines=1419 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T223918Z-5c03aead.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=38659e626cfb0dacd74590656a70e4c5747700c76ae7bd3989869967bde8a970 lines=84 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T223918Z-5c03aead.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=2c96b49d0843cd4c0b0def52bfecb70f8d931fa6182b7cc2acd0e45ad9489a4e lines=3 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T223918Z-5c03aead.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=92e4e290cf9b5a21ad83d031fd1fe0ff18352b3286705da5541ef9f075a8cb0e lines=21 raw=.dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/prompt-1-2-20261226T223918Z-5c03aead.log>>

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
