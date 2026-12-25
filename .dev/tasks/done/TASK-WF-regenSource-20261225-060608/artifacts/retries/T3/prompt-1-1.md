72dca74a3f1b83a268ab562fae7cfb7b12e40ff6
Review one task for spec compliance.

Task brief: ## Task 3: Add tests for folders that must be reported, for a waiting result and for the build after `route`

Depends on: Task 2

Add tests to `tests/asks/test_decision_decide_commands.py`, next to the test of Task 1, with the module's helpers (`build`, `build_at`, `route_at`, `write_result`, `result_at`, `as_shipped`, `decided_of`). Each test that builds twice moves the pinned clock forward between the builds. No test counts all entries of the out-root; "no new folder" is checked on the names that end in `-q-000001-standard`.

- One parametrized test for a run folder that must be reported, not reused. Each case builds once, changes the folder, and builds again. The cases: `request.json` removed; `request.json` cut to half its bytes; `request.json` whose `origin.ask_id` names another ask; `request.json` whose `output_dir` names another folder; the folder replaced by a symbolic link to a folder elsewhere; a second intact folder of the same question and depth under another stamp; `result.json` cut to half its bytes; `result.json` holding a JSON list; `result.json` as a symbolic link to a file that does not exist; a `run-clock.json` beside the request and no result (a run that started and did not finish); a `models.jsonl` beside the request and no result. Each case asserts exit 2, reason `run_dir_exists`, a `detail` that names the folder and holds the words `run build again`, that no new run folder of the question was made, and that the bytes of every file already present are unchanged.
- One test for the lock file: `<out-root>/build.lock` is a symbolic link to a path outside the out-root that does not exist. The build is refused `run_dir_exists`, the link's target still does not exist, and no run folder was made.
- One test for the out-root: the out-root is a symbolic link to an empty folder elsewhere. The build is refused `run_dir_exists` and that folder is still empty. This test, the lock-file test and the dangling out-root case also assert that `detail` ends with `Remove or rename that path, then run build again.` (review finding M4 of the second plan review).
- One test each for three more unusable states: the out-root is a dangling link, the out-root is a plain file, and `<out-root>/build.lock` is a folder. Each build is refused exit 2 `run_dir_exists`, the dangling link's target still does not exist, the plain file keeps its bytes and no run folder was made (review finding M3 of the second plan review).
- One test that a folder holding a saved, unrouted `result.json` is returned with `reused` true and `result_present` true, and that the following `route` on the returned folder records exactly one `decided` line.
- One test that a folder of another question and a folder of another depth in the same out-root do not stop a fresh build of this question.
- One test with the shipped switches (`as_shipped(monkeypatch)`): build, build again in a later second (same folder, config `v0`), write a saved `v0` result, `route`, then build again and get exit 2 with reason `already_decided`.

Run `uv run pytest tests/asks/test_decision_decide_commands.py -q` and save the output to `./artifacts/t3-tests.log`.

Covers: REQ-1646002, REQ-1646003

