07f4ee7f60a5c1e503cda6e4059c9e5fed900791
Review one task for spec compliance.

Task brief: ## Task 4: Extract the pure parts of the project Run lookup in the ask relay

Edit `src/superclaude/cli/asks/relay.py`. `discover_project_run` (reads `orchestration run-list --json` and the repo name, then matches `COORD-<RepoName>`) and `origin_repo_name` mix the process calls with logic. Extract two functions that start nothing: `repo_name_from_origin(stdout)`, returning the same `(name, cause)` pair `origin_repo_name` returns, built on `parse_origin` and its existing messages; and `project_run_from_reply(code, out, name)`, returning a `Discovery`, holding exactly the validation and matching of the current function (exit code, JSON, `ok` true, a `result.runs` list, malformed rows, the legacy row skipped, `OBJECTIVE_PREFIX` plus the name matched through `_names_project`, exactly one gives `found`, none `missing`, two or more `ambiguous`, every failure `unreadable`, every message naming `--run`). `discover_project_run` and `origin_repo_name` call them and behave exactly as before. Keep `_names_project` and `OBJECTIVE_PREFIX` where they are.

Acceptance criteria:
- `tests/asks/test_run_discovery.py` passes unchanged, and so do the pins on this file: `tests/engine/test_callsite_inventory.py` (still one `read_runner` site in `discover_project_run` and one `subprocess.run` site in `origin_repo_name`), `tests/engine/test_callsite_static.py` (the single `git` literal is still found in `relay.py`) and `tests/engine/test_allowlist_asks.py`.
- New direct tests in `tests/asks/test_run_discovery.py` for the two extracted functions: one match, none, two matches, `COORD-IronClaude-tools` not matching `IronClaude`, another project's `COORD-` Run ignored, a malformed row, a nonzero exit, not JSON, `ok` not true, no `runs` list, and an origin URL that is not a GitHub URL.
- `uv run pytest tests/asks tests/engine -q` passes.
Global constraints: 
- Keep the 90 s sweep budget and its pins unchanged: `Budget` in `src/superclaude/cli/sweep/probes.py`, `tests/sweep/test_probes_allowlist.py` (the two 90 s assertions), and `tests/engine/test_registry_modules.py` (the 190 s sum). Do not touch `QUIET_FINGERPRINT_FIELDS` or `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py`; their pin in `tests/sweep/test_watch_contract.py` stays green.
- The cutoff never drops a ledger entry that has the reason `live_worktree` or `hook_added`. The first is the owner-approved exception for a live worktree. The second is an addition that the source does not state: `add_run` in `src/superclaude/cli/sweep/ledger.py` gives a Run that was just restarted by the hook the reason `hook_added` and a fresh `added_at` but keeps its old `last_active_at`, so without the exception a restarted Run would drop. Report it as a deviation from the source text.
- The age check is the function `entry_recent` in `src/superclaude/cli/sweep/ledger.py`, not `ledger_entry_recent` in `src/superclaude/cli/sweep/scope.py` as the source note names it: `scope.py` imports only the standard library, while the check needs `STALE_TASK_DAYS` and `_as_dt` from `ledger.py` (which imports `click` and the engine modules). Report it as a deviation from the source text, with this reason.
- The source note says `observe()` takes the Run id as an argument. The plan instead leaves the Run out of `observe` and sets it in the module's `process` stage, so the payload checks still run before the Run lookup (an invalid scan stays `input_unusable` whatever the lookup says, as today) and `Observation` keeps its shape for `src/superclaude/cli/coord_watch/pending.py` and `changes.py`. Report it as a deviation from the source text, with this reason.
- A ledger entry with no usable `last_active_at` (a ledger written before this change, or a Run added by hand) is dropped only when its existing flag `stale_open_tasks_only` is true. Worker times (`worker-show`) are not part of "last active".
- The watcher's lookup of the coordinator Run adds exactly two read-only argvs to its allowlist: `orchestration run-list --json` and `git -C <root> remote get-url origin`. Nothing else is added, and the send argv of `WATCH_SEND` is unchanged. Missing, ambiguous and unreadable all end the tick with the existing token `run_mismatch`: no send, no state change.
- Existing pins change only where the design changes on purpose, and only in the files the tasks name. Tests that pin the old exactly-one-Run rule are rewritten, not deleted.
- Out of scope: the cron line, the host, X-006, switching the wake on, the 90 s budget, reading `git status` in parallel, a timing record in the report, and `/usr/local/bin/superclaude`. The documents keep saying that stage two (the wake) is not switched on.
- Use `uv run` for every Python command and `uvx ruff@0.15.20` for lint and format checks (the version CI uses).
Start sha: 07f4ee7f60a5c1e503cda6e4059c9e5fed900791
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/relay.py b/src/superclaude/cli/asks/relay.py
index caaf004f3..a62d100b5 100644
--- a/src/superclaude/cli/asks/relay.py
+++ b/src/superclaude/cli/asks/relay.py
@@ -214,7 +214,15 @@ def origin_repo_name() -> tuple[str | None, str]:
         return None, f"git could not read the origin remote ({type(exc).__name__})"
     if proc.returncode != 0:
         return None, "git could not read the origin remote"
