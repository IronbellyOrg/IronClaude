d9005f1ccd49de10a06ee2aff69fe95f8ebfb2f2
Review one task for spec compliance.

Task brief: Task 10 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 10: Write SKILL.md with the waves, the go sentence and the stop table", plan lines 155-170; read them in full, they list everything `SKILL.md` carries and every test). Work asked: create `src/superclaude/skills/sc-release-protocol/SKILL.md` (target 115 lines, ceiling 127; the builder's file is 75 lines of long lines) with frontmatter `name` (`sc:release-protocol`), `description`, `allowed-tools`; wave 0 intake, waves 1 to 6 of the design (section 2 of `.dev/designs/20261210-release/design.md`, untracked, read-only); the go prompt and the pinned reply `go release X.Y.Z at <sha8>` ending with a line starting `DECISION NEEDED:`; the REVIEW hand-off message for both pull requests; the eight stop codes with reasons (the PREP reason names `/sc:release-prep X.Y.Z` and says the release data lives in the installed-data module, without a checkout path); the typed wave 6 lines; the release notes from the merge commit (`git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>` before `gh release create ... --notes-file <notes-file>`); the merge-back typed lines; the Will Not list worded so the file holds none of the tokens its own scan bans; never-as-worker and no `--unattended`; `record.sh` and `poll-ci-checks.sh` by installed path and project path; no `src/superclaude/` path. Add the structure tests to `tests/skills/test_release_protocol.py`, including `test_evidence_posted_once` and `test_review_message_names_pr_and_rerun`. Judge also whether the skill text is faithful to the script behaviour in `src/superclaude/skills/sc-release-protocol/scripts/release.sh` (what each subcommand prints and when it stops) and to design sections 2, 8, 9 and 12.
AC ids in bullet order:
T10.AC1: The skill folder holds exactly three files (`SKILL.md`, `scripts/release.sh`, `templates/result.md`) and `SKILL.md` is at most 127 lines, each asserted by a test; its frontmatter has the three fields (the full `make lint-architecture` cannot exit 0 before Task 11).
T10.AC2: `uv run pytest tests/skills/test_turn_end_marker.py` passes with `SKILL.md` in place: every owner-wait phrase has a `DECISION NEEDED:` line within the block plus 8 non-blank lines.
T10.AC3: A test pins the go sentence and the `DECISION NEEDED:` line, a test asserts the stop table names exactly the eight codes, and a test asserts both cross-skill scripts appear with an installed path and a project path.
T10.AC4: The scan asserts `SKILL.md` has none of `git add`, `git commit`, `git push`, `git tag`, `--admin`, `--squash`, `--rebase`, `--auto`, `--delete-branch`, `make test`, `uv build`, `update.sh` or a `src/superclaude/` path, and passes on a `SKILL.md` that carries the Will Not sentence and the `PREP` reason as written; the one typed merge-back `gh pr merge --merge --match-head-commit` line is allowed and is classified in Task 12.
T10.AC5: `test_evidence_posted_once` and `test_review_message_names_pr_and_rerun` exist in `tests/skills/test_release_protocol.py` and pass.
T10.AC6: A text pin `test_release_notes_come_from_the_merge_commit` asserts that `SKILL.md` holds the `git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>` line before its `gh release create` line, and that the release line names `--notes-file <notes-file>` and not `docs/releases/`.
T10.AC7: The result block printed at the end ends with `next: /sc:post-release vX.Y.Z` and a test confirms the skill text says so.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: d9005f1ccd49de10a06ee2aff69fe95f8ebfb2f2
Diff against the start snapshot: `SKILL.md` is a new untracked file; `tests/skills/test_release_protocol.py` is untracked, with the Task 9 version in the start snapshot tree d9005f1ccd49de10a06ee2aff69fe95f8ebfb2f2: compare with `git show d9005f1ccd49de10a06ee2aff69fe95f8ebfb2f2:tests/skills/test_release_protocol.py | diff - tests/skills/test_release_protocol.py`. You may run read-only commands and the tests (no edits, no git writes): `uv run pytest tests/skills/test_release_protocol.py -q` (about 55 s), `uv run pytest tests/skills/test_turn_end_marker.py -q`, `uv run ruff check tests/skills/test_release_protocol.py`. Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z; graph rows are leads only.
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
