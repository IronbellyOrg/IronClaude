4853be811d31b337a2fac96499dbf402f54c5946
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=25 of=554 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-3-1-20261226T165224Z-74fa33db.log sha256=74fa33db4257471b31a962c2a444c099187996d1e145c49beb88e6c1851b73f5 bytes=42758 lines=554 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=c5cb62f2396a5701f50fa293ff868bda992ba19ab129464f7c6b6a78b0161a3d lines=25 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-3-1-20261226T165224Z-74fa33db.log>>
Global constraints: <<slot elided: name=global_constraints sha256=aaedbdea3969ebb11c738e5d6bc6b9882c990a2bb5442912cfbd493be765046d lines=15 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-3-1-20261226T165224Z-74fa33db.log>>
Start sha: <<slot elided: name=start_sha sha256=451690f3d559db7e4d8885bbd7cc25faa57faa8e90dde7ae52cc4515afe7c94b lines=1 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-3-1-20261226T165224Z-74fa33db.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=498761fbbf5832e513f969e54a1532f509652a243c07a0793f5c97043722753d lines=463 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-3-1-20261226T165224Z-74fa33db.log>>
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=604ca78c87ea146a2f588326beae510412678f4a551898e29724663a6ed53fca lines=6 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-3-1-20261226T165224Z-74fa33db.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=95ff1c45f59391fb72f5a7019b84ffbffd5fda7e282e14582caef76fbbfada55 lines=19 raw=.dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/prompt-3-1-20261226T165224Z-74fa33db.log>>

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
