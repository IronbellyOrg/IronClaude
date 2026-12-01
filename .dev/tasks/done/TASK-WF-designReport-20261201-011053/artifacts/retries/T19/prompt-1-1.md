f8279a2e1c681515cb3f0ae1cf151e48c73538b1
Review one task for spec compliance.

Task brief: ## Task 19: Build level full-submit behind the refusal switch

Depends on: Task 4, Task 8

In `src/superclaude/cli/issue_pipeline/handoff.py` add the module constant `SUBMIT_AUTHORIZED = False` (the one-boolean pattern of `IR7_REFUSE` in `orca_worktree.py:865` and `GOVERNED_LEVELS_ALLOWED` of the watcher), and make `mark(..., to_state="start-reserved")` refuse a record whose `level` is `full-submit` with `{"status": "blocked", "reason": "submit-not-authorized"}` while it is false, as one of the checks that run before the intent file is created (Task 4). The contract text refuses `full-submit` earlier, at step H3 before `adopt-create` (Task 15); this code check is the backstop. Confirm that `handoff-create` still accepts `full-submit` and that `brief.build(..., level="full-submit")` (Task 8) works, so enabling the level later is one boolean plus the owner's approval of amendment A5 in `WORKER-CONTRACT.md`, which this task does not write. Add tests to `tests/issue_pipeline/test_handoff.py` and `tests/issue_pipeline/test_handoff_cli.py`.

Acceptance criteria:
- A `full-submit` record is created and listed, and `handoff-mark --to start-reserved` for it returns `blocked` with `submit-not-authorized`, creates no intent file and leaves the revision unchanged.
- With the constant patched to true in the test only, the same mark succeeds and creates the intent file.
- Levels `worktree` and `full` are unaffected by the switch.
- The replacement for AC-9 holds: no code path starts a `full-submit` agent while the constant is false.
- The source gates of Section 7 pass for the whole change: `uv run pytest`, `make lint` and `make verify-sync`.

AC ids: T19.AC1, T19.AC2, T19.AC3, T19.AC4, T19.AC5 (in the order of the Acceptance criteria bullets)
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
Start sha: f8279a2e1c681515cb3f0ae1cf151e48c73538b1
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/handoff.py b/src/superclaude/cli/issue_pipeline/handoff.py
index 9ebbb3ba9..4830f9569 100644
--- a/src/superclaude/cli/issue_pipeline/handoff.py
+++ b/src/superclaude/cli/issue_pipeline/handoff.py
@@ -497,6 +497,10 @@ def _rewrite(folder: Path, name: str, doc: dict[str, Any]) -> None:
 
 # ---- start intent and by-dispatch pointer (plan Task 4) ----
 
+# Refusal switch for level full-submit: enabling it is this boolean plus the
+# owner's approval of amendment A5 in WORKER-CONTRACT.md.
+SUBMIT_AUTHORIZED = False
+
 INTENT_SUFFIX = ".start-intent"
 DISPATCH_DIR = "by-dispatch"
 
@@ -590,6 +594,8 @@ def mark(
                 new["cleanup"]["claim"] in ("retired", "already_gone", "blocked"),
                 "cleanup-missing",
             )
+            if new["level"] == "full-submit" and not SUBMIT_AUTHORIZED:
+                return _result("blocked", doc, "submit-not-authorized", hid)
         if target == "coordinator-agent-started":
             _need(new["execution"]["dispatch_id"] is not None, "dispatch-missing")
         validate_record(new)
diff --git a/tests/issue_pipeline/test_handoff.py b/tests/issue_pipeline/test_handoff.py
index bf6c18654..8dfdb338e 100644
--- a/tests/issue_pipeline/test_handoff.py
+++ b/tests/issue_pipeline/test_handoff.py
@@ -735,3 +735,50 @@ def test_attempts_never_overwrite_after_the_full_chain(tmp_path: Path) -> None:
     assert res["status"] == "written"
     assert path.read_bytes() == before
     assert len(ho.read_all(tmp_path)) == 2
+
+
+# ---- full-submit refusal switch (plan Task 19) ----
+
+
+def test_full_submit_record_is_created_and_listed(tmp_path: Path) -> None:
+    hid, _ = made(tmp_path, level="full-submit")
+    assert [r["level"] for r in ho.read_all(tmp_path)] == ["full-submit"]
+    assert ho.SUBMIT_AUTHORIZED is False
+    assert hid
+
+
+def test_full_submit_reservation_is_refused_while_the_switch_is_false(
+    tmp_path: Path,
+) -> None:
+    hid, path = made(tmp_path, level="full-submit")
+    before = path.read_bytes()
+    res = ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
+    assert res["status"] == "blocked"
+    assert res["reason"] == "submit-not-authorized"
+    assert res["revision"] == 1 and res["state"] == "handed-off"
+    assert not intent_path(tmp_path, hid).exists()
+    assert path.read_bytes() == before
+
+
+def test_full_submit_reservation_succeeds_with_the_switch_patched_true(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    hid, _ = made(tmp_path, level="full-submit")
+    monkeypatch.setattr(ho, "SUBMIT_AUTHORIZED", True)
+    res = ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
+    assert res["status"] == "written" and res["revision"] == 2
+    assert intent_path(tmp_path, hid).is_file()
+
+
+@pytest.mark.parametrize("level", ["worktree", "full"])
+def test_other_levels_are_unaffected_by_the_switch(tmp_path: Path, level: str) -> None:
+    hid, _ = made(tmp_path, level=level)
+    res = ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
+    assert res["status"] == "written"
+    assert intent_path(tmp_path, hid).is_file()
+
+
+def test_brief_build_still_accepts_full_submit() -> None:
+    from superclaude.cli.issue_pipeline import brief
+
+    assert brief.build(452, "implement", None, "a" * 32, "full-submit")
diff --git a/tests/issue_pipeline/test_handoff_cli.py b/tests/issue_pipeline/test_handoff_cli.py
index b948ecece..1cba3e1c5 100644
--- a/tests/issue_pipeline/test_handoff_cli.py
+++ b/tests/issue_pipeline/test_handoff_cli.py
@@ -219,3 +219,22 @@ def test_held_lock_prints_retry_and_exits_75(folder, inputs) -> None:
             )
         )
         assert create.exit_code == 75
+
+
+def test_full_submit_is_created_listed_and_its_reservation_is_refused(
+    folder, inputs
+) -> None:
+    res = _run(*_create_args(folder, inputs, **{"--level": "full"}), "--submit")
+    assert res.exit_code == 0, res.output
+    rec = _show(folder)[0]
+    assert rec["level"] == "full-submit"
+    go = _mark(
+        folder, rec["handoff_id"], 1, "--to", "start-reserved",
+        "--set", "cleanup.claim=blocked", "--set", "cleanup.reason=claim-handle-unknown",
+        "--set", f"execution.nonce={'a' * 32}", "--set", "execution.start_intent_id=i-1",
+    )  # fmt: skip
+    out = json.loads(go.output)
+    assert out["status"] == "blocked" and out["reason"] == "submit-not-authorized"
+    assert out["revision"] == 1
+    assert not list((folder / "handoff").glob("*.start-intent"))
+    assert _show(folder)[0]["revision"] == 1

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
