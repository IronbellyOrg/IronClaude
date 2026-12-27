6753fa5938c494a9f4e806d699fd966ab8b249a3
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=32 truncated=no
raw: .dev/evidence/TASK-WF-part01RemainderS-20261226-231404/prompt-2-1-20261226T234345Z-e6ea0f38.log sha256=e6ea0f38cf4d418e06e0318bf1e6ad18c69619a88f390410e4b57f0415b6ece2 bytes=6750 lines=32 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=58ddaef49e7e90f97c213761e0150311710ce1baeb20b79d44580820c1b93364 lines=1 raw=.dev/evidence/TASK-WF-part01RemainderS-20261226-231404/prompt-2-1-20261226T234345Z-e6ea0f38.log>>
Global constraints: <<slot elided: name=global_constraints sha256=a4f9e8fbe3e703ab30f7de52400d523d7273961a1c76d359f071b68f2a78150f lines=1 raw=.dev/evidence/TASK-WF-part01RemainderS-20261226-231404/prompt-2-1-20261226T234345Z-e6ea0f38.log>>
Start sha: <<slot elided: name=start_sha sha256=b1a110b56d7400cecc074cba2ac9fb3aacfab38034067ab3941dd01ebbf0d817 lines=1 raw=.dev/evidence/TASK-WF-part01RemainderS-20261226-231404/prompt-2-1-20261226T234345Z-e6ea0f38.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=4279e0607a0128e99ce58906292049fa180178538df7577045f238cae8a7a174 lines=2 raw=.dev/evidence/TASK-WF-part01RemainderS-20261226-231404/prompt-2-1-20261226T234345Z-e6ea0f38.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=1bd9e1fd99b21bfe3f81232311d94ec95e4ba5349285799cfc354ecebabe487d lines=1 raw=.dev/evidence/TASK-WF-part01RemainderS-20261226-231404/prompt-2-1-20261226T234345Z-e6ea0f38.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=d2942a6019d6cae2e920bae57efccc120e9b060b33e381ea0908bbf3513bb610 lines=1 raw=.dev/evidence/TASK-WF-part01RemainderS-20261226-231404/prompt-2-1-20261226T234345Z-e6ea0f38.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=060691a161ead759d6d9513557ec5a8bfdc2a2afd0cd1d8ad1ce814d101c4d8e lines=1 raw=.dev/evidence/TASK-WF-part01RemainderS-20261226-231404/prompt-2-1-20261226T234345Z-e6ea0f38.log>>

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
