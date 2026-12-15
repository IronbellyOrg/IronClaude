8ae1a4f93466972c6a58e2b5254675f84927f5ec
Review one task for spec compliance.

Task brief: Task 2 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (the section "## Task 2: Create release.sh with its shared helpers, the ORIGIN stop and the test harness", plan lines 45-61; read them). Work asked: create `src/superclaude/skills/sc-release-protocol/scripts/release.sh` (bash, `set -u -o pipefail`; usage `release.sh <state|open|before|merge|tag> <version> [--go <sha8>] [--title "<text>"] [--kind release|back]`; prints `CHECK <name> pass|fail|stop code=<CODE> key=value`; exits 1 on a stop or fail; prints `CHECK already_final pass` and exits 0 when an act is already done; writes no file in the checkout; check names map to stop codes origin=ORIGIN, record=RECORD, ancestor=NOT_ANCESTOR, prep=PREP, review=REVIEW, checks=CHECKS, select=PR_SELECT, shape=MERGE_SHAPE, roles=ORIGIN with why=roles_missing; shared helpers `roles`, `origin_ok`, `record`; every gh call names the fork repo) and create `tests/skills/test_release_protocol.py` with the harness (temporary bare remote plus clone with three fixture branches, fixture roles file, gh stub on PATH, git wrapper on PATH that logs calls and answers the origin identity, per-test HOME and TMPDIR, fixture stubs of record.sh and poll-ci-checks.sh, env RELEASE_TEST_RECORD_SH installs the whole skill folder holding that script). The subcommand bodies (state, open, before, merge, tag) are later tasks (3 to 7); in this task they are declared placeholders printing `why=not_built`, and that is in scope.
AC ids in bullet order:
T2.AC1: A test with a second remote pointing at the upstream parent makes any subcommand print `CHECK origin stop code=ORIGIN` and exit 1; a test with the correct fork remote passes `ORIGIN`.
T2.AC2: A test with no roles file prints a stop with `why=roles_missing` that names the file to add; a test with a bad version or subcommand prints the usage only.
T2.AC3: The record helper treats a missing `record.sh`, an exit other than 0 and output without a `RECORD ok` line as refusals (three tests), and reads only `commit`, `version` and `parent` from a good line.
T2.AC4: With `RELEASE_TEST_RECORD_SH` set to a fixture script inside a two-file fixture folder, the record helper runs that script and not the stub (one test); a test reads the harness's `git remote get-url origin` against the fixture clone and prints `IronbellyOrg/IronClaude` (do not depend on the unmerged `file-tests.sh`).
T2.AC5: `release.sh` is executable: `chmod 755`, a test asserts `os.access(path, os.X_OK)` only (no index check).
T2.AC6: `release.sh` contains no `gh` call without the fork repository name except `gh auth status`, and no `--admin`, `--squash`, `--rebase`, `--auto`, `--delete-branch` or `--force`.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach. Design reference for the script contract: `.dev/designs/20261210-release/design.md` (untracked file, read-only).
Start sha: 8ae1a4f93466972c6a58e2b5254675f84927f5ec
Diff against the start snapshot: Both files are new and untracked, so a plain `git diff` of tracked files shows nothing for them. The review package is the full contents of these two files (read them with the Read tool or cat): `src/superclaude/skills/sc-release-protocol/scripts/release.sh` and `tests/skills/test_release_protocol.py`. Start snapshot tree: 8ae1a4f93466972c6a58e2b5254675f84927f5ec (neither file exists in it; `git show 8ae1a4f93466972c6a58e2b5254675f84927f5ec:tests/skills/test_release_protocol.py` fails). You may run read-only commands and the test suite (no edits, no git writes): `ls -l src/superclaude/skills/sc-release-protocol/scripts/`; `bash -n` on the script; `uv run pytest tests/skills/test_release_protocol.py -q` (it only writes under pytest's temp folder); `uv run ruff check tests/skills/test_release_protocol.py`; `grep -n 'gh ' src/superclaude/skills/sc-release-protocol/scripts/release.sh`. For the real mirror of the git wrapper idea see `tests/skills/test_closeout_protocol.py` (GIT_WRAPPER, Scratch). Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/release-skill projectPath=/home/coder/workspaces/worktrees/IronClaude/release-skill; the index describes the old base, so treat graph rows as leads only.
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
