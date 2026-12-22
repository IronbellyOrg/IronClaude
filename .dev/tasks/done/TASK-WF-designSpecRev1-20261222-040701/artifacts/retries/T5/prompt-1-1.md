2c24a93daa3ffc11e84f1b1c594ffc2b9f084627
Review one task for spec compliance.

Task brief: ## Task 5: Replace the pre-commit ruff hook with a local hook that calls the launcher

Depends on: Task 2

In `.pre-commit-config.yaml`, replace lines 126 to 134 (the comment that says `rev` must equal the pyproject pin and names the missing `quick-check.yml`, the `astral-sh/ruff-pre-commit` repository entry, `rev: v0.15.20`, hook `ruff-format`, `files: '^(src|tests)/'`) with exactly this block, at the same indentation as its neighbours:

```yaml
  # ruff version comes from .ruff-version via scripts/ruff.sh (the only place a version is named).
  - repo: local
    hooks:
      - id: ruff-format
        name: ruff format (.ruff-version)
        entry: scripts/ruff.sh
        args: [format, --force-exclude]
        language: script
        files: '^(src|tests)/.*\.(py|pyi|md)$'
```

`pass_filenames` stays at its default so pre-commit appends the staged file names. `--force-exclude` is required: pre-commit passes file names explicitly, and without the flag ruff would reformat the six frozen eval scorers under `src/superclaude/cli/review/decide/eval/` that `pyproject.toml` lines 185 to 194 exclude. `language: script` matches the two existing local hooks (lines 144 and 145, 159 and 160) and needs the launcher to be executable. The hook pattern also matches Markdown, so this task runs the hook only on files that are formatted already; the run over every file belongs to the reformat task (Task 11).

Covers: REQ-618002

Acceptance criteria:
- `grep -nE 'ruff-pre-commit|quick-check|v0\.15' .pre-commit-config.yaml` prints nothing, and the file still parses: `uv run python -c "import yaml; yaml.safe_load(open('.pre-commit-config.yaml'))"` exits 0.
- `uvx pre-commit validate-config .pre-commit-config.yaml` exits 0 (`pre-commit` itself is not installed in this workspace, hence `uvx`).
- `uvx pre-commit run ruff-format --files tests/cli/eval/test_ban_import_rule.py` exits 0 and `git status --porcelain tests/cli/eval/test_ban_import_rule.py` prints nothing, so the hook runs the launcher and leaves a formatted file alone.
- `uvx pre-commit run ruff-format --files src/superclaude/cli/review/decide/eval/_proc.py` exits 0 and `git status --porcelain src/superclaude/cli/review/decide/eval/` prints nothing, so a frozen scorer passed by name is not touched.
- The other hooks of the file (shellcheck at lines 119 to 124, `block-claude-generated-mirrors`, `verify-bare-review-mirror-matches-src`) are unchanged.
- Start state: none, reads no runtime id at start: .pre-commit-config.yaml:126-134

AC ids (source order):
T5.AC1: `grep -nE 'ruff-pre-commit|quick-check|v0\.15' .pre-commit-config.yaml` prints nothing, and the file still parses: `uv run python -c "import yaml; yaml.safe_load(open('.pre-commit-config.yaml'))"` exits 0.
T5.AC2: `uvx pre-commit validate-config .pre-commit-config.yaml` exits 0 (`pre-commit` itself is not installed in this workspace, hence `uvx`).
T5.AC3: `uvx pre-commit run ruff-format --files tests/cli/eval/test_ban_import_rule.py` exits 0 and `git status --porcelain tests/cli/eval/test_ban_import_rule.py` prints nothing, so the hook runs the launcher and leaves a formatted file alone.
T5.AC4: `uvx pre-commit run ruff-format --files src/superclaude/cli/review/decide/eval/_proc.py` exits 0 and `git status --porcelain src/superclaude/cli/review/decide/eval/` prints nothing, so a frozen scorer passed by name is not touched.
T5.AC5: The other hooks of the file (shellcheck at lines 119 to 124, `block-claude-generated-mirrors`, `verify-bare-review-mirror-matches-src`) are unchanged.
T5.AC6: Start state: none, reads no runtime id at start: .pre-commit-config.yaml:126-134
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
Start sha: 2c24a93daa3ffc11e84f1b1c594ffc2b9f084627
Diff against the start snapshot: 
diff --git a/.pre-commit-config.yaml b/.pre-commit-config.yaml
index 688ed0a0f..fcf551470 100644
--- a/.pre-commit-config.yaml
+++ b/.pre-commit-config.yaml
@@ -123,15 +123,15 @@ repos:
         args: ['--severity=warning']
         exclude: '^tests/troubleshoot/fixtures/'
 
-  # Python formatting — mirrors the CI gate (`ruff format --check src/ tests/`
-  # in quick-check.yml and test.yml). `rev` MUST equal the `ruff==` pin in
-  # pyproject.toml: ruff's formatter output is version-sensitive, so a skewed
-  # hook would format differently from CI.
-  - repo: https://github.com/astral-sh/ruff-pre-commit
-    rev: v0.15.20
+  # ruff version comes from .ruff-version via scripts/ruff.sh (the only place a version is named).
+  - repo: local
     hooks:
       - id: ruff-format
-        files: '^(src|tests)/'
+        name: ruff format (.ruff-version)
+        entry: scripts/ruff.sh
+        args: [format, --force-exclude]
+        language: script
+        files: '^(src|tests)/.*\.(py|pyi|md)$'
 
   # AC11 / R-017 / T01.20 — source-of-truth discipline gate
   # Rejects generated `.claude/` mirrors on the commit path. Full mirror drift
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t5-checks.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t5-checks.log
new file mode 100644
index 000000000..a5e306127
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t5-checks.log
@@ -0,0 +1,21 @@
+== removed references (expect none) ==
+grep exit=1 (1 means none)
+== yaml parses ==
+yaml ok
+rc=0
+== validate-config ==
+rc=0
+== hook on a formatted test file ==
+ruff format (.ruff-version)..............................................Passed
+rc=0
+status of that file: []
+== hook on a frozen scorer passed by name ==
+ruff format (.ruff-version)..............................................Passed
+rc=0
+status of eval dir: []
+== other hooks unchanged (diff of the file outside the replaced block) ==
+ .pre-commit-config.yaml | 14 +++++++-------
+ 1 file changed, 7 insertions(+), 7 deletions(-)
+122:      - id: shellcheck
+142:      - id: block-claude-generated-mirrors
+157:      - id: verify-bare-review-mirror-matches-src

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
