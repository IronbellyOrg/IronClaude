db37337fd9e4356416b1b621c497568300ef9c29
Review one task for spec compliance.

Task brief: ## Task 11: Execute the board rows (`board-add`, `iteration`) with a read first and a read-back after

In `<skill>/scripts/lib/apply.py` add the row executor and its use for the Project kinds `board-add` and `iteration`. At the start of `apply --approved` resolve live, by name, the Project id from the configured organization and Project number (hand it to `Gh.set_project_id` and refuse with `E-ITER-REPO-REFUSED` when it differs from `facts.json`), the field ids and the iteration ids; none is stored. Stories go one after another, a story's rows by `writeplan.ORDER` and `SEQUENCE`. For each row, in this order: read the issue; a closed issue is `skipped-closed` with no call (this check comes before the `requires` check); then the `requires` check: an entry that is `verified`, `already-correct` or `left-alone` lets the row go on; an entry that is `restricted` or `skipped-closed` gives this row the same state with the reason `requires <action id>` and no call; an entry that is `failed` or `drift` makes this row `failed` with that reason and no call. Then read the current value: the desired value is journaled `already-correct` with no call; a `left-alone` row is journaled `left-alone` with the piece, the current value, the planned value and `blocks approved`; a re-read row whose value changed since planning is `drift`; the plan-time value gets an `intent` journal row, then one `Gh.write` call, then a read-back, then `verified` when the read-back shows the desired value; any third value is `drift`, never overwritten, listed; a write the account may not make (HTTP 403 or 404 on a repository the writer can read, or `restricted` set in the row) is `restricted` with the permission needed and the refusal seen, never a token; any other failed write is `failed`. After a timeout or a transport error the row is re-read and decided by the same cases, never retried blindly. Independent rows continue after a failure and nothing is reversed. A `move` ruling's `iteration` row (Task 9) is the one row written over a set value: its `observed before` is the plan-time value and the same three cases apply; an iteration title the board does not list is `failed` with the reason "iteration not on the board".

Tests in `<tests>/test_apply.py` with `FakeGh` rules for reads and writes: a write that succeeds and reads back is `verified` and the fake saw exactly one write call; a timeout after a successful add is re-read and journaled `verified` without a second write call; a third observed value is `drift` and no write follows; a closed issue is `skipped-closed` and its later rows take `skipped-closed` (reason `requires`), not `failed`; a read-only repository is `restricted` and its dependent rows are `restricted`; a row whose requirement `failed` is `failed` with the reason and no call; the second `apply --approved` run (no new `live`) writes nothing and journals every row `already-correct`; the item edit is never made for an issue not on the board; a `move` row writes over the set Iteration and reads back, and one naming an unknown title is `failed`; a Project id that differs from `facts.json` refuses before any write.

Acceptance criteria:
- Each case above passes beside a clean case; the journal of each holds an `intent` row before every write call and a final state per action.
- `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_gh.py -q` passes; `tests/skills/test_worker_contract.py` passes for any new `gh` text line.

Depends on: Task 9, Task 10

AC ids (source order):
T11.AC1: Each case above passes beside a clean case; the journal of each holds an `intent` row before every write call and a final state per action.
T11.AC2: `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_gh.py -q` passes; `tests/skills/test_worker_contract.py` passes for any new `gh` text line.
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
Start sha: db37337fd9e4356416b1b621c497568300ef9c29
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 68bed58f9..8f8c3996e 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -1757,6 +1757,7 @@ def _live(ctx: Ctx) -> Result:
         baseline if baseline is not None else live.snapshot_projection(ctx.run, keys),
         got["rows"],
         got["new_issues"],
+        frozenset(selection.iteration_moves(rulings.read_effective(ctx.run), cfg)),
     )
     files, changed = live.write(ctx.run, got, stamp, state.iso(ctx.now), lines)
     kv = {
@@ -2384,7 +2385,7 @@ def _apply(ctx: Ctx) -> Result:
                 outputs=[applymod.DRY],
             )
         approval = applymod.check_approved(run, cfg, g, ctx.args.approved)
-        got = applymod.approved_run(run, cfg, g, approval, ctx.now)
+        got = applymod.approved_run(run, cfg, _facts(ctx), g, approval, ctx.now)
     except (brief.BriefError, qa.QaRefused) as exc:
         return _refusal(exc)
     return Result(
@@ -2396,9 +2397,11 @@ def _apply(ctx: Ctx) -> Result:
             "rows": got["rows"],
             "run": got["run"],
             "not_run": got["not_run"],
+            **{k.replace("-", "_"): v for k, v in sorted(got["counts"].items())},
         },
         inputs=["apply-plan.tsv", "approvals.tsv"],
