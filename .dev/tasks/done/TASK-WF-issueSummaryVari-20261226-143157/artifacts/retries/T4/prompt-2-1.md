9cbd2a082cb113a73ff424406ccc34ff77b9fdf4
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=32 truncated=no
raw: .dev/evidence/TASK-WF-issueSummaryVari-20261226-143157/prompt-2-1-20261226T192042Z-202afb56.log sha256=202afb56e62e0e2f586e64ec3c88f515597dfc193777944fa76e1385e488631b bytes=6685 lines=32 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=c8054e58fbf06c9cbfe754012124f8a4a4a07aa4ee1d4dffa7241a92a46aa340 lines=1 raw=.dev/evidence/TASK-WF-issueSummaryVari-20261226-143157/prompt-2-1-20261226T192042Z-202afb56.log>>
Global constraints: <<slot elided: name=global_constraints sha256=42f2af80d1fff53157ea3ebda953508f7445fb99ce33c17d56e32e199344439f lines=1 raw=.dev/evidence/TASK-WF-issueSummaryVari-20261226-143157/prompt-2-1-20261226T192042Z-202afb56.log>>
Start sha: <<slot elided: name=start_sha sha256=c5de18d8cdb14abdc7e85b6eb50bfa6646cc8ef64de3ee903a1f9ab0e59c8816 lines=1 raw=.dev/evidence/TASK-WF-issueSummaryVari-20261226-143157/prompt-2-1-20261226T192042Z-202afb56.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=37db160c230e66a0e0b49087bccb8163f676e1a97e9c8f3ec49df7f27d48f88d lines=1 raw=.dev/evidence/TASK-WF-issueSummaryVari-20261226-143157/prompt-2-1-20261226T192042Z-202afb56.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=6bc456abe75ead8040e4f1c189b8c195145404d64a8cdb4131ce676efc683059 lines=1 raw=.dev/evidence/TASK-WF-issueSummaryVari-20261226-143157/prompt-2-1-20261226T192042Z-202afb56.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=d9f9feea0621de3e66bd7ef193216114b00bc18d57f63e6939a24470d70991d1 lines=2 raw=.dev/evidence/TASK-WF-issueSummaryVari-20261226-143157/prompt-2-1-20261226T192042Z-202afb56.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=55891f2066bf4d4514ee824e381a38412e9a0ed46c5014452e8ed7e0cdc1898f lines=1 raw=.dev/evidence/TASK-WF-issueSummaryVari-20261226-143157/prompt-2-1-20261226T192042Z-202afb56.log>>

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
