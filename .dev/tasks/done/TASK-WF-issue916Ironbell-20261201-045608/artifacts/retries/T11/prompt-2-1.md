2fe4189b028f3f8dc5e88c68de4fd162db4d8d86
Review one task for spec compliance.

Task brief: 
Depends on: Task 10

Run `make sync-dev`, then `make verify-sync`, `make lint`, and `uv run pytest tests/skills/test_model_alias_policy.py tests/skills tests/agents tests/commands -q`. Stage `.dev/tasks` and the changed `src/`, `plugins/`, `tests/` and `docs/` files plus `.dev/issues/916/`; stage nothing under `.claude/`.

Acceptance criteria:
- T11.AC1: `make verify-sync` and `make lint` exit 0, and the pytest run reports zero failures.
- T11.AC2: `git diff --cached --name-only` lists no path starting with `.claude/` other than `.claude/settings.json`.
- T11.AC3: The changed agent files are exactly the 32 files of Tasks 2 to 6 under `src/superclaude/agents/` plus `plugins/superclaude/agents/implement-retry-adviser.md`, 33 in all.
Global constraints: 
- Only the 32 agents named in Tasks 2 to 6 change. The 12 `model: sonnet` agents, the 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, and every `effort:` line stay as they are.
- The line added is exactly `model: inherit`, placed as the last line of the agent's frontmatter, directly before the closing `---`. No undated native model id (for example `claude-sonnet-5-5`) appears in any file.
- Edit `src/superclaude/` and the one plugin copy named in Task 7 only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- The move of the 12 `sonnet` agents waits for issue 932 (role tier limits must not apply to models named in agent files); the owner answered this on 2026-11-28 and it is out of this plan.
Start sha: 2fe4189b028f3f8dc5e88c68de4fd162db4d8d86
Diff against the start snapshot: diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-gates.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-gates.log
new file mode 100644
index 000000000..2c08d29c8
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-gates.log
@@ -0,0 +1,22 @@
+$ make sync-dev
+   Agents:    49 files
+   Commands:  36 files
+   Hooks:     18 files
+   Templates: 52 files
+rc=0
+$ make verify-sync
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+rc=0
+$ make lint
+Running linter...
+uv run ruff check .
+All checks passed!
+rc=0
+$ uv run ruff format --check src/ tests/
+
+6 files would be reformatted, 1604 files already formatted
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest.log
new file mode 100644
index 000000000..74b590996
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest.log
@@ -0,0 +1,13 @@
+$ uv run pytest tests/skills/test_model_alias_policy.py tests/skills tests/agents tests/commands -q
+/home/coder/.local/share/uv/python/cpython-3.10-linux-x86_64-gnu/lib/python3.10/subprocess.py:526: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-444/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
+=========================== short test summary info ============================
+FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
+======= 1 failed, 3399 passed, 2 skipped, 2 xfailed in 215.90s (0:03:35) =======
+$ (the one failure) the machine-wide git ignore ~/.config/git/ignore:4 lists **/.claude/settings.local.json, so git add of that file in the test's temporary repo is refused
+$ XDG_CONFIG_HOME=/tmp/xdg-empty916 uv run pytest tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified -q
+
+============================== 1 passed in 0.61s ===============================
+$ same with the whole tests/skills/test_issue_orca_worktree.py file
+============================= 220 passed in 56.15s =============================
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest-clean-env.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest-clean-env.log
new file mode 100644
index 000000000..cad7fef5e
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest-clean-env.log
@@ -0,0 +1,4 @@
+$ XDG_CONFIG_HOME=/tmp/xdg-empty916 uv run pytest tests/skills/test_model_alias_policy.py tests/skills tests/agents tests/commands -q
+tests/commands/test_worktrees_command.py ............                    [100%]
+
+============ 3400 passed, 2 skipped, 2 xfailed in 213.53s (0:03:33) ============
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-extra-pytest.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-extra-pytest.log
new file mode 100644
index 000000000..d62a17a0d
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-extra-pytest.log
@@ -0,0 +1,5 @@
+$ uv run pytest tests/audit tests/troubleshoot tests/unit/test_cli_install.py -q
+    fixturefunc = resolve_fixture_function(fixturedef, request)
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+====================== 1595 passed, 2 warnings in 25.25s =======================
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-stage.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-stage.log
new file mode 100644
index 000000000..45806f0f8
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-stage.log
@@ -0,0 +1,9 @@
+$ git diff --cached --name-only | grep -E "^\.claude/" (expect none)
+rc=1
+$ git diff --cached --name-only -- src/superclaude/agents plugins/superclaude/agents | wc -l (expect 33)
+33
+$ git diff --cached --numstat -- src/superclaude/agents plugins/superclaude/agents (each 1 0)
+     33 1 0
+$ git diff --cached --name-only | grep -vE "^(src/superclaude/agents/|plugins/superclaude/agents/|\.dev/)"
+docs/reference/model-aliases.md
+tests/skills/test_model_alias_policy.py
Delta diff from the previous reviewed tree (empty on the first review): diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest-clean-env.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest-clean-env.log
new file mode 100644
index 000000000..cad7fef5e
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest-clean-env.log
@@ -0,0 +1,4 @@
+$ XDG_CONFIG_HOME=/tmp/xdg-empty916 uv run pytest tests/skills/test_model_alias_policy.py tests/skills tests/agents tests/commands -q
+tests/commands/test_worktrees_command.py ............                    [100%]
+
+============ 3400 passed, 2 skipped, 2 xfailed in 213.53s (0:03:33) ============
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T11.AC1 at=.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest.log:6 anchor="the pytest run reports zero failures" chk=amiss:y,false:n,harm:n,constraint:n family=ac1-pytest-failure fix=run the exact AC command in a clean environment (empty XDG_CONFIG_HOME) and record that run first=start origin=new: the recorded pytest run shows 1 failed; the cause is the machine-wide git ignore, not this diff
Saved-probe re-check hit locations (may be empty): ./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest-clean-env.log:4 (probe: failed)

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