-        outputs=[applymod.LOG],
+        outputs=[applymod.LOG]
+        + (["apply-journal.tsv"] if run.p("apply-journal.tsv").is_file() else []),
         extra={"approval": approval["id"]},
     )
 
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
deleted file mode 100644
index c3eb617fa..000000000
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
+++ /dev/null
@@ -1,256 +0,0 @@
-"""Wave 11, `apply` (design section 11): the dry run, and the refusals that stand before any write of `apply --approved <approval id>`.
-
-`apply-plan.tsv` is read here and never rewritten. The dry run reads each row's current value from GitHub (read calls only) and writes
-`apply-dry.md`. An approved run checks the approval first (each failed check is a refusal with its code, exit 4, and nothing written);
-kinds the approval dropped and kinds the config switched off are taken out of the run and listed in `apply-log.md`, never journaled.
-Standard library only.
-"""
-
-from __future__ import annotations
-
-import json
-from datetime import datetime
-
-from . import brief, intake, live, qa, render, review, snapshot, state, tables
-
-BLOCKED_BY_KINDS = ("blocked-by", "blocked-by-remove")
-LOG = "apply-log.md"
-DRY = "apply-dry.md"
-
-
-# ---------------------------------------------------------------- the approval and the refusals
-def _time(text: str) -> datetime:
-    return datetime.fromisoformat(text.replace("Z", "+00:00"))
-
-
-def approval_row(run: state.Run, approval_id: str) -> dict:
-    """The row of `approvals.tsv` named by the id, else E-ITER-NOT-APPROVED (exit 4)."""
-    rows = (
-        tables.read(run.p("approvals.tsv")) if run.p("approvals.tsv").is_file() else []
-    )
-    for r in rows:
-        if r["id"] == approval_id:
-            return r
-    raise brief.BriefError(
-        "E-ITER-NOT-APPROVED",
-        f"no approval {approval_id!r} is recorded in approvals.tsv",
-        4,
-    )
-
-
-def check_approved(run: state.Run, cfg: dict, g, approval_id: str) -> dict:
-    """Every precondition of `apply --approved`, in order; returns the approval row. Nothing is written on a refusal."""
-    row = approval_row(run, approval_id)
-    if row["plan_hash"] != state.plan_hash(run):
-        raise brief.BriefError(
-            "E-ITER-APPROVAL-STALE",
-            f"approval {approval_id} was given for another plan: the plan changed after it",
-            4,
-        )
-    stale = live.stale_reason(run) or qa.plan_stale(run)
-    if stale:
-        stale = stale if "`plan-writes`" in stale else f"{qa.PLAN_STALE} ({stale})"
-        raise brief.BriefError("E-ITER-LIVE-STALE", stale, 4)
-    reads = live.reads_in_order(run)
-    read_at = _time(
-        json.loads(reads[-1].read_text(encoding="utf-8")).get(
-            "read_at", "1970-01-01T00:00:00Z"
-        )
-    )
-    if not read_at > _time(row["time"]):
-        raise brief.BriefError(
-            "E-ITER-LIVE-STALE",
-            f"the newest live read is not later than approval {approval_id}: run live and plan-writes again, then apply",
-            4,
-        )
-    review.refuse_while_blocking(run)
-    intake.read_writer(g, cfg)  # E-ITER-WRITER, exit 4
-    rows = plan_rows(run)
-    blocked = sorted({r["kind"] for r in rows if r["kind"] in BLOCKED_BY_KINDS})
-    if blocked:
-        raise brief.BriefError(
-            "E-ITER-KIND-NOT-APPROVED",
-            f"the plan holds {', '.join(blocked)}, which this version does not write",
-            4,
-        )
-    return row
-
-
-def plan_rows(run: state.Run) -> list:
-    p = run.p("apply-plan.tsv")
-    return tables.read(p) if p.is_file() else []
-
-
-def filtered(rows: list, cfg: dict, approval: dict | None) -> tuple:
-    """(rows to run, [(row, reason)] taken out): kinds the approval dropped (`without`) and kinds the config switched off."""
-    dropped = set(filter(None, (approval or {}).get("without", "").split(",")))
-    keep, out = [], []
-    for r in rows:
-        if r["kind"] in dropped:
-            out.append((r, f"the approval dropped {r['kind']} (without)"))
-        elif not cfg.get("writes", {}).get(r["kind"], True):
-            out.append((r, f"the config switches {r['kind']} off"))
-        else:
-            keep.append(r)
-    return keep, out
-
-
-# ---------------------------------------------------------------- what GitHub holds now
-class Reader:
-    """Current values by read calls only: the issue of a story and the Project board, each read once until `refresh`."""
-
-    def __init__(self, g, cfg: dict):
-        self.g, self.cfg = g, cfg
-        self._repo_keys = {r["repo"].lower(): r["key"] for r in cfg["repositories"]}
-        self._issues: dict = {}
-        self._board = None
-
-    def issue(self, row: dict, fresh: bool = False) -> dict:
-        k = row["story key"]
-        if fresh or k not in self._issues:
-            self._issues[k] = (
-                self.g.api_json(f"repos/{row['repository']}/issues/{row['issue']}")
-                or {}
-            )
-        return self._issues[k]
-
-    def board(self, fresh: bool = False) -> tuple:
-        if fresh or self._board is None:
-            items, _ = snapshot.read_board(self.g, self.cfg)
-            by_key, fields = snapshot.board_rows(items, self.cfg, self._repo_keys)
-            self._board = (by_key, {(f["key"], f["field"]): f["value"] for f in fields})
-        return self._board
-
-    def current(self, row: dict, fresh: bool = False) -> str:
-        """The value of the row's piece now, in the form the plan's `observed before` has: empty when it is not set."""
-        kind, key = row["kind"], row["story key"]
-        if kind in ("board-add", "iteration", "pipeline", "status"):
-            by_key, fields = self.board(fresh)
-            item = by_key.get(key)
-            if kind == "board-add":
-                return "on the board" if item else ""
-            if item is None:
-                return ""
-            if kind == "iteration":
-                return item["iteration"]
-            if kind == "status":
-                return item["status"]
-            return fields.get((key, row["field"]), "")
-        issue = self.issue(row, fresh)
-        if kind == "trigger-label":
-            labels = [(x or {}).get("name", "") for x in issue.get("labels") or []]
-            return row["desired"] if row["desired"] in labels else ""
-        if kind in ("assignee-add", "assignee-remove"):
-            now = [(a or {}).get("login", "") for a in issue.get("assignees") or []]
-            if kind == "assignee-remove":
-                gone = row["observed before"].lower() not in {a.lower() for a in now}
-                return row["desired"] if gone else row["observed before"]
-            if not now:
-                return ""
-            return (
-                row["desired"]
-                if [a.lower() for a in now] == [row["desired"].lower()]
-                else ",".join(now)
-            )
-        if kind == "approved":
-            return live.approved_value(
-                issue, (self.cfg.get("release") or {}).get("approved_field", "")
-            )
-        raise ValueError(f"no reader for kind {kind}")
-
-
-def is_closed(issue: dict) -> bool:
-    return issue.get("state") == "closed"
-
-
-def decide(row: dict, current: str) -> str:
-    """`left-alone`, `already-correct`, `write` (the plan-time value is still there) or `drift` (any third value)."""
-    if row["blocks approved"]:
-        return "left-alone"
-    if current == row["desired"]:
-        return "already-correct"
-    if current == row["observed before"]:
-        return "write"
-    return "drift"
-
-
-# ---------------------------------------------------------------- the dry run
-WORDS = {
-    "write": "would write",
-    "already-correct": "would leave: already correct",
-    "left-alone": "would leave: left alone",
-    "drift": "would leave: changed since planning (drift)",
-    "restricted": "would skip: restricted",
-    "closed": "would skip: closed",
-    "off": "would skip: kind not run",
-}
-
-
-def dry_run(run: state.Run, cfg: dict, g, now: datetime) -> dict:
-    """Read every row's value and write `apply-dry.md`; returns the counts. Nothing goes to GitHub and nothing is journaled."""
-    rows = plan_rows(run)
-    keep, out = filtered(rows, cfg, None)
-    reader = Reader(g, cfg)
-    verdicts = [(r, "off", "") for r, _why in out]
-    for r in keep:
-        if is_closed(reader.issue(r)):
-            verdicts.append((r, "closed", ""))
-            continue
-        cur = reader.current(r)
-        d = decide(r, cur)
-        if d == "write" and r["restricted"] == "yes":
-            d = "restricted"
-        verdicts.append((r, d, cur))
-    counts = {k: 0 for k in WORDS}
-    for _r, d, _c in verdicts:
-        counts[d] += 1
-    order = {r["action id"]: n for n, r in enumerate(rows)}
-    lines = [
-        f"# Apply dry run, run {run.id}",
-        "",
-        f"Read at {state.iso(now)}. Nothing was written to GitHub and nothing was journaled.",
-        "",
-    ]
-    for r, d, cur in sorted(verdicts, key=lambda v: order[v[0]["action id"]]):
-        value = (
-            f"{render.untrusted_title(r['observed before']) or 'not set'} -> {render.untrusted_title(r['desired'])}"
-            if d == "write"
-            else f"now {render.untrusted_title(cur) or 'not set'}"
-            if d in ("already-correct", "drift", "left-alone")
-            else ""
-        )
-        lines.append(
-            f"- {r['action id']} {r['story key']} {r['kind']}: {WORDS[d]}"
-            + (f" ({value})" if value else "")
-        )
-    lines += ["", "## Counts", ""]
-    lines += [f"- {WORDS[k]}: {counts[k]}" for k in WORDS]
-    run.p(DRY).write_text("\n".join(lines) + "\n", encoding="utf-8")
-    return {"rows": len(rows), **{k.replace("-", "_"): v for k, v in counts.items()}}
-
-
-# ---------------------------------------------------------------- the log of an approved run
-def log(run: state.Run, text: str) -> None:
-    """Append to `apply-log.md`, which is never rewritten; the file starts with its header."""
-    p = run.p(LOG)
-    head = "" if p.exists() else "# Apply log\n"
-    with open(p, "a", encoding="utf-8") as fh:
-        fh.write(head + text.rstrip("\n") + "\n")
-
-
-def approved_run(run: state.Run, cfg: dict, g, approval: dict, now: datetime) -> dict:
-    """The part of an approved run that stands before any row is attempted: the log header and the rows taken out of the run."""
-    keep, out = filtered(plan_rows(run), cfg, approval)
-    log(
-        run,
-        f"\n## {state.iso(now)} approval {approval['id']}\n\n"
-        f"The approver's line: {render.fenced(approval['line'], 500)}\n",
-    )
-    for r, why in out:
-        log(run, f"- not run: {r['action id']} {r['story key']} {r['kind']}: {why}")
-    return {
-        "rows": len(keep) + len(out),
-        "run": len(keep),
-        "not_run": len(out),
-        "keep": keep,
-    }
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
index 32cf54b15..6b2c9a4a4 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
@@ -13,7 +13,17 @@ from types import SimpleNamespace
 
 from . import gh as ghmod
 from . import keys as keymod
-from . import live, planrecord, render, review, snapshot, state, tables
+from . import (
+    live,
+    planrecord,
+    render,
+    review,
+    rulings,
+    selection,
+    snapshot,
+    state,
+    tables,
+)
 
 TEMPLATES = state.SKILL_BASE / "templates" / "build"
 BLOCK_KEYS = (
@@ -290,6 +300,7 @@ def live_text(run: state.Run, cfg: dict | None, facts: dict | None, stamp: str)
             baseline if baseline is not None else live.snapshot_projection(run, keys),
             got["rows"],
             got["new_issues"],
+            frozenset(selection.iteration_moves(rulings.read_effective(run), cfg)),
         )
     except (
         ghmod.GhError,
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py
deleted file mode 100644
index c3ff4bfa1..000000000
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py
+++ /dev/null
@@ -1,62 +0,0 @@
-"""The action journal `apply-journal.tsv` (design section 11): one row for every state change of every write action, never rewritten.
-
-This module is the only writer of the file. An `intent` row goes in before each call; the row that settles the action follows it
-(`verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed` or `left-alone`). A journal that ends on an `intent`
-row is an interrupted run: `open_intents` names those actions so `apply` can read them again. Standard library only.
-"""
-
-from __future__ import annotations
-
-from datetime import datetime
-
-from . import render, state, tables
-
-NAME = "apply-journal.tsv"
-KEYS = ("action id", "story key", "kind", "state")
-OPTIONAL = ("observed before", "desired", "observed after", "detail")
-
-
-def _rows(run: state.Run) -> list[dict]:
-    p = run.p(NAME)
-    return tables.read(p, NAME) if p.is_file() else []
-
-
-def append(run: state.Run, row: dict, now: datetime | None = None) -> dict:
-    """Add one row at the end and return it as written.
-
-    The caller gives the action id, story key, kind and state, and may give the observed before, desired and observed after values
-    and a detail. The row's number and time are set here. The three values keep their real text but may hold no tab or line break
-    (`tables.TablesError` otherwise). `detail` may carry text from GitHub (an error line, a login, a title), so it goes through
-    `render.untrusted_title`.
-    """
-    unknown = [k for k in row if k not in KEYS + OPTIONAL]
-    if unknown:
-        raise tables.TablesError(f"{NAME}: unknown column {unknown[0]}")
-    missing = [k for k in KEYS if k not in row]
-    if missing:
-        raise tables.TablesError(f"{NAME}: column {missing[0]} is missing")
-    out = {k: row.get(k, "") for k in KEYS + OPTIONAL}
-    out["detail"] = render.untrusted_title(out["detail"])
-    out["seq"] = str(len(_rows(run)) + 1)
-    out["time"] = state.iso(now or state.utc_now())
-    tables.append(run.p(NAME), out, NAME)
-    return out
-
-
-def last_states(run: state.Run) -> dict[str, str]:
-    """The last state of each action id, in the order the actions first appear."""
-    last: dict[str, str] = {}
-    for r in _rows(run):
-        last[r["action id"]] = r["state"]
-    return last
-
-
-def open_intents(run: state.Run) -> list[str]:
-    """The action ids whose last row is `intent`: a call may have been made and was never settled."""
-    return [a for a, s in last_states(run).items() if s == "intent"]
-
-
-def final(run: state.Run, action_id: str) -> str | None:
-    """The settled state of one action, or None when it has no row or its last row is still `intent`."""
-    s = last_states(run).get(action_id)
-    return None if s in (None, "intent") else s
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
index d75189c22..e6e35a34a 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
@@ -122,14 +122,19 @@ def snapshot_projection(run: state.Run, keys: list) -> list:
     )
 
 
