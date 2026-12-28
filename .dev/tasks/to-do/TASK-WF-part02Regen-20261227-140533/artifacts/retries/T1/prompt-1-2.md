3f17b4534ce8d91d729178d80e8af2f5af1c4e4b
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=25 of=543 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-1-2-20261227T205745Z-a8cadcc6.log sha256=a8cadcc6fc6ce78ca3766829bdc24359ee8e82673ef0f6f6f671427e3105c113 bytes=33494 lines=543 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=a0f060e192027273c89a3cbc1e51ac15b615137d168a8b8afa8a5487c6a3a0b2 lines=19 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-1-2-20261227T205745Z-a8cadcc6.log>>
Global constraints: <<slot elided: name=global_constraints sha256=01900ec874c3baac7b1ac45bfd6077f43b6d13746b7046296ca3d7bb352257ae lines=14 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-1-2-20261227T205745Z-a8cadcc6.log>>
Start sha: <<slot elided: name=start_sha sha256=add2f0892c855156fdb232a944243cbbe9a94e673b18906933cfc9700d923e3e lines=1 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-1-2-20261227T205745Z-a8cadcc6.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=ee74c927b4ca6c1da2a7fd9e3deb5c582d205b2c88cb05757e197558ba32f9c2 lines=7 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-1-2-20261227T205745Z-a8cadcc6.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=da0f50f1bdc554529647625d8ce0a00496c7d7be17a05cf20e76001104813803 lines=473 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-1-2-20261227T205745Z-a8cadcc6.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=b8d60eb5e3d73878c51f1b0795fc887955ba949081f6f357e63be65dacb59e54 lines=4 raw=.dev/evidence/TASK-WF-part02Regen-20261227-140533/prompt-1-2-20261227T205745Z-a8cadcc6.log>>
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
