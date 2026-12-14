2c98165133304a3a619f8bddbd3996632917cad8
Review one task for spec compliance.

Task brief: ## Task 9: Print the replay warning sentences in the status text

Depends on: Task 7

In `src/superclaude/cli/issue_watch/cli.py` (the retry listing at lines 191 to 209, where `shlex.join(item['argv'])` is echoed) add four sentences after the argv line, only for an entry that prints a replay argv: run it on the host that launched, as the same user; wait until the first session has settled; check the session list first, because an id the host never saw starts a new session; the automatic path's approval and stage re-checks are not applied to a hand replay. The `--json` report from `status_report` (`src/superclaude/cli/issue_watch/cycle.py:2366`) gets no new key. Tests go in `tests/issue_watch/test_cli.py`, which has the helper `retry_argv(orca, n, cwd, op)` at line 248 and `_retryable` at line 1423.

Acceptance criteria:
T9.AC1: A `status` test for a timed-out entry that holds a saved id prints the argv with that id, `retry_state` `not_possible` with reason `gate_closed`, and each of the four sentences once.
T9.AC2: An entry that prints no argv (`(no claim prompt was recorded for this launch)`) and a `closed` entry print none of the four sentences, and `status --json` output is byte-identical to before.
T9.AC3: `uv run pytest tests/issue_watch/test_cli.py -q` is green.
Global constraints: ## Constraints

