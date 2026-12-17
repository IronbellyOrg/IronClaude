86bc0f63ba0441d67138d26a016b6d5cf60e6eb1
Review one task for spec compliance.

Task brief: Task 8 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 8: Pin the script with a banned-flag scan, a stop-code coverage test and the page-equals-script check", plan lines 130-140; read them). Work asked: extend `tests/skills/test_release_protocol.py` with three tests. First `test_every_stop_code_has_a_seeded_case`, which compares the eight codes (ORIGIN, RECORD, NOT_ANCESTOR, PREP, REVIEW, CHECKS, PR_SELECT, MERGE_SHAPE) with the `code=` values printed by `release.sh` (using the check-name table of Task 2) and with the codes used in the stub tests. Second, a raw-line scan that reads every non-comment line of `release.sh` for `--admin`, `--auto`, `--squash`, `--rebase`, `--delete-branch`, `--force`, `--delete`, `tag -d`, `tag -f` and `gh pr create`, and asserts only the two writer functions hold a push or merge command. Third `test_page_lines_match_the_script`: split every fenced line of `docs/developer-guide/release-procedure.md` on `&&` and keep each segment that starts with `gh pr merge` or `git push origin`; remove the `<...>` placeholders and the shell variables from each page segment and from every script line that holds a merge or push command, collapse spaces, then assert the fixed words in order (`gh pr merge`, `--repo IronbellyOrg/IronClaude`, `--merge`, `--match-head-commit`; `git push origin`) appear in order in BOTH the normalised page segment and at least one normalised script line of the same kind; the test fails when the page holds no merge segment or no push segment. Fix any script line the scan flags. Only the test file is meant to change (plus any script line the scan flags; none was flagged). `tests/docs/test_release_procedure.py` is not edited by this task. The page is the current (old-flow) page; Task 15 rewrites it later. Design reference: `.dev/designs/20261210-release/design.md` section 9 and 11 (untracked, read-only).
AC ids in bullet order:
T8.AC1: The stop-code test fails when a code is removed from the stub tests and passes with all eight present.
T8.AC2: The raw-line scan passes on `release.sh` and fails on a copy with `--squash` added (tripwire only, noted in the test comment).
T8.AC3: The page-equals-script test passes on the current page and fails on a copy of the page whose merge line lacks `--match-head-commit`.
T8.AC4: `uv run pytest tests/skills/test_release_protocol.py` passes in full, and `tests/docs/test_release_procedure.py` is not edited by this task.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: 86bc0f63ba0441d67138d26a016b6d5cf60e6eb1
Diff against the start snapshot: Both files are untracked; the review package is their full current contents. Start snapshot tree 86bc0f63ba0441d67138d26a016b6d5cf60e6eb1 holds the Task 7 versions: compare with `git show 86bc0f63ba0441d67138d26a016b6d5cf60e6eb1:tests/skills/test_release_protocol.py | diff - tests/skills/test_release_protocol.py` (the script `release.sh` should be unchanged: `git show 86bc0f63ba0441d67138d26a016b6d5cf60e6eb1:src/superclaude/skills/sc-release-protocol/scripts/release.sh | diff - src/superclaude/skills/sc-release-protocol/scripts/release.sh`; `git status --short tests/docs` should print nothing). You may run read-only commands and the test suite (no edits, no git writes): `uv run pytest tests/skills/test_release_protocol.py -q` (about 45 s), `-k "stop_code or raw_line or page_lines"`, `uv run ruff check tests/skills/test_release_protocol.py`. Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z; graph rows are leads only.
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
