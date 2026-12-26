b08226fb8750ebcb7cd5ad15f20531e9d8264920
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=90 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-5-2-20261226T130034Z-5d22dbd3.log sha256=5d22dbd3b63e90b946baf15a51b34d7a03f47d59d852e48ec1cfab11b88e98fa bytes=20762 lines=90 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=26e0d459f3ebd30e231ee30df1b88277bc0646ce9466aa573505a9f79b936635 lines=23 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-5-2-20261226T130034Z-5d22dbd3.log>>
Global constraints: <<slot elided: name=global_constraints sha256=219e15b9b3775fbfb02115c366bf087204fb5e513a0ea61d373da99d65bdc209 lines=17 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-5-2-20261226T130034Z-5d22dbd3.log>>
Start sha: <<slot elided: name=start_sha sha256=882f483837f35be34a330c1fe6cd19eb2b2502af3e4278de75372391e485c334 lines=1 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-5-2-20261226T130034Z-5d22dbd3.log>>
Diff against the start snapshot: 

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=6307ad1a82ea86a7b3a43fd0d8d627d6f8e1b02b170a0f08cb3afc406ee592e6 lines=8 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-5-2-20261226T130034Z-5d22dbd3.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=8df33873ed5f5ba96d1b1230886ced7bc764e9d729b9a41b2feb2a48aba73267 lines=14 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-5-2-20261226T130034Z-5d22dbd3.log>>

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
