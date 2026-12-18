b13843d493251bf671ba712cd447516baf752922
Review one task for spec compliance.

Task brief: Task 3 of the plan. Its text and acceptance criteria (AC ids T3.AC1, T3.AC2, ... in source order, one per bullet under "Acceptance criteria:") follow.
## Task 3: Pin the lifecycle field the watcher reads in tests/sweep/test_watch_contract.py and tests/sweep/test_classify.py

In `tests/sweep/test_watch_contract.py`, add a test that uses the existing `payload` fixture and the existing `locations`, `rename` and `missing_fields` helpers: every row of the real sweep payload carries `detail.dimensions.lifecycle` as one of `settled`, `running` or `unknown`, and renaming that path is reported by `missing_fields(mutated, ("rows[].detail.dimensions.lifecycle",))` as exactly that path. Do not edit `src/superclaude/cli/sweep/contract.py`: this local pin replaces adding the path to `WATCH_CONSUMED_FIELDS`, which would take a file outside the issue's allowed list.

In `tests/sweep/test_classify.py`, add a test that classifies Orca rows with outcomes `succeeded`, `partial`, `failed`, none and `in_progress`, passes each result through the production `to_json` and asserts the row's `detail.dimensions.lifecycle`: `settled` for the first three, `unknown` for none, `running` for `in_progress` (MF-1). Build it with `ctx = make_ctx(now)` and `report_module.to_json(run(sweep_input(now, orca_rows=[orca(outcome=o)]), ctx), ctx, "")`, where `report_module` is the already-imported `superclaude.cli.sweep.report`.

Acceptance criteria:
- Both new tests pass on the unfixed code (they pin producer behaviour the fix relies on) and are named so a reader sees they guard the watcher's lifecycle input.
- If the `to_json` assertion cannot be built with the existing helpers, stop and ask before dropping it (MF-1).
- `uv run pytest tests/sweep/test_watch_contract.py tests/sweep/test_classify.py` passes.

Global constraints: the plan Constraints section follows.
## Constraints

- Edit only the files named in the tasks: `src/superclaude/cli/coord_watch/observation.py`, `tests/coord_watch/test_observation.py`, `tests/coord_watch/test_module.py`, `tests/sweep/test_watch_contract.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/cli/sweep/probes.py`, `classify.py`, `contract.py`, `models.py`, `src/superclaude/cli/coord_watch/changes.py`, `pending.py`, `module.py` or any documentation file in this change; the issue says to stop and ask first if another file is needed.
- Every exemption compares by exact equality: the lifecycle value `"settled"`, the note strings `NOTE_EXITED_UNREADABLE` and `NOTE_CONTRACT_UNREADABLE`, and the reason text `worktree removed: contract gone`. No prefix, substring or regular-expression match on a lifecycle, note or reason text in the new exemption code; exact equality only. Exact membership of a dispatch id in `gone_only`, `cut_shows`, `contract_gaps` or `cleaned`, and the unchanged `startswith(UNREAD_NOTES)` trigger, are allowed (MF-2).
- Do not change the rule for a transcript or `claude project` source, a worker-list source, a cut worker-show, `outside root`, `kept copy refused: ...`, or any other note; do not touch `ASK_SOURCE_PREFIXES`.
- Reading the Git state of a large worktree (the 8 MiB `check-attr` output limit in `probes.py`) is deferred: an unscanned `git status` source already does not block seeding, and the deferral is recorded in the pull request, not fixed here.
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The reduced live payload `./artifacts/live-payload-reduced.json`, the replay script `./artifacts/replay_tick.py` and the unfixed-code witness `./artifacts/hc1-negative-witness-unfixed.txt` already exist there.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include every file listed in these tasks.

Start sha: b13843d493251bf671ba712cd447516baf752922

Diff against the start snapshot: output of `git diff b13843d493251bf671ba712cd447516baf752922 -- tests/sweep/test_watch_contract.py tests/sweep/test_classify.py` follows, then the full contents of any untracked file in the touched set, then the Codegraph context block.
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index 60e352444..2d7fcce5b 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -741,6 +741,32 @@ def test_rule1_gate_policy_none_declines_and_a_wait_reaches_rule_4(now):
     assert declined.class_name != WAITING and N_ASK in declined.notes
 
 
+@pytest.mark.parametrize(
+    ("outcome", "lifecycle"),
+    [
+        ("succeeded", "settled"),
+        ("partial", "settled"),
+        ("failed", "settled"),
+        (None, "unknown"),
+        ("in_progress", "running"),
+    ],
+)
+def test_the_lifecycle_the_change_watcher_reads_leaves_to_json_with_its_row(
+    now, outcome, lifecycle
+):
+    """Issue 1443: the change watcher reads a row as settled only when ``detail.dimensions.lifecycle``
+    is exactly "settled", so the real producer is pinned here: the row and its JSON agree."""
+    ctx = make_ctx(now)
+    result = run(sweep_input(now, orca_rows=[orca(outcome=outcome)]), ctx)
+
+    data = report_module.to_json(result, ctx, "")
+
+    assert by_id(result)["orca:D1"].row.lifecycle == lifecycle
+    assert [
+        (r["row_id"], r["detail"]["dimensions"]["lifecycle"]) for r in data["rows"]
+    ] == [("orca:D1", lifecycle)]
+
+
 def test_rule1_without_orca_row_declines_unless_ruling_halt(now):
     plain = classify(row(contract=contract("blocked", reason="q")), make_ctx(now))
     assert (plain.class_name, plain.notes) == (UNKNOWN, (N_NOT_OBSERVED,))
diff --git a/tests/sweep/test_watch_contract.py b/tests/sweep/test_watch_contract.py
index 5a3304e92..54c81b5a2 100644
--- a/tests/sweep/test_watch_contract.py
+++ b/tests/sweep/test_watch_contract.py
@@ -152,6 +152,26 @@ def test_a_deleted_or_renamed_watched_path_is_reported_by_the_presence_check(
     assert missing_fields(mutated) == [path]
 
 
+# The change watcher reads one more path, ``rows[].detail.dimensions.lifecycle`` (issue 1443): a row whose
+# lifecycle is exactly "settled" may be read although its contract and exit evidence never can be. The path
+# is not in ``WATCH_CONSUMED_FIELDS`` (``contract.py`` is outside this change), so this file pins it alone;
+# ``TYPES`` above must keep the same keys as ``WATCH_CONSUMED_FIELDS``.
+LIFECYCLE = "rows[].detail.dimensions.lifecycle"
+
+
+def test_every_row_carries_a_lifecycle_the_watcher_can_read(payload):
+    found = locations(payload, LIFECYCLE)
+
+    assert missing_fields(payload, (LIFECYCLE,)) == []
+    assert payload["rows"] and len(found) == len(payload["rows"])
+    for node, key in found:
+        assert node[key] in {"settled", "running", "unknown"}, node[key]
+
+
+def test_a_renamed_lifecycle_path_is_reported_by_the_presence_check(payload):
+    assert missing_fields(rename(payload, LIFECYCLE), (LIFECYCLE,)) == [LIFECYCLE]
+
+
 def test_the_quiet_list_is_the_watch_list_without_observed_at_or_a_subset_of_it():
     watch = set(contract.WATCH_CONSUMED_FIELDS)
     quiet = set(contract.QUIET_FINGERPRINT_FIELDS)

Codegraph context
index_state: fresh
checked_at: 2026-12-18T00:33:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1443
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1443
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): none found; Q2b ran on the Grep/Read floor.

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
