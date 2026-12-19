480cf85921475a3fcc66688ff8070f50754342af
Review one task for spec compliance.

Task brief: ## Task 3: Give the rule file and the release page the same rule and the five labels

Edit `src/superclaude/rules/core/changelog_maintenance.md` and `docs/developer-guide/release-procedure.md` (Step 1). There is no plugin or other mirror of either file.

- `changelog_maintenance.md`: in Mandatory Process, change the `### Added` and `### Fixed` example under `## [Unreleased]` to labelled headings (`### New: ...`, `### Fixed: ...`) and replace the `Categories:` line with the five labels `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`, each heading starting with one of them. In Step 6 change the `### Added` example the same way. Replace the three bullets of the Semantic Versioning section with the X, Y and Z rule table of the source, saying that `release_prep.py propose` picks the version by it and that numbers do not roll over (6.9.0 is followed by 6.10.0).
- `release-procedure.md` Step 1: replace the MAJOR, MINOR and PATCH table and the sentence under it with the same rule table, the same labels and the statement that `/sc:release-prep` with no version picks the version and says why, while a typed version above the newest tag still works. The two files use the same wording for the table.

Acceptance criteria:
- T3.AC1: Start state: none, reads no runtime id at start: src/superclaude/rules/core/changelog_maintenance.md:64
- T3.AC2: Both files hold the same three-row rule table, the same five labels, and no `### Added` example; `grep -n "### Added" src/superclaude/rules/core/changelog_maintenance.md` finds nothing.
- T3.AC3: `tests/docs/test_release_procedure.py` still passes, and `src/superclaude/rules/core/ib_agent_core.md` and `DIRECTORY_STRUCTURE.md`, which mention the rule file by name, still point at a file that exists.

Global constraints: ## Constraints
- Build small (Clay's order in the source): reuse `_section`, `_vt`, `_show`, `refuse`, `emit` of `scripts/release_prep.py` and `_shipped_files` and `_shipped_skills` of `scripts/gen_retired_install_data.py` by import; copy none of them. Delete first: the three-candidate printer and the tests and prose that pin it go away.
- Keep the change to `propose` and the label check. Do not add a second check mode, a flag, a configuration value or a new rules file. A typed version still works and must be above the newest tag, as it does today.
- One small test per behaviour in the existing files of `tests/release_prep/`. No test pins skill or command wording, no test per refusal code, no edge-case matrix, no recorded fixture.
- Plain English and no em or en dashes in every changed text. Every heading added to `CHANGELOG.md` under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
- Edit `src/superclaude/` and the repository files only. Do not stage anything under `.claude/`; run `make sync-dev` if a local copy is wanted.
- The commit and pull request step rebases the branch on `integration` first, and the pull request body states the lines added and removed with code and tests apart and names what was reused.
Start sha: 480cf85921475a3fcc66688ff8070f50754342af
Diff against the start snapshot: The full diff of this task (git diff of the start snapshot against the worktree, src/ and docs/ only, no untracked files in the touched set) is the file /home/coder/workspaces/worktrees/IronClaude/issue-1470/.dev/tasks/to-do/TASK-WF-issue1470Release-20261219-152721/artifacts/diffs/T3-1-1.diff . Read it. The live files are /home/coder/workspaces/worktrees/IronClaude/issue-1470/src/superclaude/rules/core/changelog_maintenance.md and /home/coder/workspaces/worktrees/IronClaude/issue-1470/docs/developer-guide/release-procedure.md .

Codegraph context
index_state: fresh
checked_at: 2026-12-19T15:30:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1470
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1470
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (from Grep, Q2b): `docs/developer-guide/release-procedure.md` rows near its end cite `changelog_maintenance.md` by line number (the diff updates the Semantic Versioning row); `src/superclaude/rules/core/ib_agent_core.md` and `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md` name the rule file; `tests/unit/test_cli_install.py` names it; the rule file has no plugin or other mirror in the repository.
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
