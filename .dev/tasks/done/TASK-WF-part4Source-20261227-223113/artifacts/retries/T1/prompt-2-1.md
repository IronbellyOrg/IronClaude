991f9d0a1d64602fb0814f94d79793be2ce06932
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=308 truncated=no
raw: .dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T223947Z-f52f122e.log sha256=f52f122ebae3c43ede861b14a32f69f88fff4fcf29e4bf4aad442d897262429a bytes=19611 lines=308 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=7972a8f81e699e6ae44c77e0a6f1470e26abfcf0bfd9fcca5d1a2da03bfeaa57 lines=10 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T223947Z-f52f122e.log>>
Global constraints: <<slot elided: name=global_constraints sha256=60f49ba1b33dd5d7a9b1e422a45355a5716e72ef42d03ddf2ceae3a5e3b9b124 lines=11 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T223947Z-f52f122e.log>>
Start sha: <<slot elided: name=start_sha sha256=c76719564f9d658e91558c7cf050ba7acda25030d6173c567a3ecb05b831c4c6 lines=1 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T223947Z-f52f122e.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=6536ec0ccb03bc8e2cc7afa3095f59c93cc79fd9e5e6c95b0ef384f0aa9b5fec lines=229 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T223947Z-f52f122e.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=22f15632a61687de3d7141320747008a3662f991ce30d9b888021b842eafa0bc lines=28 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T223947Z-f52f122e.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=041903bf489d5bf6c885e4323d7eb0f19035c0b429d2de3caf543381bab66daf lines=2 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T223947Z-f52f122e.log>>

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
