13c3bd3deac4109f6a4c35d1ef755f971c4de7f1
Review one task for spec compliance.

Task brief: ## Task 10: Add the `apply` verb with its preconditions and the dry run

Create `<skill>/scripts/lib/apply.py` and register the verb in `<skill>/scripts/iterplan.py`: `register("apply", _apply, 11, _apply_args, writes=("apply-dry.md", "apply-journal.tsv", "apply-log.md", "restricted-writes.md"))`; remove `apply` from `NOT_BUILT_WAVE` (line 108) there (`ready-check` stays until Task 16). The `apply links` verb is a different registered name and keeps working. The flag of the verb is `--approved <approval id>` (without it, a dry run); the standard `--rebuild` flag that `writes=` gives it stays. The receipt of a run with `--approved` records the approval id.

Rewrite `<tests>/test_driver.py::test_a_verb_outside_the_i1_set_exits_2_saying_it_is_not_built_in_this_version` (line 76): it asserts that `apply` exits 2 with "not built"; use `build handoffs` and `publish-prep` (wave 8 and 12, which stay unbuilt) and drop the `apply` and wave 11 assertions; the line 95 area keeps `has_unbuilt_line` for 8 and 12 only.

Dry run: reads `apply-plan.tsv` and, for every row, the current value from GitHub with read calls only, and writes `apply-dry.md` with one `would` line per row (`would write`, `would leave: already correct`, `would leave: left alone`, `would skip: restricted`, `would skip: closed`) and the counts; it writes nothing to GitHub, journals nothing and never rewrites `apply-plan.tsv`.

`--approved <id>` preconditions, each a refusal with its code and exit 4 and nothing written: the id names a row of `approvals.tsv` (else `E-ITER-NOT-APPROVED`); that row's `plan_hash` equals `state.plan_hash(run)` (else `E-ITER-APPROVAL-STALE`); `live.stale_reason(run)` and `qa.plan_stale(run)` are empty (else `E-ITER-LIVE-STALE`: this is the wave 11 check that `apply-plan.tsv` is unchanged since the last live read, because `qa.plan_stale` compares the file with `plan-writes`' receipt hash and its inputs with the newest read); the newest live read is later than the approval row's `time` (else `E-ITER-LIVE-STALE`, G11); `review.refuse_while_blocking(run)` (`E-ITER-REVIEW-CAP`, exit 5); the authenticated account (`Gh.login()`) equals the config's writer login (`E-ITER-WRITER`, exit 4). Kinds the approval line dropped (`without <kind>`, column `without`) and kinds the config's `writes` object switches off are filtered out before any call; `skipped` is not a journal state, so each filtered row is listed in `apply-log.md` with its reason and is never journaled. A blocked-by kind in the plan is refused with `E-ITER-KIND-NOT-APPROVED`. `apply-log.md` is append-only with a header holding the UTC time, the approval id and the approver's exact line; the line and every GitHub-supplied name written there go through `render.untrusted_title`.

