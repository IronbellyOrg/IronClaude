6f9ebbc42a485d369a40d05f9284892be8238736
Review one task for spec compliance.

Task brief: ## Task 7: Remove the ruff pin from the `dev` extra

Depends on: Task 5, Task 6

In `pyproject.toml`, delete lines 50 to 54 of `[project.optional-dependencies]` `dev`: the four comment lines that begin `# Pinned exactly: ruff format output is version-sensitive...` and the entry `"ruff==0.15.20",`. Add no replacement entry: an unpinned `ruff` entry would put a floating ruff in `.venv/bin`, which `uv run ruff` would pick before any pinned one. The neighbouring entries `"scipy>=1.10.0",  # For A/B testing` (line 49) and `"mypy>=1.0",` (line 55) stay. The ruff tables at lines 175 to 220 stay unchanged. `uv.lock` is not tracked, so there is nothing to refresh.

Covers: REQ-618001, REQ-618002

Acceptance criteria:
- `grep -nE 'ruff==|ruff>=|"ruff"' pyproject.toml` prints nothing, `git grep -nE '0\.1[5-9]\.[0-9]+' -- pyproject.toml .pre-commit-config.yaml .github/workflows Makefile` prints nothing, and the dev extra still lists `pytest-cov`, `pytest-benchmark`, `scipy` and `mypy`.
- `uv run python -c "import tomllib; tomllib.load(open('pyproject.toml','rb'))"` exits 0.
- `[tool.ruff.format] exclude` (the six frozen scorers, lines 185 to 194) is byte-identical to before.
- `uv run pytest tests/cli/eval/ -v` passes with no ruff installed in the venv.

AC ids (source order):
T7.AC1: `grep -nE 'ruff==|ruff>=|"ruff"' pyproject.toml` prints nothing, `git grep -nE '0\.1[5-9]\.[0-9]+' -- pyproject.toml .pre-commit-config.yaml .github/workflows Makefile` prints nothing, and the dev extra still lists `pytest-cov`, `pytest-benchmark`, `scipy` and `mypy`.
T7.AC2: `uv run python -c "import tomllib; tomllib.load(open('pyproject.toml','rb'))"` exits 0.
T7.AC3: `[tool.ruff.format] exclude` (the six frozen scorers, lines 185 to 194) is byte-identical to before.
T7.AC4: `uv run pytest tests/cli/eval/ -v` passes with no ruff installed in the venv.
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
Start sha: 6f9ebbc42a485d369a40d05f9284892be8238736
Diff against the start snapshot: 
diff --git a/pyproject.toml b/pyproject.toml
index eb043a03e..03468f1d2 100644
--- a/pyproject.toml
+++ b/pyproject.toml
@@ -47,11 +47,6 @@ dev = [
     "pytest-cov>=4.0.0",
     "pytest-benchmark>=4.0.0",
     "scipy>=1.10.0",  # For A/B testing
-    # Pinned exactly: `ruff format` output is version-sensitive, so an
-    # unpinned floor let CI install newer ruffs whose reformatting drifted
-    # `ruff format --check` red against the committed tree. Pin so CI and
-    # local format deterministically agree; bump deliberately + reformat.
-    "ruff==0.15.20",
     "mypy>=1.0",
 ]
 test = [
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t7-checks.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t7-checks.log
new file mode 100644
index 000000000..945153f67
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t7-checks.log
@@ -0,0 +1,21 @@
+== ruff pins in pyproject.toml (expect none) ==
+grep exit=1 (1 means none)
+== version-looking strings 0.15-0.19 in the four config places (expect none) ==
+git grep exit=1 (1 means none)
+== dev extra entries ==
+   Building superclaude @ file:///home/coder/workspaces/worktrees/IronClaude/issue-618
+      Built superclaude @ file:///home/coder/workspaces/worktrees/IronClaude/issue-618
+Uninstalled 1 package in 41ms
+Installed 1 package in 21ms
+['pytest-cov>=4.0.0', 'pytest-benchmark>=4.0.0', 'scipy>=1.10.0', 'mypy>=1.0']
+toml parses; required dev entries present
+rc=0
+== [tool.ruff.format] exclude identical to HEAD ==
+format table identical (12 lines)
+== pytest tests/cli/eval/ ==
+tests/cli/eval/test_tavily_eval_capability.py ...                        [ 98%]
+tests/cli/eval/test_validation_commands.py ..................            [100%]
+
+======================= 1350 passed, 4 skipped in 28.57s =======================
+pytest rc=0
+ruff module in venv: False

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