-def drift(old: list, new: list, new_issues: list) -> list:
-    """The differences between two projections, one line each, as the session would read them."""
+def drift(
+    old: list, new: list, new_issues: list, ok_new: frozenset = frozenset()
+) -> list:
+    """The differences between two projections, one line each, as the session would read them.
+
+    A key in `ok_new` (one a `move` ruling just added to the read) is not drift when the earlier read lacks it."""
     was = {r["key"]: r for r in old}
     out = []
     for r in new:
         before = was.get(r["key"])
         if before is None:
-            out.append(f"{r['key']}: not in the earlier read")
+            if r["key"] not in ok_new:
+                out.append(f"{r['key']}: not in the earlier read")
             continue
         for c in DRIFT_COLUMNS[1:]:
             if before[c] != r[c]:
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py
index de7c3e784..72f43f189 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py
@@ -23,16 +23,22 @@ with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
     VOCAB = json.load(_fh)
 
 COUNT_QUERY = "query($owner:String!,$name:String!){repository(owner:$owner,name:$name){issues(states:OPEN){totalCount}}}"
-BOARD_QUERY = (
-    "query($org:String!,$number:Int!,$cursor:String){organization(login:$org){projectV2(number:$number){"
-    "items(first:100,after:$cursor){totalCount pageInfo{hasNextPage endCursor} nodes{id "
+ITEM_FIELDS = (  # what one Project item is read as, on the whole board and alone
+    "id "
     "content{__typename ... on Issue{number repository{nameWithOwner}} ... on PullRequest{number repository{nameWithOwner}}} "
     "fieldValues(first:100){pageInfo{hasNextPage} nodes{__typename "
     "... on ProjectV2ItemFieldIterationValue{title field{... on ProjectV2FieldCommon{name}}} "
     "... on ProjectV2ItemFieldSingleSelectValue{name field{... on ProjectV2FieldCommon{name}}} "
     "... on ProjectV2ItemFieldTextValue{text field{... on ProjectV2FieldCommon{name}}} "
-    "... on ProjectV2ItemFieldNumberValue{number field{... on ProjectV2FieldCommon{name}}}}}}}}}}"
+    "... on ProjectV2ItemFieldNumberValue{number field{... on ProjectV2FieldCommon{name}}}}}"
+)
+BOARD_QUERY = (
+    "query($org:String!,$number:Int!,$cursor:String){organization(login:$org){projectV2(number:$number){"
+    "items(first:100,after:$cursor){totalCount pageInfo{hasNextPage endCursor} nodes{"
+    + ITEM_FIELDS
+    + "}}}}}"
 )
+ITEM_QUERY = "query($id:ID!){node(id:$id){... on ProjectV2Item{" + ITEM_FIELDS + "}}}"
 CLOSEOUT_MARKER = re.compile(r"<!--\s*sc:closeout\s+pr=(\d+)\s+verdict=([a-z_]+)\s*-->")
 CLOSEOUT_NOTE = re.compile(
     r"What remains:\n(.*?)\n\s*\nWhy:\s*(.*?)\n\s*\nThe issue stays open\.", re.DOTALL
diff --git a/tests/skills/iteration_plan/snapworld.py b/tests/skills/iteration_plan/snapworld.py
index 2ebd06c0d..4d65d2ebd 100644
--- a/tests/skills/iteration_plan/snapworld.py
+++ b/tests/skills/iteration_plan/snapworld.py
@@ -105,6 +105,55 @@ class World:
         self.board_total = None
         self.counts = {}  # name -> int or [int, ...]
 
+    def project_payload(self):
+        """The Project as the live Project read answers it: an Iteration field with three iterations, and the release fields."""
+        iterations = [
+            {
+                "id": "IT3",
+                "title": "Iteration 3",
+                "startDate": "2026-11-30",
+                "duration": 14,
+            },
+            {
+                "id": "IT4",
+                "title": "Iteration 4",
+                "startDate": "2026-12-14",
+                "duration": 14,
+            },
+            {
+                "id": "IT5",
+                "title": "Iteration 5",
+                "startDate": "2026-12-28",
+                "duration": 14,
+            },
+        ]
+        return {
+            "id": "PVT_sample",
+            "title": "Sample board",
+            "fields": {
+                "nodes": [
+                    {
+                        "__typename": "ProjectV2IterationField",
+                        "id": "F_iter",
+                        "name": "Iteration",
+                        "configuration": {
+                            "iterations": iterations,
+                            "completedIterations": [],
+                        },
+                    },
+                    {
+                        "__typename": "ProjectV2SingleSelectField",
+                        "id": "F_status",
+                        "name": "Status",
+                        "options": [
+                            {"id": "S_back", "name": "Backlog"},
+                            {"id": "S_ready", "name": "Ready"},
+                        ],
+                    },
+                ]
+            },
+        }
+
     def _count(self, name):
         v = self.counts.get(name)
         if v is None:
@@ -134,6 +183,23 @@ class World:
                         }
                     ),
                 )
+            if (
+                "projectV2(number:$number){id title" in text
+            ):  # the Project, its fields and iterations
+                return gh.Result(
+                    0,
+                    json.dumps(
+                        {
+                            "data": {
+                                "organization": {"projectV2": self.project_payload()}
+                            }
+                        }
+                    ),
+                )
+            if "node(id:$id)" in text:  # one Project item
+                wanted = re.search(r"\bid=(\S+)", text).group(1)
+                node = next((i for i in self.board if i["id"] == wanted), None)
+                return gh.Result(0, json.dumps({"data": {"node": node}}))
             total = (
                 self.board_total if self.board_total is not None else len(self.board)
             )
diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
deleted file mode 100644
index 326bf53e2..000000000
--- a/tests/skills/iteration_plan/test_apply.py
+++ /dev/null
@@ -1,401 +0,0 @@
-# ruff: noqa: F811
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
-    # closeout only reads it, and the driver only names it in the `writes=` of the `apply` registration
-    assert named == {"lib/journal.py", "lib/closeout.py", "iterplan.py"}
-    text = (SKILL / "scripts" / "lib" / "closeout.py").read_text(encoding="utf-8")
-    assert "write_text" not in text.split("def board_counts")[1].split("\ndef ")[0]
-    driver = (SKILL / "scripts" / "iterplan.py").read_text(encoding="utf-8")
-    assert driver.count("apply-journal") == 1
-    registration = driver.split('register(\n    "apply",')[1].split("\n)\n")[0]
-    assert '"apply-journal.tsv"' in registration
-
-
-# ---------------------------------------------------------------- the verb: the dry run and the refusals before any write
-import json  # noqa: E402
-import types  # noqa: E402
-
-import iterplan  # noqa: E402
-from lib import apply as applymod  # noqa: E402
-from lib import gh as ghmod  # noqa: E402
-from lib import review  # noqa: E402
-
-from .conftest import FakeGh  # noqa: E402
-from .test_ongoing_live import live_box, run_live, world, write_cards  # noqa: E402,F401
-
-APPROVED_AT = "2026-12-12T05:00:00Z"  # before the fixed clock of the fixtures (06:00): the live reads are later
-
-
-def verb(capsys, run, *argv):
-    code = iterplan.main([*argv, "--run", str(run.path), "--session", "s1"])
-    out = capsys.readouterr().out.splitlines()
-    return code, [ln for ln in out if ln.startswith("ITERPLAN ")][0]
-
-
-def write_calls(world):
-    return FakeGh.write_calls(types.SimpleNamespace(calls=world.calls))
-
-
-@pytest.fixture
-def planned(world, live_box, capsys, monkeypatch):
-    """A run with the live read and `apply-plan.tsv` of two watcher stories, and a gh whose account is the writer."""
-    cfg = json.loads(live_box.p("config.lock.json").read_text())
-    owner = cfg["people"][0]["id"]
-    write_cards(live_box, "none")
-    live_box.p("plan", "map.json").write_text(
-        json.dumps(
-            {
-                "stories": {
-                    k: {"owner": owner, "rank": i}
-                    for i, k in enumerate(("WEB-12", "WEB-13"))
-                }
-            }
-        ),
-        encoding="utf-8",
-    )
-    facts = json.loads(live_box.p("facts.json").read_text())
-    facts["writer"] = {"person": cfg["writer"]}
-    live_box.p("facts.json").write_text(json.dumps(facts))
-    login = next(p["login"] for p in cfg["people"] if p["id"] == cfg["writer"])
-    account = {"login": login}
-    original = world.run
-
-    def run(args):
-        if args[:2] == ["api", "user"]:
-            return ghmod.Result(
-                0, json.dumps({"login": account["login"], "id": 1, "type": "User"}), ""
-            )
-        return original(args)
-
-    monkeypatch.setattr(world, "run", run)
-    assert run_live(live_box, capsys)[0] == 0
-    assert verb(capsys, live_box, "plan-writes")[0] == 0
-    live_box.account = account
-    live_box.world = world
-    return live_box
-
-
-def approve(run, aid="A1", at=APPROVED_AT, without="", plan_hash=None):
-    tables.append(
-        run.p("approvals.tsv"),
-        {
-            "id": aid,
-            "time": at,
-            "approver": "kim",
-            "plan_code": state.plan_code(run),
-            "plan_hash": plan_hash or state.plan_hash(run),
-            "line": "approve run x plan code y `rm -rf /` ‮",
-            "channel": "chat",
-            "relayed_by": "",
-            "without": without,
-            "no_publish": "no",
-            "accept_findings": "",
-        },
-    )
-
-
-def refused(capsys, run, code_word, exit_code=4, aid="A1"):
-    before = run.p("apply-plan.tsv").read_bytes()
-    code, line = verb(capsys, run, "apply", "--approved", aid)
-    assert code == exit_code and code_word in line, line
-    assert (
-        not run.p("apply-journal.tsv").exists() and not run.p("apply-log.md").exists()
-    )
-    assert run.p("apply-plan.tsv").read_bytes() == before
-    assert write_calls(run.world) == []  # a refusal reads GitHub at most, never writes
-
-
-def test_the_dry_run_reads_every_row_writes_nothing_to_github_and_leaves_the_plan_byte_equal(
-    world, planned, capsys
-):
-    before = planned.p("apply-plan.tsv").read_bytes()
-    n = len(tables.read(planned.p("apply-plan.tsv")))
-    assert n > 0
-    code, line = verb(capsys, planned, "apply")
-    assert code == 0 and "mode=dry-run" in line and f"rows={n}" in line, line
-    assert write_calls(world) == []
-    assert planned.p("apply-plan.tsv").read_bytes() == before
-    assert not planned.p("apply-journal.tsv").exists()
-    text = planned.p("apply-dry.md").read_text(encoding="utf-8")
-    for r in tables.read(planned.p("apply-plan.tsv")):
-        assert text.count(f"- {r['action id']} ") == 1
-    assert text.count("\n- would") == 7 and "would write" in text
-
-
-def test_the_dry_run_is_refused_without_a_plan_and_names_a_closed_issue_and_a_restricted_row(
-    world, planned, capsys
-):
-    world.issues["sample-org/web"][0]["state"] = (
-        "closed"  # WEB-12 closed since planning
-    )
-    assert verb(capsys, planned, "apply")[0] == 0
-    text = planned.p("apply-dry.md").read_text(encoding="utf-8")
-    assert "WEB-12 board-add: would skip: closed" in text
-    assert (
-        "WEB-13 board-add: would " in text
-        and "WEB-13 board-add: would skip" not in text
-    )
-    planned.p("apply-plan.tsv").unlink()
-    code, line = verb(capsys, planned, "apply")
-    assert code == 1 and "run plan-writes first" in line
-
-
-def test_an_approved_run_passes_every_check_and_logs_the_line_neutral_and_the_dropped_kind(
-    world, planned, capsys
-):
-    approve(planned, without="iteration")
-    code, line = verb(capsys, planned, "apply", "--approved", "A1")
-    assert code == 0 and "mode=approved" in line and "approval=A1" in line, line
-    log = planned.p("apply-log.md").read_text(encoding="utf-8")
-    assert log.startswith("# Apply log\n") and "approval A1" in log
-    assert "‮" not in log and "`" not in log
-    assert "not run:" in log and "iteration: the approval dropped iteration" in log
-    assert not planned.p(
-        "apply-journal.tsv"
-    ).exists()  # a dropped row is listed, never journaled
-    assert not state.has_unbuilt_line(planned, 11)  # `apply` writes no wave 11 line
-    receipts = [r for r in state.receipts(planned) if r["verb"] == "apply"]
-    assert receipts[-1]["extra"]["approval"] == "A1"
-    assert write_calls(world) == []  # the row executors come in the next tasks
-
-
-def test_no_approval_row_is_refused_with_not_approved(planned, capsys):
-    refused(capsys, planned, "E-ITER-NOT-APPROVED", aid="A9")
-
-
-def test_a_plan_that_changed_after_the_approval_is_refused_as_stale(planned, capsys):
-    approve(planned, plan_hash="0" * 64)
-    refused(capsys, planned, "E-ITER-APPROVAL-STALE")
-
-
-def test_a_ruling_added_after_the_approval_is_refused_as_stale(planned, capsys):
-    approve(planned)
-    tables.append(
-        planned.p("rulings.tsv"),
-        {
-            "id": "R9",
-            "time": "t",
-            "kind": "note",
-            "key": "WEB-12",
-            "before": "",
-            "value": "later",
-            "reason": "r",
-            "source": "s",
-            "by": "kim",
-            "supersedes": "",
-        },
-    )
-    refused(capsys, planned, "E-ITER-APPROVAL-STALE")
-
-
-def test_a_live_read_made_after_the_plan_was_written_is_refused_as_stale(
-    planned, capsys
-):
-    approve(planned)
-    before = planned.p("apply-plan.tsv").read_bytes()
-    assert (
-        run_live(planned, capsys)[0] == 0
-    )  # a newer read: `plan-writes` has not seen it
-    refused(capsys, planned, "E-ITER-LIVE-STALE")
-    assert planned.p("apply-plan.tsv").read_bytes() == before
-    code, line = verb(
-        capsys, planned, "plan-writes"
-    )  # the passing order: live, plan-writes, apply
-    assert code == 0 and "changed=no" in line, line
-    assert planned.p("apply-plan.tsv").read_bytes() == before  # bytes unchanged
-    assert (
-        verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
-    )  # the first approval stands
-
-
-def test_a_live_read_older_than_the_approval_is_refused(planned, capsys):
-    approve(planned, at="2026-12-12T07:00:00Z")
-    refused(capsys, planned, "E-ITER-LIVE-STALE")
-
-
-def test_a_blocking_review_row_is_refused_with_exit_5(planned, capsys, monkeypatch):
-    approve(planned)
-    monkeypatch.setattr(
-        review,
-        "blocking_rows",
-        lambda run: [
-            {"target": "plan", "lid": "L1", "category": "safety", "status": "open"}
-        ],
-    )
-    refused(capsys, planned, "E-ITER-REVIEW-CAP", exit_code=5)
-
-
-def test_a_gh_account_that_is_not_the_writer_is_refused(planned, capsys):
-    approve(planned)
-    planned.account["login"] = "someone-else"
-    refused(capsys, planned, "E-ITER-WRITER")
-
-
-def test_a_blocked_by_row_in_the_plan_is_refused(planned, capsys, monkeypatch):
-    approve(planned)
-    rows = tables.read(planned.p("apply-plan.tsv"))
-    monkeypatch.setattr(
-        applymod, "plan_rows", lambda run: [{**rows[0], "kind": "blocked-by"}]
-    )
-    refused(capsys, planned, "E-ITER-KIND-NOT-APPROVED")
-
-
-def test_kinds_the_approval_dropped_and_the_config_switched_off_are_taken_out_with_a_reason():
-    rows = [{"kind": k} for k in ("board-add", "iteration", "status", "approved")]
-    cfg = {"writes": {"status": False}}
-    keep, out = applymod.filtered(rows, cfg, {"without": "approved"})
-    assert [r["kind"] for r in keep] == ["board-add", "iteration"]
-    assert [(r["kind"], why) for r, why in out] == [
-        ("status", "the config switches status off"),
-        ("approved", "the approval dropped approved (without)"),
-    ]
-    assert applymod.filtered(rows, {"writes": {}}, None)[1] == []
-
-
-def test_decide_tells_a_write_from_a_re_read_a_left_alone_row_and_drift():
-    row = {"blocks approved": "", "desired": "B", "observed before": "A"}
-    assert applymod.decide(row, "A") == "write"
-    assert applymod.decide(row, "B") == "already-correct"
-    assert applymod.decide(row, "C") == "drift"
-    assert applymod.decide({**row, "blocks approved": "no"}, "A") == "left-alone"
-    assert (
-        applymod.decide({**row, "observed before": "B"}, "A") == "drift"
-    )  # a re-read row that changed
-
-
-def test_a_kind_the_config_switched_off_and_a_kind_the_approval_dropped_are_listed_not_run_and_never_journaled(
-    world, planned, capsys
-):
-    cfg = json.loads(planned.p("config.lock.json").read_text())
-    cfg["writes"]["board-add"] = False
-    planned.p("config.lock.json").write_text(json.dumps(cfg))
-    approve(planned, without="iteration")
-    code, line = verb(capsys, planned, "apply", "--approved", "A1")
-    assert code == 0 and "not_run=" in line, line
-    log = planned.p("apply-log.md").read_text(encoding="utf-8")
-    assert "board-add: the config switches board-add off" in log
-    assert "iteration: the approval dropped iteration (without)" in log
-    assert not planned.p("apply-journal.tsv").exists() and write_calls(world) == []

