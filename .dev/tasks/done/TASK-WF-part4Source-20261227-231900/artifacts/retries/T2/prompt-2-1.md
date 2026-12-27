099f3ce64a05509ad65f68a096a553d4e5cdaecc
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=24 of=31 truncated=no
raw: .dev/evidence/TASK-WF-part4Source-20261227-231900/prompt-2-1-20261227T233731Z-215d0dca.log sha256=215d0dcae5ab132cd9e9462d469c7111251254bbfd66c00c0e99de0b393b6d54 bytes=4488 lines=31 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=7a4f3e6e54522c0289f2d1bed720cd2231fe9a39da3e9cf1aa7d3c1f2ea7c98f lines=1 raw=.dev/evidence/TASK-WF-part4Source-20261227-231900/prompt-2-1-20261227T233731Z-215d0dca.log>>
Global constraints: <<slot elided: name=global_constraints sha256=f7d1340f1dfa220cd4295ad276e4204cc78996b27b78d0cdb7e37047ab524beb lines=1 raw=.dev/evidence/TASK-WF-part4Source-20261227-231900/prompt-2-1-20261227T233731Z-215d0dca.log>>
Start sha: <<slot elided: name=start_sha sha256=a140f1a87ec852e3ca2a63b4a33e549a6558190921a224f19defa4560c3cb39c lines=1 raw=.dev/evidence/TASK-WF-part4Source-20261227-231900/prompt-2-1-20261227T233731Z-215d0dca.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=36fb9a052c968b63621bcc8148b275dea2c8687ec772d70c9d0a3bbac9d9fd8e lines=1 raw=.dev/evidence/TASK-WF-part4Source-20261227-231900/prompt-2-1-20261227T233731Z-215d0dca.log>>
Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=72b29e83a8c40bef2efbd36deac829732d605fafe68f488bd43f5d950bf7938f lines=1 raw=.dev/evidence/TASK-WF-part4Source-20261227-231900/prompt-2-1-20261227T233731Z-215d0dca.log>>
Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=801c1b2739a97882fd92795bebf6e43ce681f63467362c21f46dd0ea7508223f lines=1 raw=.dev/evidence/TASK-WF-part4Source-20261227-231900/prompt-2-1-20261227T233731Z-215d0dca.log>>
Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=188245f516cdb15ac4148324d3bd05b3eeb908a329d9f929cec7728707603706 lines=1 raw=.dev/evidence/TASK-WF-part4Source-20261227-231900/prompt-2-1-20261227T233731Z-215d0dca.log>>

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
