b4b1c98da9ed8d2c6b931a8e97b6b2c9cae73fc9
Review one task for spec compliance.

Task brief: ## Task 19: Extend the offline replay with the write waves and the five negative cases

In `<tests>/test_replay_fixture.py` (the offline Iteration-4-shaped run through waves 0 to 9, built from `<tests>/replay_data.py`) extend the replay through waves 10 and 11 with the fake `gh`, in the working order: `live`, `plan-writes`, `brief`, `ruling approve`, then a second `live`, `plan-writes` (bytes unchanged, plan code unchanged), `apply` (dry run, then `--approved`), `ready-check`, `status --final`; the block that the final `status --final` writes has `outcome: partial`, `wave: 13`, exactly the two not-built escalations ("wave 8 is not built" and "wave 12 is not built") and the board counts of the journal in its `board` key, no other escalation; the writer's own stories (60 of the 129 in this replay) appear in `ready-check.md` under "Start left to a person" and not in the block (R4-F1, R4-F2). Add the paired negative cases of the design as separate tests on the same replay world, each with its expected journal and exit code and the exact number of write calls the fake saw: a timeout after a successful add; a third observed value; a closed issue (rows `skipped-closed`, later rows `skipped-closed`, exit 0, escalated); a read-only repository with at least one watcher story (rows `restricted` including that story's dependent rows, listed in `restricted-writes.md`, exit 0 with escalations); an interrupted journal resumed.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_replay_fixture.py -q` passes; each of the five negative cases asserts its journal states, its exit code and its write-call count.
- The sequence in the test is the working order; a variant that runs `apply` right after `ruling approve` with no second `live` refuses with `E-ITER-LIVE-STALE`.

Depends on: Task 17

AC ids (source order):
T19.AC1: `<nolive> uv run pytest <tests>/test_replay_fixture.py -q` passes; each of the five negative cases asserts its journal states, its exit code and its write-call count.
T19.AC2: The sequence in the test is the working order; a variant that runs `apply` right after `ruling approve` with no second `live` refuses with `E-ITER-LIVE-STALE`.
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
Start sha: b4b1c98da9ed8d2c6b931a8e97b6b2c9cae73fc9
Diff against the start snapshot: diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
index a4eb2acf0..a0d474187 100644
--- a/tests/skills/iteration_plan/test_apply.py
+++ b/tests/skills/iteration_plan/test_apply.py
@@ -272,6 +272,11 @@ class Hub:
 
     def __init__(self, world):
         self.world, self.mode, self.labels = world, {}, {TRIGGER}
+        self.project_id = "PVT_sample"  # the Project the item reads name
+        self.iteration_ids, self.field_options = (
+            ITERATION_IDS,
+            FIELD_OPTIONS,
+        )  # a world with other ids sets its own
         self.timeline: dict = {}  # (repo, number) -> the issue-field events of the issue
         self.edits: dict = {}  # (repo, number) -> {"createdAt", "lastEditedAt", "comments"} of the issue
 
@@ -335,7 +340,7 @@ class Hub:
                 [
                     {
                         "isArchived": False,
-                        "project": {"id": "PVT_sample"},
+                        "project": {"id": self.project_id},
                         "status": {"name": values["Status"]}
                         if "Status" in values
                         else None,
@@ -498,19 +503,21 @@ class Hub:
         name = (
             "iteration"
             if flag == "--iteration-id"
-            else {"F_pipe": "pipeline", "F_status": "status"}[field_id]
+            else self.field_options[field_id][0].lower()
         )
         if self.fail(name):
             return self.fail(name)
         mode = self.mode.get(name)
         if mode != "lost":
             if name == "iteration":
-                title = ITERATION_IDS[value_id]
+                title = self.iteration_ids[value_id]
                 if mode == "third":
                     title = "Iteration 5" if title != "Iteration 5" else "Iteration 3"
                 set_iteration(self.world, node["content"]["number"], title)
             else:
-                field, options = FIELD_OPTIONS[field_id]
+                field, options = self.field_options[field_id]
+                if mode == "third":  # another option than the one asked for
+                    value_id = next(k for k in options if k != value_id)
                 nodes = [
                     n
                     for n in node["fieldValues"]["nodes"]
diff --git a/tests/skills/iteration_plan/test_replay_fixture.py b/tests/skills/iteration_plan/test_replay_fixture.py
index 8881f59e8..5b139438c 100644
--- a/tests/skills/iteration_plan/test_replay_fixture.py
+++ b/tests/skills/iteration_plan/test_replay_fixture.py
@@ -13,20 +13,25 @@ import re
 import shutil
 import subprocess
 import time
+import types
 from datetime import datetime, timezone
 from pathlib import Path
 
 import iterplan  # noqa: E402
 from click.testing import CliRunner
-from lib import gh, state, tables, workers  # noqa: E402
+from lib import brief, closeout, gh, journal, state, tables, workers  # noqa: E402
 
 from superclaude.cli.review import ledger_cmd, merge_cmd
+from tests.skills.test_iteration_plan_return_contract import check_block
 
 from . import replay_data as data
+from .conftest import FakeGh
 from .snapworld import World as SnapWorld
 from .snapworld import install_home
+from .test_apply import Hub, history, interrupt
 from .test_intake import World as IntakeWorld
 from .test_intake import team
+from .test_ongoing_live import TRIGGER
 
 GUARD = (
     Path(__file__).resolve().parents[3]
@@ -55,9 +60,44 @@ class ReplayWorld:
         self.snap = SnapWorld()
         self.snap.issues["sample-org/web"] = data.issue_payloads()
         self.snap.board = data.board_items()
+        for node in self.snap.board:  # the item ids of a real Project hold no slash
+            node["id"] = node["id"].replace("/", "-")
+        self.hub = None  # the fake of the Project, label, assignee and Approved writes: attached when the run reaches wave 11
+
+    def attach_hub(self):
+        """The writes of wave 11 answer like GitHub does (the same fake as the apply tests), over this team's Project ids."""
+        self.hub = Hub(self.snap)
+        self.hub.project_id = "PVT_1"
+        self.hub.iteration_ids = {"it3": "Iteration 3", "it4": "Iteration 4"}
+        self.hub.field_options = {
+            "F-status": (
+                "Status",
+                {
+                    f"s-{w}": w
+                    for w in ("Backlog", "Research", "Spec", "Plan", "Debug", "Ready")
+                },
+            ),
+            "F-pipe": (
+                "Pipeline",
+                {f"p-{w}": w for w in ("None", "Worktree", "Full", "Full Submit")},
+            ),
+        }
+        return self.hub
+
+    def write_calls_of_wave_11(self):
+        """Every call that writes to GitHub: the Project items, the labels, the assignees and the Approved values."""
+        return FakeGh.write_calls(types.SimpleNamespace(calls=self.calls))
 
     def run(self, args):
         self.calls.append(list(args))
+        if (
+            args[:2] == ["api", "user"] and "--jq" in args
+        ):  # the account the writer is logged in as
+            return gh.Result(0, "ceri-sample\n", "")
+        if self.hub is not None:
+            done = self.hub.handle(args)
+            if done is not None:
+                return done
         text = " ".join(args)
         if "graphql" in args:
             return self.intake.run(args) if "fields(" in text else self.snap.run(args)
@@ -84,9 +124,8 @@ class Replay:
     def __init__(self, tmp_path, monkeypatch, capsys):
         self.tmp, self.capsys, self.monkeypatch = tmp_path, capsys, monkeypatch
         # the invented board starts Iteration 4 on 14 December 2026: the day the driver reads as `today` is fixed, so the run does not age with the calendar
-        monkeypatch.setattr(
-            state, "utc_now", lambda: datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
-        )
+        self.clock = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
+        monkeypatch.setattr(state, "utc_now", lambda: self.clock)
         self.world = ReplayWorld()
         monkeypatch.setattr(gh, "default_transport", lambda: self.world)
         real = gh.Gh
@@ -221,10 +260,9 @@ class Replay:
         ), ledger
 
 
-def test_the_replay_reaches_the_approval_brief_offline(tmp_path, monkeypatch, capsys):
-    from . import replay_data as d
-
-    rp = Replay(tmp_path, monkeypatch, capsys)
+def walk_to_the_brief(rp):
+    """Waves 0 to 10 in working order, up to the approval brief (exit 5: the approver has to answer); returns the brief's output."""
+    d = data
     assert " intake ok " in rp.intake()
     # wave 1
     for verb in ("pull", "carryover", "ongoing"):
@@ -255,7 +293,18 @@ def test_the_replay_reaches_the_approval_brief_offline(tmp_path, monkeypatch, ca
     # waves 9 and 10
     verdict, ledger = rp.review_round("plan", d.fill_review)
     assert verdict["verdict"] == "PASS"
+    # the first live read made the projection `live/plan-facts.tsv`, an input of waves 5 to 7: `status` says to run those verbs again, and the plan comes out the same
+    plan_code = state.plan_code(rp.run)
+    for verb in (("select",), ("assign",), ("build", "map"), ("check", "map")):
+        rp.drive(*verb)
+    assert state.plan_code(rp.run) == plan_code and state.stale_waves(rp.run) == []
     code_line, out = rp.drive("brief", "--root", str(rp.root), code=5)
+    return out
+
+
+def test_the_replay_reaches_the_approval_brief_offline(tmp_path, monkeypatch, capsys):
+    rp = Replay(tmp_path, monkeypatch, capsys)
+    out = walk_to_the_brief(rp)
     assert rp.run.p("approval-brief.md").is_file() and "DECISION NEEDED:" in out
     _, final = rp.drive("status", "--final")
     run = rp.run
@@ -311,3 +360,342 @@ def test_the_replay_reaches_the_approval_brief_offline(tmp_path, monkeypatch, ca
         for ln in f.read_text(encoding="utf-8").splitlines()
     )
     assert tmp_path in run.path.parents and tmp_path in rp.home.parents
+
+
+# ================================================================ waves 10 and 11: the approval, the writes, the ready check and the final block
+APPROVAL_AT = "2026-12-12T06:30:00Z"  # after the first live read (06:00), before the second (07:00)
+TWO_NOT_BUILT = [
+    f"wave {n} is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run."
+    for n in (8, 12)
+]
+
+
+def approve_the_plan(rp, at=APPROVAL_AT):
+    """The approver answers with the exact line of the brief (the person the team file names as approver, who is also the writer)."""
+    approver = next(p["id"] for p in data.SHAPE["people"] if p["role"] == "approver")
+    rp.drive(
+        "ruling",
+        "approve",
+        "--message",
+        brief.approval_line(rp.run),
+        "--at",
+        at,
+        "--by",
+        approver,
+        "--channel",
+        "chat",
+    )
+
+
+def read_again(rp):
+    """The passing order after an approval: a later live read, then `plan-writes`, which leaves the plan byte for byte as the approver saw it."""
+    plan = rp.run.p("apply-plan.tsv")
+    before, code = plan.read_bytes(), state.plan_code(rp.run)
+    rp.clock = datetime(2026, 12, 12, 7, 0, tzinfo=timezone.utc)
+    rp.drive("live")
+    rp.drive("plan-writes")
+    assert plan.read_bytes() == before and state.plan_code(rp.run) == code
+
+
+def ready_to_apply(tmp_path, monkeypatch, capsys):
+    """The replay at the foot of wave 11: approved, read again, and the fake of the GitHub writes attached."""
+    rp = Replay(tmp_path, monkeypatch, capsys)
+    walk_to_the_brief(rp)
+    approve_the_plan(rp)
+    read_again(rp)
+    rp.world.attach_hub()
+    return rp
+
+
+def tally(rp):
+    """The write calls the fake saw, by what they write."""
+    out = {"label": 0, "approved": 0, "pipeline": 0, "status": 0, "other": 0}
+    for c in rp.world.write_calls_of_wave_11():
+        if c[0] == "api" and c[3].endswith("/labels"):
+            out["label"] += 1
+        elif c[0] == "api" and c[3].endswith("/issue-field-values"):
+            out["approved"] += 1
+        elif c[:2] == ["project", "item-edit"] and "F-pipe" in c:
+            out["pipeline"] += 1
+        elif c[:2] == ["project", "item-edit"] and "F-status" in c:
+            out["status"] += 1
+        else:
+            out["other"] += 1
+    return out
+
+
+def states_by_kind(rp, key=None):
+    """kind -> {last journal state: how many rows}, for the whole journal or one story."""
+    last = journal.last_states(rp.run)
+    plan = tables.read(rp.run.p("apply-plan.tsv"))
+    out = {}
+    for r in plan:
+        if key is None or r["story key"] == key:
+            st = last.get(r["action id"])
+            out.setdefault(r["kind"], {}).setdefault(st, 0)
+            out[r["kind"]][st] += 1
+    return out
+
+
+def owners(rp):
+    plan = json.loads(rp.run.p("plan", "map.json").read_text(encoding="utf-8"))
+    return {k: s["owner"] for k, s in plan["stories"].items()}
+
+
+def a_watcher_story(rp):
+    """A story that gets an `approved` row (the writer's own stories get none), by key."""
+    rows = tables.read(rp.run.p("apply-plan.tsv"))
+    return sorted(
+        {r["story key"] for r in rows if r["kind"] == "approved"},
+        key=lambda k: int(k.split("-")[1]),
+    )[0]
+
+
+def the_final_block(rp):
+    _, out = rp.drive("status", "--final")
+    return check_block(out[out.index("```yaml") :])
+
+
+def test_the_replay_approves_writes_checks_the_watcher_and_ends_partial_with_the_two_unbuilt_waves(
+    tmp_path, monkeypatch, capsys
+):
+    rp = Replay(tmp_path, monkeypatch, capsys)
+    walk_to_the_brief(rp)
+    run = rp.run
+    approve_the_plan(rp)
+    read_again(rp)
+    rp.world.attach_hub()
+    writer_stories = sorted(k for k, o in owners(rp).items() if o == "ceri")
+    assert len(writer_stories) == 60 and len(owners(rp)) == 129
+    # the dry run reads and writes nothing
+    line, _ = rp.drive("apply")
+    assert (
+        "mode=dry-run" in line and "write=456" in line and "already_correct=387" in line
+    )
+    assert run.p("apply-dry.md").is_file() and not run.p("apply-journal.tsv").exists()
+    assert rp.world.write_calls_of_wave_11() == []
+    # the approved run: every row journaled, read back, and the counts add up
+    line, _ = rp.drive("apply", "--approved", "A1")
+    assert "written=456 unchanged=387 closed=0 restricted=0 mismatches=0" in line, line
+    assert tally(rp) == {
+        "label": 129,
+        "approved": 69,
+        "pipeline": 129,
+        "status": 129,
+        "other": 0,
+    }
+    assert states_by_kind(rp) == {
+        "board-add": {"already-correct": 129},
+        "iteration": {"already-correct": 129},
+        "assignee-add": {"already-correct": 129},
+        "trigger-label": {"verified": 129},
+        "pipeline": {"verified": 129},
+        "status": {"verified": 129},
+        "approved": {"verified": 69},
+    }
+    assert not journal.open_intents(run)
+    # the writer's own stories get every piece but `approved`
+    assert {k for k in writer_stories if "approved" in states_by_kind(rp, k)} == set()
+    # the ready check: the 69 approved stories pass, the writer's 60 are left to a person
+    line, _ = rp.drive("ready-check")
+    assert "checked=69 skipped=0 left_to_a_person=60" in line, line
+    text = run.p("ready-check.md").read_text(encoding="utf-8")
+    assert re.findall(r"^## .*$", text, re.M) == [
+        "## Would be skipped by the watcher",
+        "## Start left to a person",
+    ]
+    left = text.split("## Start left to a person")[1]
+    assert sorted(re.findall(r"WEB-\d+", left), key=lambda k: int(k[4:])) == sorted(
+        writer_stories, key=lambda k: int(k[4:])
+    )
+    assert not re.findall(r"WEB-\d+", text.split("## Start left to a person")[0])
+    # the final block
+    assert state.ENDS[11](run)
+    body = the_final_block(rp)
+    assert body["outcome"] == "partial" and body["wave"] == 13
+    assert body["escalations"] == TWO_NOT_BUILT
+    assert (
+        body["board"]
+        == closeout.board_counts(run)
+        == {
+            "written": 456,
+            "unchanged": 387,
+            "closed": 0,
+            "restricted": 0,
+            "mismatches": 0,
+        }
+    )
+    assert not re.findall(
+        r"WEB-\d+", json.dumps(body)
+    )  # the writer's stories are in ready-check.md, not in the block
+    assert run.p("result.md").is_file()
+
+
+def test_apply_right_after_the_approval_with_no_second_live_read_is_refused_as_stale(
+    tmp_path, monkeypatch, capsys
+):
+    rp = Replay(tmp_path, monkeypatch, capsys)
+    walk_to_the_brief(rp)
+    approve_the_plan(rp)
+    rp.world.attach_hub()
+    line, _ = rp.drive("apply", "--approved", "A1", code=4)
+    assert "E-ITER-LIVE-STALE" in line, line
+    assert (
+        not rp.run.p("apply-journal.tsv").exists()
+        and rp.world.write_calls_of_wave_11() == []
+    )
+    read_again(rp)  # the passing order
+    rp.drive("apply", "--approved", "A1")
+    assert tally(rp)["approved"] == 69
+
+
+# ---------------------------------------------------------------- the five negative cases of the design, on the same world
+def test_a_timeout_after_a_successful_add_is_read_again_and_verified_with_no_second_write(
+    tmp_path, monkeypatch, capsys
+):
+    rp = ready_to_apply(tmp_path, monkeypatch, capsys)
+    rp.world.hub.mode["trigger-label"] = (
+        "timeout"  # every label is added, then the call times out
+    )
+    line, _ = rp.drive("apply", "--approved", "A1")
+    assert "mismatches=0" in line
+    assert states_by_kind(rp)["trigger-label"] == {"verified": 129}
+    assert states_by_kind(rp)["approved"] == {"verified": 69}
+    assert tally(rp) == {
+        "label": 129,
+        "approved": 69,
+        "pipeline": 129,
+        "status": 129,
+        "other": 0,
+    }  # no add was repeated
+
+
+def test_a_third_observed_value_is_drift_and_nothing_is_written_over_it(
+    tmp_path, monkeypatch, capsys
+):
+    rp = ready_to_apply(tmp_path, monkeypatch, capsys)
+    rp.world.hub.mode["pipeline"] = (
+        "third"  # the write lands, and the read-back shows another option
+    )
+    line, _ = rp.drive("apply", "--approved", "A1", code=1)
+    assert "E-ITER-WRITE-FAILED" in line, line
+    got = states_by_kind(rp)
+    assert got["pipeline"] == {"drift": 129}
+    assert got["trigger-label"] == {"verified": 129}
+    assert got["status"] == {
+        "failed": 129
+    }  # a Status row requires the Pipeline row before it
+    assert got["approved"] == {"failed": 69}  # and so does `approved`
+    assert tally(rp) == {
+        "label": 129,
+        "approved": 0,
+        "pipeline": 129,
+        "status": 0,
+        "other": 0,
+    }
+
+
+def test_a_closed_issue_is_skipped_closed_on_every_row_and_the_run_exits_0_with_an_escalation(
+    tmp_path, monkeypatch, capsys
+):
+    rp = ready_to_apply(tmp_path, monkeypatch, capsys)
+    key = a_watcher_story(rp)
+    number = int(key.split("-")[1])
+    next(i for i in rp.world.snap.issues["sample-org/web"] if i["number"] == number)[
+        "state"
+    ] = "closed"
+    line, _ = rp.drive("apply", "--approved", "A1")
+    assert "closed=7" in line and "mismatches=0" in line, line
+    assert set(states_by_kind(rp, key)) == {
+        "board-add",
+        "iteration",
+        "assignee-add",
+        "trigger-label",
+        "pipeline",
+        "status",
+        "approved",
+    }
+    assert {st for by in states_by_kind(rp, key).values() for st in by} == {
+        "skipped-closed"
+    }
+    assert tally(rp) == {
+        "label": 128,
+        "approved": 68,
+        "pipeline": 128,
+        "status": 128,
+        "other": 0,
+    }
+    rp.drive("ready-check")
+    body = the_final_block(rp)
+    assert (
+        body["board"]["closed"] == 7
+        and body["board"]["mismatches"] == 0
+        and body["outcome"] == "partial"
+    )
+    assert any(
+        e.startswith("board counts:") and "closed 7" in e for e in body["escalations"]
+    ), body["escalations"]
+    log = rp.run.p("apply-log.md").read_text(encoding="utf-8")
+    assert f"{key} is not counted: it has a skipped-closed row" in log
+
+
+def test_a_read_only_repository_makes_the_label_rows_and_their_dependents_restricted_and_the_run_exits_0(
+    tmp_path, monkeypatch, capsys
+):
+    rp = ready_to_apply(tmp_path, monkeypatch, capsys)
+    rp.world.hub.mode["trigger-label"] = (
+        "refused"  # the writer has no write access to label issues
+    )
+    line, _ = rp.drive("apply", "--approved", "A1")
+    assert "restricted=198" in line and "mismatches=0" in line, line
+    got = states_by_kind(rp)
+    assert got["trigger-label"] == {"restricted": 129}
+    assert got["approved"] == {"restricted": 69}  # each requires its label row
+    assert got["pipeline"] == {"verified": 129} and got["status"] == {"verified": 129}
+    assert tally(rp) == {
+        "label": 129,
+        "approved": 0,
+        "pipeline": 129,
+        "status": 129,
+        "other": 0,
+    }
+    text = rp.run.p("restricted-writes.md").read_text(encoding="utf-8")
+    key = a_watcher_story(rp)
+    assert key in text and "trigger-label" in text and "approved" in text
+    body = the_final_block(rp) if False else None
+    _, out = rp.drive("status")
+    body = check_block(out[out.index("```yaml") :])
+    assert body["board"]["restricted"] == 198 and any(
+        "restricted" in e for e in body["escalations"]
+    )
+
+
+def test_an_interrupted_journal_is_resumed_without_a_second_write_of_what_reached_github(
+    tmp_path, monkeypatch, capsys
+):
+    rp = ready_to_apply(tmp_path, monkeypatch, capsys)
+    key = a_watcher_story(rp)
+    number = int(key.split("-")[1])
+    aid = interrupt(
+        rp.run, key, "trigger-label"
+    )  # the run stopped after the intent row of this label ...
+    issue = next(
+        i for i in rp.world.snap.issues["sample-org/web"] if i["number"] == number
+    )
+    issue["labels"].append(
+        {"name": TRIGGER}
+    )  # ... and the label had reached GitHub before it stopped
+    rp.world.snap.events.setdefault(("sample-org/web", number), []).append(
+        {"event": "labeled", "label": {"name": TRIGGER}, "created_at": Hub.LABELED_AT}
+    )
+    line, _ = rp.drive("apply", "--approved", "A1")
+    assert "mismatches=0" in line
+    assert history(rp.run, aid) == ["intent", "verified"]
+    assert tally(rp) == {
+        "label": 128,
+        "approved": 69,
+        "pipeline": 129,
+        "status": 129,
+        "other": 0,
+    }
+    assert not journal.open_intents(rp.run)


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): no product code changed in this task. test_apply.py: the fake `Hub` got a `project_id`, `iteration_ids` and `field_options` of its own (defaults are the old module values, so every apply test is unchanged) and a `third` mode for single-select edits; the replay world attaches it with this team's ids (`PVT_1`, `F-pipe`, `F-status`, `it3`, `it4`). test_replay_fixture.py: the walk to the brief became the function `walk_to_the_brief`, the clock is movable (`rp.clock`), the board item ids lose their slash (a real Project item id holds none), and after the first live read the replay runs `select`, `assign`, `build map` and `check map` again, as `status` says to (the first live read makes `live/plan-facts.tsv`, an input of waves 5 to 7, and the plan code stays the same). Two mutations of apply.py (closed check off; refused write not counted restricted) each made the matching replay case fail. Acceptance run: artifacts/t19-test.log (247 passed across the replay, apply, release-order and never-overwrite files; the replay file takes about 3 minutes).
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