Tests in `<tests>/test_apply.py`: the dry run makes no write call (`FakeGh.write_calls()` empty, now counting Project calls) and leaves `apply-plan.tsv` byte-equal; each precondition refuses beside a passing case (no approval row, a stale plan hash, a ruling added after the approval, a newer live read, a live read older than the approval, a blocking review row, a `gh` account that is not the writer, a dropped kind, a switched-off kind). The passing order is approve, `live`, `plan-writes` (bytes unchanged), `apply`.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_driver.py <tests>/test_state.py -q` passes; `apply` no longer prints the not-built line or writes a wave 11 line (`ready-check` still prints its own not-built line until Task 16).
- The refusal cases write no row to `apply-journal.tsv` and make no write call.
- `tests/skills/test_iteration_plan_protocol.py` still passes except for the cases Task 23 updates (state which, in the notes of the run).

Depends on: Task 5, Task 6, Task 7, Task 8

AC ids (source order):
T10.AC1: `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_driver.py <tests>/test_state.py -q` passes; `apply` no longer prints the not-built line or writes a wave 11 line (`ready-check` still prints its own not-built line until Task 16).
T10.AC2: The refusal cases write no row to `apply-journal.tsv` and make no write call.
T10.AC3: `tests/skills/test_iteration_plan_protocol.py` still passes except for the cases Task 23 updates (state which, in the notes of the run).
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
Start sha: 13c3bd3deac4109f6a4c35d1ef755f971c4de7f1
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
index 4d411e2d3..30ed2b96b 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
@@ -16,7 +16,7 @@ Every file of the first build, grouped, with what uses it. A test compares this
 | `scripts/lib/selection.py` `scripts/lib/assignment.py` `scripts/lib/workmap.py` `scripts/lib/mapcheck.py` `scripts/lib/planrecord.py` | waves 5 to 7 |
 | `scripts/lib/qa.py` `scripts/lib/review.py` | the review rounds and the ledger gate of waves 4 and 9 |
 | `scripts/lib/live.py` `scripts/lib/writeplan.py` `scripts/lib/brief.py` `scripts/lib/closeout.py` | wave 10 and wave 13 |
-| `scripts/lib/journal.py` | wave 11: the action journal, the only writer of `apply-journal.tsv` |
+| `scripts/lib/journal.py` `scripts/lib/apply.py` | wave 11: the action journal (the only writer of `apply-journal.tsv`), the `apply` dry run and its checks |
 | `data/vocabulary.json` `data/thresholds.json` `data/tsv-schemas.json` `data/qa-reads.json` `data/release-pieces.json` | the closed lists, numbers, table columns, live reads per review target and release vocabularies the scripts read |
 | `data/error-codes.json` | the 37 error codes |
 | `templates/record.md` `templates/card-file.md` `templates/buckets.md` `templates/links-report.md` `templates/qa-report.md` | class A: stub-first run files that a worker or the session fills in place (wave 0, 2, 3, 4, 4 and 9) |
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 92db3fcde..68bed58f9 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -26,6 +26,7 @@ from typing import Callable
 # The library is found from this file, never from the working directory.
 sys.path.insert(0, str(Path(__file__).resolve().parent))
 
+from lib import apply as applymod  # noqa: E402
 from lib import (  # noqa: E402
     assignment,
     brief,
@@ -108,7 +109,6 @@ ALL_VERBS = [
 NOT_BUILT_WAVE = {
     "build handoffs": 8,
     "check handoffs": 8,
-    "apply": 11,
     "ready-check": 11,
     "publish-prep": 12,
     "prepare place": None,
@@ -2351,6 +2351,72 @@ def _approve(ctx: Ctx, cfg: dict) -> Result:
 register("ruling approve", _ruling_approve, 10, _ruling_approve_args)
 
 
+# ---------------------------------------------------------------- wave 11: apply
+def _apply_args(p: argparse.ArgumentParser) -> None:
+    p.add_argument(
+        "--approved",
+        default="",
+        metavar="ID",
+        help="the id of the approval row to write under; without it `apply` is a dry run that reads and writes nothing to GitHub",
+    )
+
+
+def _apply(ctx: Ctx) -> Result:
+    """Wave 11: the dry run (`apply-dry.md`), or with `--approved <id>` the checks of the approval and the rows it covers."""
+    cfg = ctx.config()
+    run = ctx.run
+    if not run.p("apply-plan.tsv").is_file():
+        return Result(
+            "failed",
+            1,
+            {"message": "there is no apply-plan.tsv: run plan-writes first"},
+            errors=["no apply-plan.tsv"],
+        )
+    g = ghmod.Gh(cfg)
+    try:
+        if not ctx.args.approved:
+            counts = applymod.dry_run(run, cfg, g, ctx.now)
+            return Result(
+                "ok",
+                0,
+                {"mode": "dry-run", **counts},
+                inputs=["apply-plan.tsv"],
+                outputs=[applymod.DRY],
+            )
+        approval = applymod.check_approved(run, cfg, g, ctx.args.approved)
+        got = applymod.approved_run(run, cfg, g, approval, ctx.now)
+    except (brief.BriefError, qa.QaRefused) as exc:
+        return _refusal(exc)
+    return Result(
+        "ok",
+        0,
+        {
+            "mode": "approved",
+            "approval": approval["id"],
+            "rows": got["rows"],
+            "run": got["run"],
+            "not_run": got["not_run"],
+        },
+        inputs=["apply-plan.tsv", "approvals.tsv"],
+        outputs=[applymod.LOG],
+        extra={"approval": approval["id"]},
+    )
+
+
+register(
+    "apply",
+    _apply,
+    11,
+    _apply_args,
+    writes=(
+        "apply-dry.md",
+        "apply-journal.tsv",
+        "apply-log.md",
+        "restricted-writes.md",
+    ),
+)
+
+
 # ---------------------------------------------------------------- close and return (wave 13) and the status report
 def _status_args(p: argparse.ArgumentParser) -> None:
     p.add_argument(
diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
deleted file mode 100644
index aee13ce1d..000000000
--- a/tests/skills/iteration_plan/test_apply.py
+++ /dev/null
@@ -1,128 +0,0 @@
-"""`apply` (wave 11): the action journal and, in later tasks, the verb itself, its dry run, its preconditions and its rows."""
-
-import sys
-from datetime import datetime, timezone
-from pathlib import Path
-
-import pytest
-
-SKILL = (
-    Path(__file__).resolve().parents[3]
-    / "src"
-    / "superclaude"
-    / "skills"
-    / "sc-iteration-plan-protocol"
-)
-sys.path.insert(0, str(SKILL / "scripts"))
-from lib import closeout, journal, state, tables  # noqa: E402
-
-NOW = datetime(2026, 12, 14, 10, 0, 0, tzinfo=timezone.utc)
-
-
-def row(action="a-1", st="intent", **more):
-    return {
-        "action id": action,
-        "story key": "WEB-1",
-        "kind": "board-add",
-        "state": st,
-        **more,
-    }
-
-
-@pytest.fixture
-def run(tmp_path):
-    return state.Run(tmp_path)
-
-
-def test_appending_a_row_keeps_every_earlier_row_byte_equal(run):
-    journal.append(run, row("a-1", "intent"), NOW)
-    before = run.p("apply-journal.tsv").read_bytes()
-    out = journal.append(
-        run, row("a-1", "verified", **{"observed after": "item PVTI_1"}), NOW
-    )
-    after = run.p("apply-journal.tsv").read_bytes()
-    assert after.startswith(before) and after != before
-    assert out["seq"] == "2" and out["time"] == "2026-12-14T10:00:00Z"
-    assert [r["seq"] for r in tables.read(run.p("apply-journal.tsv"))] == ["1", "2"]
-
-
-def test_an_open_intent_is_an_action_whose_last_row_is_intent_and_not_a_settled_one(
-    run,
-):
-    journal.append(run, row("a-1", "intent"), NOW)
-    journal.append(run, row("a-1", "verified"), NOW)
-    journal.append(run, row("a-2", "intent"), NOW)
-    journal.append(run, row("a-3", "intent"), NOW)
-    journal.append(run, row("a-3", "failed", detail="timeout"), NOW)
-    assert journal.open_intents(run) == ["a-2"]
-    assert journal.last_states(run) == {
-        "a-1": "verified",
-        "a-2": "intent",
-        "a-3": "failed",
-    }
-    assert journal.final(run, "a-1") == "verified"
-    assert journal.final(run, "a-2") is None and journal.final(run, "a-9") is None
-    assert journal.open_intents(state.Run(run.path / "nowhere")) == []
-
-
-def test_a_value_with_a_line_break_or_a_tab_is_refused_and_nothing_is_written(run):
-    for column in ("observed before", "desired", "observed after"):
-        for bad in ("a\nb", "a\tb", "a\rb"):
-            with pytest.raises(tables.TablesError):
-                journal.append(run, row(**{column: bad}), NOW)
-    assert not run.p("apply-journal.tsv").exists()
-    good = journal.append(run, row(desired="Iteration 14 (id it14)"), NOW)
-    assert good["desired"] == "Iteration 14 (id it14)"  # the real value stays as it is
-
-
-def test_a_row_outside_the_closed_lists_or_with_a_wrong_column_is_refused(run):
-    for bad in (
-        row(st="done"),
-        {**row(), "kind": "close-issue"},
-        {**row(), "note": "x"},
-        {k: v for k, v in row().items() if k != "story key"},
-    ):
-        with pytest.raises(tables.TablesError):
-            journal.append(run, bad, NOW)
-    assert not run.p("apply-journal.tsv").exists()
-
-
-def test_a_detail_from_github_comes_out_neutral(run):
-    out = journal.append(
-        run,
-        row(st="failed", detail="denied ‮gnp.exe `rm -rf` <b>x</b>\nsecond line"),
-        NOW,
-    )
-    d = out["detail"]
-    assert "‮" not in d and "`" not in d and "<" not in d and "\n" not in d
-    assert tables.read(run.p("apply-journal.tsv"))[0]["detail"] == d
-
-
-def test_the_board_counts_read_a_journal_made_by_the_writer(run):
-    states = (
-        ["verified"] * 3
-        + ["already-correct"] * 2
-        + ["skipped-closed", "restricted", "drift", "failed"]
-        + ["left-alone"] * 4
-        + ["intent"]
-    )
-    for i, s in enumerate(states):
-        journal.append(run, row(f"a-{i}", s), NOW)
-    assert closeout.board_counts(run) == {
-        "written": 3,
-        "unchanged": 2,
-        "closed": 1,
-        "restricted": 1,
-        "mismatches": 2,
-    }
-
-
-def test_lib_journal_is_the_only_writer_of_the_journal_file():
-    named = {
-        p.relative_to(SKILL / "scripts").as_posix()
-        for p in (SKILL / "scripts").rglob("*.py")
-        if "apply-journal" in p.read_text(encoding="utf-8")
-    }
-    assert named == {"lib/journal.py", "lib/closeout.py"}  # closeout only reads it
-    text = (SKILL / "scripts" / "lib" / "closeout.py").read_text(encoding="utf-8")
-    assert "write_text" not in text.split("def board_counts")[1].split("\ndef ")[0]
diff --git a/tests/skills/iteration_plan/test_driver.py b/tests/skills/iteration_plan/test_driver.py
index d63db5877..9161ebe59 100644
--- a/tests/skills/iteration_plan/test_driver.py
+++ b/tests/skills/iteration_plan/test_driver.py
@@ -76,17 +76,20 @@ def test_every_verb_prints_exactly_one_iterplan_line(run, capsys):
 def test_a_verb_outside_the_i1_set_exits_2_saying_it_is_not_built_in_this_version(
     run, capsys
 ):