--- new file src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py (full contents) ---
"""Wave 11, `apply` (design section 11): the dry run, and the refusals that stand before any write of `apply --approved <approval id>`.

`apply-plan.tsv` is read here and never rewritten. The dry run reads each row's current value from GitHub (read calls only) and writes
`apply-dry.md`. An approved run checks the approval first (each failed check is a refusal with its code, exit 4, and nothing written);
kinds the approval dropped and kinds the config switched off are taken out of the run and listed in `apply-log.md`, never journaled.
Standard library only.
"""

from __future__ import annotations

import json
import re
from datetime import datetime

from . import brief, intake, journal, live, qa, render, review, snapshot, state, tables
from . import gh as ghmod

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
        self._item_ids: dict = {}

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
            self._item_ids = {k: r["item_id"] for k, r in by_key.items()}
        return self._board

    def item_id(self, key: str) -> str:
        return self._item_ids.get(key, "")

    def refresh_item(self, key: str) -> None:
        """Read one story's Project item again: by the item query when its item id is known, else by the whole board (it may have just been added)."""
        if not self.item_id(key):
            self.board(fresh=True)
            return
        data = self.g.graphql(snapshot.ITEM_QUERY, id=self.item_id(key))
        node = (data.get("data") or {}).get("node")
        by_key, fields = self.board()
        by_key.pop(key, None)
        for k in [k for k in fields if k[0] == key]:
            del fields[k]
        if node:
            got, vals = snapshot.board_rows([node], self.cfg, self._repo_keys)
            by_key.update(got)
            fields.update({(f["key"], f["field"]): f["value"] for f in vals})

    def current(self, row: dict, fresh: bool = False) -> str:
        """The value of the row's piece now, in the form the plan's `observed before` has: empty when it is not set."""
        kind, key = row["kind"], row["story key"]
        if kind in ("board-add", "iteration", "pipeline", "status"):
            if fresh and self._board is not None:
                self.refresh_item(key)
            by_key, fields = self.board()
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


# ---------------------------------------------------------------- the rows of an approved run
BOARD_KINDS = (
    "board-add",
    "iteration",
)  # the kinds this executor writes; later kinds join it in the tasks that build them
EXECUTED = BOARD_KINDS
GOOD_REQUIRES = ("verified", "already-correct", "left-alone")
INHERIT_REQUIRES = ("restricted", "skipped-closed")
REFUSED = re.compile(r"\b(403|404)\b")
TIMEOUT = re.compile(
    r"time[sd]? ?out|deadline exceeded|connection (?:reset|refused|closed)|unexpected eof|no such host|network is unreachable|i/o timeout",
    re.IGNORECASE,
)  # a transport error that gh reports as a plain failure: the value is read again, the call is never repeated
PERMISSION = {
    "board-add": "write access to the organization Project",
    "iteration": "write access to the organization Project",
}


def _v(text) -> str:
    """A journal value: the real text, with any line break or tab folded into one space."""
    return snapshot.cell(text)


class Applier:
    """The rows of one approved run, one story after another: read, decide, journal an intent, write once, read back."""

    def __init__(self, run: state.Run, cfg: dict, g, reader: Reader, project: dict):
        self.run, self.cfg, self.g, self.reader, self.project = (
            run,
            cfg,
            g,
            reader,
            project,
        )
        self.states = journal.last_states(run)
        self.counts: dict = {}

    def note(self, row: dict, st: str, before="", after="", detail="") -> str:
        journal.append(
            self.run,
            {
                "action id": row["action id"],
                "story key": row["story key"],
                "kind": row["kind"],
                "state": st,
                "observed before": _v(before),
                "desired": _v(row["desired"]),
                "observed after": _v(after),
                "detail": detail,
            },
        )
        self.states[row["action id"]] = st
        if st != "intent":
            self.counts[st] = self.counts.get(st, 0) + 1
            log(
                self.run,
                f"- {row['action id']} {row['story key']} {row['kind']}: {st}"
                + (f" ({render.untrusted_title(detail, 200)})" if detail else ""),
            )
        return st

    def requires(self, row: dict):
        """None when every required action allows this row, else (state, reason) for the row."""
        for rid in filter(None, row["requires"].split(",")):
            st = self.states.get(rid)
            if st in GOOD_REQUIRES:
                continue
            if st in INHERIT_REQUIRES:
                return st, f"requires {rid}"
            return "failed", f"requires {rid}" + (f" ({st})" if st else " (not run)")
        return None

    def execute(self, row: dict) -> str:
        try:
            return self._execute(row)
        except (
            ghmod.GhError,
            snapshot.SnapshotError,
        ) as exc:  # a read that fails leaves the row `failed`; a later run decides it again
            return self.note(row, "failed", detail=f"{exc.code}: {exc.message}")

    def _execute(self, row: dict) -> str:
        issue = self.reader.issue(row, fresh=True)
        blocked = self.requires(row)
        if is_closed(
            issue
        ):  # checked first: no read of the value and no call; a row after a skipped one names the action it requires
            why = (
                blocked[1]
                if blocked and blocked[0] == "skipped-closed"
                else "the issue is closed"
            )
            return self.note(row, "skipped-closed", detail=why)
        if blocked:
            return self.note(row, blocked[0], detail=blocked[1])
        cur = self.reader.current(row, fresh=True)
        d = decide(row, cur)
        if d == "left-alone":
            return self.note(
                row,
                "left-alone",
                before=cur,
                detail=f"{row['field']} is now {render.untrusted_title(cur) or 'not set'}; the plan wanted {render.untrusted_title(row['desired'])}; blocks approved: {row['blocks approved']}",
            )
        if d == "already-correct":
            return self.note(row, "already-correct", before=cur, after=cur)
        if d == "drift":
            return self.note(
                row,
                "drift",
                before=cur,
                after=cur,
                detail=f"{row['field']} was {render.untrusted_title(row['observed before']) or 'not set'} when planned and is now {render.untrusted_title(cur) or 'not set'}",
            )
        return self._write(row, cur)

    def _write(self, row: dict, cur: str) -> str:
        kind, key = row["kind"], row["story key"]
        if row["restricted"] == "yes":
            return self.note(
                row,
                "restricted",
                before=cur,
                detail=f"needs {PERMISSION[kind]}; the plan marks the writer as lacking it",
            )
        if kind == "board-add":
            args, text = self.g.build_write(
                "board-add",
                url=f"https://github.com/{row['repository']}/issues/{row['issue']}",
            )
            call = "board-add"
        else:
            item = self.reader.item_id(key)
            title = next(
                (i for i in self.project["iterations"] if i["title"] == row["desired"]),
                None,
            )
            if not item:
                return self.note(
                    row, "failed", before=cur, detail="the issue is not on the board"
                )
            if title is None:
                return self.note(
                    row, "failed", before=cur, detail="iteration not on the board"
                )
            args, text = self.g.build_write(
                "item-edit",
                item_id=item,
                project_id=self.project["id"],
                field_id=self.project["fields"][self.cfg["iteration_field"]]["id"],
                iteration_id=title["id"],
            )
            call = "item-edit"
        self.note(row, "intent", before=cur)
        tmp = self.run.p("tmp")
        tmp.mkdir(exist_ok=True)
        res = self.g.write(call, args, text, tmp)
        timed_out = res.rc == 125 or res.rc == 124 or bool(TIMEOUT.search(res.err))
        if res.rc != 0 and not timed_out:
            if REFUSED.search(res.err):
                return self.note(
                    row,
                    "restricted",
                    before=cur,
                    detail=f"needs {PERMISSION[kind]}; GitHub refused: {render.untrusted_title(res.err, 200)}",
                )
            return self.note(
                row,
                "failed",
                before=cur,
                detail=f"the call failed: {render.untrusted_title(res.err, 200)}",
            )
        after = self.reader.current(
            row, fresh=True
        )  # a timeout is re-read, never tried again
        if after == row["desired"]:
            return self.note(row, "verified", before=cur, after=after)
        if after == cur:
            why = (
                "the call timed out and the value did not change"
                if timed_out
                else "the read-back still shows the old value"
            )
            return self.note(row, "failed", before=cur, after=after, detail=why)
        return self.note(
            row,
            "drift",
            before=cur,
            after=after,
            detail=f"after the write the value is {render.untrusted_title(after) or 'not set'}, not the planned one",
        )


def project_of(g, cfg: dict, facts: dict) -> dict:
    """The Project, its field ids and iteration ids, read live by name; refused when its id is not the one intake recorded."""
    project = intake.read_project(g, cfg)
    recorded = (facts.get("project") or {}).get("id")
    if not recorded or project["id"] != recorded:
        raise ghmod.GhError(
            "E-ITER-REPO-REFUSED",
            "the configured Project does not resolve to the Project intake recorded",
            4,
        )
    g.set_project_id(project["id"])
    return project


