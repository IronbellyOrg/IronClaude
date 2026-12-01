9cf668c4c93af4462ce0a52d5eb3dd85f08a271d
Review one task for spec compliance.

Task brief: ## Task 10: Add the enforce subcommand and share the enforcement helper with launch

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` extract the enforcement block of `cmd_launch` (lines 1779-1807: `enforcement_preflight(wt)` defined at line 998, `install_l2(wt)` and `l2_status(wt)`, the `W-L2-ABSENT` note and the `IR7_REFUSE` refusal) into one helper that both callers use, and add `cmd_enforce(args)`: `enforce --number <N> --source <D> --level worktree|full|full-submit` resolves the worktree the way `cmd_launch` does (`guarded_record_path(source, main_common)`, lines 1748-1751), runs the helper, prints one JSON object with `status` (`ok` or `failed`), `warning`, `detail` and `layers`, and writes no pending record, no launch entry and no `launch-result.json`, and starts no agent. Register it in `build_parser` (line 1906) beside `pending` (lines 1936-1943) and keep the `main` argument guard (line 1950) consistent. `enforcement_preflight` and `stale_prompt` have `cmd_launch` as their only caller; `cmd_launch` output (`launch_result` JSON, warning codes, the order preflight, then `install_l2`, then `publish_pending`) must not change. Extend `tests/skills/test_issue_orca_worktree.py` (its `SCRIPT` at line 23) in the style of `test_la2_launch_record_is_private_and_published_before_the_launch` (line 1449) and `test_ir7_l2_absent_warns_and_the_launch_proceeds` (line 1974).

Acceptance criteria:
- `enforce` prints `status: ok` when the guard and settings are in place and `status: failed` with `W-ENFORCEMENT-ABSENT` and a detail naming each failed condition when they are not.
- A successful `enforce` leaves the source folder byte-identical (no `worktree.json` change, no `launch-result.json`, no new file under the `pending` folder).
- The existing launch tests of `tests/skills/test_issue_orca_worktree.py` (including lines 1449, 1550, 1567, 1871-1905 and 1974) pass unchanged.
- `W-L2-ABSENT` appears in `enforce` output exactly when `l2_status` is not `owned`, and `enforce` never refuses for it while `IR7_REFUSE` is false.

AC ids: T10.AC1, T10.AC2, T10.AC3, T10.AC4 (in the order of the Acceptance criteria bullets)
Global constraints: ## Constraints

- Owner decisions already applied (source Section 1): no initial agent exists; the claim terminal is closed only by a recorded identity after it is proven stopped, otherwise `cleanup-blocked` is recorded and escalated; `full --submit` moves to the coordinator but stays refused until amendment A5 is approved; the coordinator starts the work agent with `adopt-create`, `pending`, `brief.build` and `worker-start`.
- Out of scope: level `none` behaviour (its brief output stays byte-identical), the watcher under `src/superclaude/cli/issue_watch/` (its prompt and argv are already pinned by `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py`), the adoption-row contract of `src/superclaude/cli/issue_pipeline/approval_record.py`, and removal of the `launch` subcommand of `orca_worktree.py`.
- Edit only under `src/superclaude/`, `tests/` and `docs/designs/`, plus the two living documents that Task 14 names (`docs/user-guide/commands.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`) and (M-F2) the plugin guard mirror `plugins/superclaude/hooks/scripts/launch-level-guard.sh`. Run `make sync-dev` before running tests that read the installed copies. Never add `.claude/` paths to a commit.
- Installed primitives (`refs/`, `SKILL.md`, `commands/`, `WORKER-CONTRACT.md`) never tell an agent to read a `src/superclaude/...` path; they use `~/.claude/...` installed paths or the `superclaude` CLI.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` is a standalone script run with `uv run --no-project python`; package code under `src/superclaude/cli/` cannot import it. The handoff module therefore carries its own copy of the hard-link exclusive create pattern of `publish_no_replace` (`orca_worktree.py:1166-1201`). This corrects Section 3.2.5 of the source, which names `publish_no_replace` for reuse.
- Handoff folder locking reuses `approval_record.init_dir` (creates the folder 0700 and its `lock` file 0600) and `approval_record._Guard` (flock, `lock-held` refusal); new CLI verbs follow the existing style: a positional directory, one JSON result on stdout, `refused:<reason>` with exit 1 for a closed refusal, `lock-held, retry` with exit 75.
- A Run id, a Dispatch id or an approval event is never taken from a file the claim writes: the coordinator reads them from Orca (`worker-list`) and from the watcher store (read-only).
- Still unverified and not assumed by any task: whether the launch-level guard accepts a coordinator-started agent at stage `implement` or level `full-submit`, where a session obtains its own terminal handle, whether a claim can read the watcher's `dispatch.json`, and which worktree holds the claim session that step H4 counts (source Section 3.1 puts the claim in the Coordinator worktree, while step H4 counts agents in the issue worktree). Task 14 records all four as open in the claim documentation.
- Deliberate deviations from the source, each repeated in the task that carries it: Task 2 checks an identical `handoff_id` (`already`) before rule L (`blocked`); Task 3 allows the closed keys to be written without a state change, applies `sets` together with the transition, allows `handed-off` to `settled` for an `outcome` of `failed` or `blocked` (a person's decision; the source table has no such row), and refuses `start-reserved` for an `outcome` other than `ready`; Task 4 has `mark(start-reserved)` create the start intent itself, so the coordinator never creates it (source step H7 says it does, and no verb creates an intent alone); Task 1 lets the three worktree fields be null for a `failed` or `blocked` record.
- Coordinator-side checks: steps H2 to H10 are contract text. The plan verifies them by the text test of Task 18 and by the record-side tests of Tasks 2 to 6. The live scenarios of source Section 4 (AC-12, AC-1, AC-7, INV-001, INV-009, INV-010, INV-016, INV-018) need a running Orca and cannot be unit tested without a new decision API that the source does not specify, so Task 12 lists them as observations of the ship gate (OB-H1), where the source also puts them. No task invents such an API.
- Per-task checks: a task that edits an installed primitive, a script or a document ends with `make sync-dev` and `make verify-sync` passing, and a task that edits Python code also keeps `make lint` clean. The plan has no verification-only task; the whole-plan run of the source gates (`uv run pytest`, `make lint`, `make verify-sync`) is named in the acceptance criteria of the last task and is otherwise the executor's.
Start sha: 9cf668c4c93af4462ce0a52d5eb3dd85f08a271d
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 492571cfa..a24b66c98 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -1736,6 +1736,76 @@ def stale_prompt(source: Path, wt: Path, number: int) -> str | None:
     )
 
 
