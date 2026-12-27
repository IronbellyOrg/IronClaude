7c7b89e4bcf8fcecd0284506db2af21b18383506
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=27 of=678 truncated=no
raw: .dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T230130Z-7a921195.log sha256=7a9211957adac511690106662c1816c7c4ef61bdb0504240428c0d81e5edd6ab bytes=37066 lines=678 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=25f6c405ffbbd8ab52b6d3bb2f619999edfd32115923bc90e3ee007dee966ca8 lines=12 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T230130Z-7a921195.log>>
Global constraints: <<slot elided: name=global_constraints sha256=60f49ba1b33dd5d7a9b1e422a45355a5716e72ef42d03ddf2ceae3a5e3b9b124 lines=11 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T230130Z-7a921195.log>>
Start sha: <<slot elided: name=start_sha sha256=e844995fba2ca536ba6276fa1a40c436c2f418b349b2932bb69cfb007ab741c3 lines=1 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T230130Z-7a921195.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=e5ce41e4e51b7a8265ebc5516df5f588be4fc9a289b8ebc648a3f1c00cf7711a lines=598 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T230130Z-7a921195.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=bfdd3f67d1280aee2999b176b5df573a1c88c5cb60335c1fb0b420e066faa23c lines=27 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T230130Z-7a921195.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=155d4406bc4bc07cad64f3544cb123343f3c1feb8f52353867a3d25d4cf57947 lines=2 raw=.dev/evidence/TASK-WF-part4Source-20261227-223113/prompt-2-1-20261227T230130Z-7a921195.log>>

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
