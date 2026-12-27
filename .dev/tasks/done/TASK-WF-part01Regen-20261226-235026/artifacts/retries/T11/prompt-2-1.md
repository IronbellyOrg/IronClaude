9a22ec1e2e4378e5c7aaf54e6a26827c58c8b633
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=387 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T023142Z-215a3bd9.log sha256=215a3bd9dbb2457e21581921aec5c18589ce92b12afe87a7790617209a1ba621 bytes=36409 lines=387 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=01e2c965c216622525f44421b22a6e8bf47cab61d6df802cdca4013214e8b8f4 lines=18 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T023142Z-215a3bd9.log>>

Global constraints: <<slot elided: name=global_constraints sha256=b6e534c313f5e71890341a63e8388e205418d3e10a9a85953bb914340a10ae00 lines=21 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T023142Z-215a3bd9.log>>

Start sha: <<slot elided: name=start_sha sha256=9f33ccd70e904227c13316b8227865c2c31b2eab4b28c8637285d67990f66667 lines=1 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T023142Z-215a3bd9.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=3527a913dc1109f12c33a97e960b583b599881541a7c2ac4e3bcac38bd60516b lines=227 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T023142Z-215a3bd9.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=1b12295e816485dce42183e9f14db9db6eba6231afcf6b8b5fa75f35f76fc986 lines=70 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T023142Z-215a3bd9.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=2d89d1b86f869a6b1cb8042fc554616657cf870f910ffad9780f830520432dfd lines=6 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T023142Z-215a3bd9.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=068b99fd172dbd3eaa1fca1948ea0334bd96348bb00c67308343723694238b16 lines=14 raw=.dev/evidence/TASK-WF-part01Regen-20261226-235026/prompt-2-1-20261227T023142Z-215a3bd9.log>>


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