+def check_enforcement(
+    wt: str,
+) -> tuple[dict | None, tuple[str, str], list[tuple[str, str]]]:
+    """The enforcement block shared by ``launch`` and ``enforce``.
+
+    Returns (refusal, l2, l2_notes). ``refusal`` is a ready launch_result dict
+    when the IR-4 preflight failed (enforcement_hook "missing") or, with
+    IR7_REFUSE on, when the L2 hook is not owned (enforcement_hook "installed");
+    else None. ``l2`` is the (state, reason) answer of l2_status after
+    install_l2; ``l2_notes`` holds the W-L2-ABSENT note when it is not owned.
+    """
+    absent = enforcement_preflight(wt)
+    if absent:
+        note = (
+            "W-ENFORCEMENT-ABSENT",
+            "the launch-level guard would not be effective: "
+            + "; ".join(absent)
+            + ". This check verified the claim process only (its "
+            "HOME, PATH, environment and the settings files on "
+            "disk), not the environment the agent would run in",
+        )
+        return (
+            launch_result("failed", [note], enforcement_hook="missing"),
+            ("", ""),
+            [],
+        )
+    # Source §3.2 steps 4-6: claim the L2 hook (its answer is advisory), re-check
+    # it read-only (that answer is the one reported), and warn when it is not
+    # owned. With IR7_REFUSE on, the same note refuses here instead.
+    install_l2(wt)
+    l2, l2_reason = l2_status(wt)
+    l2_notes = [("W-L2-ABSENT", L2_ABSENT_WHY + l2_reason)] if l2 != "owned" else []
+    if IR7_REFUSE and l2_notes:
+        return (
+            launch_result("failed", l2_notes, enforcement_hook="installed"),
+            (l2, l2_reason),
+            l2_notes,
+        )
+    return None, (l2, l2_reason), l2_notes
+
+
+def cmd_enforce(args: argparse.Namespace) -> int:
+    """Check (and install) the enforcement layers for the issue worktree; start nothing.
+
+    Writes no pending record, no launch entry and no launch-result.json.
+    """
+    main_common = git_common_dir()
+    wt = guarded_record_path(Path(args.source), main_common) if main_common else None
+    if wt is None:
+        result = launch_result(
+            "failed", [("W-LAUNCH-FAILED", "no usable worktree record")]
+        )
+        layers = None
+    else:
+        refused, l2, l2_notes = check_enforcement(wt)
+        if refused:
+            result, layers = refused, None
+        else:
+            result = launch_result("ok", l2_notes)
+            layers = session_report(wt, l2)[1]
+    return emit(
+        {
+            "status": result["status"],
+            "warning": result["warning"],
+            "detail": result["detail"],
+            "layers": layers,
+        }
+    )
+
+
 def cmd_launch(args: argparse.Namespace) -> int:
     source, number = Path(args.source), args.number
     failed = "W-LAUNCH-FAILED"
@@ -1772,39 +1842,13 @@ def cmd_launch(args: argparse.Namespace) -> int:
     if stale:
         return finish(launch_result("failed", [(failed, stale)]))
     # Order: the already-launched and stale-prompt checks above come first, the