-    code, lines, _ = drive(capsys, "apply", "--run", str(run.path), "--session", "s1")
+    code, lines, _ = drive(
+        capsys, "build", "handoffs", "--run", str(run.path), "--session", "s1"
+    )
     assert (
         code == 2
         and "not-built" in lines[0]
-        and "wave 11 not built in this version" in lines[0]
+        and "wave 8 not built in this version" in lines[0]
     )
-    assert "wave 11 not built in this version" in state.record_text(run).split("\n")
+    assert "wave 8 not built in this version" in state.record_text(run).split("\n")
     drive(
-        capsys, "apply", "--run", str(run.path), "--session", "s1"
+        capsys, "build", "handoffs", "--run", str(run.path), "--session", "s1"
     )  # repeat-safe: the line is written once
-    assert state.record_text(run).count("wave 11 not built in this version") == 1
+    assert state.record_text(run).count("wave 8 not built in this version") == 1
+    assert "apply" in iterplan.VERBS and "apply" not in iterplan.NOT_BUILT_WAVE
     for verb, wave in (("build handoffs", 8), ("publish-prep", 12)):
         code, lines, _ = drive(
             capsys, *verb.split(), "--run", str(run.path), "--session", "s1"

--- new file src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py (full contents) ---
"""Wave 11, `apply` (design section 11): the dry run, and the refusals that stand before any write of `apply --approved <approval id>`.

`apply-plan.tsv` is read here and never rewritten. The dry run reads each row's current value from GitHub (read calls only) and writes
`apply-dry.md`. An approved run checks the approval first (each failed check is a refusal with its code, exit 4, and nothing written);
kinds the approval dropped and kinds the config switched off are taken out of the run and listed in `apply-log.md`, never journaled.
Standard library only.
"""

from __future__ import annotations

import json
from datetime import datetime

from . import brief, intake, live, qa, render, review, snapshot, state, tables

BLOCKED_BY_KINDS = ("blocked-by", "blocked-by-remove")
LOG = "apply-log.md"
DRY = "apply-dry.md"


# ---------------------------------------------------------------- the approval and the refusals
def _time(text: str) -> datetime:
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def approval_row(run: state.Run, approval_id: str) -> dict:
    """The row of `approvals.tsv` named by the id, else E-ITER-NOT-APPROVED (exit 4)."""
    rows = (
        tables.read(run.p("approvals.tsv")) if run.p("approvals.tsv").is_file() else []
    )
    for r in rows:
        if r["id"] == approval_id:
            return r
    raise brief.BriefError(
        "E-ITER-NOT-APPROVED",
        f"no approval {approval_id!r} is recorded in approvals.tsv",
        4,
    )


def check_approved(run: state.Run, cfg: dict, g, approval_id: str) -> dict:
    """Every precondition of `apply --approved`, in order; returns the approval row. Nothing is written on a refusal."""
    row = approval_row(run, approval_id)
    if row["plan_hash"] != state.plan_hash(run):
        raise brief.BriefError(
            "E-ITER-APPROVAL-STALE",
            f"approval {approval_id} was given for another plan: the plan changed after it",
            4,
        )
    stale = live.stale_reason(run) or qa.plan_stale(run)
    if stale:
        stale = stale if "`plan-writes`" in stale else f"{qa.PLAN_STALE} ({stale})"
        raise brief.BriefError("E-ITER-LIVE-STALE", stale, 4)
    reads = live.reads_in_order(run)
    read_at = _time(
        json.loads(reads[-1].read_text(encoding="utf-8")).get(
            "read_at", "1970-01-01T00:00:00Z"
        )
    )
    if not read_at > _time(row["time"]):
        raise brief.BriefError(
            "E-ITER-LIVE-STALE",
            f"the newest live read is not later than approval {approval_id}: run live and plan-writes again, then apply",
            4,
        )
    review.refuse_while_blocking(run)
    intake.read_writer(g, cfg)  # E-ITER-WRITER, exit 4
    rows = plan_rows(run)
    blocked = sorted({r["kind"] for r in rows if r["kind"] in BLOCKED_BY_KINDS})
    if blocked:
        raise brief.BriefError(
            "E-ITER-KIND-NOT-APPROVED",
            f"the plan holds {', '.join(blocked)}, which this version does not write",
            4,
        )
    return row


def plan_rows(run: state.Run) -> list:
    p = run.p("apply-plan.tsv")
    return tables.read(p) if p.is_file() else []


def filtered(rows: list, cfg: dict, approval: dict | None) -> tuple:
    """(rows to run, [(row, reason)] taken out): kinds the approval dropped (`without`) and kinds the config switched off."""
    dropped = set(filter(None, (approval or {}).get("without", "").split(",")))
    keep, out = [], []
    for r in rows:
        if r["kind"] in dropped:
            out.append((r, f"the approval dropped {r['kind']} (without)"))
        elif not cfg.get("writes", {}).get(r["kind"], True):
            out.append((r, f"the config switches {r['kind']} off"))
        else:
            keep.append(r)
    return keep, out


# ---------------------------------------------------------------- what GitHub holds now
class Reader:
    """Current values by read calls only: the issue of a story and the Project board, each read once until `refresh`."""

    def __init__(self, g, cfg: dict):
        self.g, self.cfg = g, cfg
        self._repo_keys = {r["repo"].lower(): r["key"] for r in cfg["repositories"]}
        self._issues: dict = {}
        self._board = None

    def issue(self, row: dict, fresh: bool = False) -> dict:
        k = row["story key"]
        if fresh or k not in self._issues:
            self._issues[k] = (
                self.g.api_json(f"repos/{row['repository']}/issues/{row['issue']}")
                or {}
            )
        return self._issues[k]

    def board(self, fresh: bool = False) -> tuple:
        if fresh or self._board is None:
            items, _ = snapshot.read_board(self.g, self.cfg)
            by_key, fields = snapshot.board_rows(items, self.cfg, self._repo_keys)
            self._board = (by_key, {(f["key"], f["field"]): f["value"] for f in fields})
        return self._board

    def current(self, row: dict, fresh: bool = False) -> str:
        """The value of the row's piece now, in the form the plan's `observed before` has: empty when it is not set."""
        kind, key = row["kind"], row["story key"]
        if kind in ("board-add", "iteration", "pipeline", "status"):
            by_key, fields = self.board(fresh)
            item = by_key.get(key)
            if kind == "board-add":
                return "on the board" if item else ""
            if item is None:
                return ""
            if kind == "iteration":
                return item["iteration"]
            if kind == "status":
                return item["status"]
            return fields.get((key, row["field"]), "")
        issue = self.issue(row, fresh)
        if kind == "trigger-label":
            labels = [(x or {}).get("name", "") for x in issue.get("labels") or []]
            return row["desired"] if row["desired"] in labels else ""
        if kind in ("assignee-add", "assignee-remove"):
            now = [(a or {}).get("login", "") for a in issue.get("assignees") or []]
            if kind == "assignee-remove":
                gone = row["observed before"].lower() not in {a.lower() for a in now}
                return row["desired"] if gone else row["observed before"]
            if not now:
                return ""
            return (
                row["desired"]
                if [a.lower() for a in now] == [row["desired"].lower()]
                else ",".join(now)
            )
        if kind == "approved":
            return live.approved_value(
                issue, (self.cfg.get("release") or {}).get("approved_field", "")
            )
        raise ValueError(f"no reader for kind {kind}")


def is_closed(issue: dict) -> bool:
    return issue.get("state") == "closed"


def decide(row: dict, current: str) -> str:
    """`left-alone`, `already-correct`, `write` (the plan-time value is still there) or `drift` (any third value)."""
    if row["blocks approved"]:
        return "left-alone"
    if current == row["desired"]:
        return "already-correct"
    if current == row["observed before"]:
        return "write"
    return "drift"


# ---------------------------------------------------------------- the dry run
WORDS = {
    "write": "would write",
    "already-correct": "would leave: already correct",
    "left-alone": "would leave: left alone",
    "drift": "would leave: changed since planning (drift)",
    "restricted": "would skip: restricted",
    "closed": "would skip: closed",
    "off": "would skip: kind not run",
}


def dry_run(run: state.Run, cfg: dict, g, now: datetime) -> dict:
    """Read every row's value and write `apply-dry.md`; returns the counts. Nothing goes to GitHub and nothing is journaled."""
    rows = plan_rows(run)
    keep, out = filtered(rows, cfg, None)
    reader = Reader(g, cfg)
    verdicts = [(r, "off", "") for r, _why in out]
    for r in keep:
        if is_closed(reader.issue(r)):
            verdicts.append((r, "closed", ""))
            continue
        cur = reader.current(r)
        d = decide(r, cur)
        if d == "write" and r["restricted"] == "yes":
            d = "restricted"
        verdicts.append((r, d, cur))
    counts = {k: 0 for k in WORDS}
    for _r, d, _c in verdicts:
        counts[d] += 1
    order = {r["action id"]: n for n, r in enumerate(rows)}
    lines = [
        f"# Apply dry run, run {run.id}",
        "",
        f"Read at {state.iso(now)}. Nothing was written to GitHub and nothing was journaled.",
        "",
    ]
    for r, d, cur in sorted(verdicts, key=lambda v: order[v[0]["action id"]]):
        value = (
            f"{render.untrusted_title(r['observed before']) or 'not set'} -> {render.untrusted_title(r['desired'])}"
            if d == "write"
            else f"now {render.untrusted_title(cur) or 'not set'}"
            if d in ("already-correct", "drift", "left-alone")
            else ""
        )
        lines.append(
            f"- {r['action id']} {r['story key']} {r['kind']}: {WORDS[d]}"
            + (f" ({value})" if value else "")
        )
    lines += ["", "## Counts", ""]
    lines += [f"- {WORDS[k]}: {counts[k]}" for k in WORDS]
    run.p(DRY).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"rows": len(rows), **{k.replace("-", "_"): v for k, v in counts.items()}}


