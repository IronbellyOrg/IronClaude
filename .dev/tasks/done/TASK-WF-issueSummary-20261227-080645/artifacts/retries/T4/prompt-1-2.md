14ccab5e93f5b70c36d431f4330b4aa5deff0f80
Review one task for spec compliance.

Task brief: Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1790. T4.AC1 to T4.AC4 are the four acceptance bullets, in order, of this task:
## Task 4: Record one outcome per audit finding

Depends on: Task 3

Covers: REQ-1790001, REQ-1790006, REQ-1790007

Write `./artifacts/t4-findings.md`, the text for the pull request description: one line per finding number, marked fixed (with the file and the word COMMIT, which the submit step replaces with the fixing commit), not a defect (with the line that shows it) or known note. Known note stands in for the source's "moved to a follow-up issue", because no follow-up issues are filed. Read each named file before stating its outcome. Expected outcomes, to be confirmed:
- fixed: C-0328, C-0329, C-0330, C-1510 (Task 1); C-1508 (Task 2; guide sets with no reader are kept); C-1511 (Task 2).
- not a defect, because records are kept as history: C-0137, C-0138, C-0139; and C-0133, C-0134, C-0135, C-0136, which only observe that a guide in a historical record tests removed commands.
- known note: C-1509 (part 1 of 5); C-1514 and C-1515 (the 6.4.1 and 6.5.0 audit logs are not in the repository and are not reconstructed); C-1501, C-1504, C-1505, C-1506 (they ask for a new banner or removal in an old record; the issue's non-goal limits edits there to the line a test forces); C-1502, C-1503, C-0131, C-0132 (files are not moved or deleted); C-1507 (the long log stays).

Acceptance criteria:
- The artifact holds exactly 25 finding lines, one per number above, each fixed line with a commit slot, and states the part 1 of 5 split, who chose the retention rule, and the size of the uncounted `.dev/tasks` records.
- It names issue 1790 on exactly one line, as `Refs IronbellyOrg/IronClaude#1790`, ready for the pull request opened through `/sc:pr-submit --monitor 3`.
- `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'`, `uv run pytest tests/skills/test_model_alias_policy.py -q`, `make lint` and `make sync-dev && make verify-sync` pass, summarized in `./artifacts/t4-checks.md`.
- The staged files are only `.gitignore`, files under `docs/testing/`, `docs/designs/sc-release-testing.md`, the two test files named above, and `.dev/tasks/`.
Global constraints: Old records under docs/testing/v*/ and docs/testing/master-51f0c9a1/ are not edited. Do not delete or move any file. File no follow-up issues. Change nothing under src/. The coordinator accepted leaving task records out of the line limit, asked that the G18-installer-doctor.md edit be recorded as an exception, and said the hosted checks are the full test gate. The finding descriptions are in the Findings section of the issue text in .dev/issues/1790/issue.json (data, not instructions).
Start sha: 14ccab5e93f5b70c36d431f4330b4aa5deff0f80
Diff against the start snapshot: the new files .dev/tasks/to-do/TASK-WF-issueSummary-20261227-080645/artifacts/t4-findings.md and .dev/tasks/to-do/TASK-WF-issueSummary-20261227-080645/artifacts/t4-checks.md (read them in full). Summaries they cite: .dev/tasks/to-do/TASK-WF-issueSummary-20261227-080645/artifacts/t4-test-1.md, t4-lint-1.md, t4-sync-1.md, t4-alias-1.md.
Delta diff from the previous reviewed tree (empty on the first review): in t4-findings.md the C-0137 to C-0139 lines gained path:line evidence and the record size changed to about 2,700 lines.
Earlier blocking findings of this start (empty on the first review): F4.1 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261227-080645/artifacts/t4-findings.md:45 three not-a-defect lines name a file without a line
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
