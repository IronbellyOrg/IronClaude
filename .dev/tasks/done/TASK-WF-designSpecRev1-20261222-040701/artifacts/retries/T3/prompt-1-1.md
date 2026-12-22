784ae9997bb9ac3b62eee478dbc20908709d3567
Review one task for spec compliance.

Task brief: ## Task 3: Run the CI lint and format steps through the launcher

Depends on: Task 2

In `.github/workflows/test.yml`, job `lint` ("Lint, Plugin, Sync and Dependency Checks"), change the run command of step "Run ruff linter" (line 102) from `ruff check src/ tests/` to `scripts/ruff.sh check src/ tests/`, and the run command of step "Check ruff formatting" (line 106) from `ruff format --check src/ tests/` to `scripts/ruff.sh format --check src/ tests/`. Keep both step names. Keep the install step `uv pip install -e ".[dev]"` (line 98) because later steps of the job need the dev extra; `astral-sh/setup-uv@v10.3.2` (line 91) already provides `uvx`. CI learns the ruff version from the checked-out `.ruff-version`, so it needs no credential for the private Coder repository.

Covers: REQ-618003, REQ-618005

Acceptance criteria:
- `git grep -nE '^\s+(uvx )?ruff ' .github/workflows` prints nothing, and `grep -c 'scripts/ruff.sh' .github/workflows/test.yml` prints `2`.
- The step names "Run ruff linter" and "Check ruff formatting" are unchanged, and the steps that follow in the `lint` job (plugin load, fixtures, `make verify-deps`, `make sync-dev`, `make verify-sync`, `make lint-architecture`, `pytest tests/cli/test_verify_sync_hooks.py`) are unchanged.
- The workflow file stays valid YAML: `uv run python -c "import yaml,sys; yaml.safe_load(open('.github/workflows/test.yml'))"` exits 0.
- `scripts/ruff.sh --version` prints the same text as `ruff --version` in this Coder workspace (`ruff 0.17.7`), so the command the two CI steps now run is the version a current Coder workspace has.

AC ids (source order):
T3.AC1: `git grep -nE '^\s+(uvx )?ruff ' .github/workflows` prints nothing, and `grep -c 'scripts/ruff.sh' .github/workflows/test.yml` prints `2`.
T3.AC2: The step names "Run ruff linter" and "Check ruff formatting" are unchanged, and the steps that follow in the `lint` job (plugin load, fixtures, `make verify-deps`, `make sync-dev`, `make verify-sync`, `make lint-architecture`, `pytest tests/cli/test_verify_sync_hooks.py`) are unchanged.
T3.AC3: The workflow file stays valid YAML: `uv run python -c "import yaml,sys; yaml.safe_load(open('.github/workflows/test.yml'))"` exits 0.
T3.AC4: `scripts/ruff.sh --version` prints the same text as `ruff --version` in this Coder workspace (`ruff 0.17.7`), so the command the two CI steps now run is the version a current Coder workspace has.
Global constraints: ## Constraints

- Edit installed skill and template text under `src/superclaude/` only, then run `make sync-dev`; the copies under `.claude/` are generated, ignored by git, and must never be staged.
- Do not add an `exclude` for Markdown or for any other new path to `[tool.ruff.format]` in `pyproject.toml`; leave the `[tool.ruff]`, `[tool.ruff.format]` and `[tool.ruff.lint]` tables (lines 175 to 220) unchanged.
- Do not edit the private Coder repository; the matching Coder change is only described in the decision record of the last task.
- Do not add a guard test file for the version source, and do not add an environment variable or any second place that names a ruff version.
- The `/sc:pr-submit` skill text must not name `scripts/ruff.sh`: the skill is installed into other projects that have neither the script nor the version file.
- The ruff version is `0.17.7`, the version the Coder workspace has today (`ruff --version` prints `ruff 0.17.7`); every reformat in this plan is produced by that version through the launcher.
- Dated records that quote 0.15.20 (`docs/designs/issue-watcher.md` lines 97 and 841, `docs/testing/v6.0.0/post-release-report.md` line 141) and `scripts/dependency_baseline.txt` stay unchanged.
- `uv.lock` is not tracked (it is ignored by `.gitignore`), so it has no edit.
- Every acceptance check below must be able to pass at the point where its own task ends: a check that needs the result of a later task is placed in that later task. The full-suite run and the format-gate runs are therefore in the last file-changing task.
- No task commits anything, and no task stages anything except the one `git add scripts/ruff.sh` of Task 2's mode check (D-1). The step that publishes the work stages every changed path, `scripts/ruff.sh` and `.ruff-version` included, and never a path under `.claude/`.
Start sha: 784ae9997bb9ac3b62eee478dbc20908709d3567
Diff against the start snapshot: 
diff --git a/.github/workflows/test.yml b/.github/workflows/test.yml
index 844c434f0..e7e775a1b 100644
--- a/.github/workflows/test.yml
+++ b/.github/workflows/test.yml
@@ -99,11 +99,11 @@ jobs:
 
       - name: Run ruff linter
         run: |
-          ruff check src/ tests/
+          scripts/ruff.sh check src/ tests/
 
       - name: Check ruff formatting
         run: |
-          ruff format --check src/ tests/
+          scripts/ruff.sh format --check src/ tests/
 
       - name: Verify pytest plugin loaded
         run: |
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t3-checks.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t3-checks.log
new file mode 100644
index 000000000..29ae534c4
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t3-checks.log
@@ -0,0 +1,15 @@
+== bare ruff lines in workflows (expect none) ==
+git grep exit=1 (1 means none)
+== launcher count in test.yml (expect 2) ==
+2
+102:          scripts/ruff.sh check src/ tests/
+106:          scripts/ruff.sh format --check src/ tests/
+== step names ==
+100:      - name: Run ruff linter
+104:      - name: Check ruff formatting
+== yaml parses ==
+yaml ok
+rc=0
+== versions ==
+launcher: ruff 0.17.7
+workspace: ruff 0.17.7

Codegraph context
index_state: fresh
checked_at: 2026-12-22T04:12:32Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-618
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-618
call codegraph only when index_state: fresh, never to widen scope
Q2b: no symbol definition, signature or behaviour was changed by this task, so there is no dependent to list.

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