# ---------------------------------------------------------------- the log of an approved run
def log(run: state.Run, text: str) -> None:
    """Append to `apply-log.md`, which is never rewritten; the file starts with its header."""
    p = run.p(LOG)
    head = "" if p.exists() else "# Apply log\n"
    with open(p, "a", encoding="utf-8") as fh:
        fh.write(head + text.rstrip("\n") + "\n")


def approved_run(run: state.Run, cfg: dict, g, approval: dict, now: datetime) -> dict:
    """The part of an approved run that stands before any row is attempted: the log header and the rows taken out of the run."""
    keep, out = filtered(plan_rows(run), cfg, approval)
    log(
        run,
        f"\n## {state.iso(now)} approval {approval['id']}\n\n"
        f"The approver's line: {render.fenced(approval['line'], 500)}\n",
    )
    for r, why in out:
        log(run, f"- not run: {r['action id']} {r['story key']} {r['kind']}: {why}")
    return {
        "rows": len(keep) + len(out),
        "run": len(keep),
        "not_run": len(out),
        "keep": keep,
    }


--- new file tests/skills/iteration_plan/test_apply.py (full contents) ---
# ruff: noqa: F811
"""`apply` (wave 11): the action journal and, in later tasks, the verb itself, its dry run, its preconditions and its rows."""

