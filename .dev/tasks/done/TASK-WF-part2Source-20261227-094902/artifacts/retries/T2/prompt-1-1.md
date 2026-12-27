Review one task for spec compliance.

Task brief: Task 2: Write the pull request description and run the final checks. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1790. The plan is .dev/tasks/to-do/TASK-WF-part2Source-20261227-094902/TASK-WF-part2Source-20261227-094902.md. T2.AC1: The description names the issue on exactly one line, as `Refs IronbellyOrg/IronClaude#1790`. T2.AC2: `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'`, `make lint` and `make sync-dev && make verify-sync` pass, summarized in `./artifacts/t2-checks.md`. T2.AC3: The changed delivery files are only under `docs/testing/release/`. Task text: Depends on: Task 1 Write `./artifacts/t2-description.md`: this is part 2 of 5 of issue 1790; what it does; part 3 holds D03 and D16 and line 5 of G12, part 4 D05, D06 and E01, part 5 D08 and E02, line 5 of G17 and the guide location statements in `docs/designs/sc-release-testing.md`; the finding C-1509 (the release test depends on the oldest folder) is partly done; the size of the uncounted `.dev/tasks` records, and that the coordinator, not the owner, accepted leaving them out.
Global constraints: Old records under docs/testing/v*/ are not edited. Do not delete or move any file. Changed delivery files are only under docs/testing/release/.
Start sha: c1b014b903003b25f080873602c3ba75ef133cd2
Diff against the start snapshot: the task added only .dev/tasks/to-do/TASK-WF-part2Source-20261227-094902/artifacts/t2-description.md, t2-checks.md and t2-test-1.md (machine-captured test record). Delivery files changed by the whole branch: run `git diff --stat 2b53263db226874ff7bf6842cafb8fa44bf31bc9 -- docs` and `git status --short docs`.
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
