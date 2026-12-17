27b92837e5f3d045753ef7b2ac6e1ee28daa6fdf
Review one task for spec compliance.

Task brief: ## Task 1: the manifest gate (design section 1.1 to 1.3)

In `src/superclaude/cli/review/manifest.py`, function `advance_stage`, refuse advancing `collected` when `m["t2_engine_effective"] == "panel"` and the number of distinct `reviewer_id` values with a recorded `collected` attempt (any completion) is below `m["reviewers_resolved"]`. Raise `Invalid` with the fixed message of design section 1.2. Add the 7 tests of design section 1.3 to `tests/review/test_review_manifest.py`, in the style of the neighbouring tests.

Acceptance criteria:
- AC1: `advance_stage` on a panel manifest at state `dispatched` with `reviewers_resolved` 3 and no attempts raises `mf.Invalid` whose text contains `0 recorded, 3 resolved` and `--stage collected --reviewer-id`.
- AC2: the same manifest advances `collected` once all three reviewers have a `collected` attempt, including one recorded `failed` and one `timed_out`.
- AC3: shadow and legacy manifests advance `collected` with no attempts, and an identical replay of a committed `collected` stage on a panel manifest returns `False`.
- AC4: the CLI `superclaude review manifest advance --stage collected` exits non-zero and prints the message on a panel manifest with no attempts.
- AC5: `uv run pytest tests/review/test_review_manifest.py` and `uv run pytest tests/review` pass, and `make lint` is clean.
Global constraints: - Contract 1.9.0 and the stable contract fields are unchanged; the default engine stays `legacy`.
- Shadow and legacy manifests must behave exactly as before.
- `SKILL.md` may change only inside section 4.3a (the shadow-confinement test enforces it).
- Only these files may change: `src/superclaude/cli/review/manifest.py`, `tests/review/test_review_manifest.py`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `tests/cli/reflect/test_panel_engine.py`, and new files under `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/`.
Start sha: 27b92837e5f3d045753ef7b2ac6e1ee28daa6fdf
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/manifest.py b/src/superclaude/cli/review/manifest.py
index 8dbd3fcfc..3477ca746 100644
--- a/src/superclaude/cli/review/manifest.py
+++ b/src/superclaude/cli/review/manifest.py
@@ -314,6 +314,19 @@ def advance_stage(m: dict, stage: str, payload: dict | None = None) -> bool:
         if res > req:
             raise Invalid("reviewers_resolved cannot exceed reviewers_requested")
         m["reviewers_requested"], m["reviewers_resolved"] = req, res
+    if stage == "collected" and m.get("t2_engine_effective") == "panel":
+        # attempts can only be recorded while their stage is open, so the check is here and not after
+        recorded = {
+            a["reviewer_id"] for a in m["attempts"] if a["stage"] == "collected"
+        }
+        resolved = m.get("reviewers_resolved") or 0
+        if len(recorded) < resolved:
+            raise Invalid(
+                f"collected needs a recorded attempt for every resolved reviewer: {len(recorded)} recorded, "
+                f"{resolved} resolved; record each missing one with: superclaude review manifest advance "
+                f"--out <dir> --stage collected --reviewer-id <id> --attempt-id 1 --completion complete "
+                f"(use the reviewer_id values of panel/resolution.json)"
+            )
     m["stages"][stage] = {
         "payload_sha256": digest,
         "outputs": dict(outputs),
diff --git a/tests/review/test_review_manifest.py b/tests/review/test_review_manifest.py
index 09b229153..d5fb8c654 100644
--- a/tests/review/test_review_manifest.py
+++ b/tests/review/test_review_manifest.py
@@ -52,6 +52,10 @@ def walk(m, upto="published"):
             if stage == "resolved"
             else {"outputs": {f"{stage}.json": h(stage)}}
         )
+        if stage == "collected" and m["t2_engine_effective"] == "panel":
+            # a panel run records one collected attempt per resolved reviewer, as the gate requires
+            for i in range(m["reviewers_resolved"]):
+                mf.record_attempt(m, "collected", f"w{i}", "a1", "complete")
         mf.advance_stage(m, stage, payload)
     return m
 
@@ -197,6 +201,67 @@ def test_attempt_inputs_are_checked():
         mf.record_attempt(m, "dispatched", "", "a1", "complete")
 
 
