59fe237dcfac9fe04896733ab99b8137f0917570
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=28 of=1062 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T153631Z-277f8ed8.log sha256=277f8ed8e865d1954df9b2aede2a5f5b9a7c9a33cd52989d82b2ffbab2c1f031 bytes=80841 lines=1062 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=1e96aa12c80f571fac1e4ebc8c17ae083ae175663b5a9747066f67551fe6bc7d lines=37 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T153631Z-277f8ed8.log>>
Global constraints: <<slot elided: name=global_constraints sha256=608bb562384e7131ba73181bfecfcaf187b30fc19dbf3b641a6e5650e52b3e8f lines=19 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T153631Z-277f8ed8.log>>
Start sha: <<slot elided: name=start_sha sha256=8f61d49cf3dd6b720b547731197d069dc0db4a68ace5de0d3a4aa8e1c204b8fd lines=1 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T153631Z-277f8ed8.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=22bc34b5df963d474e624aebad54390b45185a3d35424a16a60dd495c92e8168 lines=977 raw=.dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/prompt-1-1-20261226T153631Z-277f8ed8.log>>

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