import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
from lib import closeout, journal, state, tables  # noqa: E402

NOW = datetime(2026, 12, 14, 10, 0, 0, tzinfo=timezone.utc)


def row(action="a-1", st="intent", **more):
    return {
        "action id": action,
        "story key": "WEB-1",
        "kind": "board-add",
        "state": st,
        **more,
    }


@pytest.fixture
def run(tmp_path):
    return state.Run(tmp_path)


def test_appending_a_row_keeps_every_earlier_row_byte_equal(run):
    journal.append(run, row("a-1", "intent"), NOW)
    before = run.p("apply-journal.tsv").read_bytes()
    out = journal.append(
        run, row("a-1", "verified", **{"observed after": "item PVTI_1"}), NOW
    )
    after = run.p("apply-journal.tsv").read_bytes()
    assert after.startswith(before) and after != before
    assert out["seq"] == "2" and out["time"] == "2026-12-14T10:00:00Z"
    assert [r["seq"] for r in tables.read(run.p("apply-journal.tsv"))] == ["1", "2"]


def test_an_open_intent_is_an_action_whose_last_row_is_intent_and_not_a_settled_one(
    run,
):
    journal.append(run, row("a-1", "intent"), NOW)
    journal.append(run, row("a-1", "verified"), NOW)
    journal.append(run, row("a-2", "intent"), NOW)
    journal.append(run, row("a-3", "intent"), NOW)
    journal.append(run, row("a-3", "failed", detail="timeout"), NOW)
    assert journal.open_intents(run) == ["a-2"]
    assert journal.last_states(run) == {
        "a-1": "verified",
        "a-2": "intent",
        "a-3": "failed",
    }
    assert journal.final(run, "a-1") == "verified"
    assert journal.final(run, "a-2") is None and journal.final(run, "a-9") is None
    assert journal.open_intents(state.Run(run.path / "nowhere")) == []


def test_a_value_with_a_line_break_or_a_tab_is_refused_and_nothing_is_written(run):
    for column in ("observed before", "desired", "observed after"):
        for bad in ("a\nb", "a\tb", "a\rb"):
            with pytest.raises(tables.TablesError):
                journal.append(run, row(**{column: bad}), NOW)
    assert not run.p("apply-journal.tsv").exists()
    good = journal.append(run, row(desired="Iteration 14 (id it14)"), NOW)
    assert good["desired"] == "Iteration 14 (id it14)"  # the real value stays as it is


def test_a_row_outside_the_closed_lists_or_with_a_wrong_column_is_refused(run):
    for bad in (
        row(st="done"),
        {**row(), "kind": "close-issue"},
        {**row(), "note": "x"},
        {k: v for k, v in row().items() if k != "story key"},
    ):
        with pytest.raises(tables.TablesError):
            journal.append(run, bad, NOW)
    assert not run.p("apply-journal.tsv").exists()


def test_a_detail_from_github_comes_out_neutral(run):
    out = journal.append(
        run,
        row(st="failed", detail="denied ‮gnp.exe `rm -rf` <b>x</b>\nsecond line"),
        NOW,
    )
    d = out["detail"]
    assert "‮" not in d and "`" not in d and "<" not in d and "\n" not in d
    assert tables.read(run.p("apply-journal.tsv"))[0]["detail"] == d