-    # IR-4 preflight next, and only then publish_pending, so a refusal leaves no
-    # launch record and starts no agent. enforcement_hook in the result means:
-    # "installed" the preflight passed, "missing" it failed and the launch was
-    # refused, null (the launch_result default) no preflight ran.
-    absent = enforcement_preflight(wt)
-    if absent:
-        return finish(
-            launch_result(
-                "failed",
-                [
-                    (
-                        "W-ENFORCEMENT-ABSENT",
-                        "the launch-level guard would not be effective: "
-                        + "; ".join(absent)
-                        + ". This check verified the claim process only (its "
-                        "HOME, PATH, environment and the settings files on "
-                        "disk), not the environment the agent would run in",
-                    )
-                ],
-                enforcement_hook="missing",
-            )
-        )
+    # enforcement helper next, and only then publish_pending, so a refusal leaves
+    # no launch record and starts no agent.
+    refused, (l2, l2_reason), l2_notes = check_enforcement(wt)
+    if refused:
+        return finish(refused)
     hook = "installed"
     notes: list[tuple[str, str]] = []
-    # Source §3.2 steps 4-6, before publish_pending: claim the L2 hook (its
-    # answer is advisory), re-check it read-only (that answer is the one the
-    # launch reports), and warn when it is not owned. With IR7_REFUSE on, the
-    # same note refuses here instead, before any launch record or agent exists.
-    install_l2(wt)
-    l2, l2_reason = l2_status(wt)
-    l2_notes = [("W-L2-ABSENT", L2_ABSENT_WHY + l2_reason)] if l2 != "owned" else []
-    if IR7_REFUSE and l2_notes:
-        return finish(launch_result("failed", l2_notes, enforcement_hook=hook))
     word = "full-submit" if args.submit else args.level
     try:
         nonce, pending = publish_pending(word)
@@ -1941,6 +1985,16 @@ def build_parser() -> argparse.ArgumentParser:
         "--level", required=True, choices=["worktree", "full", "full-submit"]
     )
     pe.set_defaults(func=cmd_pending)
+    en = sub.add_parser(
+        "enforce",
+        help="check the launch-level guard for the issue worktree; start no agent",
+    )
+    en.add_argument("--number", required=True, type=issue_number)
+    en.add_argument("--source", required=True)
+    en.add_argument(
+        "--level", required=True, choices=["worktree", "full", "full-submit"]
+    )
+    en.set_defaults(func=cmd_enforce)
     return parser
 
 
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index 036d78d7e..de4f12f85 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -1992,6 +1992,73 @@ def test_ir7_l2_absent_warns_and_the_launch_proceeds(
     assert {p.name: p.read_bytes() for p in hooks.iterdir()} == before
 
 
+# --- enforce: the shared enforcement block without a launch ------------------
+
+
+def run_enforce(
+    fake: FakeOrca, git_repo: Path, source: Path, level: str = "full"
+) -> dict:
+    args = ["enforce", "--number", str(NUMBER), "--source", str(source)]
+    args += ["--level", level]
+    return run_json(*args, env=fake.env(SC_ORCA_SHIM_INTERVAL="0"), cwd=git_repo)
+
+
+def folder_bytes(root: Path) -> dict[str, bytes]:
+    return {
+        str(p.relative_to(root)): p.read_bytes() for p in root.rglob("*") if p.is_file()
+    }
+
+
+@pytest.mark.parametrize("level", ["worktree", "full", "full-submit"])
+def test_enforce_ok_changes_nothing_and_starts_no_agent(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, level: str
+) -> None:
+    launch_scene(fake_orca, git_repo, issue_dir)
+    before = folder_bytes(issue_dir)
+    data = run_enforce(fake_orca, git_repo, issue_dir, level)
+    assert data["status"] == "ok"
+    assert set(data) == {"status", "warning", "detail", "layers"}
+    assert data["layers"][0].startswith("L1 guard: effective")
+    assert folder_bytes(issue_dir) == before
+    assert not (issue_dir / "launch-result.json").exists()
+    pend = pending_dir(fake_orca)
+    assert not pend.exists() or not list(pend.iterdir())
+    assert launch_calls(fake_orca) == []
+
+
+def test_enforce_names_w_l2_absent_exactly_when_l2_is_not_owned(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    launch_scene(fake_orca, git_repo, issue_dir)
+    data = run_enforce(fake_orca, git_repo, issue_dir)
+    owned = data["layers"][1].startswith("L2 pre-push: owned ")
+    assert owned == (data["warning"] is None)
+    assert data["status"] == "ok"  # IR7_REFUSE is off: never a refusal for it
+    if not owned:
+        assert data["warning"] == "W-L2-ABSENT"
+
+
+def test_enforce_fails_with_w_enforcement_absent_and_names_the_condition(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    launch_scene(fake_orca, git_repo, issue_dir, hook=None)
+    before = folder_bytes(issue_dir)
+    data = run_enforce(fake_orca, git_repo, issue_dir)
+    assert data["status"] == "failed"
+    assert data["warning"] == "W-ENFORCEMENT-ABSENT"
+    assert "launch-level-guard.sh is not installed" in data["detail"]
+    assert data["layers"] is None
+    assert folder_bytes(issue_dir) == before
+    assert launch_calls(fake_orca) == []
+
+
+def test_enforce_without_a_worktree_record_fails(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    data = run_enforce(fake_orca, git_repo, issue_dir)
+    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
+
+
 # --- IR-4 preflight: one refusal per failing condition ------------------------
 
 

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
