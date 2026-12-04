de4e7eef8f1d35260a9897ce516f954c985165a8
Review one task for spec compliance.

Task brief: ## Task 8: Show the kept-copy label in both report formats and prove the sweep adds no write

Depends on: Task 6, Task 7

Check `src/superclaude/cli/sweep/report.py`: the `Source coverage` section prints `s.coverage` and `s.unscanned` in the text report (lines 305 to 319) and as the JSON keys `coverage` and `unscanned` (lines 915 to 917), and the row evidence prints the Task 7 kept-copy text. Edit `report.py` only if a label or reason from Tasks 5 to 7 is dropped or altered there (for example by `sanitize`); otherwise leave it unchanged and say so in the test docstring.

Extend `tests/sweep/test_report.py` with a case built through `classify_all` that shows, in the text report and in the JSON, the `read (kept copy)` source row, the kept-copy evidence on the finished row, a `kept copy refused:` reason on a refused row, both window coverage texts of Task 6, and the `NOTE_KEPT_CONFLICT` note on a conflict row. Extend `tests/sweep/test_readonly.py` (snapshot-diff tests that run `superclaude sweep run` through `CliRunner` with `patch_orca` and `patch_git`, fixtures in `tests/sweep/conftest.py`) with one run that takes the accepted-copy path, built with the Task 2 writer, and one that takes a refused-copy path, each asserting that `.dev/run-contracts/` is byte-identical before and after and that no file is created outside `.dev/sweeps/` (the reports the sweep already publishes there are the only writes, which is the reading of "writes no file" stated in the Constraints).