def test_the_board_counts_read_a_journal_made_by_the_writer(run):
    states = (
        ["verified"] * 3
        + ["already-correct"] * 2
        + ["skipped-closed", "restricted", "drift", "failed"]
        + ["left-alone"] * 4
        + ["intent"]
    )
    for i, s in enumerate(states):
        journal.append(run, row(f"a-{i}", s), NOW)
    assert closeout.board_counts(run) == {
        "written": 3,
        "unchanged": 2,
        "closed": 1,
        "restricted": 1,
        "mismatches": 2,
    }


def test_lib_journal_is_the_only_writer_of_the_journal_file():
    named = {
        p.relative_to(SKILL / "scripts").as_posix()
        for p in (SKILL / "scripts").rglob("*.py")
        if "apply-journal" in p.read_text(encoding="utf-8")
    }
    # closeout only reads it, and the driver only names it in the `writes=` of the `apply` registration
    assert named == {"lib/journal.py", "lib/closeout.py", "iterplan.py"}
    text = (SKILL / "scripts" / "lib" / "closeout.py").read_text(encoding="utf-8")
    assert "write_text" not in text.split("def board_counts")[1].split("\ndef ")[0]
    driver = (SKILL / "scripts" / "iterplan.py").read_text(encoding="utf-8")
    assert driver.count("apply-journal") == 1
    registration = driver.split('register(\n    "apply",')[1].split("\n)\n")[0]
    assert '"apply-journal.tsv"' in registration


# ---------------------------------------------------------------- the verb: the dry run and the refusals before any write
import json  # noqa: E402
import types  # noqa: E402

import iterplan  # noqa: E402
from lib import apply as applymod  # noqa: E402
from lib import gh as ghmod  # noqa: E402
from lib import review  # noqa: E402

from .conftest import FakeGh  # noqa: E402
from .test_ongoing_live import live_box, run_live, world, write_cards  # noqa: E402,F401

APPROVED_AT = "2026-12-12T05:00:00Z"  # before the fixed clock of the fixtures (06:00): the live reads are later


def verb(capsys, run, *argv):
    code = iterplan.main([*argv, "--run", str(run.path), "--session", "s1"])
    out = capsys.readouterr().out.splitlines()
    return code, [ln for ln in out if ln.startswith("ITERPLAN ")][0]


def write_calls(world):
    return FakeGh.write_calls(types.SimpleNamespace(calls=world.calls))


@pytest.fixture
def planned(world, live_box, capsys, monkeypatch):
    """A run with the live read and `apply-plan.tsv` of two watcher stories, and a gh whose account is the writer."""
    cfg = json.loads(live_box.p("config.lock.json").read_text())
    owner = cfg["people"][0]["id"]
    write_cards(live_box, "none")
    live_box.p("plan", "map.json").write_text(
        json.dumps(
            {
                "stories": {
                    k: {"owner": owner, "rank": i}
                    for i, k in enumerate(("WEB-12", "WEB-13"))
                }
            }
        ),
        encoding="utf-8",
    )
    facts = json.loads(live_box.p("facts.json").read_text())
    facts["writer"] = {"person": cfg["writer"]}
    live_box.p("facts.json").write_text(json.dumps(facts))
    login = next(p["login"] for p in cfg["people"] if p["id"] == cfg["writer"])
    account = {"login": login}
    original = world.run

    def run(args):
        if args[:2] == ["api", "user"]:
            return ghmod.Result(
                0, json.dumps({"login": account["login"], "id": 1, "type": "User"}), ""
            )
        return original(args)

    monkeypatch.setattr(world, "run", run)
    assert run_live(live_box, capsys)[0] == 0
    assert verb(capsys, live_box, "plan-writes")[0] == 0
    live_box.account = account
    live_box.world = world
    return live_box


def approve(run, aid="A1", at=APPROVED_AT, without="", plan_hash=None):
    tables.append(
        run.p("approvals.tsv"),
        {
            "id": aid,
            "time": at,
            "approver": "kim",
            "plan_code": state.plan_code(run),
            "plan_hash": plan_hash or state.plan_hash(run),
            "line": "approve run x plan code y `rm -rf /` ‮",
            "channel": "chat",
            "relayed_by": "",
            "without": without,
            "no_publish": "no",
            "accept_findings": "",
        },
    )


def refused(capsys, run, code_word, exit_code=4, aid="A1"):
    before = run.p("apply-plan.tsv").read_bytes()
    code, line = verb(capsys, run, "apply", "--approved", aid)
    assert code == exit_code and code_word in line, line
    assert (
        not run.p("apply-journal.tsv").exists() and not run.p("apply-log.md").exists()
    )
    assert run.p("apply-plan.tsv").read_bytes() == before
    assert write_calls(run.world) == []  # a refusal reads GitHub at most, never writes


def test_the_dry_run_reads_every_row_writes_nothing_to_github_and_leaves_the_plan_byte_equal(
    world, planned, capsys
):
    before = planned.p("apply-plan.tsv").read_bytes()
    n = len(tables.read(planned.p("apply-plan.tsv")))
    assert n > 0
    code, line = verb(capsys, planned, "apply")
    assert code == 0 and "mode=dry-run" in line and f"rows={n}" in line, line
    assert write_calls(world) == []
    assert planned.p("apply-plan.tsv").read_bytes() == before
    assert not planned.p("apply-journal.tsv").exists()
    text = planned.p("apply-dry.md").read_text(encoding="utf-8")
    for r in tables.read(planned.p("apply-plan.tsv")):
        assert text.count(f"- {r['action id']} ") == 1
    assert text.count("\n- would") == 7 and "would write" in text


def test_the_dry_run_is_refused_without_a_plan_and_names_a_closed_issue_and_a_restricted_row(
    world, planned, capsys
):
    world.issues["sample-org/web"][0]["state"] = (
        "closed"  # WEB-12 closed since planning
    )
    assert verb(capsys, planned, "apply")[0] == 0
    text = planned.p("apply-dry.md").read_text(encoding="utf-8")
    assert "WEB-12 board-add: would skip: closed" in text
    assert (
        "WEB-13 board-add: would " in text
        and "WEB-13 board-add: would skip" not in text
    )
    planned.p("apply-plan.tsv").unlink()
    code, line = verb(capsys, planned, "apply")
    assert code == 1 and "run plan-writes first" in line