-    slug = parse_origin(proc.stdout)
+    return repo_name_from_origin(proc.stdout)
+
+
+def repo_name_from_origin(stdout: str) -> tuple[str | None, str]:
+    """The repository name in the stdout of ``git remote get-url origin``, or ``(None, cause)``.
+
+    Starts no process: the part of ``origin_repo_name`` that the change watcher shares (issue 1347).
+    """
+    slug = parse_origin(stdout)
     if slug is None:
         return None, "the origin remote is not a GitHub URL"
     return slug.split("/", 1)[1], ""
@@ -256,6 +264,15 @@ def discover_project_run() -> Discovery:
         return _unreadable(
             f"`orchestration run-list` did not run ({type(exc).__name__})"
         )
+    return project_run_from_reply(code, out, name)
+
+
+def project_run_from_reply(code: int, out: str, name: str) -> Discovery:
+    """Validate a ``run-list --json`` reply and pick the one Run named ``COORD-<name>``.
+
+    Starts no process: the part of ``discover_project_run`` that the change watcher shares (issue
+    1347). The checks, the legacy-row skip and the three outcomes are those documented there.
+    """
     if code != 0:
         return _unreadable(f"`orchestration run-list` exited {code}")
     try:
diff --git a/tests/asks/test_run_discovery.py b/tests/asks/test_run_discovery.py
index 775422561..5346bf908 100644
--- a/tests/asks/test_run_discovery.py
+++ b/tests/asks/test_run_discovery.py
@@ -524,3 +524,108 @@ def test_the_worst_case_lookup_leaves_the_sweep_a_usable_budget():
         <= net.PRECHECK_TIMEOUT_S - post_sweep
     )
     assert commands.CHECK_BUDGET_S - worst_lookup >= commands.MIN_SWEEP_S