Acceptance criteria:
T8.AC1: The report test shows each label or reason above in both the text report and the JSON output.
T8.AC2: Both read-only runs leave every file under `.dev/run-contracts/` byte-identical and create no file outside `.dev/sweeps/`.
T8.AC3: `uv run pytest tests/sweep/ -q` passes.
Global constraints: - Scope is the six items of the source: the `contract keep` command with its receipt, the `--check` gate, the ignore rule, the sweep fallback with its trust checks, the coordinator rule text, and the live check on a new Run. Not in scope: recovering the 194 contracts already lost on the measured Run (those rows stay "could not determine"), and reading removed worktrees' transcripts as a second proof.
- Route: this plan was built through `/sc:workflow` from the issue summary. The summary's own route line names `/sc:design`, and the saved issue names `/sc:workflow`; no design document exists, so every design choice is stated inside a task, and the owner decisions below are listed for confirmation.
- Reading of "the sweep writes no file": the sweep writes no file except the reports it already publishes under `.dev/sweeps/` (the report, its JSON pair, `latest.json` and the history trim), and the new fallback writes nothing. The issue's acceptance wording is literally unmeetable by any sweep run, so this is the plan's reading and is flagged for the owner.
- The sweep stays read-only apart from that publication. New string constants in `src/superclaude/cli/sweep/probes.py` must not equal any verb in `FORBIDDEN_VERBS` of `tests/sweep/test_probes_allowlist.py` (the test `test_probes_source_holds_no_write_verb_even_as_a_string` checks every string constant of the file).
- Only the coordinator writes a kept copy. The key is the dispatch id taken from Orca, never from the contract file; the Run id is also taken from Orca. No kept copy is ever written under `.dev/issues/` or `.dev/tasks/`; files a plan task writes under its own `./artifacts/` folder are plan artifacts and are not kept copies.
- Existing behaviour stays: `probes._read_contracts` keeps its positional signature (tests call it as `_read_contracts(rows, (root,), now, sources[, budget])`); a worktree-gone contract with no kept-copy folder still yields the source row `unscanned: worktree removed: contract gone`; a live original always wins over a copy; the guard-refused rule of `_rule_finished` is unchanged.
- New text in `src/superclaude/core/WORKER-CONTRACT.md` names the installed CLI (`superclaude contract keep`) and no `src/superclaude/...` path, because that file is installed into other projects. The sentence at line 292 and the guard sentence at line 293 stay byte-identical.
- Files under `.claude/` are generated copies and are never edited; edit only under `src/superclaude/`, `tests/`, `docs/memory/` if a skill writes there, and the repository root file `.gitignore`.
- Decisions this plan makes and flags for the owner: the slack between `dispatch_ended` and `kept_at` (Task 6 stops blocked until the owner states it); the reading of "writes no file" above; a kept `partial` copy with an Orca outcome of `partial` is treated as a conflict (the source is silent, Task 7); a child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check` (Task 9); and a second Orca Run for the live check, which the executor never creates and only the owner decides in chat (Task 10; src/superclaude/core/WORKER-CONTRACT.md lines 95 to 99 allow one Run per project, B2).
Start sha: de4e7eef8f1d35260a9897ce516f954c985165a8
Diff against the start snapshot: diff --git a/tests/sweep/test_readonly.py b/tests/sweep/test_readonly.py
index 593f946b1..fd88d68d2 100644
--- a/tests/sweep/test_readonly.py
+++ b/tests/sweep/test_readonly.py
@@ -604,3 +604,119 @@ def test_real_git_lock_free_status_and_gitignore(tmp_path):
             "control inconclusive: a plain git status did not rewrite the index here",
             stacklevel=1,
         )
+
+
+# --- Issue 954, Task 8: the kept-copy fallback writes nothing -------------------------------------------
+
+
+def _kept_env(sweep_env, tamper: bool):
+    """Keep a contract with the real writer, remove its worktree, and fake the Orca answers.
+
+    The worker's brief names the contract in the removed worktree, so the sweep falls back to
+    the kept copy under ``<root>/.dev/run-contracts/``. ``tamper`` changes one byte of the copy
+    afterwards, so the copy is refused.
+    """
+    from superclaude.cli.contract import contract_group
+
+    root = sweep_env.root
+    gone = sweep_env.sweep_root.base / "worktrees" / root.name / "gone-wt"
+    original = gone / ".dev" / "y" / "return-contract.yaml"
+    original.parent.mkdir(parents=True)
+    original.write_text("worker_status: succeeded\nreason: done\n", encoding="utf-8")
+    kept = CliRunner().invoke(
+        contract_group,
+        [
+            "keep",
+            "--root",
+            str(root),
+            "--dispatch",
+            DISPATCH,
+            "--run",
+            RUN,
+            "--from",
+            str(original),
+        ],
+    )
+    assert kept.exit_code == 0, kept.output
+    shutil.rmtree(gone)  # the worktree is removed
+    if tamper:
+        copy = root / ".dev" / "run-contracts" / DISPATCH / "return-contract.yaml"
+        copy.write_text(copy.read_text("utf-8") + "# changed\n", encoding="utf-8")
+    sweep_env.orca.respond(
+        WORKER_LIST,
+        {
+            "workers": [
+                {
+                    "dispatchId": DISPATCH,
+                    "taskId": "task_0",
+                    "dispatchStatus": "completed",
+                    "resource": {"worktreeId": f"repo-1::{gone}"},
+                }
+            ]
+        },
+    )
+    # An ended worker keeps its path only in ``worker.worktreeId`` of its show (issue 766).
+    sweep_env.orca.respond(
+        WORKER_SHOW,
+        {
+            "dispatch": {
+                "id": DISPATCH,
+                "runId": RUN,
+                "status": "completed",
+                "assigneeHandle": "term_abc",
+            },
+            "worker": {"worktreeId": f"repo-1::{gone}"},
+            "projection": {"liveness": {"verdict": "exited"}},
+            "terminal": {},
+        },
+    )
+    sweep_env.orca.respond(
+        TASKS_ALL, {"tasks": [{"id": "task_0", "spec": f"write {original}"}]}
+    )
+    return root / ".dev" / "run-contracts"
+
+
+def _sources(result) -> dict[str, dict]:
+    report = Path(json.loads(result.stdout)["report_path"])
+    pair = json.loads(report.with_suffix(".json").read_text("utf-8"))
+    return {s["name"]: s for s in pair["sources"]}
+
+
+@pytest.mark.parametrize(
+    ("tamper", "coverage", "unscanned"),
+    [
+        (
+            False,
+            "read (kept copy; window check skipped: dispatch_ended absent)",
+            None,
+        ),
+        (True, "unscanned", "kept copy refused: hash mismatch"),
+    ],
+    ids=["accepted-copy", "refused-copy"],
+)
+def test_the_kept_copy_fallback_leaves_the_kept_folder_untouched_and_writes_only_reports(
+    sweep_env, tamper, coverage, unscanned
+):
+    kept_dir = _kept_env(sweep_env, tamper)
+    before_kept = snapshot([kept_dir])
+    before = snapshot(sweep_env.paths)
+
+    result = _invoke(sweep_env)
+
+    assert result.exit_code == 0, result.output
+    source = _sources(result)[f"contract {DISPATCH}"]
+    assert (source["coverage"], source["unscanned"]) == (coverage, unscanned)
+    # Every file under .dev/run-contracts/ is byte-identical, and the only additions anywhere are
+    # the reports under .dev/sweeps/ (the reading of "the sweep writes no file", Constraints).
+    assert snapshot([kept_dir]) == before_kept
+    report = Path(json.loads(result.stdout)["report_path"])
+    assert_only_added(
+        before,
+        snapshot(sweep_env.paths),
+        {
+            report,
+            report.with_suffix(".json"),
+            sweep_env.sweeps / commands.LATEST_NAME,
+            sweep_env.sweeps,
+        },
+    )
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index a174f4d0c..8812195e5 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -2101,3 +2101,75 @@ def test_report_gives_no_advice_to_delete_anything_under_dev_tasks(ctx):
     banned = re.compile(r"delete|remove|rm |clean", re.IGNORECASE)
     for line in mentions:
         assert banned.search(line) is None, line
+
+
+# --- Issue 954, Task 8: the kept-copy labels reach both report formats ---------------------------------
+
+KEPT_SOURCES = (
+    ("contract D1", "read (kept copy)", 5, None),
+    ("contract D3", "unscanned", None, "kept copy refused: hash mismatch"),
+    (
+        "contract D4",
+        "read (kept copy; window check skipped: dispatch_ended absent)",
+        7,
+        None,
+    ),
+    ("contract D5", "read (kept copy; window start unknown)", 9, None),
+    (
+        "contract D6",
+        "unscanned",
+        None,
+        "kept copy refused: kept_at outside the dispatch window",
+    ),
+)
+
+
+def _kept_report_result(ctx):
+    finished = obs("D1", outcome="succeeded", status="completed")
+    conflict = obs("D2", outcome="failed", status="completed")
+    kept_paths = {
+        d: Path(f"/sweep-root/.dev/run-contracts/{d}/return-contract.yaml")
+        for d in ("D1", "D2")
+    }
+    inp = sweep_input(
+        ctx.now,
+        orca_rows=(finished, conflict),
+        contracts=(
+            ContractRecord(
+                path=kept_paths["D1"], worker_status="succeeded", kept_dispatch="D1"
+            ),
+            ContractRecord(
+                path=kept_paths["D2"], worker_status="succeeded", kept_dispatch="D2"
+            ),
+        ),
+        sources=tuple(SourceCoverage(*s) for s in KEPT_SOURCES),
+    )
+    return classify_all(inp, ctx)
+
+
+def test_the_kept_copy_labels_reach_the_text_report_and_the_json(ctx):
+    # report.py already prints each source's coverage and unscanned text, and each row's evidence
+    # and notes, through ``sanitize`` (lines 305-319 and 905-928); this test shows that sanitize
+    # leaves every kept-copy label as written, so report.py needs no edit.
+    result = _kept_report_result(ctx)
+    text = report.render(result, ctx)
+    payload = report.to_json(result, ctx, "/r.md")
+
+    sources = {s["name"]: s for s in payload["sources"]}
+    for name, coverage, _, unscanned in KEPT_SOURCES:
+        assert sources[name]["coverage"] == coverage
+        assert sources[name]["unscanned"] == unscanned
+        assert coverage in text
+        if unscanned:
+            assert f"unscanned: {unscanned}" in text
+
+    rows = {r["row_id"]: r for r in payload["rows"]}
+    assert rows["orca:D1"]["class"] == FINISHED
+    assert "parsed kept copy" in rows["orca:D1"]["evidence"]
+    assert "parsed kept copy" in text
+    assert rows["orca:D2"]["class"] == UNKNOWN
+    assert (
+        "conflict: kept copy disagrees with the Orca outcome"
+        in rows["orca:D2"]["notes"]
+    )
+    assert "conflict: kept copy disagrees with the Orca outcome" in text


Codegraph context
index_state: fresh
checked_at: 2026-12-04T07:32:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-954
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-954
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: this task changes tests only; src/superclaude/cli/sweep/report.py is unchanged. report.py prints each source's coverage and unscanned text in _source_coverage (lines 305-319) and as the JSON keys coverage and unscanned (lines 905-920), and each row's evidence and notes (lines 925-928), all through sanitize. The new report test shows sanitize leaves every kept-copy label as written. The read-only tests run `superclaude sweep run` through CliRunner with the sweep_env fixture; the accepted case is built with the Task 2 writer. The full tests/sweep and tests/cli/test_contract_keep.py run passes (artifact t8-tests.log).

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
