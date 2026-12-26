d1e45952846ad8ba32231bcdd5fd9b8844b7db26
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=699 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-1-1-20261226T132241Z-df9b53bc.log sha256=df9b53bc5f850f6ae2ba798fe63be50eeb1f0e0d3c9adae0415862cf45612813 bytes=47251 lines=699 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=6de37d87946dc60dfb20da5b28474aed0d973be72b95bfca108fbb7af0a42ec4 lines=48 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-1-1-20261226T132241Z-df9b53bc.log>>
Global constraints: <<slot elided: name=global_constraints sha256=219e15b9b3775fbfb02115c366bf087204fb5e513a0ea61d373da99d65bdc209 lines=17 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-1-1-20261226T132241Z-df9b53bc.log>>
Start sha: <<slot elided: name=start_sha sha256=94190a53e1fd99bf3f7a562cb96dde5d8f976ed83d8ef1f8602e8e85e30e77cb lines=1 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-1-1-20261226T132241Z-df9b53bc.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=22841afb030cae9a1929602413028fd0d0fb58c4ec42d59a9d54d545ead9cb91 lines=606 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-1-1-20261226T132241Z-df9b53bc.log>>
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
