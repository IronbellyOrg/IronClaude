eb492d072c976c88cba4dfa8f71e4182746015a6
Review one task for spec compliance.

Task brief: ## Task 5: Add `--round` and the `settled` choice to the `adopt-create` and `adopt-mark` verbs in `cli.py`

Depends on: Task 4

Edit `src/superclaude/cli/issue_pipeline/cli.py`. Add an optional `--round` option (`click.IntRange(min=1)`, default none) to `adopt-create` (`adopt_create_command`, line 121) and to `adopt-mark` (`adopt_mark_command`, line 132), pass it to `approval_record.adopt_create` and `approval_record.adopt_mark` as the keyword `round`, and add `settled` to the `--state` choice of `adopt-mark` (line 130). Update the `--dispatch-id` help text ("Required for `started`", line 131) and the command docstring (line 135) to include `settled`. There is no `adopt-show` verb. `_row_facts` (line 707) is not changed. Add the new tests first, as CLI-runner cases in `tests/issue_pipeline/test_approval_record.py` that use a temporary approvals folder. This task is the runtime-entrypoint replay of the closure row: after the green run, copy `./artifacts/t5-red.log` and `./artifacts/t5-green.log` to `.dev/issues/1626/t5-red.log` and `.dev/issues/1626/t5-green.log`.

Acceptance criteria:
- A CLI-runner test shows `adopt-create` prints `round` 1 on the first call, `adopt-mark --state started --dispatch-id <id>` then `adopt-mark --state settled --dispatch-id <id>` succeed, and a second `adopt-create` prints `round` 2 with result `created`. The test also parses the JSON printed by `adopt-mark --state started` and `adopt-mark --state settled` and asserts `round` is 1 for round 1 and 2 for round 2 (and for the repeat settle's `already` output), not only the exit status (V2-2).
- A CLI-runner test shows `--round 0` is a usage error, `--round 3` with only round 1 settled exits with the closed word `refused:bad-round` for `adopt-create`, and `adopt-mark --round 3` with only round 1 present exits `refused:bad-round`.
- The `--dispatch-id` help text and the command docstring name `settled`.
- Existing CLI tests in `tests/issue_pipeline/test_approval_record.py`, `tests/issue_pipeline/test_publish_ok.py` (`test_existing_verbs_are_untouched`) and `tests/issue_pipeline/test_stage_status.py` stay green.
- Red and green logs `./artifacts/t5-red.log` and `./artifacts/t5-green.log` exist, and both are copied to `.dev/issues/1626/`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/cli.py:121

Acceptance criterion ids (in source order):
T5.AC1: A CLI-runner test shows `adopt-create` prints `round` 1 on the first call, `adopt-mark --state started --dispatch-id <id>` then `adopt-mark --state settled --dispatch-id <id>` succeed, and a second `adopt-create` prints `round` 2 with result `created`. The test also parses the JSON printed by `adopt-mark --state started` and `adopt-mark --state settled` and asserts `round` is 1 for round 1 and 2 for round 2 (and for the repeat settle's `already` output), not only the exit status (V2-2).
T5.AC2: A CLI-runner test shows `--round 0` is a usage error, `--round 3` with only round 1 settled exits with the closed word `refused:bad-round` for `adopt-create`, and `adopt-mark --round 3` with only round 1 present exits `refused:bad-round`.
T5.AC3: The `--dispatch-id` help text and the command docstring name `settled`.
T5.AC4: Existing CLI tests in `tests/issue_pipeline/test_approval_record.py`, `tests/issue_pipeline/test_publish_ok.py` (`test_existing_verbs_are_untouched`) and `tests/issue_pipeline/test_stage_status.py` stay green.
T5.AC5: Red and green logs `./artifacts/t5-red.log` and `./artifacts/t5-green.log` exist, and both are copied to `.dev/issues/1626/`.
T5.AC6: Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/cli.py:121
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: eb492d072c976c88cba4dfa8f71e4182746015a6
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 1dd8186d3..5c3d8e1c9 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -114,28 +114,54 @@ def init_command(approvals_dir: str) -> None:
     click.echo("ok")
 
 
+_ROUND = click.option(
+    "--round",
+    "round_number",
+    type=click.IntRange(min=1),
+    default=None,
+    help="The round to name; with none, the latest round (adopt-mark) or the next one (adopt-create).",
+)
+
+
 @issue_pipeline_group.command("adopt-create")
 @_DIR
 @_ISSUE
 @_STAGE
-def adopt_create_command(approvals_dir: str, issue: int, stage: str) -> None:
-    """Reserve (issue, stage); only a `created` result may start a worker."""
-    _run_record(lambda: approval_record.adopt_create(approvals_dir, issue, stage))
+@_ROUND
+def adopt_create_command(
+    approvals_dir: str, issue: int, stage: str, round_number: int | None
+) -> None:
+    """Reserve a round of (issue, stage); only a `created` result may start a worker."""
+    _run_record(
+        lambda: approval_record.adopt_create(
+            approvals_dir, issue, stage, round=round_number
+        )
+    )
 
 
 @issue_pipeline_group.command("adopt-mark")
 @_DIR
 @_ISSUE
 @_STAGE
-@click.option("--state", type=click.Choice(["started", "uncertain"]), required=True)
-@click.option("--dispatch-id", default=None, help="Required for `started`.")
+@click.option(
+    "--state", type=click.Choice(["started", "uncertain", "settled"]), required=True
+)
+@click.option(
+    "--dispatch-id", default=None, help="Required for `started` and `settled`."
+)
+@_ROUND
 def adopt_mark_command(
-    approvals_dir: str, issue: int, stage: str, state: str, dispatch_id: str | None
+    approvals_dir: str,
+    issue: int,
+    stage: str,
+    state: str,
+    dispatch_id: str | None,
+    round_number: int | None,
 ) -> None:
-    """Mark the adoption row `started` (with the Dispatch id) or `uncertain`."""
+    """Mark the adoption row `started` (with the Dispatch id), `uncertain` or `settled` (with the same Dispatch id)."""
     _run_record(
         lambda: approval_record.adopt_mark(
-            approvals_dir, issue, stage, state, dispatch_id
+            approvals_dir, issue, stage, state, dispatch_id, round=round_number
         )
     )
 
diff --git a/tests/issue_pipeline/test_approval_record.py b/tests/issue_pipeline/test_approval_record.py
index d57b7bfdb..aa83a3c68 100644
--- a/tests/issue_pipeline/test_approval_record.py
+++ b/tests/issue_pipeline/test_approval_record.py
@@ -1129,3 +1129,112 @@ def test_a_round_1_only_folder_creates_and_shows_as_today(adir: Path) -> None:
     ar.adopt_create(adir, 5, "plan", T)
     assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T)) == "uncertain-launch"
     assert ar.adopt_show(adir, 5, "plan")["state"] == "reserved"
