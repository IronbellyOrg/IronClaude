c0f86deeca409739a282525341e8cf5b65dba103
Review one task for spec compliance.

Task brief: Task 3 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 3: Add the shape check and the state subcommand", plan lines 63-73; read them). Work asked: in `src/superclaude/skills/sc-release-protocol/scripts/release.sh` add the helper `shape <M> <C>` (M has exactly two parents, `M^2` equals C, `M^1` is an ancestor of C, trees of M and C equal, M reachable from the release tip; a failure is stop MERGE_SHAPE) and the `state <version> [--go <sha8>]` subcommand (reads the remote tag `vX.Y.Z` and its peeled commit, the open pull request from the staging branch into the release branch, and the newest merged pull request from staging into release whose merge commit holds `version = "<version>"` in pyproject.toml and whose head equals the current staging tip (a fresh `git ls-remote`), with `--go` filtering the head by prefix; prints the first word that fits in the order DONE, TAGGED, PR_OPEN, MERGED, NO_PR; a merged pull request whose shape fails prints MERGED with `CHECK shape stop code=MERGE_SHAPE` and exits 1), and extend `tests/skills/test_release_protocol.py` with the shape and state tests. The output line format `CHECK state pass word=<WORD> key=value ...` is the builder's choice: the plan names no exact format. Other subcommands (open, before, merge, tag) stay placeholders printing `why=not_built` (later tasks) and that is in scope. Design reference: `.dev/designs/20261210-release/design.md` sections 4 and 7 (untracked, read-only).
AC ids in bullet order:
T3.AC1: `uv run pytest tests/skills/test_release_protocol.py -k shape` passes with cases for a good two-parent merge, a one-parent squash, a rebase, a different tree, a first parent that is not an ancestor, and a merge not reachable from the release tip; the squash and rebase cases print `CHECK shape stop code=MERGE_SHAPE` (issue criterion REQ-1269002).
T3.AC2: One test per state word asserts the word and the first command the script ran, and a rerun after each simulated step moves `MERGED` to `TAGGED` to `DONE` (issue criterion REQ-1269004).
T3.AC3: A test with six earlier untagged merged pull requests at version 6.1.0 and the argument 6.2.0 prints `NO_PR`; a test where staging moved after a merge prints `NO_PR`; a crash between merge and tag prints `MERGED`.
T3.AC4: `state` runs `ORIGIN` first and never writes.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: c0f86deeca409739a282525341e8cf5b65dba103
Diff against the start snapshot: Both files already existed at the start of this task (Task 2) and are untracked, so compare with the start snapshot like this: `git show c0f86deeca409739a282525341e8cf5b65dba103:src/superclaude/skills/sc-release-protocol/scripts/release.sh | diff - src/superclaude/skills/sc-release-protocol/scripts/release.sh` and `git show c0f86deeca409739a282525341e8cf5b65dba103:tests/skills/test_release_protocol.py | diff - tests/skills/test_release_protocol.py` (read the full current files too). Start snapshot tree: c0f86deeca409739a282525341e8cf5b65dba103. You may run read-only commands and the test suite (no edits, no git writes): `uv run pytest tests/skills/test_release_protocol.py -q`, `uv run pytest tests/skills/test_release_protocol.py -k shape -q`, `bash -n` on the script, `uv run ruff check tests/skills/test_release_protocol.py`. Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z; the index describes the old base, so graph rows are leads only.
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