def approved_run(
    run: state.Run, cfg: dict, facts: dict, g, approval: dict, now: datetime
) -> dict:
    """An approved run: the Project is resolved first (a refusal writes nothing), rows taken out are listed, then each row is attempted."""
    keep, out = filtered(plan_rows(run), cfg, approval)
    project = project_of(g, cfg, facts)
    log(
        run,
        f"\n## {state.iso(now)} approval {approval['id']}\n\n"
        f"The approver's line: {render.fenced(approval['line'], 500)}\n",
    )
    for r, why in out:
        log(run, f"- not run: {r['action id']} {r['story key']} {r['kind']}: {why}")
    reader = Reader(g, cfg)
    reader.board()
    applier = Applier(run, cfg, g, reader, project)
    for r in keep:
        if r["kind"] in EXECUTED:
            applier.execute(r)
        else:
            log(
                run,
                f"- not attempted: {r['action id']} {r['story key']} {r['kind']}: no executor in this build step",
            )
    return {
        "rows": len(keep) + len(out),
        "run": len(keep),
        "not_run": len(out),
        "counts": applier.counts,
    }


--- new file src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py (full contents) ---
"""The action journal `apply-journal.tsv` (design section 11): one row for every state change of every write action, never rewritten.

This module is the only writer of the file. An `intent` row goes in before each call; the row that settles the action follows it
(`verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed` or `left-alone`). A journal that ends on an `intent`
row is an interrupted run: `open_intents` names those actions so `apply` can read them again. Standard library only.
"""

from __future__ import annotations

from datetime import datetime

from . import render, state, tables

NAME = "apply-journal.tsv"
KEYS = ("action id", "story key", "kind", "state")
OPTIONAL = ("observed before", "desired", "observed after", "detail")


def _rows(run: state.Run) -> list[dict]:
    p = run.p(NAME)
    return tables.read(p, NAME) if p.is_file() else []


def append(run: state.Run, row: dict, now: datetime | None = None) -> dict:
    """Add one row at the end and return it as written.

    The caller gives the action id, story key, kind and state, and may give the observed before, desired and observed after values
    and a detail. The row's number and time are set here. The three values keep their real text but may hold no tab or line break
    (`tables.TablesError` otherwise). `detail` may carry text from GitHub (an error line, a login, a title), so it goes through
    `render.untrusted_title` (at most 300 characters).
    """
    unknown = [k for k in row if k not in KEYS + OPTIONAL]
    if unknown:
        raise tables.TablesError(f"{NAME}: unknown column {unknown[0]}")
    missing = [k for k in KEYS if k not in row]
    if missing:
        raise tables.TablesError(f"{NAME}: column {missing[0]} is missing")
    out = {k: row.get(k, "") for k in KEYS + OPTIONAL}
    out["detail"] = render.untrusted_title(out["detail"], 300)
    out["seq"] = str(len(_rows(run)) + 1)
    out["time"] = state.iso(now or state.utc_now())
    tables.append(run.p(NAME), out, NAME)
    return out


def last_states(run: state.Run) -> dict[str, str]:
    """The last state of each action id, in the order the actions first appear."""
    last: dict[str, str] = {}
    for r in _rows(run):
        last[r["action id"]] = r["state"]
    return last


def open_intents(run: state.Run) -> list[str]:
    """The action ids whose last row is `intent`: a call may have been made and was never settled."""
    return [a for a, s in last_states(run).items() if s == "intent"]


def final(run: state.Run, action_id: str) -> str | None:
    """The settled state of one action, or None when it has no row or its last row is still `intent`."""
    s = last_states(run).get(action_id)
    return None if s in (None, "intent") else s


--- new file tests/skills/iteration_plan/test_apply.py (full contents) ---
# ruff: noqa: F811
"""`apply` (wave 11): the action journal and, in later tasks, the verb itself, its dry run, its preconditions and its rows."""

import re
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
    for ln in driver.splitlines():
        if (
            "apply-journal" in ln and "writes=" not in ln
        ):  # the receipt names the file; nothing here opens it for writing
            assert not re.search(r"write|open\(|append|unlink|touch", ln), ln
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
from .snapworld import World, issue, item  # noqa: E402
from .test_ongoing_live import live_box, run_live, write_cards  # noqa: E402,F401

APPROVED_AT = "2026-12-12T05:00:00Z"  # before the fixed clock of the fixtures (06:00): the live reads are later


ITERATION_IDS = {"IT3": "Iteration 3", "IT4": "Iteration 4", "IT5": "Iteration 5"}


def bare_item(number, repo="sample-org/web"):
    """A Project item with no Iteration."""
    return {
        "id": f"PVTI_{repo.replace('/', '-')}_{number}",
        "content": {
            "__typename": "Issue",
            "number": number,
            "repository": {"nameWithOwner": repo},
        },
        "fieldValues": {"nodes": []},
    }


def set_iteration(world, number, title):
    """Put an Iteration value on (or take it off) the Project item of WEB-<number>."""
    node = next(i for i in world.board if i["content"]["number"] == number)
    node["fieldValues"]["nodes"] = (
        [
            {
                "__typename": "ProjectV2ItemFieldIterationValue",
                "title": title,
                "field": {"name": "Iteration"},
            }
        ]
        if title
        else []
    )


@pytest.fixture
def world():
    """WEB-12 is on the board with no Iteration, WEB-13 is not on the board, WEB-123 and DOCS-5 are in Iteration 3."""
    w = World()
    w.issues["sample-org/web"] = [issue(12, ["lou-sample"]), issue(123), issue(13)]
    w.issues["sample-org/docs"] = [issue(5)]
    w.board = [
        bare_item(12),
        item(123, "sample-org/web", "Iteration 3"),
        item(5, "sample-org/docs", "Iteration 3"),
    ]
    for node in w.board:  # the item ids of a real Project hold no slash
        node["id"] = node["id"].replace("/", "-")
    return w


class Hub:
    """What the fake GitHub does with the Project writes; `mode` says how one call goes wrong:
    `refused` (HTTP 403), `error`, `timeout` (applied, then the call times out), `lost` (answers ok, applies nothing), `third` (applies another value)."""

    def __init__(self, world):
        self.world, self.mode = world, {}

    def handle(self, args):
        if args[:2] in (["project", "item-add"], ["project", "item-edit"]):
            self.world.calls.append(
                list(args)
            )  # the world records every call, these included
            return self.add(args) if args[1] == "item-add" else self.edit(args)
        return None

    def fail(self, name):
        mode = self.mode.get(name)
        if mode == "refused":
            return ghmod.Result(1, "", "gh: Resource not accessible (HTTP 403)")
        if mode == "error":
            return ghmod.Result(1, "", "gh: boom")
        return None

    def raised(self, name):
        """After a write was applied: the way the call then goes wrong (`timeout` raises, `connection` is a plain failure)."""
        mode = self.mode.get(name)
        if mode == "timeout":
            raise TimeoutError("timed out")
        if mode == "connection":
            return ghmod.Result(1, "", "gh: read tcp: connection reset by peer")
        return None

    def add(self, args):
        if self.fail("board-add"):
            return self.fail("board-add")
        url = args[6]
        number = int(url.rsplit("/", 1)[1])
        repo = url.split("github.com/")[1].rsplit("/issues", 1)[0]
        if self.mode.get("board-add") != "lost":
            self.world.board.append(bare_item(number, repo))
        return self.raised("board-add") or ghmod.Result(0, "PVTI_new", "")

    def edit(self, args):
        if self.fail("iteration"):
            return self.fail("iteration")
        node = next(i for i in self.world.board if i["id"] == args[3])
        title = ITERATION_IDS[args[9]]
        if self.mode.get("iteration") == "third":
            title = "Iteration 5" if title != "Iteration 5" else "Iteration 3"
        if self.mode.get("iteration") != "lost":
            set_iteration(self.world, node["content"]["number"], title)
        return self.raised("iteration") or ghmod.Result(0, "", "")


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
    facts["project"] = {"id": "PVT_sample", "title": "Sample board", "number": 3}
    live_box.p("facts.json").write_text(json.dumps(facts))
    login = next(p["login"] for p in cfg["people"] if p["id"] == cfg["writer"])
    account = {"login": login}
    original = world.run
    hub = Hub(world)

    def run(args):
        done = hub.handle(args)
        if done is not None:
            return done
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
    live_box.hub = hub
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
    dropped = {
        r["action id"]
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["kind"] == "iteration"
    }
    assert dropped and not dropped & set(
        journal.last_states(planned)
    )  # a dropped row is listed, never journaled
    assert not state.has_unbuilt_line(planned, 11)  # `apply` writes no wave 11 line
    receipts = [r for r in state.receipts(planned) if r["verb"] == "apply"]
    assert receipts[-1]["extra"]["approval"] == "A1"
    assert not [
        c for c in write_calls(world) if "item-edit" in c
    ]  # the iteration rows were taken out of the run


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
    kept = {
        r["action id"]
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["kind"] in ("board-add", "iteration")
    }
    assert not kept & set(
        journal.last_states(planned)
    )  # both kinds were taken out: nothing of them is journaled
    assert write_calls(world) == []


