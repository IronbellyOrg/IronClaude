5f6155e02617087491bc5e3f16ffd9b7248389a1
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=25 of=107 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-2-20261226T133259Z-4adbd454.log sha256=4adbd4542c90bac06d74a85dc7f9c9f118ced9fd02a1dbf3163e51bf9a2b378e bytes=16639 lines=107 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=e5028104f60b5c6b3eaa9d8cfd5e9c1352b4d3e3ecea3d9a695f9d7998f967a6 lines=13 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-2-20261226T133259Z-4adbd454.log>>
Global constraints: <<slot elided: name=global_constraints sha256=219e15b9b3775fbfb02115c366bf087204fb5e513a0ea61d373da99d65bdc209 lines=17 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-2-20261226T133259Z-4adbd454.log>>
Start sha: <<slot elided: name=start_sha sha256=8e31ef278a7763ffa686866c62225985cd70c75fcec56e80a7302e6213e4f3f5 lines=1 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-2-20261226T133259Z-4adbd454.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=abce089a729d1bce606120062e9e745466fb345ba4b9ca675f68f4616016182c lines=38 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-2-20261226T133259Z-4adbd454.log>>
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=63594a36eac25eea045f3d64af1cc64fa23b3c4b9641bb05f48c446c96dcf4d5 lines=3 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-2-20261226T133259Z-4adbd454.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=47c5b76aadd25e7ccfe84353126b8d17e7110bbd90334c4d10964811e4c6b537 lines=10 raw=.dev/evidence/TASK-WF-part05Source-20261226-113658/prompt-2-2-20261226T133259Z-4adbd454.log>>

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
