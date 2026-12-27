7ea8a1b6a3f706b68b752208d76b3ef9a7d6a6ff
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=46 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-3-1-20261227T074052Z-966cb286.log sha256=966cb286df3d9322290084ffcd71a777926b67251dd11de13062d2146c5ce7e6 bytes=8305 lines=46 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=f8ecfda6e4c25b88828252fbb8963fd88de849e5dbf30c08c6f46597c67cb543 lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-3-1-20261227T074052Z-966cb286.log>>
Global constraints: <<slot elided: name=global_constraints sha256=205d23e2a03d2b9bf3f6f131399d0f035eaa97f30d2492359182aba6e9388818 lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-3-1-20261227T074052Z-966cb286.log>>
Start sha: <<slot elided: name=start_sha sha256=df085e547c9b0d91fef3f138d85418c519c6fef114dec943405899edd3cdf37d lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-3-1-20261227T074052Z-966cb286.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=8a0432452cfd89e5f8d50ea40d9d32a2f0f8511ca896a0ad6fac3e8bc2faa8cc lines=4 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-3-1-20261227T074052Z-966cb286.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=f2c5b9811e8da8cce3f6b0c62fe6e45a41a99b86de5bf2039c6ebfdd23e4aefa lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-3-1-20261227T074052Z-966cb286.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=0e4b034735fd666e98cf0f3e772b5a0f234153320ac502bc2de80eeb300a7248 lines=6 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-3-1-20261227T074052Z-966cb286.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=44dabfdbabeded400bf647b5ff5fce725aa2dbd1547ab31a8262b688bbfd449c lines=8 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-3-1-20261227T074052Z-966cb286.log>>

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
