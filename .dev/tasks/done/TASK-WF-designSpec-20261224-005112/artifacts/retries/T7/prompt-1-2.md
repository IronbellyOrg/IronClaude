1167b41196e6de78f3c4de40e20a7e1995619ecd
Review one task for spec compliance.

Task brief: ## Task 7: Report the sweep as unhealthy when a config is refused

Implement `./source.md` section 3.7: `_report` in `cli.py` and `_enabled` in `dispatch.py`. Today `_report` judges health from child runs only, so a sweep that skips a refused config still says `sweep: clean`.

Covers: REQ-1715002

Acceptance criteria:
- T7.AC1: A sweep that skips a config as `config_invalid` or `config_unreadable` ends with `sweep: unhealthy (a config was refused)` and exit 1, also when the same sweep is waiting on a rate limit.
- T7.AC2: A JSON config with no `enabled` key is skipped `not_enabled`, not `config_unreadable`, and keeps the sweep healthy.
- T7.AC3: A sweep error is still reported first. `not_enabled` and the eligibility skips (for example `no_project` and `foreign_owner`) stay healthy, and a failed child still gives the existing unhealthy line.
- T7.AC4: `uv run pytest tests/issue_watch` passes, with new tests in `test_cli.py` or `test_dispatch.py` for these rules.
- T7.AC5: Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:583
Global constraints: ## Constraints

