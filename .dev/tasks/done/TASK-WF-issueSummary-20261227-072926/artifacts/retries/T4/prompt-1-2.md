fbf739067e8e23ff3de7e0bb357189ca2234b293
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=65 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-072926/prompt-1-2-20261227T080549Z-cc1ddf33.log sha256=cc1ddf336a29fdb3a1e0725fd11a608e07af5c89950e979fcc21cde5277ee9dd bytes=7088 lines=65 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=b3d7f199517e420032676e4e781d1a452bc6490dcb4812c09826b80df77699f7 lines=11 raw=.dev/evidence/TASK-WF-issueSummary-20261227-072926/prompt-1-2-20261227T080549Z-cc1ddf33.log>>
Global constraints: <<slot elided: name=global_constraints sha256=ddd9e4de38fd4d4c6f1e504f1ac2d03bfdbe4b5615ba49ef7f14666b450f9ea0 lines=7 raw=.dev/evidence/TASK-WF-issueSummary-20261227-072926/prompt-1-2-20261227T080549Z-cc1ddf33.log>>
Start sha: <<slot elided: name=start_sha sha256=a1300ab18d05b96acfa119aac72c04ebc8151735e9ae0090d139bcfad54b25bc lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-072926/prompt-1-2-20261227T080549Z-cc1ddf33.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=0ffdc5e6cc082519c242518845a1cf4d11c2874b3aef886e87cba22bb501c376 lines=18 raw=.dev/evidence/TASK-WF-issueSummary-20261227-072926/prompt-1-2-20261227T080549Z-cc1ddf33.log>>

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=241c927fac6c44f6ab926a40172788ca010ff7a2c67abce72ea8ed1699fb15b6 lines=1 raw=.dev/evidence/TASK-WF-issueSummary-20261227-072926/prompt-1-2-20261227T080549Z-cc1ddf33.log>>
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
