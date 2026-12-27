2f452af2531954fb4128ff926f0f4ff8205a992f
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=25 of=51 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T000843Z-2b02d5ce.log sha256=2b02d5cee5e1b501432e05ecdbdd6674f8f542bc5f1253a89220b77070a17c02 bytes=7570 lines=51 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=e5b2ba236db5af1486daf249df9e0820b95d6e5c1b67f470c0c494d9d9d36c34 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T000843Z-2b02d5ce.log>>
Global constraints: <<slot elided: name=global_constraints sha256=94026bcf6a4b9c94c8cd6aeb9a983b5fa157e13060f851e865a953a25bc6dfd7 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T000843Z-2b02d5ce.log>>
Start sha: <<slot elided: name=start_sha sha256=fc21d4f3dd017ea093f1a66d7a7a28851b74a85cd681fcd63bca0d8174e4f6e2 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T000843Z-2b02d5ce.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=a083b0073413062e5b0e2ecfa0d3fc4261a8324b80f9820b151be1c8de575066 lines=8 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T000843Z-2b02d5ce.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=f279d7809793c1802932fa645692664fe58a6b0c3bbd5de38d1e4eb8325e3003 lines=12 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T000843Z-2b02d5ce.log>>
 
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=7b41ca9a0f3a1e03529c42f7ead5fc18eed7e8f4cdd0d4cc8f7bc0d5f3610bba lines=2 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T000843Z-2b02d5ce.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=96ae6ad36fe467067c6b4a3098be7f616ef9f28f99c3827636e3ae93e63c0fd6 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-234254/prompt-2-1-20261227T000843Z-2b02d5ce.log>>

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
