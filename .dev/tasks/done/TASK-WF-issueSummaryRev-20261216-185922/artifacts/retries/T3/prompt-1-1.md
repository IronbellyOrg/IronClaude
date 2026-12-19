559575b9943d0b89063f4fa2351561697f5cb158
Review one task for spec compliance.

Task brief: Task 3 of the plan /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/TASK-WF-issueSummaryRev-20261216-185922.md (the section "## Task 3: Test each never-as-worker list copy on its own line"; read that section in the file, it is the task text). AC ids: T3.AC1 = "Both tests pass on the real docs. On private copies, removing `/sc:post-release` from only the developer-guide line fails the first test and removing it from only the orchestrator-page line fails the second." T3.AC2 = "A second mutation per file moves the name to a different line of the copy (a new line of its own, with the list line left without it) and shows the test still fails, which proves a mention elsewhere does not rescue the list. Mutations and outputs are in `./artifacts/t3-proof.log`." T3.AC3 = "The existing `test_the_tracked_issue_1386_evidence_cites_only_files_that_are_in_its_own_folder` and the rest of `uv run pytest tests/docs/test_post_release_docs.py -q` pass; `uv run ruff check tests/docs/test_post_release_docs.py` passes." Task text: add two tests to `tests/docs/test_post_release_docs.py`, reading through its existing `ROOT` (so `POST_RELEASE_DOCS_ROOT` keeps working); each finds exactly one line by its opening phrase (asserting there is exactly one such line) and requires the backticked name `/sc:post-release` inside that line itself; names `test_developer_guide_never_as_worker_list_names_post_release` and `test_orchestrator_page_never_worker_list_names_post_release`. `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/artifacts/ (files t3-proof.log and t3-extras.log).
Global constraints: Plan "## Constraints" section of the plan file named above (read it). In short: owner-gated work is not done; `CLAUDE.md` and `tests/core/test_project_claude_md_absolute_rules.py` stay out of the diff; new tests read only tracked files; no line cap or size check is added; the proof method uses a private `mktemp -d` copy, deletes nothing with `rm`, never edits the real tracked source for a proof; the work makes no commit, push or merge.
Start sha: 559575b9943d0b89063f4fa2351561697f5cb158
Diff against the start snapshot: Output of `git diff 559575b9943d0b89063f4fa2351561697f5cb158 -- tests/docs/test_post_release_docs.py` (read it yourself with that command; it adds one helper and two tests at the end of the file; no doc or source file is touched). Untracked package files under .dev/tasks/ are the ledger and artifacts.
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
