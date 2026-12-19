f3d3129e98db2f5b814889380aa7eb71f2e47223
Review one task for spec compliance.

Task brief: ## Task 2: Add the script tests and fix the fixtures the rule breaks

Edit `tests/release_prep/conftest.py`, `tests/release_prep/test_propose.py`, `tests/release_prep/test_check.py` and `tests/release_prep/test_script_rules.py`.

- `conftest.py`: put `ROOT / "scripts"` at the front of `sys.path` before `release_prep.py` is loaded, so its import of the generator resolves. Give `World` a dict `shipped` (ref to a triple of sets, default three empty sets) and make the `world` fixture replace `rp._shipped` with a lookup in it, so no test runs real git for the shipped lists. Label the changelog fixtures: `### New` becomes `### New: an entry` at `conftest.py:56` and `:224`, and the same change at `test_check.py:11,17,570,575,658,659,669,670`, so base `[Unreleased]` fixtures hold labelled headings.
- `test_propose.py`: replace `test_propose_readonly_no_version_prints_facts_and_picks_none` (it expects three candidates) with one test of the behaviour: a world where the newest tag is 6.1.0 and a command is missing at the tip prints a line holding `7.0.0`, part `X` and the command name, and the last line is `PROPOSED version=7.0.0`; and with a heading `### Added: x` under `[Unreleased]` at `origin/<base>`, the run exits 1 with `token=unlabelled_heading`, names the heading and holds no `version=`. Fix the assertion at line 511 that mentions `candidates:`.
- `test_propose.py`: add one `_pick` test with four rows, one for each part and one for the roll over: a removed command gives X; a removed agent alone gives Y; only `Fixed:` headings and no names gives Z; newest 6.9.0 with a `New:` heading gives 6.10.0. The existing `test_tag_sort_release_tags_sort_by_number_and_ignore_other_names` already shows 6.10.0 sorting above 6.9.0 and stays as it is.
- `test_propose.py`: add the replay test of the issue: for 5.0.0, 6.0.0, 6.1.0, 6.4.0, 6.4.1 and 6.5.0 it reads the `###` headings of the `[X.Y.Z]` section of `CHANGELOG.md` at the release tag (the commit `52558486a` for 6.5.0, whose tag does not exist yet) and the shipped names at that release and at the one before it (`v3.9` for 5.0.0, the nearest tag below it), calls `_pick`, and asserts the part and the main reason of each. Past headings carry no labels, so a heading counts unless it starts with `Fixed`. The expected table says, in a comment on each such row, where the rule differs from what shipped: 6.1.0 X (shipped as a minor), 6.4.0 X (shipped as a minor), 6.4.1 Y (shipped as a patch). The test skips with a reason when a tag or the commit is not present (a shallow clone), as `tests/cli/test_install_retired_files.py` does.
- `test_check.py`: add one test that a base whose `[Unreleased]` holds an unlabelled heading fails the `entries_kept` leg and names it.
- `test_script_rules.py:141`: add `gen_retired_install_data` to the allowed set of imports.

Acceptance criteria:
- T2.AC1: `uv run pytest tests/release_prep -q` passes; the new tests fail when the matching code of Task 1 is reverted (the no-version test fails on the old three-candidate printer).
- T2.AC2: The replay test runs (not skipped) in this checkout, where the tags v5.0.0, v6.0.0, v6.1.0, v6.4.0 and v6.4.1 exist, and its table shows the three notes where the rule differs from what shipped.
- T2.AC3: Tests that depend on the changed code keep passing: `tests/skills/test_release_prep_recovery.py` and `tests/skills/test_release_prep_ends_at_open_pr.py` (they use `World` from `conftest.py`) and `tests/release_prep/test_docs_sync.py`, `test_no_rerun.py`, `test_parity.py` and `test_proof_selectors.py`.
- T2.AC4: The test files grow by no more than the five small tests above plus the fixture edits.

Global constraints: ## Constraints
- Build small (Clay's order in the source): reuse `_section`, `_vt`, `_show`, `refuse`, `emit` of `scripts/release_prep.py` and `_shipped_files` and `_shipped_skills` of `scripts/gen_retired_install_data.py` by import; copy none of them. Delete first: the three-candidate printer and the tests and prose that pin it go away.
- Keep the change to `propose` and the label check. Do not add a second check mode, a flag, a configuration value or a new rules file. A typed version still works and must be above the newest tag, as it does today.
- One small test per behaviour in the existing files of `tests/release_prep/`. No test pins skill or command wording, no test per refusal code, no edge-case matrix, no recorded fixture.
- Plain English and no em or en dashes in every changed text. Every heading added to `CHANGELOG.md` under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
- Edit `src/superclaude/` and the repository files only. Do not stage anything under `.claude/`; run `make sync-dev` if a local copy is wanted.
- The commit and pull request step rebases the branch on `integration` first, and the pull request body states the lines added and removed with code and tests apart and names what was reused.
Start sha: f3d3129e98db2f5b814889380aa7eb71f2e47223
Diff against the start snapshot: The full diff of this task (git diff of the start snapshot against the worktree, tests/ only, no untracked files in the touched set) is the file /home/coder/workspaces/worktrees/IronClaude/issue-1470/.dev/tasks/to-do/TASK-WF-issue1470Release-20261219-152721/artifacts/diffs/T2-1-1.diff . Read it. The live files are under /home/coder/workspaces/worktrees/IronClaude/issue-1470/tests/release_prep/ .
Codegraph context
index_state: fresh
checked_at: 2026-12-19T15:30:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1470
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1470
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (from Grep, Q2b): the code under test is `scripts/release_prep.py` (Task 1, already complete); `tests/release_prep/test_proof_selectors.py` pins the name selector `propose_readonly`, so the replacement no-version test keeps `propose_readonly` in its name; `tests/release_prep/test_docs_sync.py`, `test_no_rerun.py`, `test_parity.py` and `tests/skills/test_release_prep_recovery.py` use `World` and `rp` from conftest.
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
