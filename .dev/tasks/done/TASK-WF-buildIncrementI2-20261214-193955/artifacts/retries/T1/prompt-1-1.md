74f90e77686361cea6a38b2807b9fc9ad41805a3
Review one task for spec compliance.

Task brief: ## Task 1: Make the selection rebuild read the live projection

In `<skill>/scripts/lib/selection.py`, `load_inputs` builds `board`, `state_of` and the `rows` list from `keys.tsv` and `board.tsv` only (the first snapshot), so after `live` finds that an issue moved to another iteration or closed, a rebuild from wave 5 still selects it. The `closed` reason is read from `row["state"]` of `rows` (line 143), so overlay both `rows` and `state_of`. When `live/plan-facts.tsv` exists, its `board_value` column replaces the board value of that key (`live.NOT_ON_BOARD` and `live.NO_ITERATION` mean no iteration) and its `state` column replaces the issue state. A key that `live` stopped reading because it left the plan keeps its last plan-facts row: `lib/live.py` `write` rewrites the file from the planned keys only, so change the `write` merge so rows of keys selected out stay (a rebuild must not select a moved story in again). Read through `lib/tables.py` with the `plan-facts.tsv` schema of `<skill>/data/tsv-schemas.json`. `load_inputs` has other callers that must keep working: `<skill>/scripts/iterplan.py` `_select` (line 1502), `lib/assignment.py` (line 374), `lib/workmap.py` (line 594) and `lib/writeplan.py` `load_inputs` (line 530); `lib/state.py` `WAVE_INPUTS[5]` already names `live/plan-facts.tsv`.

Failing-first tests in `<tests>/test_select.py` (it already calls `selection.load_inputs`, line 634): `board.tsv` puts WEB-1 in the target iteration and `live/plan-facts.tsv` puts it in "Iteration 3": WEB-1 is selected out with the closed reason `other-iteration`; a plan-facts row of a closed issue selects it out as `closed`; a second `live` after WEB-1 left the map keeps its plan-facts row, so a rebuild still selects it out; a run with no `live/plan-facts.tsv` selects exactly as before.

Acceptance criteria:
- The four cases are in `<tests>/test_select.py`; the first three fail on the base commit and pass after the change.
- `<nolive> uv run pytest <tests>/test_select.py <tests>/test_assign.py <tests>/test_map.py <tests>/test_never_overwrite.py <tests>/test_ongoing_live.py -q` passes, so the callers in `assignment.py`, `workmap.py` and `writeplan.py` still work.
- `<tests>/test_untrusted_sites.py` still passes.

AC ids (source order):
T1.AC1: The four cases are in `<tests>/test_select.py`; the first three fail on the base commit and pass after the change.
T1.AC2: `<nolive> uv run pytest <tests>/test_select.py <tests>/test_assign.py <tests>/test_map.py <tests>/test_never_overwrite.py <tests>/test_ongoing_live.py -q` passes, so the callers in `assignment.py`, `workmap.py` and `writeplan.py` still work.
T1.AC3: `<tests>/test_untrusted_sites.py` still passes.
Global constraints: ## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.
Start sha: 74f90e77686361cea6a38b2807b9fc9ad41805a3
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
index ba8ceb5b8..ef19f0c73 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
@@ -372,8 +372,13 @@ def write(
     )
     files = [f"live/{stamp}.tsv", f"live/{stamp}.json"]
     target = folder / "plan-facts.tsv"
+    # A key that left the plan (selected out, moved) keeps its last row: a rebuild of the selection reads it, so the key must not come
+    # back in from the first snapshot. Only keys this read covers are replaced.
+    now_keys = {r["key"] for r in result["rows"]}
+    kept = [r for r in (previous_projection(run) or []) if r["key"] not in now_keys]
+    merged = sorted(result["rows"] + kept, key=lambda r: keymod.parse_key(r["key"]))
     changed = tables.write(
-        target, result["rows"], "plan-facts.tsv"
+        target, merged, "plan-facts.tsv"
     )  # False and untouched when the bytes are the same
     if changed:
         files.append("live/plan-facts.tsv")
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
index 2f40fb65c..936990391 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
@@ -323,6 +323,17 @@ def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
         {r["key"]: r["iteration"] for r in _read(run, "board.tsv") if r["iteration"]}
     )
     state_of = {k: r["state"] for k, r in keys_rows.items()}
+    # The last live read beats the first snapshot: an issue that moved to another iteration or closed since then must not be selected
+    # again by a rebuild. `live` is imported here because it imports the map loader, which imports this module.
+    from . import live
+
+    for r in _read(run, "live", "plan-facts.tsv"):
+        if r["board_value"] in (live.NOT_ON_BOARD, live.NO_ITERATION):
+            board.pop(r["key"], None)
+        else:
+            board[r["key"]] = r["board_value"]
+        state_of[r["key"]] = r["state"]
+    rows = [{**r, "state": state_of.get(r["key"], r["state"])} for r in rows]
     children: dict = {}
     for p in _read(run, "parents.tsv"):
         if state_of.get(p["child"]) == "open":
diff --git a/tests/skills/iteration_plan/test_select.py b/tests/skills/iteration_plan/test_select.py
index 2a7485fd4..fab58c4fa 100644
--- a/tests/skills/iteration_plan/test_select.py
+++ b/tests/skills/iteration_plan/test_select.py
@@ -2,7 +2,7 @@
 
 import iterplan  # noqa: E402
 import pytest