- Scope: Component B of the source design (its Stage 3, the build), its documentation changes (section 3.7) and the written procedure for the post-build smoke. Component A (the live-test harness) and Stage 2 (the owner's ruling `build`) are already delivered: the harness and evidence are in `.dev/issues/1062/live-test/`, and the three PASS rows and the `Ruling:` line are in `docs/designs/issue-watcher-live-test.md`. No task edits those files except the additive lines of Task 10 and the record entry and heading rename of Task 11.
- `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False and `tests/issue_watch/test_auto_retry_gate.py` stays unedited and green.
- No config key, environment switch or toggle is added. `src/superclaude/cli/issue_watch/defaults.py` is not changed, `SCHEMA_VERSION` in `record.py` stays 3, and no reason is added to the closed audit reason table (`launch_unknown` already covers every `unknown` branch).
- Module boundaries stay as `tests/issue_watch/test_module_boundaries.py` has them: `launch.py` imports only `runner` and `_ORCA_CLIS` from `superclaude.cli.install_user_setup` besides the standard library, and `record.py` imports from `predicates` only.
- Python work uses `uv run` only (`uv run pytest tests/issue_watch -q`) and `make lint`. Each task writes its failing test first and ends with the suite green, except that Task 7 states when the suite turns green.
- A client-made operation id is observed behaviour with source support, not a promised Orca contract. The plan holds the post-build smoke as the last task (Task 11), which starts only after a run approval given in chat; no other task starts a real Orca session or touches the production cron. Task 10 writes its procedure only.
- Revert units: Tasks 1 and 2 revert alone. Tasks 3 and 4 revert together. Tasks 5 to 9 are one revert unit, because reverting only the launcher would leave saved ids that were never sent and `status` would print a replay for them.
Start sha: 2c98165133304a3a619f8bddbd3996632917cad8
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/cli.py b/src/superclaude/cli/issue_watch/cli.py
index a7083952b..6a4802e39 100644
--- a/src/superclaude/cli/issue_watch/cli.py
+++ b/src/superclaude/cli/issue_watch/cli.py
@@ -207,6 +207,16 @@ def _print_status(report: dict) -> None:
             click.echo("    (no claim prompt was recorded for this launch)")
         else:
             click.echo(f"    {shlex.join(item['argv'])}")
+            click.echo("    run it on the host that launched, as the same user")
+            click.echo("    wait until the first session has settled")
+            click.echo(
+                "    check the session list first: an id the host never saw"
+                " starts a new session"
+            )
+            click.echo(
+                "    the automatic path's approval and stage re-checks are not"
+                " applied to a hand replay"
+            )
 
 
 @issue_watch_group.command("status")
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index 893d64895..e397cd6b5 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -1312,9 +1312,11 @@ def test_status_text_lists_stale_entries_and_the_retry_commands(
         f"  issue 5: run from {_CWD}\n"
         "    retry not_possible (retry_id_unusable)\n"
         f"    {shlex.join(retry_argv('orca-ide', 5, _CWD, 'op:5.abc'))}\n"
-        f"  issue 8: run from {_CWD}\n"
+        + "".join(_REPLAY_SENTENCES)
+        + f"  issue 8: run from {_CWD}\n"
         "    retry not_possible (retry_id_unusable)\n"
         f"    {shlex.join(retry_argv('orca-ide', 8, _CWD, 'op-8'))}\n"
+        + "".join(_REPLAY_SENTENCES)
     )
 
 
@@ -1585,6 +1587,92 @@ def test_status_text_for_a_closed_retry_says_closed_and_to_inspect_first(
     assert "--retry-launch" not in result.output
 
 
+_REPLAY_SENTENCES = (
+    "    run it on the host that launched, as the same user\n",
+    "    wait until the first session has settled\n",
+    "    check the session list first: an id the host never saw starts a new session\n",
+    "    the automatic path's approval and stage re-checks are not applied to a hand"
+    " replay\n",
+)
+
+
+def test_status_text_for_a_timed_out_entry_with_a_saved_id_prints_the_replay_sentences(
+    tmp_path, config, config_file, fixed_clock, monkeypatch
+):
+    """Issue 1062 FR-20: the argv, then each of the four sentences exactly once."""
+    seed_store(
+        config, last_completed=NOW - timedelta(seconds=60), entries=(_retryable(),)
+    )
+    set_path(monkeypatch, tmp_path, "orca-ide")
+    result = run_readonly(tmp_path, "status", "--config", str(config_file))
+    assert result.exit_code == 0, result.output
+    argv_line = f"    {shlex.join(retry_argv('orca-ide', 9, _CWD, _ORCA_ID))}\n"
+    assert _ORCA_ID in argv_line
+    assert "    retry not_possible (gate_closed)\n" in result.output
+    assert result.output.count(argv_line) == 1
+    for sentence in _REPLAY_SENTENCES:
+        assert result.output.count(sentence) == 1
+    assert result.output.endswith(argv_line + "".join(_REPLAY_SENTENCES))
+
+
+def test_status_text_for_an_entry_with_no_argv_prints_no_replay_sentence(
+    tmp_path, config, config_file, fixed_clock, monkeypatch
+):
+    seed_store(
+        config,
+        last_completed=NOW - timedelta(seconds=60),
+        entries=(_retryable(launch_prompt=None),),
+    )
+    set_path(monkeypatch, tmp_path, "orca-ide")
+    result = run_readonly(tmp_path, "status", "--config", str(config_file))
+    assert result.exit_code == 0, result.output
+    assert "(no claim prompt was recorded for this launch)" in result.output
+    for sentence in _REPLAY_SENTENCES:
+        assert sentence.strip() not in result.output
+
+
+def test_status_text_for_a_closed_entry_prints_no_replay_sentence(
+    tmp_path, config, config_file, fixed_clock, monkeypatch
+):
+    seed_store(
+        config,
+        last_completed=NOW - timedelta(seconds=60),
+        entries=(_retryable(retry_at=NOW, last_reason="retry_started"),),
+    )
+    set_path(monkeypatch, tmp_path, "orca-ide")
+    result = run_readonly(tmp_path, "status", "--config", str(config_file))
+    assert result.exit_code == 0, result.output
+    for sentence in _REPLAY_SENTENCES:
+        assert sentence.strip() not in result.output
+
+
+def test_status_json_for_a_timed_out_entry_is_the_report_with_no_sentence(
+    tmp_path, config, config_file, fixed_clock, monkeypatch
+):
+    """The sentences are text only: ``--json`` is the report, byte for byte."""
+    seed_store(
+        config, last_completed=NOW - timedelta(seconds=60), entries=(_retryable(),)
+    )
+    set_path(monkeypatch, tmp_path, "orca-ide")
+    result = run_readonly(tmp_path, "status", "--json", "--config", str(config_file))
+    assert result.exit_code == 0, result.output
+    report = cycle.status_report(
+        record.FileStore(config.state_dir), audit.AuditLog(config.state_dir), NOW
+    )
+    assert result.output == json.dumps(report, indent=2, sort_keys=True) + "\n"
+    assert set(report["retry"][0]) == {
+        "issue",
+        "operation_id",
+        "cwd",
+        "argv",
+        "retry_state",
+        "retry_at",
+        "retry_reason",
+    }
+    for sentence in _REPLAY_SENTENCES:
+        assert sentence.strip() not in result.output
+
+
 @pytest.mark.parametrize(("age", "code"), [(100, 0), (900, 0), (901, 1), (1000, 1)])
 def test_status_exit_code_follows_the_age_of_the_last_completed_cycle(
     tmp_path, config, config_file, fixed_clock, age, code

Codegraph context
index_state: fresh
checked_at: 2026-12-11T18:31:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1062
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1062
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor, word-boundary search of src/ and tests/ for each changed symbol; files in the touched set are left out):
- symbol _print_status:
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
