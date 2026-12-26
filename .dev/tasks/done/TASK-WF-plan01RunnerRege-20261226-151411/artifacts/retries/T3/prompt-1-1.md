691db6ee7be0fd6afe4bb9f3a2c606831a68b7a8
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=412 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-1-1-20261226T153320Z-f1bec243.log sha256=f1bec2433abd74c4d1667648793f6acbcf0e59adb79ebe305cb55d5e8f00721a bytes=25842 lines=412 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=98a57f4e9f0723fb830b1327406a2242518e9a2694e6e178aaf231a03b132853 lines=11 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-1-1-20261226T153320Z-f1bec243.log>>
Global constraints: <<slot elided: name=global_constraints sha256=aaedbdea3969ebb11c738e5d6bc6b9882c990a2bb5442912cfbd493be765046d lines=15 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-1-1-20261226T153320Z-f1bec243.log>>
Start sha: <<slot elided: name=start_sha sha256=fb95ccd4b905c81db7db59ddeecc8afc269523edff44836356e2f6a1b5a00942 lines=1 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-1-1-20261226T153320Z-f1bec243.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=0a81c8e9bc9b8cabf2c6cddbeaab7a3f6050ca11c1019ba58d71f069b1a25d0b lines=358 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-1-1-20261226T153320Z-f1bec243.log>>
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
