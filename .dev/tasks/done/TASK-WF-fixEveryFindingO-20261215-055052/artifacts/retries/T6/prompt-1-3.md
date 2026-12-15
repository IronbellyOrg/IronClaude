132c9e71cfdd33f409250299a5b8f1f21f86d697
Review one task for spec compliance.

Task brief: the text of the file /tmp/impl-review/T6-brief.md (read it in full; it holds the task text and its AC ids T6.AC1, T6.AC2, ...)
Global constraints: the text of the file /tmp/impl-review/T6-constraints.md (read it in full)
Start sha: 132c9e71cfdd33f409250299a5b8f1f21f86d697
Diff against the start snapshot: the text of the file /tmp/impl-review/T6-diff.patch (read it in full; it is the diff of this task plus the full text of its new untracked files). The working tree at /home/coder/workspaces/worktrees/IronClaude/fix-release-prep holds the live files that the diff cites; Read them to confirm citations. Run state for codegraph: index_state fresh, checked_at 2026-12-15T05:51:30Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/fix-release-prep; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): only the R-07 row of .dev/issues/1387/findings-ledger.md changed (its "NOT done on purpose" clause now limits the exit-2 behaviour to --check and names the test that keeps the write run unchanged)
Earlier blocking findings of this start (empty on the first review): F2.1 ac=T6.AC2 at=.dev/issues/1387/findings-ledger.md:15 anchor=scripts/gen_retired_install_data.py:276-278 chk=amiss:n,false:y,harm:n,constraint:n family=ac2-ledger-claim fix=change the R-07 NOT done on purpose clause to say that only with --check does a failed git read exit 2, and that a write run still ends in a traceback
Saved-probe re-check hit locations (may be empty): (empty)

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

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy .dev/implement/<slug>/retries/, managed <pkg>/artifacts/retries/) or .dev/troubleshoot/. A citation into either makes the verdict cannot-verify.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from review-*.md and repair-*.md; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.

You cannot write files. Return your answer as plain text: the AC marks with citations, then the finding lines (none if none), then one line "Checked:" saying in one sentence what you verified.