- This plan is pull request 1 only. Do not delete, edit or move anything in `.github/issue-watch-approvers/`, `.github/CODEOWNERS`, `tests/issue_watch/test_approvers_repo_files.py`, `scripts/staging_parity.py`, the `release-pieces.json` data file, or the list reader (`github.read_approvers_source`, the saved copy `approvers-cache.json`). Deleting the three approver list files and then the reader are later pull requests with their own plans, after people have upgraded every computer.
- The pull request refers to issue 1715 without closing it: removing the existing entries, half of the fourth acceptance criterion, stays open until the later pull requests.
- Add no per-project file or entry anywhere in this repository. The two organization names are the only names added.
- Add no new setting, GitHub call, permission, saved file or audit reason. Do not change `predicates.verdict`. Keep the audit words `approvers_commit`, `approvers_age_s` and `approvers_stale`.
- Unreadable data approves nobody.
- The owner accepted on 2026-12-24 that this work touches files outside the issue's allowed paths and passes 600 changed lines.
- Tests make no live GitHub call. Extend existing test files; add none.
- In the task text, "the retired source" means an `approvers_source` whose repository is `IronbellyOrg/IronClaude` (compared ignoring case) and whose branch is exactly `integration`. "Roles only" means a loaded config with neither a local `approvers_file` nor an `approvers_source`. Paths given without a folder are under `src/superclaude/cli/issue_watch/`.
Start sha: 1167b41196e6de78f3c4de40e20a7e1995619ecd
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/cli.py b/src/superclaude/cli/issue_watch/cli.py
index b126489e6..e14717e90 100644
--- a/src/superclaude/cli/issue_watch/cli.py
+++ b/src/superclaude/cli/issue_watch/cli.py
@@ -571,8 +571,15 @@ def _report(result: dispatch.SweepResult, dry_run: bool) -> tuple[list[str], int
     unhealthy = any(
         c.killed or c.exit_code not in _CHILD_OK_EXITS for c in result.children
     )
+    # a config that is refused stays refused until a person fixes it
+    refused = any(
+        s.reason in ("config_invalid", "config_unreadable") for s in result.skipped
+    )
     if not result.ok:
         overall, code = f"sweep: error {result.error}", _EXIT_UNHEALTHY
+    elif refused:
+        overall = "sweep: unhealthy (a config was refused)"
+        code = _EXIT_UNHEALTHY
     elif result.waiting_until is not None:
         overall = f"sweep: waiting until {cycle.format_utc(result.waiting_until)}"
         code = 0
diff --git a/src/superclaude/cli/issue_watch/dispatch.py b/src/superclaude/cli/issue_watch/dispatch.py
index db89bf15d..6ebbb4ed4 100644
--- a/src/superclaude/cli/issue_watch/dispatch.py
+++ b/src/superclaude/cli/issue_watch/dispatch.py
@@ -212,7 +212,8 @@ def _enabled(path: Path) -> bool | None:
         raw = json.loads(path.read_bytes())
     except (OSError, ValueError, RecursionError):
         return None
-    return raw.get("enabled") if isinstance(raw, dict) else None
+    # a config with no key is valid and off (cycle.load_config), not unreadable
+    return raw.get("enabled", False) if isinstance(raw, dict) else None
 
 
 def _owner_left_out(config_path: Path, defaults: Defaults) -> bool:
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index 6a18160ff..0eb927c83 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -3337,3 +3337,53 @@ def test_the_evidence_warning_ignores_the_forced_on_roles_of_the_roles_flag(
     result = _check(tmp_path, config_file, "--roles")
     assert result.exit_code == 0, result.output
     assert "warning: no_approver_evidence" in result.output.splitlines()
+
+
+# -- a refused config is loud (issue 1715) -----------------------------------------
+
+
+@pytest.mark.parametrize("waiting", [False, True])
+@pytest.mark.parametrize("reason", ["config_invalid", "config_unreadable"])
+def test_run_all_is_unhealthy_when_a_config_is_refused(
+    run_all, reason, waiting
+) -> None:
+    from superclaude.cli.issue_watch import dispatch
+
+    invoke, _ = run_all
+    res = invoke(
+        result=dispatch.SweepResult(
+            ok=True,
+            skipped=(dispatch.Skipped("B", reason),),
+            waiting_until=datetime(2026, 12, 24, tzinfo=timezone.utc)
+            if waiting
+            else None,
+        )
+    )
+    assert res.exit_code == 1, res.output
+    assert res.output.strip().endswith("sweep: unhealthy (a config was refused)")
+
+
+@pytest.mark.parametrize("reason", ["not_enabled", "no_project", "foreign_owner"])
+def test_run_all_stays_clean_for_a_skip_that_is_not_a_refusal(run_all, reason) -> None:
+    from superclaude.cli.issue_watch import dispatch
+
+    invoke, _ = run_all
+    res = invoke(
+        result=dispatch.SweepResult(ok=True, skipped=(dispatch.Skipped("B", reason),))
+    )
+    assert res.exit_code == 0 and res.output.strip().endswith("sweep: clean")
+
+
+def test_run_all_reports_a_sweep_error_before_a_refused_config(run_all) -> None:
+    from superclaude.cli.issue_watch import dispatch
+
+    invoke, _ = run_all
+    res = invoke(
+        result=dispatch.SweepResult(
+            ok=False,
+            error="list_failed",
+            skipped=(dispatch.Skipped("B", "config_invalid"),),
+        )
+    )
+    assert res.exit_code == 1
+    assert res.output.strip().endswith("sweep: error list_failed")
diff --git a/tests/issue_watch/test_dispatch.py b/tests/issue_watch/test_dispatch.py
index 301bdff6b..f899633f1 100644
--- a/tests/issue_watch/test_dispatch.py
+++ b/tests/issue_watch/test_dispatch.py
@@ -1004,3 +1004,14 @@ def test_a_new_project_is_generated_checked_enabled_and_run(tmp_path, org) -> No
         (config.state_dir / "first-run.txt").read_text().startswith("first-run: passed")
     )
     assert world.started() == ["Brandnew"]
+
+
+def test_a_config_with_no_enabled_key_is_off_not_unreadable(world) -> None:
+    prepare(world)
+    path = world.config("Beta")
+    data = json.loads(path.read_text())
+    del data["enabled"]
+    path.write_text(json.dumps(data))
+    out = sweep(world)
+    assert [(s.name, s.reason) for s in out.skipped] == [("Beta", "not_enabled")]
+    assert world.started() == ["Alpha", "Gamma"]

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
