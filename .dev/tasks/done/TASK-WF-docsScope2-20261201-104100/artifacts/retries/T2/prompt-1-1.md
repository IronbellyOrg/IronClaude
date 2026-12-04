b92e94c9a125fcedef2cd0723c23fac42ef19422
Review one task for spec compliance.

Task brief: 
In `tests/skills/test_model_alias_policy.py`, change `test_cleanup_audit_docs_match_the_audit_scanner_pin` (it asserts `audit-scanner` names `claude-gw-tier1b`, then lists the files under `src/superclaude/skills/sc-cleanup-audit-protocol` plus `src/superclaude/commands/cleanup-audit.md` that contain "Haiku") so that it also fails for any of those files that contains "Sonnet". Keep the function name and the `audit-scanner` assertion, update the docstring so it says the cleanup-audit docs name neither Haiku nor Sonnet because the audit agents' model is set in their agent files, and keep the failure message naming the files. Write the check so a failure names each offending file (a list of relative paths, as the test does today).

Acceptance criteria:
- T2.AC1: Before Task 3 runs, `test_cleanup_audit_docs_match_the_audit_scanner_pin` fails and the failure lists exactly `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md` and `src/superclaude/commands/cleanup-audit.md`; the failing run is saved in `./artifacts/t2-red.log`.
- T2.AC2: Every other test in `tests/skills/test_model_alias_policy.py` still passes in the same run (only that one test fails).
- T2.AC3: `uv run --with ruff==0.15.20 ruff format --check tests/skills/test_model_alias_policy.py` and `uv run --with ruff==0.15.20 ruff check tests/skills/test_model_alias_policy.py` pass, and `make lint` passes.
Global constraints: 
- Edit only: `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`, `src/superclaude/commands/cleanup-audit.md`, `tests/skills/test_model_alias_policy.py`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, and `.dev/issues/916/` for evidence. The only other copies of these texts are the gitignored `.claude/` mirror (refreshed by `make sync-dev`) and an installed copy under `.venv/`, which is never edited; Task 1 records a search of `plugins/superclaude` for the three texts before any edit.
- Do not touch any file under `src/superclaude/agents/` or `plugins/superclaude/`, any `model:`, `effort:`, `tools:` or `permissionMode:` line, or `src/superclaude/skills/sc-reflect-protocol/SKILL.md`.
- No picker id (for example `claude-gw-tier1b`) and no undated native model id (for example `claude-sonnet-5-5`) is written into the cleanup-audit files or the developer guide. For the cleanup-audit files `test_tier_ids_appear_only_in_allowed_paths` enforces this (they sit under `src/superclaude/skills` and `src/superclaude/commands`). It does not scan `docs/`, so for the developer guide Task 4 carries its own search.
- This branch is `clayphi/issue-916-docs`, local only. Nothing is pushed, no pull request is opened and nothing is merged until pull request 1020 is merged; the branch `clayphi/issue-916-tiers` is not modified.
- This plan's run does not commit. `/sc:implement` archives the package after the last task and does not commit unless `--commit-tasks` is typed (the repository copy of the skill has that flag, the installed copy in the user's home folder does not). The agent commits afterwards on `clayphi/issue-916-docs`, staging `.dev/tasks`, the six edited files and `.dev/issues/916` and nothing under `.claude/` except `.claude/settings.json`, and pushes nothing.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run --with ruff==0.15.20 pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason that has nothing to do with this change, and `.venv` has no `ruff` module for tests that call `python -m ruff`. `pyproject.toml` pins `ruff==0.15.20` because format output changes between versions; the `ruff` on the path is a different version, so every ruff command of this plan is `uv run --with ruff==0.15.20 ruff ...`.
- A search for covering tests always carries `--include='*.py'`, so a `.json` fixture or a `.pyc` file is never passed to pytest (pytest exits with code 4 on a path it cannot collect).
- Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` writes there and `make verify-sync` must pass.
Start sha: b92e94c9a125fcedef2cd0723c23fac42ef19422
Diff against the start snapshot: diff --git a/tests/skills/test_model_alias_policy.py b/tests/skills/test_model_alias_policy.py
index 18b6e18d9..c12eb5efe 100644
--- a/tests/skills/test_model_alias_policy.py
+++ b/tests/skills/test_model_alias_policy.py
@@ -344,13 +344,21 @@ def test_issue_chains_use_the_default_brainstorm_models() -> None:
 
 
 def test_cleanup_audit_docs_match_the_audit_scanner_pin() -> None:
-    """audit-scanner names tier 1b, so the cleanup-audit docs do not say Haiku."""
+    """audit-scanner names tier 1b, so the cleanup-audit docs name neither Haiku nor Sonnet.
+
+    The audit agents' model is set in their agent files, so the docs do not repeat it.
+    """
     assert _frontmatter_model(SRC / "agents/audit-scanner.md") == "claude-gw-tier1b"
     files = [
         *sorted((SRC / "skills/sc-cleanup-audit-protocol").rglob("*.md")),
         SRC / "commands/cleanup-audit.md",
     ]
-    assert [_rel(p) for p in files if "Haiku" in p.read_text(encoding="utf-8")] == []
+    named = [
+        _rel(p)
+        for p in files
+        if any(model in p.read_text(encoding="utf-8") for model in ("Haiku", "Sonnet"))
+    ]
+    assert named == [], f"cleanup-audit docs that name a model: {named}"
 
 
 RETRY_REFS = (
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t2-red.log b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t2-red.log
new file mode 100644
index 000000000..cb85228b9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t2-red.log
@@ -0,0 +1,25 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-916
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 178 items
+
+tests/skills/test_model_alias_policy.py .................F.............. [ 17%]
+........................................................................ [ 58%]
+........................................................................ [ 98%]
+..                                                                       [100%]
+
+=================================== FAILURES ===================================
+_____________ test_cleanup_audit_docs_match_the_audit_scanner_pin ______________
+tests/skills/test_model_alias_policy.py:361: in test_cleanup_audit_docs_match_the_audit_scanner_pin
+    assert named == [], f"cleanup-audit docs that name a model: {named}"
+E   AssertionError: cleanup-audit docs that name a model: ['src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md', 'src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md', 'src/superclaude/commands/cleanup-audit.md']
+E   assert ['src/supercl...nup-audit.md'] == []
+E     
+E     Left contains 3 more items, first extra item: 'src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md'
+E     Use -v to get more diff
+=========================== short test summary info ============================
+FAILED tests/skills/test_model_alias_policy.py::test_cleanup_audit_docs_match_the_audit_scanner_pin
+======================== 1 failed, 177 passed in 2.45s =========================
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t2-ruff.log b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t2-ruff.log
new file mode 100644
index 000000000..d92f86dae
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t2-ruff.log
@@ -0,0 +1,4 @@
+uv run --with ruff==0.15.20 ruff format --check tests/skills/test_model_alias_policy.py:
+1 file already formatted
+uv run --with ruff==0.15.20 ruff check tests/skills/test_model_alias_policy.py:
+All checks passed!
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t2-lint.log b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t2-lint.log
new file mode 100644
index 000000000..4d6acb4ef
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t2-lint.log
@@ -0,0 +1,4 @@
+  ✅ PASS — architecture policy compliant (4 warning(s))
+Running linter...
+uv run ruff check .
+All checks passed!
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
