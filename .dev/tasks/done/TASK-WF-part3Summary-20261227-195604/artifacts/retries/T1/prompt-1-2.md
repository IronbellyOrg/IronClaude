45234a331d229ed822e365d57a8cad05624b1fce
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=29 of=397 truncated=no
raw: .dev/evidence/TASK-WF-part3Summary-20261227-195604/prompt-1-2-20261227T200859Z-56fba6dd.log sha256=56fba6dd3b25c995e6478efc9dce7c682c2f7725ec46d07d88cfbba974955923 bytes=23264 lines=397 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=7ccd140c1c956ac6976f936250b0a19b81331c7084436ec58167e9ecbed24b87 lines=18 raw=.dev/evidence/TASK-WF-part3Summary-20261227-195604/prompt-1-2-20261227T200859Z-56fba6dd.log>>
Global constraints: <<slot elided: name=global_constraints sha256=dbc221f9e47f6a876c8fa58a7e89c0d9ee5ffc5cbf66819a14a3a63f922bea68 lines=8 raw=.dev/evidence/TASK-WF-part3Summary-20261227-195604/prompt-1-2-20261227T200859Z-56fba6dd.log>>


Start sha: <<slot elided: name=start_sha sha256=81d52a2bea1bc8e41dc33983fb8dddf6194bb22b4f103729c76ea32148989ab8 lines=1 raw=.dev/evidence/TASK-WF-part3Summary-20261227-195604/prompt-1-2-20261227T200859Z-56fba6dd.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=45152cb49d7c70982780915da0d1053cb9d173bfecc6080f2034ebc87a242415 lines=302 raw=.dev/evidence/TASK-WF-part3Summary-20261227-195604/prompt-1-2-20261227T200859Z-56fba6dd.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=8fe71cea22e25f56aca15c3d45516fcedda9073685223816c93480463e74cff6 lines=37 raw=.dev/evidence/TASK-WF-part3Summary-20261227-195604/prompt-1-2-20261227T200859Z-56fba6dd.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=1762f2c2f8835a98669824e5bdac839cd593a215748aa61e4621612559671d09 lines=2 raw=.dev/evidence/TASK-WF-part3Summary-20261227-195604/prompt-1-2-20261227T200859Z-56fba6dd.log>>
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
