f6963a25230b1c5b811f75cfa4553133e747b1ae
Review one task for spec compliance.

Task brief: Task 2: Write the pull request description and run the final checks. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1790. The plan is .dev/tasks/to-do/TASK-WF-part5Source-20261227-131259/TASK-WF-part5Source-20261227-131259.md. T2.AC1: It names the issue on exactly one line, as `Refs IronbellyOrg/IronClaude#1790`. T2.AC2: It states part 5 of 5, that all 11 borrowed guides are now maintained copies, the number of changed delivery lines (under 1,500), and that the coordinator, not the owner, accepted leaving the `.dev/tasks` records uncounted. It notes the ignored leftover file `.claude/skills/sc-coordinator-protocol/templates/entry.md` that the sync check reports here (F1). T2.AC3: It has one outcome line for each of the 25 C-numbers of part 1's description, with C-1509 fixed, and says that findings kept as known notes were not moved to follow-up issues because the owner ordered none. T2.AC4: `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'` and `make lint` pass, summarized in `./artifacts/t2-checks.md`. T2.AC5: `make sync-dev && make verify-sync` passes, in this worktree or, when the only difference here is the ignored leftover `.claude/skills/sc-coordinator-protocol/templates/entry.md`, on a fresh copy of `Makefile`, `src/` and `scripts/`; the fresh copy's two targets are captured together and no file is deleted. T2.AC6: The changed delivery files are only under `docs/testing/release/`, plus `docs/designs/sc-release-testing.md` and `tests/skills/test_release_testing_step_files.py`. Task text: Depends on: Task 1 Write `./artifacts/t2-description.md`.
Global constraints: Old records under docs/testing/v*/ and docs/testing/master-51f0c9a1/ are not edited. Do not delete or move any file. Change nothing under src/.
Start sha: f6963a25230b1c5b811f75cfa4553133e747b1ae
Diff against the start snapshot: the task added only t2-description.md, t2-checks.md, t2-test-1.md and t2-test-2.md under .dev/tasks/to-do/TASK-WF-part5Source-20261227-131259/artifacts/ (the last two are machine-captured records). Delivery files changed by the whole branch: run `git diff --stat 8fcf93cb61e3f0e5e0e6693e5134fb9a2361571e -- docs tests` and `git status --short docs tests`. Part 1's finding list is .dev/issues/1790/pr-body.md.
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