+
+
+# --- the two pure parts the change watcher shares (issue 1347) ---------------------------------
+
+
+def reply(runs, ok=True):
+    return json.dumps({"ok": ok, "result": {"runs": runs}})
+
+
+@pytest.mark.parametrize(
+    ("stdout", "name"),
+    [
+        ("https://github.com/IronbellyOrg/IronClaude.git\n", "IronClaude"),
+        ("git@github.com:IronbellyOrg/IronClaude.git\n", "IronClaude"),
+        ("https://github.com/IronbellyOrg/IronClaude\n", "IronClaude"),
+    ],
+)
+def test_repo_name_from_origin_reads_the_name_of_a_github_url(stdout, name):
+    assert relay.repo_name_from_origin(stdout) == (name, "")
+
+
+@pytest.mark.parametrize(
+    "stdout", ["", "\n", "/srv/git/IronClaude.git\n", "https://example.com/a/b.git\n"]
+)
+def test_repo_name_from_origin_refuses_a_url_that_is_not_github(stdout):
+    assert relay.repo_name_from_origin(stdout) == (
+        None,
+        "the origin remote is not a GitHub URL",
+    )
+
+
+def test_project_run_from_reply_finds_the_one_match():
+    out = reply([{"id": OTHER_RUN, "objective": "COORD-Other: x"}, MATCH])
+    found = relay.project_run_from_reply(0, out, "IronClaude")
+    assert (found.kind, found.run_id, found.message) == ("found", PROJECT_RUN, "")
+
+
+def test_project_run_from_reply_with_no_match_is_missing_and_names_run():
+    found = relay.project_run_from_reply(
+        0, reply([{"id": OTHER_RUN, "objective": "COORD-Other"}]), "IronClaude"
+    )
+    assert found.kind == "missing" and "--run" in found.message
+    assert "COORD-IronClaude" in found.message
+
+
+def test_project_run_from_reply_with_two_matches_is_ambiguous():
+    second = {"id": SECOND_RUN, "objective": "COORD-IronClaude"}
+    found = relay.project_run_from_reply(0, reply([MATCH, second]), "IronClaude")
+    assert found.kind == "ambiguous" and "--run" in found.message
+    assert PROJECT_RUN in found.message and SECOND_RUN in found.message
+
+
+def test_project_run_from_reply_does_not_match_a_longer_project_name():
+    lookalike = {"id": LOOKALIKE_RUN, "objective": "COORD-IronClaude-tools: relay"}
+    assert (
+        relay.project_run_from_reply(0, reply([lookalike]), "IronClaude").kind
+        == "missing"
+    )
+    assert (
+        relay.project_run_from_reply(0, reply([MATCH, lookalike]), "IronClaude").run_id
+        == PROJECT_RUN
+    )
+
+
+def test_project_run_from_reply_ignores_another_projects_coordinator_run():
+    other = {"id": OTHER_RUN, "objective": "COORD-IronOrca: relay"}
+    assert (
+        relay.project_run_from_reply(0, reply([other]), "IronClaude").kind == "missing"
+    )
+
+
+def test_project_run_from_reply_skips_the_legacy_row_and_a_row_without_objective():
+    rows = [
+        {"id": "run_legacy_local", "objective": "legacy"},
+        {"id": OTHER_RUN},
+        {"id": SECOND_RUN, "objective": None},
+        MATCH,
+    ]
+    assert (
+        relay.project_run_from_reply(0, reply(rows), "IronClaude").run_id == PROJECT_RUN
+    )
+
+
+@pytest.mark.parametrize(
+    ("code", "out", "text"),
+    [
+        (3, "", "exited 3"),
+        (0, "not json", "did not return JSON"),
+        (
+            0,
+            json.dumps({"ok": False, "result": {"runs": []}}),
+            "did not return ok=true",
+        ),
+        (0, json.dumps([1]), "did not return ok=true"),
+        (0, json.dumps({"ok": True, "result": {}}), "returned no runs list"),
+        (0, json.dumps({"ok": True, "result": {"runs": "x"}}), "returned no runs list"),
+        (0, reply(["not a dict"]), "malformed Run row"),
+        (0, reply([{"id": PROJECT_RUN, "objective": 5}]), "malformed Run row"),
+        (0, reply([{"id": "bad", "objective": "COORD-IronClaude"}]), "malformed id"),
+    ],
+)
+def test_project_run_from_reply_failures_are_unreadable_and_name_run(code, out, text):
+    found = relay.project_run_from_reply(code, out, "IronClaude")
+    assert found.kind == "unreadable" and found.run_id is None
+    assert text in found.message and "--run" in found.message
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
