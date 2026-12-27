dd104b1e2880cd329e99636826ccb6abee1c5781
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=34 of=38 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T041932Z-291383ca.log sha256=291383ca7094152df6ad5a42f8b157aa8d1c5749f71e5839f502908508736cf0 bytes=4124 lines=38 redactions=0
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=388 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T041229Z-5f36fbb7.log sha256=5f36fbb72d7fe68fa7544ece437a4a0632c89514e46fb628a571cebb7dec9123 bytes=89122 lines=388 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=7212bb2b9d7acc0691c327e9f9fdb6fce55b095a8bc68cebaaacada3d9171c0f lines=1 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T041932Z-291383ca.log>>
Global constraints: <<slot elided: name=global_constraints sha256=b3e0e845bf41b2a57bd8f9dd37f7b2adfb2892d6b6344fcfede53bfabbfb4f70 lines=1 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T041932Z-291383ca.log>>
Start sha: <<slot elided: name=start_sha sha256=7dc2098a176774b0685d1c23b9684eec32eb87498f528a149f7956206177c80f lines=1 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T041932Z-291383ca.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=5e949da2fbae0abecdcbd307aa871391d08e7c08b2835740755d84b9f7ff8149 lines=1 raw=.dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/prompt-1-1-20261227T041932Z-291383ca.log>>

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
