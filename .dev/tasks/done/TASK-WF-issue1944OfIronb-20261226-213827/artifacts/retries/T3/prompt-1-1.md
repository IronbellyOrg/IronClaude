d9c857aa4b0d69a64f435a6c236703302292bd8d
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=314 truncated=no
raw: .dev/evidence/TASK-WF-issue1944OfIronb-20261226-213827/prompt-1-1-20261226T220843Z-eb4bdd00.log sha256=eb4bdd00e053e1a87a8fee9acc65d709f5194b51c69d9dd1dd8cf5daa79ac51a bytes=30610 lines=314 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=0318a2b19db1a17f39acf3b2286fdfc758f12f75ec703ce2d5cd3a00f91d3de7 lines=27 raw=.dev/evidence/TASK-WF-issue1944OfIronb-20261226-213827/prompt-1-1-20261226T220843Z-eb4bdd00.log>>
Global constraints: <<slot elided: name=global_constraints sha256=968688533e08340e2a05ce3a4f17c2114aa6e749ee46d99ddf13180190fca31c lines=8 raw=.dev/evidence/TASK-WF-issue1944OfIronb-20261226-213827/prompt-1-1-20261226T220843Z-eb4bdd00.log>>
Start sha: <<slot elided: name=start_sha sha256=bb7e4eaccd5774c482da2898fb79cffdbf252a7ea6f948411f63f399b4986345 lines=1 raw=.dev/evidence/TASK-WF-issue1944OfIronb-20261226-213827/prompt-1-1-20261226T220843Z-eb4bdd00.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=f56149ad8a698626e7c4cc1c9b59bf6e24730bdcdb8078bd77d468b1605f1c0d lines=251 raw=.dev/evidence/TASK-WF-issue1944OfIronb-20261226-213827/prompt-1-1-20261226T220843Z-eb4bdd00.log>>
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
