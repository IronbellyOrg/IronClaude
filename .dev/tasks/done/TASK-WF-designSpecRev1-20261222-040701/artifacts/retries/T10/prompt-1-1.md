15c6cf7c64f6c70900e9b05d570cb484bcf056a9
Review one task for spec compliance.

Task brief: ## Task 10: Update the CI and developer-guide docs that name the ruff commands

Depends on: Task 2

In `.github/workflows/README.md`, line 20 (job `lint`, "`ruff check` and `ruff format --check`") also names `.ruff-version` as the one place the version is set and `scripts/ruff.sh` as the launcher CI uses; in the "Local Testing" block change line 55 to `scripts/ruff.sh check src/ tests/`, line 58 to `scripts/ruff.sh format --check src/ tests/`, and line 61 to `scripts/ruff.sh format src/ tests/`. In `docs/developer-guide/test-suite-and-ci.md`, line 55 (the table row for the `lint` job that lists `ruff check src/ tests/` and `ruff format --check`) names the launcher commands `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh format --check src/ tests/`; the rest of the row stays.

Covers: REQ-618003

Acceptance criteria:
- `git grep -n 'uv run ruff' -- .github/workflows/README.md docs/developer-guide/test-suite-and-ci.md` prints nothing, and `grep -n 'scripts/ruff.sh' .github/workflows/README.md docs/developer-guide/test-suite-and-ci.md` hits lines 55, 58 and 61 of the README and line 55 of the guide.
- `grep -n 'ruff-version' .github/workflows/README.md` hits at least one line.
- No other line of either file changes.

AC ids (source order):
T10.AC1: `git grep -n 'uv run ruff' -- .github/workflows/README.md docs/developer-guide/test-suite-and-ci.md` prints nothing, and `grep -n 'scripts/ruff.sh' .github/workflows/README.md docs/developer-guide/test-suite-and-ci.md` hits lines 55, 58 and 61 of the README and line 55 of the guide.
T10.AC2: `grep -n 'ruff-version' .github/workflows/README.md` hits at least one line.
T10.AC3: No other line of either file changes.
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
Start sha: 15c6cf7c64f6c70900e9b05d570cb484bcf056a9
Diff against the start snapshot: 
diff --git a/.github/workflows/README.md b/.github/workflows/README.md
index 3dc63c72d..6779a723c 100644
--- a/.github/workflows/README.md
+++ b/.github/workflows/README.md
@@ -17,7 +17,7 @@ The `branches:` lists in `test.yml`, `boundary-guard.yml` and `contract3-generat
   - Run the suite once, in parallel (`-n auto`), stopping after 3 failures; `tests/cli/test_verify_sync_hooks.py` is excluded because it rewrites hook files in place, and runs serially in the lint job
 - **swarm-marker-matrix**: Run the swarm `imm` and `inv` acceptance lanes
 - **lint**: Lint, plugin, sync and dependency checks in one job
-  - `ruff check` and `ruff format --check`
+  - `ruff check` and `ruff format --check`, run through the launcher `scripts/ruff.sh`; `.ruff-version` is the one place the ruff version is set
   - Verify the pytest plugin loads and its fixtures are available
   - `make verify-deps` (dependency allow-list)
   - `make sync-dev`, then `make verify-sync`
@@ -52,13 +52,13 @@ uv run pytest -v
 uv run pytest --cov=superclaude --cov-report=term
 
 # Run linter
-uv run ruff check src/ tests/
+scripts/ruff.sh check src/ tests/
 
 # Check formatting
-uv run ruff format --check src/ tests/
+scripts/ruff.sh format --check src/ tests/
 
 # Auto-fix formatting
-uv run ruff format src/ tests/
+scripts/ruff.sh format src/ tests/
 
 # Verify plugin loads
 uv run pytest --trace-config | grep superclaude
diff --git a/docs/developer-guide/test-suite-and-ci.md b/docs/developer-guide/test-suite-and-ci.md
index d4d887b4b..963bdb208 100644
--- a/docs/developer-guide/test-suite-and-ci.md
+++ b/docs/developer-guide/test-suite-and-ci.md
@@ -52,7 +52,7 @@ A change to these files fails a test even when the behaviour is fine. Change the
 |---|---|---|
 | `test` (Python 3.10) | Installs `.[dev]` and `pytest-xdist`, runs `make sync-dev`, then `pytest -n auto --maxfail=3 --ignore=tests/cli/test_verify_sync_hooks.py` | `test.yml:11-47` |
 | `swarm-marker-matrix` | `pytest tests/swarm/ -m imm` and `-m inv`, one lane each | `test.yml:49-80` |
-| `lint` ("Lint, Plugin, Sync and Dependency Checks") | `ruff check src/ tests/`, `ruff format --check`, the plugin-loaded and fixtures checks, `make verify-deps`, `make sync-dev`, `make verify-sync`, `make lint-architecture`, then `tests/cli/test_verify_sync_hooks.py` serially | `test.yml:82-142` |
+| `lint` ("Lint, Plugin, Sync and Dependency Checks") | `scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`, the plugin-loaded and fixtures checks, `make verify-deps`, `make sync-dev`, `make verify-sync`, `make lint-architecture`, then `tests/cli/test_verify_sync_hooks.py` serially | `test.yml:82-142` |
 | `doctor-check` | Installs the Claude CLI, runs `superclaude install` and `superclaude doctor --verbose` | `test.yml:144-189` |
 | `test-summary` | Needs the four jobs above; fails if any failed or was cancelled | `test.yml:191-200` |
 
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t10-checks.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t10-checks.log
new file mode 100644
index 000000000..4a574e3e2
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t10-checks.log
@@ -0,0 +1,17 @@
+== uv run ruff left in the two docs (expect none) ==
+git grep exit=1 (1 means none)
+== launcher lines ==
+.github/workflows/README.md:20:  - `ruff check` and `ruff format --check`, run through the launcher `scripts/ruff.sh`; `.ruff-version` is the one place the ruff version i
+.github/workflows/README.md:55:scripts/ruff.sh check src/ tests/
+.github/workflows/README.md:58:scripts/ruff.sh format --check src/ tests/
+.github/workflows/README.md:61:scripts/ruff.sh format src/ tests/
+docs/developer-guide/test-suite-and-ci.md:55:| `lint` ("Lint, Plugin, Sync and Dependency Checks") | `scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check 
+== ruff-version in the workflows README ==
+20:  - `ruff check` and `ruff format --check`, run through the launcher `scripts/ruff.sh`; `.ruff-version` is the one place the ruff version is set
+== diff size per file ==
+ .github/workflows/README.md               | 8 ++++----
+ docs/developer-guide/test-suite-and-ci.md | 2 +-
+ 2 files changed, 5 insertions(+), 5 deletions(-)
+== format check of the two docs (Markdown in scope) ==
+2 files already formatted
+rc=0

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