+# ------------------------------------------------------------ the panel collected gate
+
+COLLECTED = {"outputs": {"collected.json": h("c")}}
+
+
+def panel_at_dispatched():
+    return walk(fresh("panel"), "dispatched")  # 3 reviewers resolved
+
+
+def test_a_panel_run_cannot_collect_without_a_recorded_attempt_per_reviewer():
+    m = panel_at_dispatched()
+    with pytest.raises(mf.Invalid) as err:
+        mf.advance_stage(m, "collected", COLLECTED)
+    assert "0 recorded, 3 resolved" in str(err.value)
+    assert "--stage collected --reviewer-id" in str(err.value)
+    assert m["state"] == "dispatched"  # nothing was committed
+
+
+def test_a_failed_or_timed_out_reviewer_still_counts_as_recorded():
+    m = panel_at_dispatched()
+    mf.record_attempt(m, "collected", "t1b-1", "a1", "failed")
+    mf.record_attempt(m, "collected", "t4-1", "a1", "timed_out")
+    mf.record_attempt(m, "collected", "t2-1", "a1", "complete")
+    assert mf.advance_stage(m, "collected", COLLECTED) is True
+    assert m["reviewers_complete"] == 1  # the gate counts attempts, not completes
+
+
+def test_two_of_three_recorded_is_refused_and_the_third_opens_the_gate():
+    m = panel_at_dispatched()
+    mf.record_attempt(m, "collected", "t1b-1", "a1", "complete")
+    mf.record_attempt(m, "collected", "t4-1", "a1", "complete")
+    with pytest.raises(mf.Invalid, match="2 recorded, 3 resolved"):
+        mf.advance_stage(m, "collected", COLLECTED)
+    mf.record_attempt(m, "collected", "t2-1", "a1", "complete")
+    assert mf.advance_stage(m, "collected", COLLECTED) is True
+    assert m["reviewers_complete"] == 3
+
+
+def test_a_second_attempt_of_one_reviewer_does_not_count_twice():
+    m = panel_at_dispatched()
+    mf.record_attempt(m, "collected", "t1b-1", "a1", "failed")
+    mf.record_attempt(m, "collected", "t1b-1", "a2", "complete")
+    mf.record_attempt(m, "collected", "t4-1", "a1", "complete")
+    with pytest.raises(mf.Invalid, match="2 recorded, 3 resolved"):
+        mf.advance_stage(m, "collected", COLLECTED)
+
+
+@pytest.mark.parametrize("engine", ["shadow", "legacy"])
+def test_shadow_and_legacy_runs_collect_without_attempts_as_before(engine):
+    m = walk(fresh(engine), "dispatched")
+    assert mf.advance_stage(m, "collected", COLLECTED) is True
+
+
+def test_replaying_a_committed_collected_stage_on_a_panel_run_is_a_no_op():
+    m = panel_at_dispatched()
+    for rid in ("t1b-1", "t4-1", "t2-1"):
+        mf.record_attempt(m, "collected", rid, "a1", "complete")
+    assert mf.advance_stage(m, "collected", COLLECTED) is True
+    assert mf.advance_stage(m, "collected", COLLECTED) is False
+
+
 # ------------------------------------------------------------ resume
 
 
@@ -506,6 +571,31 @@ def test_advance_flow_with_replay_conflict_and_out_of_order(cli_run):
     assert half.exit_code != 0
 
 
+def test_cli_collected_is_refused_on_a_panel_run_without_attempts(cli_run):
+    tmp, snap = cli_run
+    panel = {"--t2-engine-requested": "panel", "--t2-engine-effective": "panel"}
+    run("init", *init_args(tmp, snap, **panel))
+    payload = tmp / "resolved.json"
+    payload.write_text(json.dumps(RESOLVED))
+    out = ["--out", str(tmp)]
+    assert (
+        run("advance", *out, "--stage", "resolved", "--payload", str(payload)).exit_code
+        == 0
+    )
+    assert run("advance", *out, "--stage", "dispatched").exit_code == 0
+    refused = run("advance", *out, "--stage", "collected")
+    assert refused.exit_code == 1, refused.output
+    assert "0 recorded, 3 resolved" in refused.output
+    assert "--stage collected --reviewer-id" in refused.output
+    for rid in ("t1b-1", "t4-1", "t2-1"):
+        rec = run(
+            "advance", *out, "--stage", "collected", "--reviewer-id", rid,
+            "--attempt-id", "1", "--completion", "complete",
+        )  # fmt: skip
+        assert rec.exit_code == 0, rec.output
+    assert run("advance", *out, "--stage", "collected").exit_code == 0
+
+
 def test_cli_publish_in_shadow_mode_records_hashes_of_the_legacy_files(cli_run):
     tmp, snap = cli_run
     run("init", *init_args(tmp, snap))
@@ -543,6 +633,15 @@ def test_cli_publish_from_a_staging_directory_uses_temporaries_and_renames(cli_r
     out = ["--out", str(tmp)]
     run("advance", *out, "--stage", "resolved", "--payload", str(payload))
     for stage in mf.STATES[2:-1]:
+        if (
+            stage == "collected"
+        ):  # the panel gate: one recorded attempt per resolved reviewer
+            for rid in ("t1b-1", "t4-1", "t2-1"):
+                rec = run(
+                    "advance", *out, "--stage", "collected", "--reviewer-id", rid,
+                    "--attempt-id", "1", "--completion", "complete",
+                )  # fmt: skip
+                assert rec.exit_code == 0, rec.output
         run("advance", *out, "--stage", stage)
     staging = tmp / "staging"
     staging.mkdir()


Codegraph context
index_state: fresh
checked_at: 2026-12-02T17:45Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1007
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1007
call codegraph only when index_state: fresh, never to widen scope
Q2b (codegraph_callers advance_stage, 19 rows, projectPath above): dependents outside the touched files are src/superclaude/cli/review/manifest_cmd.py:160 (advance_cmd, turns Invalid into a non-zero exit), src/superclaude/cli/review/manifest.py:534 (commit_published, stage published only, not affected), tests/cli/reflect/test_panel_contract_lint.py:429 and tests/cli/reflect/test_shadow_exit_script.py:43 (shadow or no collected stage on a panel manifest; both pass in tests/cli/reflect). Rows are leads.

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
