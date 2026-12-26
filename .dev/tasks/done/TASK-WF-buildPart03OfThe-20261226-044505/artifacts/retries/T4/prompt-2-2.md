5a1711e34c20d6fe2e40e5648e1bd250a2ad1aa7
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=792 truncated=no
raw: .dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-2-20261226T054528Z-45ec2bc5.log sha256=45ec2bc52a0df3c9834f871775b078cec97a27affe2ad57d36ad9da30053b800 bytes=63942 lines=792 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=6647d3b289a12b36aa0e4120b76c7b094271425be06267891ec568828f754ab8 lines=41 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-2-20261226T054528Z-45ec2bc5.log>>
Global constraints: <<slot elided: name=global_constraints sha256=39c102e147940c83d274e3f309d750f04cf814f87d03239f3b9758785e762e32 lines=19 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-2-20261226T054528Z-45ec2bc5.log>>
Start sha: <<slot elided: name=start_sha sha256=7e8f57a6dfbb1b921f5a954b9676013ef8d36665d3f0f10bf82f59e15806ac61 lines=1 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-2-20261226T054528Z-45ec2bc5.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=47a1f583371610793dc629b6d272e550a7a016200efd9a8800e96b220d63dc0b lines=601 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-2-20261226T054528Z-45ec2bc5.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=34bc1280065d0d9244dbec1e45999d95b677f3579df62c62df60e2575775e708 lines=69 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-2-20261226T054528Z-45ec2bc5.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=6f5dd01525e9d3cf75fc805118e1035546ff2741b231bc3cf9202756b27d620d lines=2 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-2-20261226T054528Z-45ec2bc5.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=063e9159fb0ba8ba66944d403776b609b3117a04633cc9fc6d856ad49f0c59e2 lines=35 raw=.dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/prompt-2-2-20261226T054528Z-45ec2bc5.log>>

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
