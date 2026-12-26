1abd0e3a511162a3962479275ad64f56871d3f32
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=31 of=373 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-113032/prompt-1-1-20261226T121341Z-06261b08.log sha256=06261b08e2433ff42fb2bc5a29582072c412ada8b995ae260de08263c8969391 bytes=22493 lines=373 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=f3e84f344d5c4bf8d852ed4c4b37f8a8ff4b516fe9980480c071faf6c2ff9313 lines=21 raw=.dev/evidence/TASK-WF-issueSummary-20261226-113032/prompt-1-1-20261226T121341Z-06261b08.log>>

Global constraints: <<slot elided: name=global_constraints sha256=1576cb048584608c5df8d2307d73c4afe4d1bc08a9fb04174c2ae37b5950380e lines=10 raw=.dev/evidence/TASK-WF-issueSummary-20261226-113032/prompt-1-1-20261226T121341Z-06261b08.log>>

Start sha: <<slot elided: name=start_sha sha256=d84edaa5511c3f821602e4cb4deaa115f11517e84db199e1144a504d4e712bd4 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261226-113032/prompt-1-1-20261226T121341Z-06261b08.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=74a687eacfcbe0985e6b7dbfc2b088638969f9f280a18fe5014a27ebcaadb2e1 lines=310 raw=.dev/evidence/TASK-WF-issueSummary-20261226-113032/prompt-1-1-20261226T121341Z-06261b08.log>>


Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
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