# ---------------------------------------------------------------- the board rows: read first, intent, one write, read-back
def rows_of(run):
    p = run.p("apply-journal.tsv")
    return tables.read(p) if p.is_file() else []


def final_of(run, key, kind):
    """The last journal state of the one plan row of this story and kind."""
    plan = [
        r
        for r in tables.read(run.p("apply-plan.tsv"))
        if r["story key"] == key and r["kind"] == kind
    ]
    assert len(plan) == 1, (key, kind, plan)
    return journal.last_states(run).get(plan[0]["action id"])


def go(capsys, run, aid="A1", **kw):
    approve(run, aid, **kw)
    code, line = verb(capsys, run, "apply", "--approved", aid)
    assert code == 0, line
    return line


def item_calls(world, sub):
    return [c for c in write_calls(world) if c[:2] == ["project", sub]]


def test_a_write_that_succeeds_is_read_back_and_journaled_verified_after_its_intent(
    world, planned, capsys
):
    go(capsys, planned)
    assert len(item_calls(world, "item-add")) == 1  # WEB-13 only
    assert len(item_calls(world, "item-edit")) == 2  # WEB-12 and WEB-13
    for key, kind in (
        ("WEB-13", "board-add"),
        ("WEB-12", "iteration"),
        ("WEB-13", "iteration"),
    ):
        assert final_of(planned, key, kind) == "verified", (key, kind)
    assert (
        final_of(planned, "WEB-12", "board-add") == "already-correct"
    )  # a re-read row: no call
    rows = rows_of(planned)
    for (
        r
    ) in rows:  # an intent row stands before every write call, then the settling row
        if r["state"] == "verified":
            mine = [x for x in rows if x["action id"] == r["action id"]]
            assert [x["state"] for x in mine] == ["intent", "verified"]
            assert int(mine[0]["seq"]) < int(mine[1]["seq"])
    done = [r for r in rows if r["state"] == "verified" and r["kind"] == "iteration"]
    assert {r["desired"] for r in done} == {"Iteration 4"} and all(
        r["observed after"] == "Iteration 4" for r in done
    )
    assert set(journal.open_intents(planned)) == set()


def test_a_second_approved_run_writes_nothing_and_journals_every_board_row_already_correct(
    world, planned, capsys
):
    go(capsys, planned)
    n = len(write_calls(world))
    code, line = verb(capsys, planned, "apply", "--approved", "A1")
    assert code == 0, line
    assert len(write_calls(world)) == n  # no new write call
    for key, kind in (
        ("WEB-13", "board-add"),
        ("WEB-12", "iteration"),
        ("WEB-13", "iteration"),
        ("WEB-12", "board-add"),
    ):
        assert final_of(planned, key, kind) == "already-correct", (key, kind)


def test_a_timeout_after_a_successful_add_is_read_again_and_journaled_verified_without_a_second_write(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "timeout"
    go(capsys, planned)
    assert len(item_calls(world, "item-add")) == 1
    assert final_of(planned, "WEB-13", "board-add") == "verified"
    assert final_of(planned, "WEB-13", "iteration") == "verified"


def test_a_timeout_that_changed_nothing_is_failed_and_not_tried_again(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "lost"
    planned.hub.mode["iteration"] = "timeout"  # the edit is applied, then times out
    go(capsys, planned)
    assert len(item_calls(world, "item-add")) == 1  # never retried
    assert final_of(planned, "WEB-13", "board-add") == "failed"  # the add did not take
    assert (
        final_of(planned, "WEB-12", "iteration") == "verified"
    )  # the timed-out edit did, and was found by the re-read
    assert (
        len(item_calls(world, "item-edit")) == 1
    )  # WEB-13's edit was not attempted: its add failed


def test_a_third_observed_value_is_drift_and_no_write_follows(world, planned, capsys):
    set_iteration(
        world, 12, "Iteration 5"
    )  # changed on the board after the plan was made
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "iteration") == "drift"
    assert not [
        c for c in item_calls(world, "item-edit") if c[3] == "PVTI_sample-org-web_12"
    ]
    assert (
        final_of(planned, "WEB-13", "iteration") == "verified"
    )  # an independent row carries on


def test_a_value_that_is_a_third_one_after_the_write_is_drift(world, planned, capsys):
    planned.hub.mode["iteration"] = "third"
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "iteration") == "drift"


def test_a_closed_issue_is_skipped_closed_for_every_row_with_no_call(
    world, planned, capsys
):
    world.issues["sample-org/web"][2]["state"] = "closed"  # WEB-13
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "board-add") == "skipped-closed"
    assert final_of(planned, "WEB-13", "iteration") == "skipped-closed"
    details = {
        r["kind"]: r["detail"]
        for r in rows_of(planned)
        if r["story key"] == "WEB-13" and r["state"] == "skipped-closed"
    }
    assert details["board-add"] == "the issue is closed"
    assert details["iteration"].startswith(
        "requires a-"
    )  # the later row names the action it requires
    assert item_calls(world, "item-add") == []
    assert final_of(planned, "WEB-12", "iteration") == "verified"


def test_a_read_only_repository_is_restricted_and_its_dependent_rows_are_restricted(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "refused"
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "board-add") == "restricted"
    assert final_of(planned, "WEB-13", "iteration") == "restricted"
    assert len(item_calls(world, "item-edit")) == 1  # WEB-12's edit only
    detail = [
        r["detail"]
        for r in rows_of(planned)
        if r["state"] == "restricted" and r["kind"] == "board-add"
    ][0]
    assert "needs write access" in detail and "403" in detail


def test_a_row_the_plan_marks_restricted_is_journaled_restricted_with_no_call(
    world, planned, capsys
):
    facts = json.loads(planned.p("facts.json").read_text())
    facts["project_write"] = (
        "no"  # the writer cannot write to the Project: every Project row is planned restricted
    )
    planned.p("facts.json").write_text(json.dumps(facts))
    assert verb(capsys, planned, "plan-writes")[0] == 0
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "iteration") == "restricted"
    assert final_of(planned, "WEB-13", "board-add") == "restricted"
    assert final_of(planned, "WEB-13", "iteration") == "restricted"
    assert (
        final_of(planned, "WEB-12", "board-add") == "already-correct"
    )  # a re-read needs no permission
    assert write_calls(world) == []
    assert not [r for r in rows_of(planned) if r["state"] == "intent"]


def test_a_row_whose_requirement_failed_is_failed_with_the_reason_and_no_call(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "error"
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "board-add") == "failed"
    assert final_of(planned, "WEB-13", "iteration") == "failed"
    reason = [
        r["detail"]
        for r in rows_of(planned)
        if r["state"] == "failed" and r["kind"] == "iteration"
    ][0]
    assert reason.startswith("requires a-")
    assert all(c[3] != "PVTI_sample-org-web_13" for c in item_calls(world, "item-edit"))


def test_the_item_edit_is_never_made_for_an_issue_that_is_not_on_the_board(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "lost"  # the add answers ok and applies nothing
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "board-add") == "failed"
    assert final_of(planned, "WEB-13", "iteration") == "failed"
    assert [c[3] for c in item_calls(world, "item-edit")] == ["PVTI_sample-org-web_12"]


def test_a_row_whose_requirement_was_taken_out_of_the_run_is_failed_not_written(
    world, planned, capsys
):
    go(capsys, planned, without="board-add")
    assert final_of(planned, "WEB-13", "board-add") is None
    assert final_of(planned, "WEB-13", "iteration") == "failed"
    assert item_calls(world, "item-add") == []


def make_move(planned, capsys, title):
    """A `move` ruling for WEB-123 (on the board in Iteration 3), then the live read and the plan again."""
    tables.append(
        planned.p("rulings.tsv"),
        {
            "id": "R7",
            "time": "t",
            "kind": "move",
            "key": "WEB-123",
            "before": "",
            "value": title,
            "reason": "r",
            "source": "s",
            "by": "kim",
            "supersedes": "",
        },
    )
    assert run_live(planned, capsys)[0] == 0
    assert verb(capsys, planned, "plan-writes")[0] == 0


def test_a_move_row_writes_over_the_set_iteration_and_reads_it_back(
    world, planned, capsys
):
    make_move(planned, capsys, "Iteration 5")
    go(capsys, planned)
    assert final_of(planned, "WEB-123", "iteration") == "verified"
    assert final_of(planned, "WEB-123", "board-add") == "already-correct"
    edits = [
        c for c in item_calls(world, "item-edit") if c[3] == "PVTI_sample-org-web_123"
    ]
    assert len(edits) == 1 and edits[0][-1] == "IT5"
    after = [
        r
        for r in rows_of(planned)
        if r["story key"] == "WEB-123" and r["state"] == "verified"
    ][0]
    assert (
        after["observed before"] == "Iteration 3"
        and after["observed after"] == "Iteration 5"
    )


