779382b526d32182391135a50fa3e215a5281ad0
argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=prompt kept=30 of=208 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-2-20261227T072206Z-fea3f8b4.log sha256=fea3f8b42ea69d490e342ac74378b772a1e2f6f89d259ba3b54710dce71106bf bytes=25751 lines=208 redactions=0
Review one task for spec compliance.

Task brief: <<slot elided: name=task_brief sha256=5bf7816a84c17185dc3117a946a719275389b762b3c72a9828238ee2a43d6cd2 lines=12 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-2-20261227T072206Z-fea3f8b4.log>>

Global constraints: <<slot elided: name=global_constraints sha256=44b37209fc94a0b7e1d9ce9aabfeffb5554c103f7a4d2b31b4ce27b989f794a8 lines=19 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-2-20261227T072206Z-fea3f8b4.log>>

Start sha: <<slot elided: name=start_sha sha256=d8186e9c4cc3963d1a911ece88c7fdbf3f16b786ef4f83287f8d67ec587428d5 lines=1 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-2-20261227T072206Z-fea3f8b4.log>>
Diff against the start snapshot: <<slot elided: name=diff sha256=f89fe239b4949a0474eb8dc77790a28390c83b77f555b32de7f1d8a6fe29c3ca lines=90 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-2-20261227T072206Z-fea3f8b4.log>>

Delta diff from the previous reviewed tree (empty on the first review): <<slot elided: name=delta_diff sha256=9af9612395c10fb024c54c0a5281db09905f80c8ec5f510334dbf275a84c85f8 lines=48 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-2-20261227T072206Z-fea3f8b4.log>>

Earlier blocking findings of this start (empty on the first review): <<slot elided: name=prior_findings sha256=713713464d2a7c295ab5274d28805c6351b40aa0dc382ecb7df8ef3736d1053e lines=4 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-2-20261227T072206Z-fea3f8b4.log>>

Saved-probe re-check hit locations (may be empty): <<slot elided: name=recheck_list sha256=ceb62325eed8a2e853492faa6dcd39ad13bd5ac9d82ef686e9d75622b21fad5c lines=4 raw=.dev/evidence/TASK-WF-planSource0708-20261227-064227/prompt-2-2-20261227T072206Z-fea3f8b4.log>>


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
