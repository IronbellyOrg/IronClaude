2f06b151f06de4eda030f1d660b0eeb43ac828ef
Review one task for spec compliance.

Task brief: ## Task 18: Add the write cases to `test_release_order.py` and `test_never_overwrite.py`

I-1 holds the planning cases of these files. Add the cases that run the writes (each beside a passing case), using the same world builders (`<tests>/snapworld.py` `World`, `make_run`; the `inputs` and `plan_of` helpers in each file) and the order approve, `live`, `plan-writes`, `apply`: in `<tests>/test_release_order.py` the per-story order of section 11.1 as the journal shows it (`board-add`, `iteration`, ruled removals, owner add, label, `pipeline`, `status`, then `approved` last); `approved` written only after every other row is `verified`, `already-correct` or a non-blocking `left-alone` row and read back; never on an issue already approved, which also gets no label, Pipeline or Status; never on one whose approval cannot be read; a failed earlier row holds `approved` back; a Pipeline or Status that was `already-correct` at planning and changed before `apply` is journaled `drift` on its re-read row and holds `approved` back; a repository whose approver rule is `no` or `unknown` and a story the writer owns get no `approved` call (no row at planning); an open blocker, an open `hard` prerequisite and a failed blocker read get no `approved` row at planning, and the same conditions appearing after planning make the guard refuse (the guard cases of Task 14 run through `apply` here); an assignee set that is not exactly the owner gets none; the 81st trigger-labelled story of one owner is not labelled; a `Date` header in the label's second makes `apply` wait and then write once; `None` is never written. In `<tests>/test_never_overwrite.py`: for each piece, not set is written, at the planned value is `already-correct` with no write call, another value is `left-alone` with no write call and the brief's "Left alone" section lists it; a leaving person's story with an `assignee-remove` ruling ends with exactly the owner assigned and gets `approved`, and the same story with no ruling keeps the old login and gets none; a value that changes after planning is `drift`, never overwritten; a `move` ruling's `iteration` row is the only Iteration write over a set value.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_release_order.py <tests>/test_never_overwrite.py -q` passes and each new negative asserts both the journal state and that `FakeGh.write_calls()` holds no call for the refused piece.
- The existing planning cases of both files are unchanged and pass.

Depends on: Task 15

AC ids (source order):
T18.AC1: `<nolive> uv run pytest <tests>/test_release_order.py <tests>/test_never_overwrite.py -q` passes and each new negative asserts both the journal state and that `FakeGh.write_calls()` holds no call for the refused piece.
T18.AC2: The existing planning cases of both files are unchanged and pass.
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
Start sha: 2f06b151f06de4eda030f1d660b0eeb43ac828ef
Diff against the start snapshot: diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
index 6b59dd58b..a4eb2acf0 100644
--- a/tests/skills/iteration_plan/test_apply.py
+++ b/tests/skills/iteration_plan/test_apply.py
@@ -158,6 +158,7 @@ from .conftest import FakeGh  # noqa: E402
 from .snapworld import World, issue, item, single  # noqa: E402
 from .test_ongoing_live import (  # noqa: E402,F401
     TRIGGER,
+    build_live_box,
     live_box,
     run_live,
     write_cards,
@@ -217,11 +218,20 @@ def set_iteration(world, number, title):
 
 @pytest.fixture
 def world(request):
+    return build_world(getattr(request, "param", {}))
+
+
+@pytest.fixture
+def apply_world(request):
+    """The same world under a name of its own, for the test files whose own `world` fixture is another one."""
+    return build_world(getattr(request, "param", {}))
+
+
+def build_world(opts):
     """WEB-12 is on the board with no Iteration, WEB-13 is not on the board, WEB-123 and DOCS-5 are in Iteration 3.
 
-    An indirect parameter changes WEB-12: `assignees` (its assignee logins), `nodes` (its other field values on the board),
-    `iteration` (its Iteration on the board), `blocked` (the blockers GitHub lists for it)."""
-    opts = getattr(request, "param", {})
+    The options change WEB-12: `assignees` (its assignee logins), `nodes` (its other field values on the board),
+    `iteration` (its Iteration on the board), `blocked` (the blockers GitHub lists for it), and `labelled` (that many more open stories of the owner that carry the trigger label)."""
     w = World()
     w.issues["sample-org/web"] = [
         issue(12, opts.get("assignees", ["lou-sample"])),
@@ -229,6 +239,12 @@ def world(request):
         issue(13),
     ]
     w.issues["sample-org/docs"] = [issue(5)]
+    for number in range(
+        200, 200 + opts.get("labelled", 0)
+    ):  # stories of the owner that already carry the trigger label
+        extra = issue(number, ["lou-sample"])
+        extra["labels"] = [{"name": TRIGGER}]
+        w.issues["sample-org/web"].append(extra)
     for rows in w.issues.values():
         for i in rows:
             i[
@@ -236,7 +252,7 @@ def world(request):
             ] = []  # the approval can be read: nothing is approved
     first = bare_item(12)
     first["fieldValues"]["nodes"] = list(opts.get("nodes", []))
-    if opts.get("blocked"):
+    if "blocked" in opts:  # a list of blockers, or None for a read GitHub refuses
         w.blocked[(WEB_ISSUES, 12)] = opts["blocked"]
     w.board = [
         first,
@@ -523,6 +539,20 @@ def write_calls(world):
 
 @pytest.fixture
 def planned(world, live_box, capsys, monkeypatch):
+    return make_planned(world, live_box, capsys, monkeypatch)
+
+
+@pytest.fixture
+def apply_box(apply_world, tmp_path, monkeypatch, capsys):
+    return build_live_box(apply_world, tmp_path, monkeypatch, capsys)
+
+
+@pytest.fixture
+def apply_planned(apply_world, apply_box, capsys, monkeypatch):
+    return make_planned(apply_world, apply_box, capsys, monkeypatch)
+
+
+def make_planned(world, live_box, capsys, monkeypatch):
     """A run with the live read and `apply-plan.tsv` of two watcher stories, and a gh whose account is the writer."""
     cfg = json.loads(live_box.p("config.lock.json").read_text())
     owner = next(p["id"] for p in cfg["people"] if p["role"] != "approver")
diff --git a/tests/skills/iteration_plan/test_never_overwrite.py b/tests/skills/iteration_plan/test_never_overwrite.py
index 62ec4380d..6f4224f72 100644
--- a/tests/skills/iteration_plan/test_never_overwrite.py
+++ b/tests/skills/iteration_plan/test_never_overwrite.py
@@ -3,13 +3,37 @@
 is read again, a piece set to another value is left alone, and the skill never plans a write over a set value."""
 
 import json
+import types
 
 import iterplan  # noqa: E402
 import pytest
+from lib import brief, state, tables, writeplan  # noqa: E402
 from lib import rulings as rulings_mod  # noqa: E402
-from lib import state, tables, writeplan  # noqa: E402
 from lib.live import NO_ITERATION, NOT_ON_BOARD  # noqa: E402
 
+from .snapworld import single  # noqa: E402
+from .test_apply import (  # noqa: E402,F401
+    APPROVED12,
+    E12,
+    E13,
+    LABELS12,
+    LABELS13,
+    add_ruling,
+    apply_box,
+    apply_planned,
+    apply_world,
+    final_of,
+    go,
+    iteration_edits,
+    logins,
+    make_move,
+    rows_of,
+    set_iteration,
+    shapes,
+    states_of,
+    verb,
+    web_issue,
+)
 from .test_ongoing_live import live_box, run_live, world, write_cards  # noqa: E402,F401
 
 LABEL = "issue-watch:trigger"
@@ -759,3 +783,241 @@ def test_the_verb_refuses_without_a_map_or_with_a_stale_live_read(
     code, line = call()
     assert code == 4 and "E-ITER-LIVE-STALE" in line  # a map but no live read of it
     assert state.load_state(live_box)["generation"] >= 0
+
+
+# ================================================================ the writes: the never-overwrite rule, as the journal and the write calls show it
+def left_alone_text(run):
+    """What the approval brief's "Left alone" section says about the plan rows of this run."""
+    rows = tables.read(run.p("apply-plan.tsv"))
+    return brief.left_alone_section(
+        types.SimpleNamespace(rows=rows, mark=lambda key: key)
+    )
+
+
+def calls_of(run, kind, number):
+    """The write calls that touch one piece of one story."""
+    item = f"PVTI_sample-org-web_{number}"
+    field = {"iteration": "F_iter", "pipeline": "F_pipe", "status": "F_status"}
+    out = []
+    for c in shapes(run.world):
+        if kind == "board-add" and c == ("item-add", f"sample-org/web/issues/{number}"):
+            out.append(c)
+        elif kind in field and c[:3] == ("item-edit", item, field[kind]):
+            out.append(c)
+        elif (
+            kind == "assignee-add"
+            and c[1] == f"repos/sample-org/web/issues/{number}/assignees"
+        ):
+            out.append(c)
+        elif (
+            kind == "trigger-label"
+            and c[1] == f"repos/sample-org/web/issues/{number}/labels"
+        ):
+            out.append(c)
+    return out
+
+
+# (what the board holds for WEB-12 when the plan is made) -> (the state of its row after the run, whether the run wrote it)
+PIECES = [
+    ("iteration", {}, "verified", True),
+    ("iteration", {"iteration": "Iteration 4"}, "already-correct", False),
+    ("iteration", {"iteration": "Iteration 3"}, "left-alone", False),
+    ("assignee-add", {"assignees": []}, "verified", True),
+    ("assignee-add", {}, "already-correct", False),
+    ("assignee-add", {"assignees": ["max-sample"]}, "left-alone", False),
+    ("pipeline", {}, "verified", True),
+    ("pipeline", {"nodes": [single("Pipeline", "Worktree")]}, "already-correct", False),
+    ("pipeline", {"nodes": [single("Pipeline", "Full")]}, "left-alone", False),
+    ("status", {}, "verified", True),
+    ("status", {"nodes": [single("Status", "Ready")]}, "already-correct", False),
+    ("status", {"nodes": [single("Status", "Research")]}, "left-alone", False),
+]
+
+
+@pytest.mark.parametrize(
+    "apply_world,kind,state,writes",
+    [(opts, kind, state, writes) for kind, opts, state, writes in PIECES],
+    indirect=["apply_world"],
+    ids=[f"{k}-{s}" for k, _, s, _ in PIECES],
+)
+def test_each_piece_is_written_only_when_it_is_not_set_and_a_set_value_is_never_written_over(
+    apply_world, apply_planned, capsys, kind, state, writes
+):
+    go(capsys, apply_planned)
+    assert final_of(apply_planned, "WEB-12", kind) == state
+    assert len(calls_of(apply_planned, kind, 12)) == (1 if writes else 0)
+    action = next(
+        r["action id"]
+        for r in tables.read(apply_planned.p("apply-plan.tsv"))
+        if r["story key"] == "WEB-12" and r["kind"] == kind
+    )
+    mine = [r["state"] for r in rows_of(apply_planned) if r["action id"] == action]
+    assert mine == (["intent", "verified"] if writes else [state])
+    text = left_alone_text(apply_planned)
+    if state == "left-alone":
+        assert "## Left alone" in text and "WEB-12" in text
+        assert (
+            f"the {kind} is already set to" in text
+            if kind != "assignee-add"
+            else "still has max-sample assigned" in text
+        )
+    else:
+        assert "WEB-12" not in text
+
+
+def test_a_board_row_is_written_for_a_story_that_is_not_on_the_board_and_read_again_for_one_that_is(
+    apply_planned, capsys
+):
+    go(capsys, apply_planned)
+    assert final_of(apply_planned, "WEB-13", "board-add") == "verified"
+    assert len(calls_of(apply_planned, "board-add", 13)) == 1
+    assert final_of(apply_planned, "WEB-12", "board-add") == "already-correct"
+    assert (
+        calls_of(apply_planned, "board-add", 12) == []
+    )  # board-add has no other value to leave alone
+
+
+def test_a_trigger_label_the_issue_carries_already_is_read_again_and_not_added(
+    apply_planned, capsys
+):
+    web_issue(apply_planned.world, 12)["labels"].append({"name": LABEL})
+    apply_planned.world.events[
+        ("sample-org/web", 12)
+    ] = [  # the label has its event, as one added by a person has
+        {
+            "event": "labeled",
+            "label": {"name": LABEL},
+            "created_at": apply_planned.hub.LABELED_AT,
+        }
+    ]
+    replan(apply_planned, capsys)
+    go(capsys, apply_planned)
+    assert final_of(apply_planned, "WEB-12", "trigger-label") == "already-correct"
+    assert calls_of(apply_planned, "trigger-label", 12) == []
+    assert final_of(apply_planned, "WEB-13", "trigger-label") == "verified"
+    assert len(calls_of(apply_planned, "trigger-label", 13)) == 1
+
+
+def replan(run, capsys):
+    """Read the board again and write the plan again, after the test changed the world the plan is built from."""
+    assert run_live(run, capsys)[0] == 0
+    assert verb(capsys, run, "plan-writes")[0] == 0
+
+
+def set_single(world, number, field, value):
+    """Give the Project item of WEB-<number> another value of one single-select field."""
+    node = next(i for i in world.board if i["content"]["number"] == number)
+    node["fieldValues"]["nodes"] = [
+        n
+        for n in node["fieldValues"]["nodes"]
+        if (n.get("field") or {}).get("name") != field
+    ] + [single(field, value)]
+
+
+# ---------------------------------------------------------------- a value that changes between the plan and the run
+@pytest.mark.parametrize(
+    "apply_world,kind",
+    [
+        ({}, "iteration"),
+        ({}, "pipeline"),
+        ({}, "status"),
+        ({"assignees": []}, "assignee-add"),
+    ],
+    indirect=["apply_world"],
+)
+def test_a_value_that_changes_after_planning_is_drift_and_is_never_overwritten(
+    apply_world, apply_planned, capsys, kind
+):
+    world = apply_planned.world  # the piece was not set when the plan was made ...
+    if kind == "iteration":
+        set_iteration(world, 12, "Iteration 3")
+    elif kind == "assignee-add":
+        web_issue(world, 12)["assignees"].append({"login": "max-sample"})
+    else:
+        set_single(
+            world, 12, kind.capitalize(), "Full" if kind == "pipeline" else "Research"
+        )
+    go(capsys, apply_planned, code=1)  # ... and it is when the run reads it
+    assert final_of(apply_planned, "WEB-12", kind) == "drift"
+    assert calls_of(apply_planned, kind, 12) == []
+    assert "intent" not in [
+        r["state"]
+        for r in rows_of(apply_planned)
+        if r["story key"] == "WEB-12" and r["kind"] == kind
+    ]
+    assert final_of(apply_planned, "WEB-12", "approved") == "failed"
+    assert APPROVED12 not in shapes(apply_planned.world)
+
+
+# ---------------------------------------------------------------- the person who is still assigned
+@pytest.mark.parametrize("apply_world", [{"assignees": ["max-sample"]}], indirect=True)
+def test_a_story_that_still_has_another_person_assigned_keeps_them_and_gets_no_approved_without_a_ruling(
+    apply_world, apply_planned, capsys
+):
+    go(capsys, apply_planned)
+    assert final_of(apply_planned, "WEB-12", "assignee-add") == "left-alone"
+    assert logins(apply_planned.world, 12) == ["max-sample"]
+    assert [
+        c for c in shapes(apply_planned.world) if "issues/12/assignees" in str(c)
+    ] == []
+    assert "approved" not in states_of(apply_planned, "WEB-12")
+    assert APPROVED12 not in shapes(apply_planned.world)
+    assert "still has max-sample assigned" in left_alone_text(apply_planned)
+
+
+@pytest.mark.parametrize("apply_world", [{"assignees": ["max-sample"]}], indirect=True)
+def test_with_an_assignee_remove_ruling_the_same_story_ends_with_exactly_the_owner_and_gets_approved(
+    apply_world, apply_planned, capsys
+):
+    add_ruling(apply_planned, "assignee-remove", "WEB-12", "max-sample", "R9")
+    replan(apply_planned, capsys)
+    go(capsys, apply_planned)
+    assert final_of(apply_planned, "WEB-12", "assignee-remove") == "verified"
+    assert final_of(apply_planned, "WEB-12", "assignee-add") == "verified"
+    assert logins(apply_planned.world, 12) == ["lou-sample"]
+    assert final_of(apply_planned, "WEB-12", "approved") == "verified"
+    assert APPROVED12 in shapes(apply_planned.world)
+    assert "WEB-12" not in left_alone_text(apply_planned)
+
+
+# ---------------------------------------------------------------- the move ruling
+def test_a_move_rulings_iteration_row_is_the_only_iteration_write_over_a_set_value(
+    apply_planned, capsys
+):
+    make_move(apply_planned, capsys, "Iteration 5")
+    go(capsys, apply_planned)
+    over_a_set_value = [
+        r
+        for r in rows_of(apply_planned)
+        if r["kind"] == "iteration"
+        and r["state"] == "verified"
+        and r["observed before"] != ""
+    ]
+    assert [r["story key"] for r in over_a_set_value] == ["WEB-123"]
+    assert over_a_set_value[0]["observed after"] == "Iteration 5"
+    assert (
+        len(iteration_edits(apply_planned.world)) == 3
+    )  # WEB-12 and WEB-13 from empty, WEB-123 by the ruling
+    assert [
+        r["state"]
+        for r in rows_of(apply_planned)
+        if r["story key"] == "WEB-12" and r["kind"] == "iteration"
+    ] == ["intent", "verified"]
+
+
+@pytest.mark.parametrize("apply_world", [{"iteration": "Iteration 3"}], indirect=True)
+def test_a_set_iteration_with_no_move_ruling_is_never_written_over(
+    apply_world, apply_planned, capsys
+):
+    go(capsys, apply_planned)
+    assert final_of(apply_planned, "WEB-12", "iteration") == "left-alone"
+    assert [
+        r
+        for r in rows_of(apply_planned)
+        if r["kind"] == "iteration"
+        and r["state"] == "verified"
+        and r["observed before"] != ""
+    ] == []  # no iteration row wrote over a set value
+    assert not [
+        c for c in shapes(apply_planned.world) if c[:3] == ("item-edit", E12, "F_iter")
+    ]
diff --git a/tests/skills/iteration_plan/test_ongoing_live.py b/tests/skills/iteration_plan/test_ongoing_live.py
index 6f34be58e..09bb4e680 100644
--- a/tests/skills/iteration_plan/test_ongoing_live.py
+++ b/tests/skills/iteration_plan/test_ongoing_live.py
@@ -154,6 +154,11 @@ TRIGGER = "issue-watch:trigger"  # the label of the fixture config's release blo
 
 @pytest.fixture
 def live_box(world, tmp_path, monkeypatch, capsys):
+    return build_live_box(world, tmp_path, monkeypatch, capsys)
+
+
+def build_live_box(world, tmp_path, monkeypatch, capsys):
+    """The run of `live_box` over any world (a test file with its own world fixture builds its run from here)."""
     run = make_run(tmp_path, world, monkeypatch)
     facts = json.loads(run.p("facts.json").read_text())
     facts["release"] = {"trigger_label": TRIGGER}
diff --git a/tests/skills/iteration_plan/test_release_order.py b/tests/skills/iteration_plan/test_release_order.py
index 997825005..35d7e2c4e 100644
--- a/tests/skills/iteration_plan/test_release_order.py
+++ b/tests/skills/iteration_plan/test_release_order.py
@@ -1,15 +1,46 @@
+# ruff: noqa: F811
 """plan-writes, the rule cases of the release order (design 7.1): the Pipeline level rules and their closed reasons, the Status words, the launch
 route and the trigger-label cap, and the conditions under which a story gets no `approved` row."""
 
-import pytest
-from lib import writeplan  # noqa: E402
+import json
 
+import pytest
+from lib import tables, writeplan  # noqa: E402
+
+from .snapworld import single  # noqa: E402
+from .test_apply import (  # noqa: E402,F401
+    APPROVED12,
+    APPROVED13,
+    APPROVED_YES,
+    CLEAN,
+    E12,
+    E13,
+    LABELS12,
+    LABELS13,
+    WEB_ISSUES,
+    Hub,
+    add_ruling,
+    apply_box,
+    apply_planned,
+    apply_world,
+    final_of,
+    go,
+    rows_of,
+    shapes,
+    states_of,
+    verb,
+    web_issue,
+    without,
+    write_cards,
+)
 from .test_never_overwrite import (  # noqa: E402
     LABEL,
     inputs,
     kinds_of,
     piece_row,
     plan_of,
+    replan,
+    set_single,
 )
 
 
@@ -343,3 +374,442 @@ def test_the_plan_is_the_same_on_a_second_build_and_the_ids_follow_the_generatio
     assert {r["action id"] for r in writeplan.build(other).rows}.isdisjoint(
         {r["action id"] for r in a.rows}
     )
+
+
+# ================================================================ the writes: the order of section 11.1 and the guard of `approved`, as the journal and the write calls show them
+RELEASE_ORDER = [
+    "board-add",
+    "iteration",
+    "assignee-remove",
+    "assignee-add",
+    "trigger-label",
+    "pipeline",
+    "status",
+    "approved",
+]
+WATCHER_CALLS = (
+    "F_pipe",
+    "F_status",
+)  # the Pipeline and Status edits of a story, besides its label and approved calls
+
+
+def order_of(run, key):
+    """The kinds of one story in the order their rows settled in the journal (the intent rows left out)."""
+    return [
+        r["kind"]
+        for r in rows_of(run)
+        if r["story key"] == key and r["state"] != "intent"
+    ]
+
+
+def plan_kinds(run, key):
+    return {
+        r["kind"] for r in tables.read(run.p("apply-plan.tsv")) if r["story key"] == key
+    }
+
+
+def why_of(run, key, kind):
+    """The detail of the last journal row of one story's piece."""
+    return [
+        r["detail"] for r in rows_of(run) if r["story key"] == key and r["kind"] == kind
+    ][-1]
+
+
+def no_approved_call(run, number):
+    return not [
+        c
+        for c in shapes(run.world)
+        if c == ("POST", f"repos/sample-org/web/issues/{number}/issue-field-values")
+    ]
+
+
+# ---------------------------------------------------------------- the order in the journal
+def test_the_journal_shows_every_story_in_the_order_of_the_release_with_approved_last(
+    apply_planned, capsys
+):
+    go(capsys, apply_planned)
+    expected = [k for k in RELEASE_ORDER if k != "assignee-remove"]
+    assert order_of(apply_planned, "WEB-12") == expected
+    assert order_of(apply_planned, "WEB-13") == expected
+    assert shapes(apply_planned.world) == CLEAN
+
+
+@pytest.mark.parametrize(
+    "apply_world", [{"assignees": ["lou-sample", "max-sample"]}], indirect=True
+)
+def test_a_ruled_removal_stands_between_the_iteration_and_the_owners_add(
+    apply_world, apply_planned, capsys
+):
+    add_ruling(apply_planned, "assignee-remove", "WEB-12", "max-sample", "R9")
+    replan(apply_planned, capsys)
+    go(capsys, apply_planned)
+    assert order_of(apply_planned, "WEB-12") == RELEASE_ORDER
+    assert final_of(apply_planned, "WEB-12", "approved") == "verified"
+
+
+def test_approved_is_journaled_only_after_every_other_row_of_its_story_is_settled(
+    apply_planned, capsys
+):
+    go(capsys, apply_planned)
+    rows = rows_of(apply_planned)
+    for key in ("WEB-12", "WEB-13"):
+        mine = [r for r in rows if r["story key"] == key]
+        start = min(int(r["seq"]) for r in mine if r["kind"] == "approved")
+        others = [r for r in mine if r["kind"] != "approved"]
+        assert others and all(int(r["seq"]) < start for r in others)
+        final = {r["action id"]: r["state"] for r in mine if r["state"] != "intent"}
+        assert {s for a, s in final.items()} <= {"verified", "already-correct"}
+
+
+@pytest.mark.parametrize("apply_world", [{"iteration": "Iteration 3"}], indirect=True)
+def test_a_left_alone_row_that_blocks_nothing_does_not_hold_approved_back(
+    apply_world, apply_planned, capsys
+):
+    go(capsys, apply_planned)
+    assert final_of(apply_planned, "WEB-12", "iteration") == "left-alone"
+    assert final_of(apply_planned, "WEB-12", "approved") == "verified"
+    assert APPROVED12 in shapes(apply_planned.world)
+    assert not [
+        c for c in shapes(apply_planned.world) if c[:3] == ("item-edit", E12, "F_iter")
+    ]  # the set Iteration is not written over
+
+
+# ---------------------------------------------------------------- never on an issue that is approved, or whose approval cannot be read
+@pytest.mark.parametrize(
+    "approval", [APPROVED_YES, None], ids=["already-approved", "unreadable"]
+)
+def test_an_issue_that_is_approved_or_whose_approval_cannot_be_read_gets_no_label_pipeline_status_or_approved(
+    apply_planned, capsys, approval
+):
+    issue12 = web_issue(apply_planned.world, 12)
+    if approval is None:
+        del issue12["issue_field_values"]
+    else:
+        issue12["issue_field_values"] = approval
+    replan(apply_planned, capsys)
+    assert plan_kinds(apply_planned, "WEB-12").isdisjoint(
+        {"trigger-label", "pipeline", "status", "approved"}
+    )
+    go(capsys, apply_planned)
+    assert set(states_of(apply_planned, "WEB-12")) == plan_kinds(
+        apply_planned, "WEB-12"
+    )
+    assert shapes(apply_planned.world) == without(
+        LABELS12,
+        ("item-edit", E12, "F_pipe", "P_tree"),
+        ("item-edit", E12, "F_status", "S_ready"),
+        APPROVED12,
+    )  # the other story is written whole
+
+
+# ---------------------------------------------------------------- a row that did not settle holds approved back
+@pytest.mark.parametrize("piece", ["iteration", "trigger-label", "pipeline", "status"])
+def test_a_failed_earlier_row_holds_approved_back_and_nothing_writes_it(
+    apply_planned, capsys, piece
+):
+    apply_planned.hub.mode[piece] = "error"
+    go(capsys, apply_planned, code=1)
+    for key, number in (("WEB-12", 12), ("WEB-13", 13)):
+        assert final_of(apply_planned, key, piece) == "failed"
+        assert final_of(apply_planned, key, "approved") == "failed"
+        assert "requires" in why_of(apply_planned, key, "approved")
+        assert no_approved_call(apply_planned, number)
+
+
+@pytest.mark.parametrize(
+    "apply_world,field,planned_word,changed,kind",
+    [
+        (
+            {"nodes": [single("Pipeline", "Worktree")]},
+            "Pipeline",
+            "Worktree",
+            "Full",
+            "pipeline",
+        ),
+        (
+            {"nodes": [single("Status", "Ready")]},
+            "Status",
+            "Ready",
+            "Research",
+            "status",
+        ),
+    ],
+    indirect=["apply_world"],
+)
+def test_a_piece_that_was_at_its_value_when_planned_and_changed_before_apply_is_drift_and_holds_approved_back(
+    apply_world, apply_planned, capsys, field, planned_word, changed, kind
+):
+    row = next(
+        r
+        for r in tables.read(apply_planned.p("apply-plan.tsv"))
+        if r["story key"] == "WEB-12" and r["kind"] == kind
+    )
+    assert row["observed before"] == row["desired"] == planned_word
+    set_single(apply_planned.world, 12, field, changed)
+    go(capsys, apply_planned, code=1)
+    assert final_of(apply_planned, "WEB-12", kind) == "drift"
+    assert final_of(apply_planned, "WEB-12", "approved") == "failed"
+    assert no_approved_call(apply_planned, 12)
+    assert (
+        not [  # the changed value is never written over
+            c
+            for c in shapes(apply_planned.world)
+            if c[:2] == ("item-edit", E12)
+            and c[2] == {"pipeline": "F_pipe", "status": "F_status"}[kind]
+        ]
+    )
+    assert final_of(apply_planned, "WEB-13", "approved") == "verified"
+
+
+# ---------------------------------------------------------------- the stories that get no approved row
+@pytest.mark.parametrize("rule", ["no", "unknown"])
+def test_a_repository_whose_approver_rule_is_not_yes_gets_every_piece_but_approved(
+    apply_planned, capsys, rule
+):
+    facts = json.loads(apply_planned.p("facts.json").read_text())
+    facts["repositories"]["WEB"]["approver_rule"] = rule
+    apply_planned.p("facts.json").write_text(json.dumps(facts))
+    replan(apply_planned, capsys)
+    for key in ("WEB-12", "WEB-13"):
+        assert "approved" not in plan_kinds(apply_planned, key)
+        assert {"trigger-label", "pipeline", "status"} <= plan_kinds(apply_planned, key)
+    go(capsys, apply_planned)
+    assert shapes(apply_planned.world) == without(APPROVED12, APPROVED13)
+    for key in ("WEB-12", "WEB-13"):
+        mine = states_of(apply_planned, key)
+        assert "approved" not in mine  # no row, so no journal row
+        assert {mine[k] for k in ("trigger-label", "pipeline", "status")} == {
+            "verified"
+        }
+
+
+def test_a_story_the_writer_owns_gets_no_approved_row_and_the_other_story_does(
+    apply_planned, capsys
+):
+    cfg = json.loads(apply_planned.p("config.lock.json").read_text())
+    mapfile = apply_planned.p("plan", "map.json")
+    data = json.loads(mapfile.read_text())
+    data["stories"]["WEB-13"]["owner"] = cfg["writer"]
+    mapfile.write_text(json.dumps(data))
+    replan(apply_planned, capsys)
+    assert "approved" not in plan_kinds(apply_planned, "WEB-13")
+    go(capsys, apply_planned)
+    assert no_approved_call(apply_planned, 13) and not no_approved_call(
+        apply_planned, 12
+    )
+    assert "approved" not in states_of(apply_planned, "WEB-13")
+
+
+@pytest.mark.parametrize(
+    "apply_world",
+    [
+        {
+            "blocked": [
+                {
+                    "number": 9,
+                    "state": "open",
+                    "repository_url": "https://api.github.com/repos/sample-org/web",
+                }
+            ]
+        }
+    ],
+    indirect=True,
+)
+def test_an_open_blocker_at_planning_gives_no_approved_row_and_the_run_exits_0(
+    apply_world, apply_planned, capsys
+):
+    assert "approved" not in plan_kinds(apply_planned, "WEB-12")
+    go(capsys, apply_planned)
+    assert "approved" not in states_of(apply_planned, "WEB-12")
+    assert shapes(apply_planned.world) == without(APPROVED12)
+
+
+@pytest.mark.parametrize("apply_world", [{"blocked": None}], indirect=True)
+def test_a_blocker_read_that_failed_at_planning_gives_no_approved_row(
+    apply_world, apply_planned, capsys
+):
+    assert "approved" not in plan_kinds(apply_planned, "WEB-12")
+    go(capsys, apply_planned)
+    assert no_approved_call(apply_planned, 12) and not no_approved_call(
+        apply_planned, 13
+    )
+    assert "approved" not in states_of(apply_planned, "WEB-12")
+
+
+@pytest.mark.parametrize(
+    "blockers,reason",
+    [
+        (
+            [
+                {
+                    "number": 9,
+                    "state": "open",
+                    "repository_url": "https://api.github.com/repos/sample-org/web",
+                }
+            ],
+            "(f) the issue has an open blocker",
+        ),
+        (None, "(f) the blocker read did not succeed"),
+    ],
+    ids=["open-blocker", "failed-read"],
+)
+def test_a_blocker_that_appears_after_planning_makes_the_guard_refuse_and_no_call_is_made(
+    apply_planned, capsys, blockers, reason
+):
+    apply_planned.world.blocked[(WEB_ISSUES, 12)] = blockers
+    go(capsys, apply_planned, code=1)
+    assert final_of(apply_planned, "WEB-12", "approved") == "failed"
+    assert reason in why_of(apply_planned, "WEB-12", "approved")
+    assert no_approved_call(apply_planned, 12)
+    assert final_of(apply_planned, "WEB-13", "approved") == "verified"
+
+
+def test_an_open_hard_prerequisite_that_appears_after_planning_makes_the_guard_refuse_and_a_closed_one_does_not(
+    apply_planned, capsys
+):
+    write_cards(apply_planned, "WEB-123")  # WEB-13 now needs WEB-123, which is open
+    go(capsys, apply_planned, code=1)
+    assert final_of(apply_planned, "WEB-13", "approved") == "failed"
+    assert "(f) a hard prerequisite is open: WEB-123" in why_of(
+        apply_planned, "WEB-13", "approved"
+    )
+    assert no_approved_call(apply_planned, 13) and not no_approved_call(
+        apply_planned, 12
+    )
+
+
+def test_a_closed_hard_prerequisite_does_not_hold_approved_back(apply_planned, capsys):
+    write_cards(apply_planned, "WEB-123")
+    next(i for i in apply_planned.world.issues[WEB_ISSUES] if i["number"] == 123)[
+        "state"
+    ] = "closed"
+    go(capsys, apply_planned)
+    assert final_of(apply_planned, "WEB-13", "approved") == "verified"
+    assert shapes(apply_planned.world) == CLEAN
+
+
+# ---------------------------------------------------------------- the assignees must be exactly the owner
+@pytest.mark.parametrize(
+    "apply_world", [{"assignees": ["lou-sample", "max-sample"]}], indirect=True
+)
+def test_an_assignee_set_that_is_not_exactly_the_owner_at_planning_gives_no_approved_row(
+    apply_world, apply_planned, capsys
+):
+    assert "approved" not in plan_kinds(apply_planned, "WEB-12")
+    go(capsys, apply_planned)
+    assert no_approved_call(apply_planned, 12) and not no_approved_call(
+        apply_planned, 13
+    )
+    assert "approved" not in states_of(apply_planned, "WEB-12")
+    assert final_of(apply_planned, "WEB-12", "assignee-add") == "left-alone"
+    assert final_of(apply_planned, "WEB-13", "approved") == "verified"
+    assert (
+        not [  # nobody is removed and nobody is added to WEB-12 without a ruling
+            c
+            for c in shapes(apply_planned.world)
+            if c[1:2] and "issues/12/assignees" in str(c)
+        ]
+    )
+
+
+def test_a_second_assignee_that_appears_after_planning_is_drift_and_holds_approved_back(
+    apply_planned, capsys
+):
+    web_issue(apply_planned.world, 12)["assignees"].append({"login": "max-sample"})
+    go(capsys, apply_planned, code=1)
+    assert final_of(apply_planned, "WEB-12", "assignee-add") == "drift"
+    assert final_of(apply_planned, "WEB-12", "approved") == "failed"
+    assert "requires" in why_of(apply_planned, "WEB-12", "approved")
+    assert no_approved_call(apply_planned, 12)
+    assert not [
+        c for c in shapes(apply_planned.world) if "issues/12/assignees" in str(c)
+    ]
+    assert final_of(apply_planned, "WEB-13", "approved") == "verified"
+
+
+# ---------------------------------------------------------------- the cap of 80 trigger-labelled stories per owner
+@pytest.mark.parametrize("apply_world", [{"labelled": 79}], indirect=True)
+def test_the_81st_trigger_labelled_story_of_one_owner_gets_no_label_and_no_watcher_piece(
+    apply_world, apply_planned, capsys
+):
+    assert {
+        r["launch"]
+        for r in tables.read(apply_planned.p("apply-plan.tsv"))
+        if r["story key"] == "WEB-13"
+    } == {"manual"}
+    assert plan_kinds(apply_planned, "WEB-13").isdisjoint(
+        {"trigger-label", "pipeline", "status", "approved"}
+    )
+    go(capsys, apply_planned)
+    assert set(states_of(apply_planned, "WEB-13")) == {
+        "board-add",
+        "iteration",
+        "assignee-add",
+    }  # no label, Pipeline, Status or approved row in the journal
+    assert final_of(apply_planned, "WEB-12", "trigger-label") == "verified"
+    assert final_of(apply_planned, "WEB-12", "approved") == "verified"
+    assert LABELS13 not in shapes(apply_planned.world) and no_approved_call(
+        apply_planned, 13
+    )
+    assert LABELS12 in shapes(apply_planned.world) and not no_approved_call(
+        apply_planned, 12
+    )
+    assert not [
+        c
+        for c in shapes(apply_planned.world)
+        if c[:2] == ("item-edit", E13) and c[2] in WATCHER_CALLS
+    ]
+
+
+# ---------------------------------------------------------------- the clock of GitHub and the label's second
+def test_a_label_in_the_second_of_githubs_clock_makes_apply_wait_and_then_write_approved_once(
+    apply_planned, capsys
+):
+    hub, reads = apply_planned.hub, {}
+    real = hub.handle
+
+    def timed(args):
+        if args[:2] == ["api", "-i"]:
+            reads[args[2]] = reads.get(args[2], 0) + 1
+            hub.CLOCK = (
+                "Sat, 12 Dec 2026 05:59:00 GMT" if reads[args[2]] == 1 else Hub.CLOCK
+            )  # the first answer is in the second of the label's event
+        return real(args)
+
+    hub.handle = timed
+    go(capsys, apply_planned)
+    assert sorted(reads.values()) == [
+        2,
+        2,
+    ]  # one wait for each story, then the next second
+    assert shapes(apply_planned.world) == CLEAN
+    assert [c for c in shapes(apply_planned.world) if c == APPROVED12] == [APPROVED12]
+    assert {final_of(apply_planned, k, "approved") for k in ("WEB-12", "WEB-13")} == {
+        "verified"
+    }
+
+
+def test_a_clock_that_never_leaves_the_second_of_the_label_refuses_approved_after_the_waits(
+    apply_planned, capsys
+):
+    apply_planned.hub.CLOCK = "Sat, 12 Dec 2026 05:59:00 GMT"
+    go(capsys, apply_planned, code=1)
+    for key, number in (("WEB-12", 12), ("WEB-13", 13)):
+        assert final_of(apply_planned, key, "approved") == "failed"
+        assert "(b) less than a whole second" in why_of(apply_planned, key, "approved")
+        assert no_approved_call(apply_planned, number)
+
+
+# ---------------------------------------------------------------- the word None
+def test_none_is_never_written_by_any_call_of_a_whole_run(apply_planned, capsys):
+    go(capsys, apply_planned)
+    text = json.dumps([c for c in apply_planned.world.calls])
+    assert "P_none" not in text and '"None"' not in text
+    assert all(
+        "None" not in " ".join(str(x) for x in c) for c in shapes(apply_planned.world)
+    )
+    assert {r["state"] for r in rows_of(apply_planned)} <= {
+        "intent",
+        "verified",
+        "already-correct",
+    }  # nothing went wrong that a refused `None` could hide


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): no product code changed in this task. test_apply.py and test_ongoing_live.py gained shareable builders (`build_world`, `make_planned`, `build_live_box`) and three new fixtures (`apply_world`, `apply_box`, `apply_planned`), so the two named files can use the apply world without clashing with their own `world` fixture; `world`/`planned`/`live_box` behave as before. The world builder gained two options: `blocked: None` (a refused blocker read) and `labelled: N` (N more open stories of the owner that carry the trigger label). Five mutations of apply.py and gh.py (drift or left-alone becomes a write; approved ignores earlier rows; guard ignores blockers; guard ignores the clock) each made the new tests fail. The fix pass of review 1 added journal assertions to five tests (the three flagged and two positives); the probe of that family prints no hit.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/iteration_plan/test_release_order.py b/tests/skills/iteration_plan/test_release_order.py
index 8d896facd..35d7e2c4e 100644
--- a/tests/skills/iteration_plan/test_release_order.py
+++ b/tests/skills/iteration_plan/test_release_order.py
@@ -575,6 +575,12 @@ def test_a_repository_whose_approver_rule_is_not_yes_gets_every_piece_but_approv
         assert {"trigger-label", "pipeline", "status"} <= plan_kinds(apply_planned, key)
     go(capsys, apply_planned)
     assert shapes(apply_planned.world) == without(APPROVED12, APPROVED13)
+    for key in ("WEB-12", "WEB-13"):
+        mine = states_of(apply_planned, key)
+        assert "approved" not in mine  # no row, so no journal row
+        assert {mine[k] for k in ("trigger-label", "pipeline", "status")} == {
+            "verified"
+        }
 
 
 def test_a_story_the_writer_owns_gets_no_approved_row_and_the_other_story_does(
@@ -694,6 +700,9 @@ def test_an_assignee_set_that_is_not_exactly_the_owner_at_planning_gives_no_appr
     assert no_approved_call(apply_planned, 12) and not no_approved_call(
         apply_planned, 13
     )
+    assert "approved" not in states_of(apply_planned, "WEB-12")
+    assert final_of(apply_planned, "WEB-12", "assignee-add") == "left-alone"
+    assert final_of(apply_planned, "WEB-13", "approved") == "verified"
     assert (
         not [  # nobody is removed and nobody is added to WEB-12 without a ruling
             c
@@ -732,6 +741,13 @@ def test_the_81st_trigger_labelled_story_of_one_owner_gets_no_label_and_no_watch
         {"trigger-label", "pipeline", "status", "approved"}
     )
     go(capsys, apply_planned)
+    assert set(states_of(apply_planned, "WEB-13")) == {
+        "board-add",
+        "iteration",
+        "assignee-add",
+    }  # no label, Pipeline, Status or approved row in the journal
+    assert final_of(apply_planned, "WEB-12", "trigger-label") == "verified"
+    assert final_of(apply_planned, "WEB-12", "approved") == "verified"
     assert LABELS13 not in shapes(apply_planned.world) and no_approved_call(
         apply_planned, 13
     )
@@ -768,6 +784,9 @@ def test_a_label_in_the_second_of_githubs_clock_makes_apply_wait_and_then_write_
     ]  # one wait for each story, then the next second
     assert shapes(apply_planned.world) == CLEAN
     assert [c for c in shapes(apply_planned.world) if c == APPROVED12] == [APPROVED12]
+    assert {final_of(apply_planned, k, "approved") for k in ("WEB-12", "WEB-13")} == {
+        "verified"
+    }
 
 
 def test_a_clock_that_never_leaves_the_second_of_the_label_refuses_approved_after_the_waits(
@@ -789,3 +808,8 @@ def test_none_is_never_written_by_any_call_of_a_whole_run(apply_planned, capsys)
     assert all(
         "None" not in " ".join(str(x) for x in c) for c in shapes(apply_planned.world)
     )
+    assert {r["state"] for r in rows_of(apply_planned)} <= {
+        "intent",
+        "verified",
+        "already-correct",
+    }  # nothing went wrong that a refused `None` could hide
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T18.AC1 at=tests/skills/iteration_plan/test_release_order.py:566 anchor="each new negative asserts both the journal state and that `FakeGh.write_calls()` holds no call for the refused piece" chk=y,n,n,n family=negative-without-journal-assert fix=add a journal assertion to the three tests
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