def test_an_approved_run_passes_every_check_and_logs_the_line_neutral_and_the_dropped_kind(
    world, planned, capsys
):
    approve(planned, without="iteration")
    code, line = verb(capsys, planned, "apply", "--approved", "A1")
    assert code == 0 and "mode=approved" in line and "approval=A1" in line, line
    log = planned.p("apply-log.md").read_text(encoding="utf-8")
    assert log.startswith("# Apply log\n") and "approval A1" in log
    assert "‮" not in log and "`" not in log
    assert "not run:" in log and "iteration: the approval dropped iteration" in log
    assert not planned.p(
        "apply-journal.tsv"
    ).exists()  # a dropped row is listed, never journaled
    assert not state.has_unbuilt_line(planned, 11)  # `apply` writes no wave 11 line
    receipts = [r for r in state.receipts(planned) if r["verb"] == "apply"]
    assert receipts[-1]["extra"]["approval"] == "A1"
    assert write_calls(world) == []  # the row executors come in the next tasks


def test_no_approval_row_is_refused_with_not_approved(planned, capsys):
    refused(capsys, planned, "E-ITER-NOT-APPROVED", aid="A9")


def test_a_plan_that_changed_after_the_approval_is_refused_as_stale(planned, capsys):
    approve(planned, plan_hash="0" * 64)
    refused(capsys, planned, "E-ITER-APPROVAL-STALE")


def test_a_ruling_added_after_the_approval_is_refused_as_stale(planned, capsys):
    approve(planned)
    tables.append(
        planned.p("rulings.tsv"),
        {
            "id": "R9",
            "time": "t",
            "kind": "note",
            "key": "WEB-12",
            "before": "",
            "value": "later",
            "reason": "r",
            "source": "s",
            "by": "kim",
            "supersedes": "",
        },
    )
    refused(capsys, planned, "E-ITER-APPROVAL-STALE")


def test_a_live_read_made_after_the_plan_was_written_is_refused_as_stale(
    planned, capsys
):
    approve(planned)
    before = planned.p("apply-plan.tsv").read_bytes()
    assert (
        run_live(planned, capsys)[0] == 0
    )  # a newer read: `plan-writes` has not seen it
    refused(capsys, planned, "E-ITER-LIVE-STALE")
    assert planned.p("apply-plan.tsv").read_bytes() == before
    code, line = verb(
        capsys, planned, "plan-writes"
    )  # the passing order: live, plan-writes, apply
    assert code == 0 and "changed=no" in line, line
    assert planned.p("apply-plan.tsv").read_bytes() == before  # bytes unchanged
    assert (
        verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    )  # the first approval stands


def test_a_live_read_older_than_the_approval_is_refused(planned, capsys):
    approve(planned, at="2026-12-12T07:00:00Z")
    refused(capsys, planned, "E-ITER-LIVE-STALE")


def test_a_blocking_review_row_is_refused_with_exit_5(planned, capsys, monkeypatch):
    approve(planned)
    monkeypatch.setattr(
        review,
        "blocking_rows",
        lambda run: [
            {"target": "plan", "lid": "L1", "category": "safety", "status": "open"}
        ],
    )
    refused(capsys, planned, "E-ITER-REVIEW-CAP", exit_code=5)


def test_a_gh_account_that_is_not_the_writer_is_refused(planned, capsys):
    approve(planned)
    planned.account["login"] = "someone-else"
    refused(capsys, planned, "E-ITER-WRITER")


def test_a_blocked_by_row_in_the_plan_is_refused(planned, capsys, monkeypatch):
    approve(planned)
    rows = tables.read(planned.p("apply-plan.tsv"))
    monkeypatch.setattr(
        applymod, "plan_rows", lambda run: [{**rows[0], "kind": "blocked-by"}]
    )
    refused(capsys, planned, "E-ITER-KIND-NOT-APPROVED")


def test_kinds_the_approval_dropped_and_the_config_switched_off_are_taken_out_with_a_reason():
    rows = [{"kind": k} for k in ("board-add", "iteration", "status", "approved")]
    cfg = {"writes": {"status": False}}
    keep, out = applymod.filtered(rows, cfg, {"without": "approved"})
    assert [r["kind"] for r in keep] == ["board-add", "iteration"]
    assert [(r["kind"], why) for r, why in out] == [
        ("status", "the config switches status off"),
        ("approved", "the approval dropped approved (without)"),
    ]
    assert applymod.filtered(rows, {"writes": {}}, None)[1] == []


def test_decide_tells_a_write_from_a_re_read_a_left_alone_row_and_drift():
    row = {"blocks approved": "", "desired": "B", "observed before": "A"}
    assert applymod.decide(row, "A") == "write"
    assert applymod.decide(row, "B") == "already-correct"
    assert applymod.decide(row, "C") == "drift"
    assert applymod.decide({**row, "blocks approved": "no"}, "A") == "left-alone"
    assert (
        applymod.decide({**row, "observed before": "B"}, "A") == "drift"
    )  # a re-read row that changed