def test_a_move_row_naming_an_iteration_the_board_does_not_list_is_failed_with_no_call(
    world, planned, capsys
):
    make_move(planned, capsys, "Iteration 99")
    go(capsys, planned)
    assert final_of(planned, "WEB-123", "iteration") == "failed"
    detail = [
        r["detail"]
        for r in rows_of(planned)
        if r["story key"] == "WEB-123" and r["state"] == "failed"
    ][0]
    assert detail == "iteration not on the board"
    assert not [
        c for c in item_calls(world, "item-edit") if c[3] == "PVTI_sample-org-web_123"
    ]


def test_a_project_that_is_not_the_one_intake_recorded_refuses_before_any_write(
    world, planned, capsys
):
    facts = json.loads(planned.p("facts.json").read_text())
    facts["project"]["id"] = "PVT_other"
    planned.p("facts.json").write_text(json.dumps(facts))
    approve(planned)
    code, line = verb(capsys, planned, "apply", "--approved", "A1")
    assert code == 4 and "E-ITER-REPO-REFUSED" in line, line
    assert write_calls(world) == []
    assert (
        not planned.p("apply-journal.tsv").exists()
        and not planned.p("apply-log.md").exists()
    )


def test_a_connection_error_reported_as_a_plain_failure_is_read_again_not_retried(
    world, planned, capsys
):
    planned.hub.mode["iteration"] = (
        "connection"  # applied, then the call fails with a connection error text
    )
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "iteration") == "verified"
    assert (
        len(item_calls(world, "item-edit")) == 2
    )  # one call each for WEB-12 and WEB-13


def test_a_read_that_raises_while_reading_back_leaves_the_row_failed_and_the_run_going(
    world, planned, capsys, monkeypatch
):
    real = applymod.Reader.current
    seen = {"n": 0}

    def current(self, row, fresh=False):
        if fresh and row["story key"] == "WEB-12" and row["kind"] == "iteration":
            seen["n"] += 1
            if seen["n"] == 2:  # the read-back
                raise applymod.snapshot.SnapshotError("E-ITER-GH-READ", "cut off", 3)
        return real(self, row, fresh)

    monkeypatch.setattr(applymod.Reader, "current", current)
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "iteration") == "failed"
    assert (
        final_of(planned, "WEB-13", "iteration") == "verified"
    )  # the next independent row carried on
    assert not journal.open_intents(planned)



Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the fix pass changed only lib/apply.py (the closed-row reason, SnapshotError caught beside GhError in Applier.execute, and a wider TIMEOUT pattern that also reads a connection error reported as a plain gh failure again) and test_apply.py (three tests). The context of the first review still holds: live.drift gained a defaulted `ok_new` argument for keys a move ruling added (both callers pass it); the board query is built from a shared text; journal detail allows 300 characters. Row kinds other than board-add and iteration are listed as "not attempted" until Tasks 12 and 15, and the exit code 1 for a failed or drifted row is Task 15. Acceptance run: artifacts/t11-test.log.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
index 6b164004a..ab03497f6 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
@@ -272,7 +272,10 @@ EXECUTED = BOARD_KINDS
 GOOD_REQUIRES = ("verified", "already-correct", "left-alone")
 INHERIT_REQUIRES = ("restricted", "skipped-closed")
 REFUSED = re.compile(r"\b(403|404)\b")
-TIMEOUT = re.compile(r"time[sd]? ?out|deadline exceeded", re.IGNORECASE)
+TIMEOUT = re.compile(
+    r"time[sd]? ?out|deadline exceeded|connection (?:reset|refused|closed)|unexpected eof|no such host|network is unreachable|i/o timeout",
+    re.IGNORECASE,
+)  # a transport error that gh reports as a plain failure: the value is read again, the call is never repeated
 PERMISSION = {
     "board-add": "write access to the organization Project",
     "iteration": "write access to the organization Project",
@@ -336,14 +339,24 @@ class Applier:
     def execute(self, row: dict) -> str:
         try:
             return self._execute(row)
-        except ghmod.GhError as exc:  # a read that fails leaves the row `failed`; a later run decides it again
+        except (
+            ghmod.GhError,
+            snapshot.SnapshotError,
+        ) as exc:  # a read that fails leaves the row `failed`; a later run decides it again
             return self.note(row, "failed", detail=f"{exc.code}: {exc.message}")
 
     def _execute(self, row: dict) -> str:
         issue = self.reader.issue(row, fresh=True)
-        if is_closed(issue):
-            return self.note(row, "skipped-closed", detail="the issue is closed")
         blocked = self.requires(row)
+        if is_closed(
+            issue
+        ):  # checked first: no read of the value and no call; a row after a skipped one names the action it requires
+            why = (
+                blocked[1]
+                if blocked and blocked[0] == "skipped-closed"
+                else "the issue is closed"
+            )
+            return self.note(row, "skipped-closed", detail=why)
         if blocked:
             return self.note(row, blocked[0], detail=blocked[1])
         cur = self.reader.current(row, fresh=True)
diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
index a5edfcbfc..ccad466a7 100644
--- a/tests/skills/iteration_plan/test_apply.py
+++ b/tests/skills/iteration_plan/test_apply.py
@@ -226,6 +226,15 @@ class Hub:
             return ghmod.Result(1, "", "gh: boom")
         return None
 
+    def raised(self, name):
+        """After a write was applied: the way the call then goes wrong (`timeout` raises, `connection` is a plain failure)."""
+        mode = self.mode.get(name)
+        if mode == "timeout":
+            raise TimeoutError("timed out")
+        if mode == "connection":
+            return ghmod.Result(1, "", "gh: read tcp: connection reset by peer")
+        return None
+
     def add(self, args):
         if self.fail("board-add"):
             return self.fail("board-add")
@@ -234,9 +243,7 @@ class Hub:
         repo = url.split("github.com/")[1].rsplit("/issues", 1)[0]
         if self.mode.get("board-add") != "lost":
             self.world.board.append(bare_item(number, repo))
-        if self.mode.get("board-add") == "timeout":
-            raise TimeoutError("timed out")
-        return ghmod.Result(0, "PVTI_new", "")
+        return self.raised("board-add") or ghmod.Result(0, "PVTI_new", "")
 
     def edit(self, args):
         if self.fail("iteration"):
@@ -247,9 +254,7 @@ class Hub:
             title = "Iteration 5" if title != "Iteration 5" else "Iteration 3"
         if self.mode.get("iteration") != "lost":
             set_iteration(self.world, node["content"]["number"], title)
-        if self.mode.get("iteration") == "timeout":
-            raise TimeoutError("timed out")
-        return ghmod.Result(0, "", "")
+        return self.raised("iteration") or ghmod.Result(0, "", "")
 
 
 def verb(capsys, run, *argv):
@@ -653,6 +658,15 @@ def test_a_closed_issue_is_skipped_closed_for_every_row_with_no_call(
     go(capsys, planned)
     assert final_of(planned, "WEB-13", "board-add") == "skipped-closed"
     assert final_of(planned, "WEB-13", "iteration") == "skipped-closed"
+    details = {
+        r["kind"]: r["detail"]
+        for r in rows_of(planned)
+        if r["story key"] == "WEB-13" and r["state"] == "skipped-closed"
+    }
+    assert details["board-add"] == "the issue is closed"
+    assert details["iteration"].startswith(
+        "requires a-"
+    )  # the later row names the action it requires
     assert item_calls(world, "item-add") == []
     assert final_of(planned, "WEB-12", "iteration") == "verified"
 
@@ -802,3 +816,38 @@ def test_a_project_that_is_not_the_one_intake_recorded_refuses_before_any_write(
         not planned.p("apply-journal.tsv").exists()
         and not planned.p("apply-log.md").exists()
     )
+
+
+def test_a_connection_error_reported_as_a_plain_failure_is_read_again_not_retried(
+    world, planned, capsys
+):
+    planned.hub.mode["iteration"] = (
+        "connection"  # applied, then the call fails with a connection error text
+    )
+    go(capsys, planned)
+    assert final_of(planned, "WEB-12", "iteration") == "verified"
+    assert (
+        len(item_calls(world, "item-edit")) == 2
+    )  # one call each for WEB-12 and WEB-13
+
+
+def test_a_read_that_raises_while_reading_back_leaves_the_row_failed_and_the_run_going(
+    world, planned, capsys, monkeypatch
+):
+    real = applymod.Reader.current
+    seen = {"n": 0}
+
+    def current(self, row, fresh=False):
+        if fresh and row["story key"] == "WEB-12" and row["kind"] == "iteration":
+            seen["n"] += 1
+            if seen["n"] == 2:  # the read-back
+                raise applymod.snapshot.SnapshotError("E-ITER-GH-READ", "cut off", 3)
+        return real(self, row, fresh)
+
+    monkeypatch.setattr(applymod.Reader, "current", current)
+    go(capsys, planned)
+    assert final_of(planned, "WEB-12", "iteration") == "failed"
+    assert (
+        final_of(planned, "WEB-13", "iteration") == "verified"
+    )  # the next independent row carried on
+    assert not journal.open_intents(planned)
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T11.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py:345 anchor="a closed issue is `skipped-closed` and its later rows take `skipped-closed` (reason `requires`), not `failed`" chk=y,n,n,n family=closed-requires-reason fix=Keep the closed check first but name the required action as the reason on a later row: every row of a closed story got the detail "the issue is closed" and the test checks only the state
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
