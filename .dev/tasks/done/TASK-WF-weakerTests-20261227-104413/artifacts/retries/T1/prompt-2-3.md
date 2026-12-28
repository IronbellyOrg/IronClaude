0cc70af08b30893b67a796a4884f2e15c46a85da
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=51 truncated=no
raw: .dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-3-20261227T110328Z-04f7575b.log sha256=04f7575bde3ddfe68c191a23e1fe44551d0cdbecbd132cb2e4a15c310989b6a5 bytes=6639 lines=51 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=91b04b28c24f4444c4605b8b9b8769b0dda5ae466fb74cadce644bb7cce0d5a5 lines=11 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-3-20261227T110328Z-04f7575b.log>>
Global constraints: <<slot elided: name=global_constraints sha256=8c2fb56532d5229ff6a167f2d1a7de8773864bd0b5e3998a9ec7b2ff407b7898 lines=5 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-3-20261227T110328Z-04f7575b.log>>
Start sha: <<slot elided: name=start_sha sha256=bc80a9db19fbc008898a95924d6fa867412ccce6d61e1a850d79fd3eeba39433 lines=1 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-3-20261227T110328Z-04f7575b.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=7891f1ec9c6cec340d380929efdac73281ed007a36ff416fc192aaa7115ffbf7 lines=1 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-3-20261227T110328Z-04f7575b.log>>
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=53b0dc197f194a8d93f5e9213b432289e92f32bf6f6c65a5b97eb362ec540170 lines=7 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-3-20261227T110328Z-04f7575b.log>>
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