def test_a_kind_the_config_switched_off_and_a_kind_the_approval_dropped_are_listed_not_run_and_never_journaled(
    world, planned, capsys
):
    cfg = json.loads(planned.p("config.lock.json").read_text())
    cfg["writes"]["board-add"] = False
    planned.p("config.lock.json").write_text(json.dumps(cfg))
    approve(planned, without="iteration")
    code, line = verb(capsys, planned, "apply", "--approved", "A1")
    assert code == 0 and "not_run=" in line, line
    log = planned.p("apply-log.md").read_text(encoding="utf-8")
    assert "board-add: the config switches board-add off" in log
    assert "iteration: the approval dropped iteration (without)" in log
    assert not planned.p("apply-journal.tsv").exists() and write_calls(world) == []



Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): unchanged from the first review: lib/apply.py is imported only by scripts/iterplan.py. The fix pass changed tests only (test_apply.py, test_driver.py) and saved artifacts/t10-protocol.log (tests/skills/test_iteration_plan_protocol.py: 72 passed; refs/files.md already lists apply.py, so no case waits for Task 23). Medium findings of the first review were also handled: `refused()` now checks that no write call was made, and the config-off and approval-dropped kinds are tested through the verb. The two extra dry-run words (`would leave: changed since planning (drift)` and `would skip: kind not run`) are a necessary deviation to record in refs/apply.md in Task 23.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
index f0e05d783..326bf53e2 100644
--- a/tests/skills/iteration_plan/test_apply.py
+++ b/tests/skills/iteration_plan/test_apply.py
@@ -194,6 +194,7 @@ def planned(world, live_box, capsys, monkeypatch):
     assert run_live(live_box, capsys)[0] == 0
     assert verb(capsys, live_box, "plan-writes")[0] == 0
     live_box.account = account
+    live_box.world = world
     return live_box
 
 
@@ -224,6 +225,7 @@ def refused(capsys, run, code_word, exit_code=4, aid="A1"):
         not run.p("apply-journal.tsv").exists() and not run.p("apply-log.md").exists()
     )
     assert run.p("apply-plan.tsv").read_bytes() == before
+    assert write_calls(run.world) == []  # a refusal reads GitHub at most, never writes
 
 
 def test_the_dry_run_reads_every_row_writes_nothing_to_github_and_leaves_the_plan_byte_equal(
@@ -274,6 +276,7 @@ def test_an_approved_run_passes_every_check_and_logs_the_line_neutral_and_the_dr
     assert not planned.p(
         "apply-journal.tsv"
     ).exists()  # a dropped row is listed, never journaled
+    assert not state.has_unbuilt_line(planned, 11)  # `apply` writes no wave 11 line
     receipts = [r for r in state.receipts(planned) if r["verb"] == "apply"]
     assert receipts[-1]["extra"]["approval"] == "A1"
     assert write_calls(world) == []  # the row executors come in the next tasks
@@ -312,15 +315,20 @@ def test_a_live_read_made_after_the_plan_was_written_is_refused_as_stale(
     planned, capsys
 ):
     approve(planned)
+    before = planned.p("apply-plan.tsv").read_bytes()
     assert (
         run_live(planned, capsys)[0] == 0
     )  # a newer read: `plan-writes` has not seen it
     refused(capsys, planned, "E-ITER-LIVE-STALE")
-    assert (
-        verb(capsys, planned, "plan-writes")[0] == 0
+    assert planned.p("apply-plan.tsv").read_bytes() == before
+    code, line = verb(
+        capsys, planned, "plan-writes"
     )  # the passing order: live, plan-writes, apply
-    approve(planned, "A2")
-    assert verb(capsys, planned, "apply", "--approved", "A2")[0] == 0
+    assert code == 0 and "changed=no" in line, line
+    assert planned.p("apply-plan.tsv").read_bytes() == before  # bytes unchanged
+    assert (
+        verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
+    )  # the first approval stands
 
 
 def test_a_live_read_older_than_the_approval_is_refused(planned, capsys):
@@ -376,3 +384,18 @@ def test_decide_tells_a_write_from_a_re_read_a_left_alone_row_and_drift():
     assert (
         applymod.decide({**row, "observed before": "B"}, "A") == "drift"
     )  # a re-read row that changed
+
+
+def test_a_kind_the_config_switched_off_and_a_kind_the_approval_dropped_are_listed_not_run_and_never_journaled(
+    world, planned, capsys
+):
+    cfg = json.loads(planned.p("config.lock.json").read_text())
+    cfg["writes"]["board-add"] = False
+    planned.p("config.lock.json").write_text(json.dumps(cfg))
+    approve(planned, without="iteration")
+    code, line = verb(capsys, planned, "apply", "--approved", "A1")
+    assert code == 0 and "not_run=" in line, line
+    log = planned.p("apply-log.md").read_text(encoding="utf-8")
+    assert "board-add: the config switches board-add off" in log
+    assert "iteration: the approval dropped iteration (without)" in log
+    assert not planned.p("apply-journal.tsv").exists() and write_calls(world) == []
diff --git a/tests/skills/iteration_plan/test_driver.py b/tests/skills/iteration_plan/test_driver.py
index 8d2aa91a2..9161ebe59 100644
--- a/tests/skills/iteration_plan/test_driver.py
+++ b/tests/skills/iteration_plan/test_driver.py
@@ -90,9 +90,6 @@ def test_a_verb_outside_the_i1_set_exits_2_saying_it_is_not_built_in_this_versio
     )  # repeat-safe: the line is written once
     assert state.record_text(run).count("wave 8 not built in this version") == 1
     assert "apply" in iterplan.VERBS and "apply" not in iterplan.NOT_BUILT_WAVE
-    assert not state.has_unbuilt_line(
-        run, 11
-    )  # `apply` is built and writes no wave 11 line
     for verb, wave in (("build handoffs", 8), ("publish-prep", 12)):
         code, lines, _ = drive(
             capsys, *verb.split(), "--run", str(run.path), "--session", "s1"
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=tests/skills/iteration_plan/test_apply.py:322 anchor="The passing order is approve, `live`, `plan-writes` (bytes unchanged), `apply`." chk=n,n,n,y family=passing-order-test fix=Apply under the first approval after live and plan-writes and check apply-plan.tsv is byte-equal: the test applies under a new approval A2 and checks no bytes
F1.2 ac=T10.AC3 at=.dev/tasks/to-do/TASK-WF-buildIncrementI2-20261214-193955/artifacts/t10-test.log:7 anchor="still passes except for the cases Task 23 updates" chk=y,n,n,n family=evidence-missing fix=Save the run of the protocol test as artifacts/t10-protocol.log: no artifact shows it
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
