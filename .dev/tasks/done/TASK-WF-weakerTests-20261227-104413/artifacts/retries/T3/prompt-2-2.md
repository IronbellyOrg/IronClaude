cb041e1e6148dca3aa6e1b2a917da2f9eee403af
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=26 of=48 truncated=no
raw: .dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-2-20261227T111930Z-46652035.log sha256=46652035c70b32abe943d6563204aab4fec8f0ebc89b9f4eb781cd5995360aa9 bytes=6714 lines=48 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=97b58748c30e374895745a71c71f10fa3db9115c5329395b4c965ac30fe6242f lines=12 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-2-20261227T111930Z-46652035.log>>
Global constraints: <<slot elided: name=global_constraints sha256=8c2fb56532d5229ff6a167f2d1a7de8773864bd0b5e3998a9ec7b2ff407b7898 lines=5 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-2-20261227T111930Z-46652035.log>>
Start sha: <<slot elided: name=start_sha sha256=b06e891f15c81c6eb0baa2c2e122cd5202d339ed42f9d96d47bc79aa9b442fa2 lines=1 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-2-20261227T111930Z-46652035.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=d4f82ca5bb53daea9a7f88298448059e94a704584e9eab017fad91c6d7d2a95b lines=1 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-2-20261227T111930Z-46652035.log>>
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=3f4aa305831dee5bf012cc278d4c27bc513f84d88352e133f779af09b8caeed0 lines=3 raw=.dev/evidence/TASK-WF-weakerTests-20261227-104413/prompt-2-2-20261227T111930Z-46652035.log>>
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