Acceptance criteria:
- Each case of the parametrized test, the lock-file test, the out-root test and the three unusable-state cases (review finding M3 of the second plan review) is refused with exit 2 and `run_dir_exists`, leaves the old files byte-identical and makes no new run folder; the link tests leave their targets as they were.
- With the shipped single-model setting, a build after `route` recorded a result is still refused `already_decided`, as before this change.
- A saved, unrouted result is found through the returned folder and routed once; no test starts a Decide run or calls a model.
- `./artifacts/t3-tests.log` shows the whole file passing, and `git diff --stat` for this task names only `tests/asks/test_decision_decide_commands.py`.
Global constraints: - Product code changes only in `src/superclaude/cli/asks/decide_commands.py`: the body and docstring of `build_command` (lines 282-335), one import of `locked`, and at most two small private helpers beside `_read_json` (lines 165-181). No change to `src/superclaude/cli/asks/decision_decide.py`: `BUILD_REFUSALS` keeps its tokens and no refusal token is added. A folder that cannot be reused is refused with the existing token `run_dir_exists` and a `detail` text.
- In `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, one bullet is added and the end of one other bullet changes (Task 4; review finding M2 of the second plan review). The scope decision behind it is recorded in `./source.md`, section "Review findings the new plan must answer": the coordinator did not answer the scope question, the orchestration run told the worker to decide, and the worker chose this. It is the worker's choice, not the owner's, and the pull request says so. No other skill, agent or command file changes.
- Tests change only in `tests/asks/test_decision_decide_commands.py` and `tests/skills/test_coordinator_decide_step.py`. The one documentation change is the `build` row of `docs/reference/decision-ledger.md` (line 155).
- The source's scope limits hold: no redesign of the decision pipeline, no run-count policy, no enabling of a switched-off run depth, and the request-construction and eligibility rules of `decision_decide.py` (tested in `tests/asks/test_decision_decide_build.py`) stay as they are. A limit on the number of Decide runs in one coordinator wake is separate work and is named as such in the pull request.
- No task starts a Decide run or calls a model. Tests use invented text, the pinned clock of the test module and saved files under `tmp_path`.
- Recovery never writes into, renames or deletes an existing run folder. No path it opens is reached through a symbolic link: a linked out-root, a linked lock file, a linked run folder and a linked `request.json` or `result.json` are each refused. The link checks for the out-root and the lock file are a check followed by an open, the same pattern as `src/superclaude/cli/asks/decision_store.py:390`; they are not atomic.
- Known limit, to be written in the pull request: a helper that has started and has not yet run its intake step leaves a folder that still holds only `request.json`. A build in that short gap returns the folder. The change narrows the two-helper case; it does not close it.
- Wording rule for code comments, docstrings, the reference row and test names: say "no run folder and no request is written" for a reuse or a refusal, never "nothing is written", because the lock file `build.lock` is created in the out-root.
- While building, run only the affected test files. Before the commit, outside this plan: `tests/sweep` and `tests/asks` are run on the branch (it already holds `origin/integration` at `62c0bbaaf`), then the full test run once.
Start sha: 72dca74a3f1b83a268ab562fae7cfb7b12e40ff6
Diff against the start snapshot: diff --git a/tests/asks/test_decision_decide_commands.py b/tests/asks/test_decision_decide_commands.py
index ba3c334d8..2af4cac84 100644
--- a/tests/asks/test_decision_decide_commands.py
+++ b/tests/asks/test_decision_decide_commands.py
@@ -478,6 +478,196 @@ def test_a_second_build_before_route_returns_the_first_run_folder(
         assert again["result_present"] is False
 
 
+PATH_STEP = "Remove or rename that path, then run build again."
+OTHER_STAMP = "20261218T095900Z-q-000001-standard"
+
+
+def later(monkeypatch, seconds: int = 2):
+    monkeypatch.setattr(dcm, "utc_now", lambda: NOW + timedelta(seconds=seconds))
+
+
+def kept(root: Path) -> dict[str, object]:
+    """Every file (its bytes) and link (its target) under ``root``, the lock file left out."""
+    out: dict[str, object] = {}
+    for path in sorted(root.rglob("*")):
+        if path.is_symlink():
+            out[str(path)] = os.readlink(path)
+        elif path.is_file() and path.name != "build.lock":
+            out[str(path)] = path.read_bytes()
+    return out
+
+
+def rewrite_request(run_dir: Path, change) -> None:
+    path = run_dir / "request.json"
+    request = json.loads(path.read_text(encoding="utf-8"))
+    change(request)
+    path.write_text(json.dumps(request), encoding="utf-8")
+
+
+def halve(path: Path) -> None:
+    data = path.read_bytes()
+    path.write_bytes(data[: len(data) // 2])
+
+
+def as_link(run_dir: Path) -> None:
+    moved = run_dir.parent.parent / "moved"
+    run_dir.rename(moved)
+    run_dir.symlink_to(moved)
+
+
+def second_folder(run_dir: Path) -> None:
+    """A second intact folder of the same question and depth under another stamp."""
+    copy = run_dir.with_name(OTHER_STAMP)
+    copy.mkdir()
+    text = (run_dir / "request.json").read_text(encoding="utf-8")
+    (copy / "request.json").write_text(
+        text.replace(run_dir.name, OTHER_STAMP), encoding="utf-8"
+    )
+
+
+def half_result(run_dir: Path) -> None:
+    write_result(str(run_dir), result_json())
+    halve(run_dir / "result.json")
+
+
+NOT_REUSABLE = {
+    "request removed": lambda d: (d / "request.json").unlink(),
+    "request half written": lambda d: halve(d / "request.json"),
+    "request of another ask": lambda d: rewrite_request(
+        d, lambda r: r["origin"].update(ask_id=ask_id(2))
+    ),
+    "request of another folder": lambda d: rewrite_request(
+        d, lambda r: r.update(output_dir=str(d.parent / "another"))
+    ),
+    "folder is a link": as_link,
+    "two folders": second_folder,
+    "result half written": half_result,
+    "result is a list": lambda d: (d / "result.json").write_text("[]"),
+    "result is a dangling link": lambda d: (d / "result.json").symlink_to(
+        d.parent.parent / "no-such-result.json"
+    ),
+    "run started, no result": lambda d: (d / "run-clock.json").write_text("{}"),
+    "models written, no result": lambda d: (d / "models.jsonl").write_text("{}\n"),
+}
+
+
+@pytest.mark.parametrize("case", list(NOT_REUSABLE))
+def test_a_run_folder_that_is_not_intact_is_reported_and_not_reused(
+    world, tmp_path, monkeypatch, case
+):
+    seeded(world, dispatch_ask(1), classified(1))
+    _, first = build(world, tmp_path)
+    run_dir = Path(first["run_dir"])
+    NOT_REUSABLE[case](run_dir)
+    folders, files = question_folders(tmp_path / "runs"), kept(tmp_path)
+    later(monkeypatch)
+    code, out = build(world, tmp_path)
+    assert (code, out["reason"]) == (2, "run_dir_exists")
+    assert all(str(run_dir.with_name(name)) in out["detail"] for name in folders)
+    assert "run build again" in out["detail"]
+    assert question_folders(tmp_path / "runs") == folders  # no new run folder
+    assert kept(tmp_path) == files  # no file changed, no request written
+
+
+def refused_path(world, tmp_path, path: Path) -> None:
+    """``build`` refuses, names ``path`` and says what to do; no run folder is made."""
+    code, out = build(world, tmp_path)
+    assert (code, out["reason"]) == (2, "run_dir_exists")
+    assert str(path) in out["detail"]
+    assert out["detail"].endswith(PATH_STEP)
+    runs = tmp_path / "runs"
+    assert not runs.is_dir() or question_folders(runs) == []
+
+
+def test_build_never_opens_a_linked_lock_file(world, tmp_path):
+    seeded(world, dispatch_ask(1), classified(1))
+    (tmp_path / "runs").mkdir()
+    lock = tmp_path / "runs" / "build.lock"
+    lock.symlink_to(tmp_path / "outside.lock")
+    refused_path(world, tmp_path, lock)
+    assert not (tmp_path / "outside.lock").exists()
+
+
+def test_build_never_follows_a_linked_out_root(world, tmp_path):
+    seeded(world, dispatch_ask(1), classified(1))
+    (tmp_path / "elsewhere").mkdir()
+    (tmp_path / "runs").symlink_to(tmp_path / "elsewhere")
+    refused_path(world, tmp_path, tmp_path / "runs")
+    assert list((tmp_path / "elsewhere").iterdir()) == []
+
+
+def test_build_never_makes_the_target_of_a_dangling_out_root(world, tmp_path):
+    seeded(world, dispatch_ask(1), classified(1))
+    (tmp_path / "runs").symlink_to(tmp_path / "gone")
+    refused_path(world, tmp_path, tmp_path / "runs")
+    assert not (tmp_path / "gone").exists()
+
+
+def test_build_refuses_an_out_root_that_is_a_file(world, tmp_path):
+    seeded(world, dispatch_ask(1), classified(1))
+    (tmp_path / "runs").write_bytes(b"keep")
+    refused_path(world, tmp_path, tmp_path / "runs")
+    assert (tmp_path / "runs").read_bytes() == b"keep"
+
+
+def test_build_refuses_a_lock_file_that_is_a_folder(world, tmp_path):
+    seeded(world, dispatch_ask(1), classified(1))
+    lock = tmp_path / "runs" / "build.lock"
+    lock.mkdir(parents=True)
+    refused_path(world, tmp_path, lock)
+    assert list(lock.iterdir()) == []
+
+
+def test_a_folder_with_an_unrouted_result_is_returned_and_routed_once(
+    world, tmp_path, monkeypatch
+):
+    seeded(world, dispatch_ask(1), classified(1))
+    _, first = build(world, tmp_path)
+    write_result(first["run_dir"], result_json())
+    later(monkeypatch)
+    code, again = build(world, tmp_path)
+    assert (code, again["run_dir"]) == (0, first["run_dir"])
+    assert (again["reused"], again["result_present"]) == (True, True)
+    assert route_at(again["run_dir"])[0] == 0
+    assert len(decided_of(world)) == 1
+
+
+def test_folders_of_another_question_and_depth_do_not_stop_a_fresh_build(
+    world, tmp_path, monkeypatch
+):
+    seeded(
+        world,
+        dispatch_ask(1),
+        classified(1),
+        dispatch_ask(2, question="Other question?"),
+        classified(2, question="Other question?"),
+    )
+    assert build(world, tmp_path, 2)[0] == 0
+    assert build_at(tmp_path, "--depth", "deep")[0] == 0
+    later(monkeypatch)
+    code, out = build(world, tmp_path)
+    assert (code, out["status"]) == (0, "built")
+    assert "reused" not in out
+    assert question_folders(tmp_path / "runs") == [Path(out["run_dir"]).name]
+
+
+def test_as_shipped_a_repeated_build_reuses_and_a_build_after_route_is_refused(
+    world, tmp_path, monkeypatch
+):
+    as_shipped(monkeypatch)
+    seeded(world, dispatch_ask(1), classified(1))
+    _, first = build_at(tmp_path)
+    later(monkeypatch)
+    code, again = build_at(tmp_path)
+    assert (code, again["run_dir"]) == (0, first["run_dir"])
+    assert (again["reused"], again["request"]["config"]) == (True, "v0")
+    write_result(again["run_dir"], result_at("standard", config="v0"))
+    assert route_at(again["run_dir"])[0] == 0
+    later(monkeypatch, 4)
+    code, out = build_at(tmp_path)
+    assert (code, out["reason"]) == (2, "already_decided")
+
+
 # ------------------------------------------------------------- the worker's checkout
 
 
diff --git a/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t3-tests.log b/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t3-tests.log
new file mode 100644
index 000000000..8d496f22b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t3-tests.log
@@ -0,0 +1,9 @@
+........................................................................ [ 60%]
+...............................................                          [100%]
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:134
+  /home/coder/workspaces/worktrees/IronClaude/issue-1646/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1646/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1646
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+119 passed, 1 warning in 24.61s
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