+
+
+# --- issue 1626 Task 5: --round and the settled choice on the adopt verbs ----------------------
+
+
+def _cli(*args: str):
+    return CliRunner().invoke(issue_pipeline_group, list(args))
+
+
+def _cli_json(*args: str) -> dict:
+    result = _cli(*args)
+    assert result.exit_code == 0, result.output
+    return json.loads(result.output)
+
+
+def test_the_cli_walks_round_1_then_round_2_and_prints_the_round(adir: Path) -> None:
+    base = [str(adir), "--issue", "5"]
+    first = _cli_json("adopt-create", *base)
+    assert (first["result"], first["round"]) == ("created", 1)
+    started = _cli_json(
+        "adopt-mark", *base, "--state", "started", "--dispatch-id", "ctx_1"
+    )
+    assert (started["result"], started["round"]) == ("marked", 1)
+    settled = _cli_json(
+        "adopt-mark", *base, "--state", "settled", "--dispatch-id", "ctx_1"
+    )
+    assert (settled["result"], settled["round"], settled["row"]["state"]) == (
+        "marked",
+        1,
+        "settled",
+    )
+    repeat = _cli_json(
+        "adopt-mark", *base, "--state", "settled", "--dispatch-id", "ctx_1"
+    )
+    assert (repeat["result"], repeat["round"]) == ("already", 1)
+    second = _cli_json("adopt-create", *base)
+    assert (second["result"], second["round"]) == ("created", 2)
+    started_2 = _cli_json(
+        "adopt-mark", *base, "--state", "started", "--dispatch-id", "ctx_2"
+    )
+    assert (started_2["result"], started_2["round"]) == ("marked", 2)
+    settled_2 = _cli_json(
+        "adopt-mark", *base, "--state", "settled", "--dispatch-id", "ctx_2"
+    )
+    assert (settled_2["result"], settled_2["round"]) == ("marked", 2)
+    repeat_2 = _cli_json(
+        "adopt-mark", *base, "--state", "settled", "--dispatch-id", "ctx_2"
+    )
+    assert (repeat_2["result"], repeat_2["round"]) == ("already", 2)
+    # an explicit --round reaches the helper on both verbs
+    one = _cli_json(
+        "adopt-mark",
+        *base,
+        "--state",
+        "settled",
+        "--dispatch-id",
+        "ctx_1",
+        "--round",
+        "1",
+    )
+    assert (one["result"], one["round"]) == ("already", 1)
+    third = _cli_json("adopt-create", *base, "--round", "3")
+    assert (third["result"], third["round"]) == ("created", 3)
+
+
+def test_round_0_is_a_usage_error_on_both_verbs(adir: Path) -> None:
+    base = [str(adir), "--issue", "5"]
+    for verb, extra in (
+        ("adopt-create", []),
+        ("adopt-mark", ["--state", "uncertain"]),
+    ):
+        result = _cli(verb, *base, *extra, "--round", "0")
+        assert result.exit_code == 2 and "round" in result.output
+
+
+def test_a_round_beyond_the_latest_exits_with_the_closed_word_bad_round(
+    adir: Path,
+) -> None:
+    base = [str(adir), "--issue", "5"]
+    _cli_json("adopt-create", *base)
+    _cli_json("adopt-mark", *base, "--state", "started", "--dispatch-id", "ctx_1")
+    _cli_json("adopt-mark", *base, "--state", "settled", "--dispatch-id", "ctx_1")
+    created = _cli("adopt-create", *base, "--round", "3")
+    assert (created.exit_code, created.output.strip()) == (1, "refused:bad-round")
+    marked = _cli(
+        "adopt-mark",
+        *base,
+        "--state",
+        "settled",
+        "--dispatch-id",
+        "ctx_1",
+        "--round",
+        "3",
+    )
+    assert (marked.exit_code, marked.output.strip()) == (1, "refused:bad-round")
+    # an explicit --round 1 on the settled round 1 is the closed already-started
+    again = _cli("adopt-create", *base, "--round", "1")
+    assert (again.exit_code, again.output.strip()) == (1, "refused:already-started")
+    assert sorted(os.listdir(adir)) == ["adoption-5-plan.json", "lock"]
+
+
+def test_the_state_choice_offers_settled_and_the_help_names_it(adir: Path) -> None:
+    helped = _cli("adopt-mark", "--help")
+    assert helped.exit_code == 0
+    assert "settled" in helped.output
+    assert "--round" in helped.output
+    assert "--round" in _cli("adopt-create", "--help").output
+    bad = _cli("adopt-mark", str(adir), "--issue", "5", "--state", "bogus")
+    assert bad.exit_code == 2

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b): the verbs call the helper functions adopt_create and adopt_mark of the approval record module with the new keyword round (Task 4 and Task 3, already done); _run_record (src/superclaude/cli/issue_pipeline/cli.py:44-54) prints the result as it is, so adopt-create and adopt-mark now print a top-level round; _row_facts (cli.py:714) is not changed and stage-status keeps printing only the state. The copies of the red and green logs required by the last AC are at /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/issues/1626/t5-red.log and t5-green.log (outside the diff paths). Existing CLI tests in the approval record test module, test_publish_ok.py (test_existing_verbs_are_untouched) and test_stage_status.py pass: all of tests/issue_pipeline passes (t5-green.log).
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t5-red.log and t5-green.log (a green-only task has only the green log) in the same folder.
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
