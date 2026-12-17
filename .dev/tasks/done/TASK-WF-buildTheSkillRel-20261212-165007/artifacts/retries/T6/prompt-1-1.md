f85e6f4a331f2fbea903ee7d97fa7b654603f63e
Review one task for spec compliance.

Task brief: Task 6 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 6: Add the merge subcommand with the pinned merge command", plan lines 102-114; read them). Work asked: in `src/superclaude/skills/sc-release-protocol/scripts/release.sh` add `merge <version> --go <sha8>` for an approved pull request, and the shared `checks` helper. Order: ORIGIN; `state` must be PR_OPEN (in MERGED, TAGGED or DONE run `shape`, print `already_final`, stop); `git fetch` and `find_pr` (exactly one open, non-draft, same-repository pull request from staging into release whose head is the record commit, else PR_SELECT); `record.sh check --head <headRefOid>` with the version and `--go` rules of Task 4; a fresh release tip that is an ancestor of the record commit (NOT_ANCESTOR); REVIEW unless `reviewDecision` is APPROVED; CHECKS; then the one allowed command `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <record commit>`; then `shape`. `checks` runs the installed `sc-pr-submit-protocol/scripts/poll-ci-checks.sh --pr <n> --repo IronbellyOrg/IronClaude` (project copy second) and stops when it is missing (`missing_script`), exits non-zero (`poll_failed`), lists no checks (`none_listed`), reports `polling` (`pending`), reports `findings` (`failed`) or a `head_sha` other than the expected head (`head_differs`); a skipped check counts as passed. A refused merge is never retried. Extend `tests/skills/test_release_protocol.py`. Notes on the builder's choices: the record gate and the ancestor gate were factored out of `before` into `record_gate` and `ancestor_gate` (shared with `merge`); `find_pr` is split in two because the record commit is only known after the record check (exactly one, non-draft, same-repository first; the head equals the record commit right after the record gate, `why=head_not_record_commit`); the fake `gh pr merge` in the tests performs the merge on the remote through an `exec` hook. The design is `.dev/designs/20261210-release/design.md` sections 8 to 10 (untracked, read-only). `cmd_tag` stays a placeholder (Task 7).
AC ids in bullet order:
T6.AC1: Stub tests cover every `CHECKS` token with a stub `poll-ci-checks.sh` line and show no `gh pr merge` call in each (issue criterion REQ-1269003, second half).
T6.AC2: A stub with `REVIEW_REQUIRED` prints stop `REVIEW`; two open pull requests, a draft and a head that is not the record commit print `PR_SELECT`.
T6.AC3: The merge call in the log equals the one pinned command exactly, with the record commit as the pin; a test asserts it is the only `gh pr merge` form in `release.sh`.
T6.AC4: A rerun after a successful merge prints `already_final` and makes no second merge call.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: f85e6f4a331f2fbea903ee7d97fa7b654603f63e
Diff against the start snapshot: Both files are untracked; the review package is their full current contents. Start snapshot tree f85e6f4a331f2fbea903ee7d97fa7b654603f63e holds the Task 5 versions: compare with `git show f85e6f4a331f2fbea903ee7d97fa7b654603f63e:<path> | diff - <path>` for `src/superclaude/skills/sc-release-protocol/scripts/release.sh` and `tests/skills/test_release_protocol.py`. You may run read-only commands and the test suite (no edits, no git writes; the tests build their own temporary repositories under pytest's temp folder): `uv run pytest tests/skills/test_release_protocol.py -q` (about 50 s), `-k merge`, `bash -n` on the script, `uv run ruff check tests/skills/test_release_protocol.py`. Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z; graph rows are leads only.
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