-from lib import selection, state, tables  # noqa: E402
+from lib import live, selection, state, tables  # noqa: E402
 
 from .snapworld import World, install_home, issue, item, make_run  # noqa: E402
 
@@ -669,3 +669,110 @@ def test_load_inputs_reads_the_run_files(box):
 
 def iterplan_config(box):
     return iterplan.Ctx(args=None, run=box, session="s1").config()
+
+
+def fact(key, state="open", board_value="Iteration 3"):
+    """One row of live/plan-facts.tsv (the projection `live` keeps)."""
+    return {
+        **dict.fromkeys(live.FACT_COLUMNS, ""),
+        "key": key,
+        "state": state,
+        "board_value": board_value,
+        "blocker_read": "ok",
+        "carry": "no",
+        "picked_up": "no",
+    }
+
+
+def facts_world(box, facts_rows=None):
+    """WEB-1 and WEB-2, both on the board in the target iteration (first snapshot); returns {key: (in_out, reason)} of a rebuild."""
+    box.p("plan").mkdir(exist_ok=True)
+    krow = lambda k, n: {  # noqa: E731
+        "key": k,
+        "repo": "sample-org/web",
+        "repo_node_id": "R1",
+        "number": str(n),
+        "issue_node_id": f"I{n}",
+        "state": "open",
+        "title": f"T {k}",
+        "assignees": "",
+        "board_item_id": "",
+        "iteration": "",
+    }
+    tables.write(box.p("keys.tsv"), [krow("WEB-1", 1), krow("WEB-2", 2)])
+    tables.write(
+        box.p("board.tsv"),
+        [
+            {
+                "key": k,
+                "item_id": f"PVTI_{k}",
+                "iteration": "Iteration 3",
+                "status": "",
+                "size": "",
+            }
+            for k in ("WEB-1", "WEB-2")
+        ],
+    )
+    tables.write(
+        box.p("manifest.tsv"),
+        [
+            {"key": k, "input_file": f"inputs/{k}.md", "batch": "01"}
+            for k in ("WEB-1", "WEB-2")
+        ],
+    )
+    box.p("cards").mkdir(exist_ok=True)
+    box.p("cards", "batch-01.md").write_text(
+        "Status: complete\n\n" + card_text("WEB-1") + card_text("WEB-2"),
+        encoding="utf-8",
+    )
+    if facts_rows is not None:
+        box.p("live").mkdir(exist_ok=True)
+        tables.write(box.p("live", "plan-facts.tsv"), facts_rows)
+    inp = selection.load_inputs(
+        box,
+        iterplan_config(box),
+        {
+            "iteration": {"title": "Iteration 3"},
+            "ending_iteration": {"title": "Iteration 2"},
+        },
+    )
+    return {r["key"]: (r["in_out"], r["reason"]) for r in selection.decide(inp)}
+
+
+def test_a_rebuild_without_a_live_read_selects_as_the_first_snapshot_did(box):
+    assert facts_world(box)["WEB-1"][0] == "in"
+
+
+def test_a_rebuild_reads_the_live_board_value_and_drops_an_issue_that_moved(box):
+    rows = facts_world(box, [fact("WEB-1", board_value="Iteration 9")])
+    assert rows["WEB-1"] == ("out", "other-iteration")
+    assert rows["WEB-2"][0] == "in"  # no plan-facts row: the first snapshot stands
+
+
+def test_a_rebuild_reads_the_live_state_and_drops_a_closed_issue(box):
+    rows = facts_world(box, [fact("WEB-1", state="closed")])
+    assert rows["WEB-1"] == ("out", "closed")
+
+
+def test_a_live_row_means_no_iteration_when_the_item_has_none_or_is_off_the_board(box):
+    for value in (live.NO_ITERATION, live.NOT_ON_BOARD):
+        rows = facts_world(box, [fact("WEB-1", board_value=value)])
+        assert rows["WEB-1"][0] == "in", value
+
+
+def test_the_live_write_keeps_the_projection_row_of_a_key_that_left_the_plan(box):
+    box.p("live").mkdir(exist_ok=True)
+    tables.write(
+        box.p("live", "plan-facts.tsv"),
+        [fact("WEB-1", board_value="Iteration 9"), fact("WEB-2")],
+    )
+    result = {
+        "detail": [],
+        "rows": [fact("WEB-2")],
+        "owner_counts": {},
+        "new_issues": [],
+    }
+    live.write(box, result, "20261215T000000Z", "2026-12-15T00:00:00Z", [])
+    kept = {r["key"]: r for r in tables.read(box.p("live", "plan-facts.tsv"))}
+    assert kept["WEB-1"]["board_value"] == "Iteration 9" and "WEB-2" in kept
+    assert facts_world(box)["WEB-1"] == ("out", "other-iteration")


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): `selection.load_inputs` is also called by iterplan.py `_select`, lib/assignment.py and lib/workmap.py (via the map loader) and lib/writeplan.py `load_inputs`; none of these files is in the diff. `live.write` is called only by iterplan.py `_live` (not in the diff). The task's acceptance command runs test_assign, test_map, test_never_overwrite and test_ongoing_live and they pass (268 passed).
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
