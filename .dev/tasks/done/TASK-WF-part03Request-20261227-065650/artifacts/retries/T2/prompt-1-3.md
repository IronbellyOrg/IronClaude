e7cb2bdb9698011f98be469356023d856a0fe165
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=35 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-3-20261227T072343Z-35cc8790.log sha256=35cc8790c8826e362f44eb98e645a7cb89c56d317323a3ec68100b756923016c bytes=4792 lines=35 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=f5900a52223a42ccb91df2106eeced74dfa08d690b280fac743ed35fb4940dcc lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-3-20261227T072343Z-35cc8790.log>>
Global constraints: <<slot elided: name=global_constraints sha256=205d23e2a03d2b9bf3f6f131399d0f035eaa97f30d2492359182aba6e9388818 lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-3-20261227T072343Z-35cc8790.log>>
Start sha: <<slot elided: name=start_sha sha256=f262a72b9fd0df116b04d5b32db0e2098258710edc044e6485e649a50b9025a8 lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-3-20261227T072343Z-35cc8790.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=bcfb6b7992dab52c460c0c18fa581c5eba0844afa9aab44faf4724d7de5c59fa lines=3 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-3-20261227T072343Z-35cc8790.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=99334875f03a386c1e69ac277db4916c7396bae0106e7d02045515247c1e7b60 lines=1 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-3-20261227T072343Z-35cc8790.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=b5e10c11e3b98ed9c3fed3d31b69e5a69bdd517c0072ee5a977e8f165f2f6fdd lines=2 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-3-20261227T072343Z-35cc8790.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=931e8a8bf31cc1ac246b2c622ad0650826b34a1a110a565d73a696751d8240da lines=2 raw=.dev/evidence/TASK-WF-part03Request-20261227-065650/prompt-1-3-20261227T072343Z-35cc8790.log>>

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
