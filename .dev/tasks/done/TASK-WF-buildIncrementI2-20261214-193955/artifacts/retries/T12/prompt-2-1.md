2d6fe99ac860abd302f9db2d801a046bd10dd556
Review one task for spec compliance.

Task brief: ## Task 12: Execute the issue and watcher rows, with the approved-since-planning check

In `<skill>/scripts/lib/apply.py` extend the executor of Task 11 to the kinds `assignee-remove`, `assignee-add`, `trigger-label`, `pipeline` and `status`, with the same closed-issue, `requires`, read-first, journal, read-back and `drift` rules. For assignees the set semantics of REQ 7.8 apply: `assignee-add` is `verified` when the login is in the set afterwards whatever else is there, `assignee-remove` when the login is gone and the others are untouched; an assignee counts only when the login is in the response and in the read-back. The trigger label is read first (`repos/<owner>/<name>/labels/<name>`): a label the repository lacks is a `failed` row with the reason "label missing" and no write call. Before the first watcher piece of a story (`trigger-label`, `pipeline`, `status`, `approved`) read the issue's `Approved` value (the `issue_field_values` shape of `lib/live.py` `approved_value`): when it is approved, or cannot be read, journal the story's watcher rows `drift` with the reason and write none (a trigger label added after an approval voids it, design 11.1 "An issue already approved"); the exception is a story whose journal already holds this run's `verified` `approved` action, where the watcher rows are read and journaled `already-correct` (a repeat run).

Tests in `<tests>/test_apply.py`: assignee add and remove read back by the set rule, a removal that leaves the others; the trigger label is added once and a missing label is a `failed` row with no write call; a story approved after planning gets `drift` on every watcher row and no write call; the same story on a repeat run with this run's verified `approved` action in the journal is `already-correct`; an unreadable approval is `drift`; Pipeline and Status are written only from empty (or `Backlog` for Status) and `None` is never written.

Acceptance criteria:
- The cases pass beside clean ones; `FakeGh.write_calls()` is exact for each.
- `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_release_order.py <tests>/test_never_overwrite.py -q` passes.

Depends on: Task 11

AC ids (source order):
T12.AC1: The cases pass beside clean ones; `FakeGh.write_calls()` is exact for each.
T12.AC2: `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_release_order.py <tests>/test_never_overwrite.py -q` passes.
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
Start sha: 2d6fe99ac860abd302f9db2d801a046bd10dd556
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
deleted file mode 100644
index ab03497f6..000000000
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
+++ /dev/null
@@ -1,503 +0,0 @@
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
-import re
-from datetime import datetime
-
-from . import brief, intake, journal, live, qa, render, review, snapshot, state, tables
-from . import gh as ghmod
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
-        self._item_ids: dict = {}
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
-            self._item_ids = {k: r["item_id"] for k, r in by_key.items()}
-        return self._board
-
-    def item_id(self, key: str) -> str:
-        return self._item_ids.get(key, "")
-
-    def refresh_item(self, key: str) -> None:
-        """Read one story's Project item again: by the item query when its item id is known, else by the whole board (it may have just been added)."""
-        if not self.item_id(key):
-            self.board(fresh=True)
-            return
-        data = self.g.graphql(snapshot.ITEM_QUERY, id=self.item_id(key))
-        node = (data.get("data") or {}).get("node")
-        by_key, fields = self.board()
-        by_key.pop(key, None)
-        for k in [k for k in fields if k[0] == key]:
-            del fields[k]
-        if node:
-            got, vals = snapshot.board_rows([node], self.cfg, self._repo_keys)
-            by_key.update(got)
-            fields.update({(f["key"], f["field"]): f["value"] for f in vals})
-
-    def current(self, row: dict, fresh: bool = False) -> str:
-        """The value of the row's piece now, in the form the plan's `observed before` has: empty when it is not set."""
-        kind, key = row["kind"], row["story key"]
-        if kind in ("board-add", "iteration", "pipeline", "status"):
-            if fresh and self._board is not None:
-                self.refresh_item(key)
-            by_key, fields = self.board()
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
-# ---------------------------------------------------------------- the rows of an approved run
-BOARD_KINDS = (
-    "board-add",
-    "iteration",
-)  # the kinds this executor writes; later kinds join it in the tasks that build them
-EXECUTED = BOARD_KINDS
-GOOD_REQUIRES = ("verified", "already-correct", "left-alone")
-INHERIT_REQUIRES = ("restricted", "skipped-closed")
-REFUSED = re.compile(r"\b(403|404)\b")
-TIMEOUT = re.compile(
-    r"time[sd]? ?out|deadline exceeded|connection (?:reset|refused|closed)|unexpected eof|no such host|network is unreachable|i/o timeout",
-    re.IGNORECASE,
-)  # a transport error that gh reports as a plain failure: the value is read again, the call is never repeated
-PERMISSION = {
-    "board-add": "write access to the organization Project",
-    "iteration": "write access to the organization Project",
-}
-
-
-def _v(text) -> str:
-    """A journal value: the real text, with any line break or tab folded into one space."""
-    return snapshot.cell(text)
-
-
-class Applier:
-    """The rows of one approved run, one story after another: read, decide, journal an intent, write once, read back."""
-
-    def __init__(self, run: state.Run, cfg: dict, g, reader: Reader, project: dict):
-        self.run, self.cfg, self.g, self.reader, self.project = (
-            run,
-            cfg,
-            g,
-            reader,
-            project,
-        )
-        self.states = journal.last_states(run)
-        self.counts: dict = {}
-
-    def note(self, row: dict, st: str, before="", after="", detail="") -> str:
-        journal.append(
-            self.run,
-            {
-                "action id": row["action id"],
-                "story key": row["story key"],
-                "kind": row["kind"],
-                "state": st,
-                "observed before": _v(before),
-                "desired": _v(row["desired"]),
-                "observed after": _v(after),
-                "detail": detail,
-            },
-        )
-        self.states[row["action id"]] = st
-        if st != "intent":
-            self.counts[st] = self.counts.get(st, 0) + 1
-            log(
-                self.run,
-                f"- {row['action id']} {row['story key']} {row['kind']}: {st}"
-                + (f" ({render.untrusted_title(detail, 200)})" if detail else ""),
-            )
-        return st
-
-    def requires(self, row: dict):
-        """None when every required action allows this row, else (state, reason) for the row."""
-        for rid in filter(None, row["requires"].split(",")):
-            st = self.states.get(rid)
-            if st in GOOD_REQUIRES:
-                continue
-            if st in INHERIT_REQUIRES:
-                return st, f"requires {rid}"
-            return "failed", f"requires {rid}" + (f" ({st})" if st else " (not run)")
-        return None
-
-    def execute(self, row: dict) -> str:
-        try:
-            return self._execute(row)
-        except (
-            ghmod.GhError,
-            snapshot.SnapshotError,
-        ) as exc:  # a read that fails leaves the row `failed`; a later run decides it again
-            return self.note(row, "failed", detail=f"{exc.code}: {exc.message}")
-
-    def _execute(self, row: dict) -> str:
-        issue = self.reader.issue(row, fresh=True)
-        blocked = self.requires(row)
-        if is_closed(
-            issue
-        ):  # checked first: no read of the value and no call; a row after a skipped one names the action it requires
-            why = (
-                blocked[1]
-                if blocked and blocked[0] == "skipped-closed"
-                else "the issue is closed"
-            )
-            return self.note(row, "skipped-closed", detail=why)
-        if blocked:
-            return self.note(row, blocked[0], detail=blocked[1])
-        cur = self.reader.current(row, fresh=True)
-        d = decide(row, cur)
-        if d == "left-alone":
-            return self.note(
-                row,
-                "left-alone",
-                before=cur,
-                detail=f"{row['field']} is now {render.untrusted_title(cur) or 'not set'}; the plan wanted {render.untrusted_title(row['desired'])}; blocks approved: {row['blocks approved']}",
-            )
-        if d == "already-correct":
-            return self.note(row, "already-correct", before=cur, after=cur)
-        if d == "drift":
-            return self.note(
-                row,
-                "drift",
-                before=cur,
-                after=cur,
-                detail=f"{row['field']} was {render.untrusted_title(row['observed before']) or 'not set'} when planned and is now {render.untrusted_title(cur) or 'not set'}",
-            )
-        return self._write(row, cur)
-
-    def _write(self, row: dict, cur: str) -> str:
-        kind, key = row["kind"], row["story key"]
-        if row["restricted"] == "yes":
-            return self.note(
-                row,
-                "restricted",
-                before=cur,
-                detail=f"needs {PERMISSION[kind]}; the plan marks the writer as lacking it",
-            )
-        if kind == "board-add":
-            args, text = self.g.build_write(
-                "board-add",
-                url=f"https://github.com/{row['repository']}/issues/{row['issue']}",
-            )
-            call = "board-add"
-        else:
-            item = self.reader.item_id(key)
-            title = next(
-                (i for i in self.project["iterations"] if i["title"] == row["desired"]),
-                None,
-            )
-            if not item:
-                return self.note(
-                    row, "failed", before=cur, detail="the issue is not on the board"
-                )
-            if title is None:
-                return self.note(
-                    row, "failed", before=cur, detail="iteration not on the board"
-                )
-            args, text = self.g.build_write(
-                "item-edit",
-                item_id=item,
-                project_id=self.project["id"],
-                field_id=self.project["fields"][self.cfg["iteration_field"]]["id"],
-                iteration_id=title["id"],
-            )
-            call = "item-edit"
-        self.note(row, "intent", before=cur)
-        tmp = self.run.p("tmp")
-        tmp.mkdir(exist_ok=True)
-        res = self.g.write(call, args, text, tmp)
-        timed_out = res.rc == 125 or res.rc == 124 or bool(TIMEOUT.search(res.err))
-        if res.rc != 0 and not timed_out:
-            if REFUSED.search(res.err):
-                return self.note(
-                    row,
-                    "restricted",
-                    before=cur,
-                    detail=f"needs {PERMISSION[kind]}; GitHub refused: {render.untrusted_title(res.err, 200)}",
-                )
-            return self.note(
-                row,
-                "failed",
-                before=cur,
-                detail=f"the call failed: {render.untrusted_title(res.err, 200)}",
-            )
-        after = self.reader.current(
-            row, fresh=True
-        )  # a timeout is re-read, never tried again
-        if after == row["desired"]:
-            return self.note(row, "verified", before=cur, after=after)
-        if after == cur:
-            why = (
-                "the call timed out and the value did not change"
-                if timed_out
-                else "the read-back still shows the old value"
-            )
-            return self.note(row, "failed", before=cur, after=after, detail=why)
-        return self.note(
-            row,
-            "drift",
-            before=cur,
-            after=after,
-            detail=f"after the write the value is {render.untrusted_title(after) or 'not set'}, not the planned one",
-        )
-
-
-def project_of(g, cfg: dict, facts: dict) -> dict:
-    """The Project, its field ids and iteration ids, read live by name; refused when its id is not the one intake recorded."""
-    project = intake.read_project(g, cfg)
-    recorded = (facts.get("project") or {}).get("id")
-    if not recorded or project["id"] != recorded:
-        raise ghmod.GhError(
-            "E-ITER-REPO-REFUSED",
-            "the configured Project does not resolve to the Project intake recorded",
-            4,
-        )
-    g.set_project_id(project["id"])
-    return project
-
-
-def approved_run(
-    run: state.Run, cfg: dict, facts: dict, g, approval: dict, now: datetime
-) -> dict:
-    """An approved run: the Project is resolved first (a refusal writes nothing), rows taken out are listed, then each row is attempted."""
-    keep, out = filtered(plan_rows(run), cfg, approval)
-    project = project_of(g, cfg, facts)
-    log(
-        run,
-        f"\n## {state.iso(now)} approval {approval['id']}\n\n"
-        f"The approver's line: {render.fenced(approval['line'], 500)}\n",
-    )
-    for r, why in out:
-        log(run, f"- not run: {r['action id']} {r['story key']} {r['kind']}: {why}")
-    reader = Reader(g, cfg)
-    reader.board()
-    applier = Applier(run, cfg, g, reader, project)
-    for r in keep:
-        if r["kind"] in EXECUTED:
-            applier.execute(r)
-        else:
-            log(
-                run,
-                f"- not attempted: {r['action id']} {r['story key']} {r['kind']}: no executor in this build step",
-            )
-    return {
-        "rows": len(keep) + len(out),
-        "run": len(keep),
-        "not_run": len(out),
-        "counts": applier.counts,
-    }
diff --git a/tests/skills/iteration_plan/snapworld.py b/tests/skills/iteration_plan/snapworld.py
index 4d65d2ebd..8586c12c2 100644
--- a/tests/skills/iteration_plan/snapworld.py
+++ b/tests/skills/iteration_plan/snapworld.py
@@ -150,6 +150,17 @@ class World:
                             {"id": "S_ready", "name": "Ready"},
                         ],
                     },
+                    {
+                        "__typename": "ProjectV2SingleSelectField",
+                        "id": "F_pipe",
+                        "name": "Pipeline",
+                        "options": [
+                            {"id": "P_none", "name": "None"},
+                            {"id": "P_tree", "name": "Worktree"},
+                            {"id": "P_full", "name": "Full"},
+                            {"id": "P_submit", "name": "Full Submit"},
+                        ],
+                    },
                 ]
             },
         }
diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
deleted file mode 100644
index ccad466a7..000000000
--- a/tests/skills/iteration_plan/test_apply.py
+++ /dev/null
@@ -1,853 +0,0 @@
-# ruff: noqa: F811
-"""`apply` (wave 11): the action journal and, in later tasks, the verb itself, its dry run, its preconditions and its rows."""
-
-import re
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
-    for ln in driver.splitlines():
-        if (
-            "apply-journal" in ln and "writes=" not in ln
-        ):  # the receipt names the file; nothing here opens it for writing
-            assert not re.search(r"write|open\(|append|unlink|touch", ln), ln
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
-from .snapworld import World, issue, item  # noqa: E402
-from .test_ongoing_live import live_box, run_live, write_cards  # noqa: E402,F401
-
-APPROVED_AT = "2026-12-12T05:00:00Z"  # before the fixed clock of the fixtures (06:00): the live reads are later
-
-
-ITERATION_IDS = {"IT3": "Iteration 3", "IT4": "Iteration 4", "IT5": "Iteration 5"}
-
-
-def bare_item(number, repo="sample-org/web"):
-    """A Project item with no Iteration."""
-    return {
-        "id": f"PVTI_{repo.replace('/', '-')}_{number}",
-        "content": {
-            "__typename": "Issue",
-            "number": number,
-            "repository": {"nameWithOwner": repo},
-        },
-        "fieldValues": {"nodes": []},
-    }
-
-
-def set_iteration(world, number, title):
-    """Put an Iteration value on (or take it off) the Project item of WEB-<number>."""
-    node = next(i for i in world.board if i["content"]["number"] == number)
-    node["fieldValues"]["nodes"] = (
-        [
-            {
-                "__typename": "ProjectV2ItemFieldIterationValue",
-                "title": title,
-                "field": {"name": "Iteration"},
-            }
-        ]
-        if title
-        else []
-    )
-
-
-@pytest.fixture
-def world():
-    """WEB-12 is on the board with no Iteration, WEB-13 is not on the board, WEB-123 and DOCS-5 are in Iteration 3."""
-    w = World()
-    w.issues["sample-org/web"] = [issue(12, ["lou-sample"]), issue(123), issue(13)]
-    w.issues["sample-org/docs"] = [issue(5)]
-    w.board = [
-        bare_item(12),
-        item(123, "sample-org/web", "Iteration 3"),
-        item(5, "sample-org/docs", "Iteration 3"),
-    ]
-    for node in w.board:  # the item ids of a real Project hold no slash
-        node["id"] = node["id"].replace("/", "-")
-    return w
-
-
-class Hub:
-    """What the fake GitHub does with the Project writes; `mode` says how one call goes wrong:
-    `refused` (HTTP 403), `error`, `timeout` (applied, then the call times out), `lost` (answers ok, applies nothing), `third` (applies another value)."""
-
-    def __init__(self, world):
-        self.world, self.mode = world, {}
-
-    def handle(self, args):
-        if args[:2] in (["project", "item-add"], ["project", "item-edit"]):
-            self.world.calls.append(
-                list(args)
-            )  # the world records every call, these included
-            return self.add(args) if args[1] == "item-add" else self.edit(args)
-        return None
-
-    def fail(self, name):
-        mode = self.mode.get(name)
-        if mode == "refused":
-            return ghmod.Result(1, "", "gh: Resource not accessible (HTTP 403)")
-        if mode == "error":
-            return ghmod.Result(1, "", "gh: boom")
-        return None
-
-    def raised(self, name):
-        """After a write was applied: the way the call then goes wrong (`timeout` raises, `connection` is a plain failure)."""
-        mode = self.mode.get(name)
-        if mode == "timeout":
-            raise TimeoutError("timed out")
-        if mode == "connection":
-            return ghmod.Result(1, "", "gh: read tcp: connection reset by peer")
-        return None
-
-    def add(self, args):
-        if self.fail("board-add"):
-            return self.fail("board-add")
-        url = args[6]
-        number = int(url.rsplit("/", 1)[1])
-        repo = url.split("github.com/")[1].rsplit("/issues", 1)[0]
-        if self.mode.get("board-add") != "lost":
-            self.world.board.append(bare_item(number, repo))
-        return self.raised("board-add") or ghmod.Result(0, "PVTI_new", "")
-
-    def edit(self, args):
-        if self.fail("iteration"):
-            return self.fail("iteration")
-        node = next(i for i in self.world.board if i["id"] == args[3])
-        title = ITERATION_IDS[args[9]]
-        if self.mode.get("iteration") == "third":
-            title = "Iteration 5" if title != "Iteration 5" else "Iteration 3"
-        if self.mode.get("iteration") != "lost":
-            set_iteration(self.world, node["content"]["number"], title)
-        return self.raised("iteration") or ghmod.Result(0, "", "")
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
-    facts["project"] = {"id": "PVT_sample", "title": "Sample board", "number": 3}
-    live_box.p("facts.json").write_text(json.dumps(facts))
-    login = next(p["login"] for p in cfg["people"] if p["id"] == cfg["writer"])
-    account = {"login": login}
-    original = world.run
-    hub = Hub(world)
-
-    def run(args):
-        done = hub.handle(args)
-        if done is not None:
-            return done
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
-    live_box.hub = hub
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
-    dropped = {
-        r["action id"]
-        for r in tables.read(planned.p("apply-plan.tsv"))
-        if r["kind"] == "iteration"
-    }
-    assert dropped and not dropped & set(
-        journal.last_states(planned)
-    )  # a dropped row is listed, never journaled
-    assert not state.has_unbuilt_line(planned, 11)  # `apply` writes no wave 11 line
-    receipts = [r for r in state.receipts(planned) if r["verb"] == "apply"]
-    assert receipts[-1]["extra"]["approval"] == "A1"
-    assert not [
-        c for c in write_calls(world) if "item-edit" in c
-    ]  # the iteration rows were taken out of the run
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
-    kept = {
-        r["action id"]
-        for r in tables.read(planned.p("apply-plan.tsv"))
-        if r["kind"] in ("board-add", "iteration")
-    }
-    assert not kept & set(
-        journal.last_states(planned)
-    )  # both kinds were taken out: nothing of them is journaled
-    assert write_calls(world) == []
-
-
-# ---------------------------------------------------------------- the board rows: read first, intent, one write, read-back
-def rows_of(run):
-    p = run.p("apply-journal.tsv")
-    return tables.read(p) if p.is_file() else []
-
-
-def final_of(run, key, kind):
-    """The last journal state of the one plan row of this story and kind."""
-    plan = [
-        r
-        for r in tables.read(run.p("apply-plan.tsv"))
-        if r["story key"] == key and r["kind"] == kind
-    ]
-    assert len(plan) == 1, (key, kind, plan)
-    return journal.last_states(run).get(plan[0]["action id"])
-
-
-def go(capsys, run, aid="A1", **kw):
-    approve(run, aid, **kw)
-    code, line = verb(capsys, run, "apply", "--approved", aid)
-    assert code == 0, line
-    return line
-
-
-def item_calls(world, sub):
-    return [c for c in write_calls(world) if c[:2] == ["project", sub]]
-
-
-def test_a_write_that_succeeds_is_read_back_and_journaled_verified_after_its_intent(
-    world, planned, capsys
-):
-    go(capsys, planned)
-    assert len(item_calls(world, "item-add")) == 1  # WEB-13 only
-    assert len(item_calls(world, "item-edit")) == 2  # WEB-12 and WEB-13
-    for key, kind in (
-        ("WEB-13", "board-add"),
-        ("WEB-12", "iteration"),
-        ("WEB-13", "iteration"),
-    ):
-        assert final_of(planned, key, kind) == "verified", (key, kind)
-    assert (
-        final_of(planned, "WEB-12", "board-add") == "already-correct"
-    )  # a re-read row: no call
-    rows = rows_of(planned)
-    for (
-        r
-    ) in rows:  # an intent row stands before every write call, then the settling row
-        if r["state"] == "verified":
-            mine = [x for x in rows if x["action id"] == r["action id"]]
-            assert [x["state"] for x in mine] == ["intent", "verified"]
-            assert int(mine[0]["seq"]) < int(mine[1]["seq"])
-    done = [r for r in rows if r["state"] == "verified" and r["kind"] == "iteration"]
-    assert {r["desired"] for r in done} == {"Iteration 4"} and all(
-        r["observed after"] == "Iteration 4" for r in done
-    )
-    assert set(journal.open_intents(planned)) == set()
-
-
-def test_a_second_approved_run_writes_nothing_and_journals_every_board_row_already_correct(
-    world, planned, capsys
-):
-    go(capsys, planned)
-    n = len(write_calls(world))
-    code, line = verb(capsys, planned, "apply", "--approved", "A1")
-    assert code == 0, line
-    assert len(write_calls(world)) == n  # no new write call
-    for key, kind in (
-        ("WEB-13", "board-add"),
-        ("WEB-12", "iteration"),
-        ("WEB-13", "iteration"),
-        ("WEB-12", "board-add"),
-    ):
-        assert final_of(planned, key, kind) == "already-correct", (key, kind)
-
-
-def test_a_timeout_after_a_successful_add_is_read_again_and_journaled_verified_without_a_second_write(
-    world, planned, capsys
-):
-    planned.hub.mode["board-add"] = "timeout"
-    go(capsys, planned)
-    assert len(item_calls(world, "item-add")) == 1
-    assert final_of(planned, "WEB-13", "board-add") == "verified"
-    assert final_of(planned, "WEB-13", "iteration") == "verified"
-
-
-def test_a_timeout_that_changed_nothing_is_failed_and_not_tried_again(
-    world, planned, capsys
-):
-    planned.hub.mode["board-add"] = "lost"
-    planned.hub.mode["iteration"] = "timeout"  # the edit is applied, then times out
-    go(capsys, planned)
-    assert len(item_calls(world, "item-add")) == 1  # never retried
-    assert final_of(planned, "WEB-13", "board-add") == "failed"  # the add did not take
-    assert (
-        final_of(planned, "WEB-12", "iteration") == "verified"
-    )  # the timed-out edit did, and was found by the re-read
-    assert (
-        len(item_calls(world, "item-edit")) == 1
-    )  # WEB-13's edit was not attempted: its add failed
-
-
-def test_a_third_observed_value_is_drift_and_no_write_follows(world, planned, capsys):
-    set_iteration(
-        world, 12, "Iteration 5"
-    )  # changed on the board after the plan was made
-    go(capsys, planned)
-    assert final_of(planned, "WEB-12", "iteration") == "drift"
-    assert not [
-        c for c in item_calls(world, "item-edit") if c[3] == "PVTI_sample-org-web_12"
-    ]
-    assert (
-        final_of(planned, "WEB-13", "iteration") == "verified"
-    )  # an independent row carries on
-
-
-def test_a_value_that_is_a_third_one_after_the_write_is_drift(world, planned, capsys):
-    planned.hub.mode["iteration"] = "third"
-    go(capsys, planned)
-    assert final_of(planned, "WEB-12", "iteration") == "drift"
-
-
-def test_a_closed_issue_is_skipped_closed_for_every_row_with_no_call(
-    world, planned, capsys
-):
-    world.issues["sample-org/web"][2]["state"] = "closed"  # WEB-13
-    go(capsys, planned)
-    assert final_of(planned, "WEB-13", "board-add") == "skipped-closed"
-    assert final_of(planned, "WEB-13", "iteration") == "skipped-closed"
-    details = {
-        r["kind"]: r["detail"]
-        for r in rows_of(planned)
-        if r["story key"] == "WEB-13" and r["state"] == "skipped-closed"
-    }
-    assert details["board-add"] == "the issue is closed"
-    assert details["iteration"].startswith(
-        "requires a-"
-    )  # the later row names the action it requires
-    assert item_calls(world, "item-add") == []
-    assert final_of(planned, "WEB-12", "iteration") == "verified"
-
-
-def test_a_read_only_repository_is_restricted_and_its_dependent_rows_are_restricted(
-    world, planned, capsys
-):
-    planned.hub.mode["board-add"] = "refused"
-    go(capsys, planned)
-    assert final_of(planned, "WEB-13", "board-add") == "restricted"
-    assert final_of(planned, "WEB-13", "iteration") == "restricted"
-    assert len(item_calls(world, "item-edit")) == 1  # WEB-12's edit only
-    detail = [
-        r["detail"]
-        for r in rows_of(planned)
-        if r["state"] == "restricted" and r["kind"] == "board-add"
-    ][0]
-    assert "needs write access" in detail and "403" in detail
-
-
-def test_a_row_the_plan_marks_restricted_is_journaled_restricted_with_no_call(
-    world, planned, capsys
-):
-    facts = json.loads(planned.p("facts.json").read_text())
-    facts["project_write"] = (
-        "no"  # the writer cannot write to the Project: every Project row is planned restricted
-    )
-    planned.p("facts.json").write_text(json.dumps(facts))
-    assert verb(capsys, planned, "plan-writes")[0] == 0
-    go(capsys, planned)
-    assert final_of(planned, "WEB-12", "iteration") == "restricted"
-    assert final_of(planned, "WEB-13", "board-add") == "restricted"
-    assert final_of(planned, "WEB-13", "iteration") == "restricted"
-    assert (
-        final_of(planned, "WEB-12", "board-add") == "already-correct"
-    )  # a re-read needs no permission
-    assert write_calls(world) == []
-    assert not [r for r in rows_of(planned) if r["state"] == "intent"]
-
-
-def test_a_row_whose_requirement_failed_is_failed_with_the_reason_and_no_call(
-    world, planned, capsys
-):
-    planned.hub.mode["board-add"] = "error"
-    go(capsys, planned)
-    assert final_of(planned, "WEB-13", "board-add") == "failed"
-    assert final_of(planned, "WEB-13", "iteration") == "failed"
-    reason = [
-        r["detail"]
-        for r in rows_of(planned)
-        if r["state"] == "failed" and r["kind"] == "iteration"
-    ][0]
-    assert reason.startswith("requires a-")
-    assert all(c[3] != "PVTI_sample-org-web_13" for c in item_calls(world, "item-edit"))
-
-
-def test_the_item_edit_is_never_made_for_an_issue_that_is_not_on_the_board(
-    world, planned, capsys
-):
-    planned.hub.mode["board-add"] = "lost"  # the add answers ok and applies nothing
-    go(capsys, planned)
-    assert final_of(planned, "WEB-13", "board-add") == "failed"
-    assert final_of(planned, "WEB-13", "iteration") == "failed"
-    assert [c[3] for c in item_calls(world, "item-edit")] == ["PVTI_sample-org-web_12"]
-
-
-def test_a_row_whose_requirement_was_taken_out_of_the_run_is_failed_not_written(
-    world, planned, capsys
-):
-    go(capsys, planned, without="board-add")
-    assert final_of(planned, "WEB-13", "board-add") is None
-    assert final_of(planned, "WEB-13", "iteration") == "failed"
-    assert item_calls(world, "item-add") == []
-
-
-def make_move(planned, capsys, title):
-    """A `move` ruling for WEB-123 (on the board in Iteration 3), then the live read and the plan again."""
-    tables.append(
-        planned.p("rulings.tsv"),
-        {
-            "id": "R7",
-            "time": "t",
-            "kind": "move",
-            "key": "WEB-123",
-            "before": "",
-            "value": title,
-            "reason": "r",
-            "source": "s",
-            "by": "kim",
-            "supersedes": "",
-        },
-    )
-    assert run_live(planned, capsys)[0] == 0
-    assert verb(capsys, planned, "plan-writes")[0] == 0
-
-
-def test_a_move_row_writes_over_the_set_iteration_and_reads_it_back(
-    world, planned, capsys
-):
-    make_move(planned, capsys, "Iteration 5")
-    go(capsys, planned)
-    assert final_of(planned, "WEB-123", "iteration") == "verified"
-    assert final_of(planned, "WEB-123", "board-add") == "already-correct"
-    edits = [
-        c for c in item_calls(world, "item-edit") if c[3] == "PVTI_sample-org-web_123"
-    ]
-    assert len(edits) == 1 and edits[0][-1] == "IT5"
-    after = [
-        r
-        for r in rows_of(planned)
-        if r["story key"] == "WEB-123" and r["state"] == "verified"
-    ][0]
-    assert (
-        after["observed before"] == "Iteration 3"
-        and after["observed after"] == "Iteration 5"
-    )
-
-
-def test_a_move_row_naming_an_iteration_the_board_does_not_list_is_failed_with_no_call(
-    world, planned, capsys
-):
-    make_move(planned, capsys, "Iteration 99")
-    go(capsys, planned)
-    assert final_of(planned, "WEB-123", "iteration") == "failed"
-    detail = [
-        r["detail"]
-        for r in rows_of(planned)
-        if r["story key"] == "WEB-123" and r["state"] == "failed"
-    ][0]
-    assert detail == "iteration not on the board"
-    assert not [
-        c for c in item_calls(world, "item-edit") if c[3] == "PVTI_sample-org-web_123"
-    ]
-
-
-def test_a_project_that_is_not_the_one_intake_recorded_refuses_before_any_write(
-    world, planned, capsys
-):
-    facts = json.loads(planned.p("facts.json").read_text())
-    facts["project"]["id"] = "PVT_other"
-    planned.p("facts.json").write_text(json.dumps(facts))
-    approve(planned)
-    code, line = verb(capsys, planned, "apply", "--approved", "A1")
-    assert code == 4 and "E-ITER-REPO-REFUSED" in line, line
-    assert write_calls(world) == []
-    assert (
-        not planned.p("apply-journal.tsv").exists()
-        and not planned.p("apply-log.md").exists()
-    )
-
-
-def test_a_connection_error_reported_as_a_plain_failure_is_read_again_not_retried(
-    world, planned, capsys
-):
-    planned.hub.mode["iteration"] = (
-        "connection"  # applied, then the call fails with a connection error text
-    )
-    go(capsys, planned)
-    assert final_of(planned, "WEB-12", "iteration") == "verified"
-    assert (
-        len(item_calls(world, "item-edit")) == 2
-    )  # one call each for WEB-12 and WEB-13
-
-
-def test_a_read_that_raises_while_reading_back_leaves_the_row_failed_and_the_run_going(
-    world, planned, capsys, monkeypatch
-):
-    real = applymod.Reader.current
-    seen = {"n": 0}
-
-    def current(self, row, fresh=False):
-        if fresh and row["story key"] == "WEB-12" and row["kind"] == "iteration":
-            seen["n"] += 1
-            if seen["n"] == 2:  # the read-back
-                raise applymod.snapshot.SnapshotError("E-ITER-GH-READ", "cut off", 3)
-        return real(self, row, fresh)
-
-    monkeypatch.setattr(applymod.Reader, "current", current)
-    go(capsys, planned)
-    assert final_of(planned, "WEB-12", "iteration") == "failed"
-    assert (
-        final_of(planned, "WEB-13", "iteration") == "verified"
-    )  # the next independent row carried on
-    assert not journal.open_intents(planned)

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
from urllib.parse import quote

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
BOARD_KINDS = ("board-add", "iteration")
ISSUE_KINDS = ("assignee-remove", "assignee-add", "trigger-label")
FIELD_KINDS = ("pipeline", "status")  # single-select fields of the Project item
WATCHER_PIECES = (
    "trigger-label",
    "pipeline",
    "status",
)  # what the watcher reads before it sees `Approved`
EXECUTED = (
    BOARD_KINDS + ISSUE_KINDS + FIELD_KINDS
)  # the kinds this executor writes; `approved` joins it in Task 15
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
    "pipeline": "write access to the organization Project",
    "status": "write access to the organization Project",
    "assignee-add": "write access to the repository (assign issues)",
    "assignee-remove": "write access to the repository (assign issues)",
    "trigger-label": "write access to the repository (label issues)",
}


def _v(text) -> str:
    """A journal value: the real text, with any line break or tab folded into one space."""
    return snapshot.cell(text)


class Applier:
    """The rows of one approved run, one story after another: read, decide, journal an intent, write once, read back."""

    def __init__(
        self, run: state.Run, cfg: dict, g, reader: Reader, project: dict, rows: list
    ):
        self.run, self.cfg, self.g, self.reader, self.project = (
            run,
            cfg,
            g,
            reader,
            project,
        )
        self.states = journal.last_states(run)
        self.counts: dict = {}
        self.approved_ids = {
            r["story key"]: r["action id"] for r in rows if r["kind"] == "approved"
        }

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
        gone = self.approved_since_planning(row, issue)
        if gone:
            return self.note(row, "drift", detail=gone)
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
        if (
            d == "write" and self.approved_here(row)
        ):  # the repeat-run exception reads a watcher piece; it never writes one after the approval
            return self.note(
                row,
                "drift",
                before=cur,
                after=cur,
                detail="the story is approved by this run and the piece is not at its planned value; it is not written again",
            )
        if d == "drift":
            return self.note(
                row,
                "drift",
                before=cur,
                after=cur,
                detail=f"{row['field']} was {render.untrusted_title(row['observed before']) or 'not set'} when planned and is now {render.untrusted_title(cur) or 'not set'}",
            )
        return self._write(row, cur)

    def approved_here(self, row: dict) -> bool:
        """The journal holds this story's own `approved` action as `verified`: a watcher piece may be read again and never written."""
        done = self.approved_ids.get(row["story key"])
        return (
            bool(done)
            and row["kind"] in WATCHER_PIECES
            and self.states.get(done) == "verified"
        )

    def approved_since_planning(self, row: dict, issue: dict) -> str:
        """The reason a watcher piece is not written: the issue is approved (a trigger label added after an approval voids it), or its approval cannot be read.

        The exception is a story whose own `approved` action this journal already holds as `verified`: a repeat run reads its pieces again."""
        if row["kind"] not in WATCHER_PIECES:
            return ""
        if self.approved_here(row):
            return ""
        value = live.approved_value(
            issue, (self.cfg.get("release") or {}).get("approved_field", "")
        )
        if value == "":
            return ""
        return (
            "the approval cannot be read, so the issue counts as approved"
            if value == "unknown"
            else "the issue is already approved (a later trigger label would void that)"
        )

    def _field_option(self, row: dict) -> tuple:
        """(field id, option id) of a Pipeline or Status value on the Project; `None` is never written."""
        rel = self.cfg.get("release") or {}
        field = rel.get(
            "pipeline_field" if row["kind"] == "pipeline" else "status_field"
        )
        node = self.project["fields"].get(field) or {}
        if row["desired"] == "None":
            return None, None
        return node.get("id"), (node.get("options") or {}).get(row["desired"])

    def _label_exists(self, row: dict) -> bool:
        name = quote(
            row["desired"], safe=""
        )  # a path part for the read, never text an agent reads
        got = self.g.api_json_optional(f"repos/{row['repository']}/labels/{name}")
        return got is not None

    def _build(self, row: dict, cur: str, before: list):
        """(call name, args, input text), or the settled state of a row that cannot be written."""
        kind, key = row["kind"], row["story key"]
        tmp = self.run.p("tmp")
        tmp.mkdir(exist_ok=True)
        where = dict(repo=row["repository"], number=row["issue"], tmp_dir=tmp)
        if kind == "board-add":
            args, text = self.g.build_write(
                "board-add",
                url=f"https://github.com/{row['repository']}/issues/{row['issue']}",
            )
            return "board-add", args, text
        if kind == "assignee-add":
            body = {"assignees": [row["desired"]]}
            return ("assignee-add",) + self.g.build_write(
                "assignee-add", body=body, **where
            )
        if kind == "assignee-remove":
            body = {"assignees": [row["observed before"]]}
            return ("assignee-remove",) + self.g.build_write(
                "assignee-remove", body=body, **where
            )
        if kind == "trigger-label":
            if not self._label_exists(row):
                return self.note(row, "failed", before=cur, detail="label missing")
            body = {"labels": [row["desired"]]}
            return ("trigger-label",) + self.g.build_write(
                "trigger-label", body=body, **where
            )
        item = self.reader.item_id(key)
        if not item:
            return self.note(
                row, "failed", before=cur, detail="the issue is not on the board"
            )
        if kind == "iteration":
            title = next(
                (i for i in self.project["iterations"] if i["title"] == row["desired"]),
                None,
            )
            if title is None:
                return self.note(
                    row, "failed", before=cur, detail="iteration not on the board"
                )
            edit = dict(
                field_id=self.project["fields"][self.cfg["iteration_field"]]["id"],
                iteration_id=title["id"],
            )
        else:
            field_id, option_id = self._field_option(row)
            if not field_id or not option_id:
                return self.note(
                    row,
                    "failed",
                    before=cur,
                    detail=f"{row['kind']} value {render.untrusted_title(row['desired'])} is not an option of the Project",
                )
            edit = dict(field_id=field_id, option_id=option_id)
        return ("item-edit",) + self.g.build_write(
            "item-edit", item_id=item, project_id=self.project["id"], **edit
        )

    def _landed(
        self,
        row: dict,
        cur: str,
        before: list,
        res,
        after_issue: dict,
        after: str,
        timed_out: bool = False,
    ) -> tuple:
        """(state, detail) once the call is over and the value was read again: the set rule for assignees, the value for the rest."""
        kind, login = (
            row["kind"],
            row["desired"] if row["kind"] == "assignee-add" else row["observed before"],
        )
        if kind in ("assignee-add", "assignee-remove"):
            now = {
                (a or {}).get("login", "").lower()
                for a in after_issue.get("assignees") or []
            }
            was = {a.lower() for a in before}
            if kind == "assignee-add":
                told = _response_logins(res)  # None: there is no answer to read
                if told is None and not timed_out:
                    return "failed", "GitHub's answer holds no assignee list to check"
                if (
                    login.lower() in now
                    and (timed_out and told is None or login.lower() in told)
                ):  # only a call that timed out has no answer: the read-back alone then counts
                    return "verified", ""
                if login.lower() in now:
                    return (
                        "failed",
                        "the login is in the read-back but not in GitHub's answer",
                    )
                return (
                    "failed",
                    "GitHub did not assign the login (it may not be assignable)",
                )
            if login.lower() not in now and now == was - {login.lower()}:
                return "verified", ""
            if now == was:
                return "failed", "the login is still assigned after the call"
            return "drift", "the assignees changed in a way the plan did not make"
        if after == row["desired"]:
            return "verified", ""
        if after == cur:
            return "failed", "the read-back still shows the old value"
        return (
            "drift",
            f"after the write the value is {render.untrusted_title(after) or 'not set'}, not the planned one",
        )

    def _write(self, row: dict, cur: str) -> str:
        kind = row["kind"]
        if row["restricted"] == "yes":
            return self.note(
                row,
                "restricted",
                before=cur,
                detail=f"needs {PERMISSION[kind]}; the plan marks the writer as lacking it",
            )
        before = [
            (a or {}).get("login", "")
            for a in self.reader.issue(row).get("assignees") or []
        ]
        built = self._build(row, cur, before)
        if isinstance(built, str):  # the row was settled while it was built
            return built
        call, args, text = built
        self.note(row, "intent", before=cur)
        res = self.g.write(call, args, text, self.run.p("tmp"))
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
        st, why = self._landed(
            row, cur, before, res, self.reader.issue(row), after, timed_out
        )
        if st == "failed" and timed_out and not why.startswith("GitHub did not"):
            why = "the call timed out and the value did not change"
        return self.note(row, st, before=cur, after=after, detail=why)


def _response_logins(res) -> set | None:
    """The logins GitHub's answer to an assignee call lists, or None when the answer holds none to read (a timeout)."""
    try:
        got = json.loads(res.out) if res.out and res.out.strip() else None
    except ValueError:
        return None
    if not isinstance(got, dict) or "assignees" not in got:
        return None
    return {(a or {}).get("login", "").lower() for a in got["assignees"] or []}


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
    applier = Applier(run, cfg, g, reader, project, keep)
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


--- new file tests/skills/iteration_plan/test_apply.py (full contents) ---
# ruff: noqa: F811
"""`apply` (wave 11): the action journal and, in later tasks, the verb itself, its dry run, its preconditions and its rows."""

import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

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
from .snapworld import World, issue, item, single  # noqa: E402
from .test_ongoing_live import (  # noqa: E402,F401
    TRIGGER,
    live_box,
    run_live,
    write_cards,
)

APPROVED_AT = "2026-12-12T05:00:00Z"  # before the fixed clock of the fixtures (06:00): the live reads are later


ITERATION_IDS = {"IT3": "Iteration 3", "IT4": "Iteration 4", "IT5": "Iteration 5"}
FIELD_OPTIONS = {
    "F_status": ("Status", {"S_back": "Backlog", "S_ready": "Ready"}),
    "F_pipe": (
        "Pipeline",
        {
            "P_none": "None",
            "P_tree": "Worktree",
            "P_full": "Full",
            "P_submit": "Full Submit",
        },
    ),
}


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
    """Put an Iteration value on (or take it off) the Project item of WEB-<number>; its other values stay."""
    node = next(i for i in world.board if i["content"]["number"] == number)
    kept = [
        n
        for n in node["fieldValues"]["nodes"]
        if n["__typename"] != "ProjectV2ItemFieldIterationValue"
    ]
    node["fieldValues"]["nodes"] = kept + (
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
def world(request):
    """WEB-12 is on the board with no Iteration, WEB-13 is not on the board, WEB-123 and DOCS-5 are in Iteration 3.

    An indirect parameter changes WEB-12: `assignees` (its assignee logins), `nodes` (its other field values on the board)."""
    opts = getattr(request, "param", {})
    w = World()
    w.issues["sample-org/web"] = [
        issue(12, opts.get("assignees", ["lou-sample"])),
        issue(123),
        issue(13),
    ]
    w.issues["sample-org/docs"] = [issue(5)]
    for rows in w.issues.values():
        for i in rows:
            i[
                "issue_field_values"
            ] = []  # the approval can be read: nothing is approved
    first = bare_item(12)
    first["fieldValues"]["nodes"] = list(opts.get("nodes", []))
    w.board = [
        first,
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
        self.world, self.mode, self.labels = world, {}, {TRIGGER}

    def rest(self, args):
        """POST or DELETE of assignees, POST of labels: applied to the issue the world holds, answered like GitHub answers."""
        method, path, file = args[2], args[3], args[5]
        m = re.match(r"repos/([^/]+/[^/]+)/issues/(\d+)/(assignees|labels)$", path)
        repo, number, what = m.group(1), int(m.group(2)), m.group(3)
        name = {
            "assignees": "assignee-" + ("add" if method == "POST" else "remove"),
            "labels": "trigger-label",
        }[what]
        body = json.loads(open(file, encoding="utf-8").read())
        if self.fail(name):
            return self.fail(name)
        issue = next(i for i in self.world.issues[repo] if i["number"] == number)
        mode = self.mode.get(name)
        if mode != "lost":
            if what == "labels":
                issue["labels"] += [{"name": x} for x in body["labels"]]
            elif method == "POST" and mode != "unassignable":
                issue["assignees"] += [{"login": x} for x in body["assignees"]]
            elif method == "DELETE":
                gone = {x.lower() for x in body["assignees"]}
                issue["assignees"] = [
                    a for a in issue["assignees"] if a["login"].lower() not in gone
                ]
        return self.raised(name) or self.reply(name, issue)

    def handle(self, args):
        if args[:1] == ["api"] and "-X" in args:
            self.world.calls.append(list(args))
            return self.rest(args)
        label = (
            re.match(r"repos/([^/]+/[^/]+)/labels/(.+)$", args[-1])
            if args[:1] == ["api"]
            else None
        )
        if label:
            known = label.group(2) in {quote(x, safe="") for x in self.labels}
            return (
                ghmod.Result(0, json.dumps({"name": label.group(2)}), "")
                if known
                else ghmod.Result(1, "", "gh: Not Found (HTTP 404)")
            )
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

    def reply(self, name, issue):
        """The answer to an applied issue write: the issue as GitHub returns it (`empty`: an answer with nothing in it)."""
        if self.mode.get(name) == "empty":
            return ghmod.Result(0, "", "")
        return ghmod.Result(0, json.dumps(issue), "")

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
        """`project item-edit --id I --project-id P --field-id F (--iteration-id X | --single-select-option-id X)`."""
        node = next(i for i in self.world.board if i["id"] == args[3])
        field_id, flag, value_id = args[7], args[8], args[9]
        name = (
            "iteration"
            if flag == "--iteration-id"
            else {"F_pipe": "pipeline", "F_status": "status"}[field_id]
        )
        if self.fail(name):
            return self.fail(name)
        mode = self.mode.get(name)
        if mode != "lost":
            if name == "iteration":
                title = ITERATION_IDS[value_id]
                if mode == "third":
                    title = "Iteration 5" if title != "Iteration 5" else "Iteration 3"
                set_iteration(self.world, node["content"]["number"], title)
            else:
                field, options = FIELD_OPTIONS[field_id]
                nodes = [
                    n
                    for n in node["fieldValues"]["nodes"]
                    if (n.get("field") or {}).get("name") != field
                ]
                nodes.append(
                    {
                        "__typename": "ProjectV2ItemFieldSingleSelectValue",
                        "name": options[value_id],
                        "field": {"name": field},
                    }
                )
                node["fieldValues"]["nodes"] = nodes
        return self.raised(name) or ghmod.Result(0, "", "")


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
    owner = next(p["id"] for p in cfg["people"] if p["role"] != "approver")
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
    for n, key in enumerate(
        ("WEB-12", "WEB-13"), 1
    ):  # the owner is set to launch by hand: a ruling makes the story a watcher story
        tables.append(
            live_box.p("rulings.tsv"),
            {
                "id": f"R{n}",
                "time": "t",
                "kind": "launch",
                "key": key,
                "before": "",
                "value": "watcher",
                "reason": "r",
                "source": "s",
                "by": cfg["writer"],
                "supersedes": "",
            },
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
        c for c in write_calls(world) if "--iteration-id" in c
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
    assert not [
        c
        for c in write_calls(world)
        if c[:2] == ["project", "item-add"] or "--iteration-id" in c
    ]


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


def shapes(world):
    """Every write call, by what it does: (the call, the thing it writes to, the field and value for an item edit)."""
    out = []
    for c in write_calls(world):
        if c[0] == "api":
            out.append((c[2], c[3]))
        elif c[1] == "item-add":
            out.append(("item-add", c[-1].split("github.com/")[1]))
        else:
            out.append(("item-edit", c[3], c[7], c[9]))
    return out


E12, E13 = "PVTI_sample-org-web_12", "PVTI_sample-org-web_13"
LABELS12 = ("POST", "repos/sample-org/web/issues/12/labels")
LABELS13 = ("POST", "repos/sample-org/web/issues/13/labels")
CLEAN = [  # a whole run on the fixture, in the order of the plan: WEB-12 then WEB-13
    ("item-edit", E12, "F_iter", "IT4"),
    LABELS12,
    ("item-edit", E12, "F_pipe", "P_tree"),
    ("item-edit", E12, "F_status", "S_ready"),
    ("item-add", "sample-org/web/issues/13"),
    ("item-edit", E13, "F_iter", "IT4"),
    ("POST", "repos/sample-org/web/issues/13/assignees"),
    LABELS13,
    ("item-edit", E13, "F_pipe", "P_tree"),
    ("item-edit", E13, "F_status", "S_ready"),
]


def without(*gone):
    return [c for c in CLEAN if c not in gone]


def project_writes(world):
    return [c for c in write_calls(world) if c[0] == "project"]


def iteration_edits(world):
    return [c for c in item_calls(world, "item-edit") if "--iteration-id" in c]


def item_calls(world, sub):
    return [c for c in write_calls(world) if c[:2] == ["project", sub]]


def test_a_write_that_succeeds_is_read_back_and_journaled_verified_after_its_intent(
    world, planned, capsys
):
    go(capsys, planned)
    assert len(item_calls(world, "item-add")) == 1  # WEB-13 only
    assert len(iteration_edits(world)) == 2  # WEB-12 and WEB-13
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
        len(iteration_edits(world)) == 1
    )  # WEB-13's edit was not attempted: its add failed


def test_a_third_observed_value_is_drift_and_no_write_follows(world, planned, capsys):
    set_iteration(
        world, 12, "Iteration 5"
    )  # changed on the board after the plan was made
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "iteration") == "drift"
    assert not [c for c in iteration_edits(world) if c[3] == "PVTI_sample-org-web_12"]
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
    assert len(iteration_edits(world)) == 1  # WEB-12's edit only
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
    assert (
        project_writes(world) == []
    )  # the issue rows need no Project permission and are written
    assert not [
        r
        for r in rows_of(planned)
        if r["state"] == "intent"
        and r["kind"] in ("board-add", "iteration", "pipeline", "status")
    ]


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
    assert all(c[3] != "PVTI_sample-org-web_13" for c in iteration_edits(world))


def test_the_item_edit_is_never_made_for_an_issue_that_is_not_on_the_board(
    world, planned, capsys
):
    planned.hub.mode["board-add"] = "lost"  # the add answers ok and applies nothing
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "board-add") == "failed"
    assert final_of(planned, "WEB-13", "iteration") == "failed"
    assert [c[3] for c in iteration_edits(world)] == ["PVTI_sample-org-web_12"]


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
    edits = [c for c in iteration_edits(world) if c[3] == "PVTI_sample-org-web_123"]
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
    assert not [c for c in iteration_edits(world) if c[3] == "PVTI_sample-org-web_123"]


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
    assert len(iteration_edits(world)) == 2  # one call each for WEB-12 and WEB-13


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


# ---------------------------------------------------------------- the issue rows and the watcher rows
WEB_ISSUES = "sample-org/web"
APPROVED_YES = [
    {"issue_field_name": "Approved", "single_select_option": {"name": "Yes"}}
]


def web_issue(world, number):
    return next(i for i in world.issues[WEB_ISSUES] if i["number"] == number)


def logins(world, number):
    return sorted(a["login"] for a in web_issue(world, number)["assignees"])


def api_calls(world, what):
    """The write calls of one issue endpoint: assignees or labels."""
    return [
        c for c in write_calls(world) if c[0] == "api" and c[3].endswith("/" + what)
    ]


def add_ruling(planned, kind, key, value, rid):
    tables.append(
        planned.p("rulings.tsv"),
        {
            "id": rid,
            "time": "t",
            "kind": kind,
            "key": key,
            "before": "",
            "value": value,
            "reason": "r",
            "source": "s",
            "by": "kim",
            "supersedes": "",
        },
    )


def states_of(run, key):
    """kind -> last journal state of every plan row of one story."""
    done = journal.last_states(run)
    return {
        r["kind"]: done.get(r["action id"])
        for r in tables.read(run.p("apply-plan.tsv"))
        if r["story key"] == key
    }


def test_an_assignee_is_added_once_and_verified_by_the_set_rule(world, planned, capsys):
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "assignee-add") == "verified"
    assert (
        final_of(planned, "WEB-12", "assignee-add") == "already-correct"
    )  # the owner is assigned already
    assert len(api_calls(world, "assignees")) == 1 and logins(world, 13) == [
        "lou-sample"
    ]
    mine = [
        r["state"]
        for r in rows_of(planned)
        if r["kind"] == "assignee-add" and r["story key"] == "WEB-13"
    ]
    assert mine == ["intent", "verified"]
    assert shapes(world) == CLEAN


def test_a_login_github_does_not_assign_is_failed_not_verified(world, planned, capsys):
    planned.hub.mode["assignee-add"] = (
        "unassignable"  # the answer is ok and the login is not in it
    )
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "assignee-add") == "failed"
    detail = [
        r["detail"]
        for r in rows_of(planned)
        if r["kind"] == "assignee-add" and r["state"] == "failed"
    ][0]
    assert "did not assign" in detail and logins(world, 13) == []
    assert shapes(world) == without(LABELS13)  # the label row requires the assignee row


@pytest.mark.parametrize(
    "world", [{"assignees": ["lou-sample", "max-sample"]}], indirect=True
)
def test_a_ruled_removal_is_read_back_and_leaves_the_other_assignee(
    world, planned, capsys
):
    assert not any(
        states_of(planned, "WEB-12").values()
    )  # nothing is done before apply
    add_ruling(planned, "assignee-remove", "WEB-12", "max-sample", "R9")
    assert (
        run_live(planned, capsys)[0] == 0
        and verb(capsys, planned, "plan-writes")[0] == 0
    )
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "assignee-remove") == "verified"
    assert logins(world, 12) == [
        "lou-sample"
    ]  # the owner stays; only the ruled login went
    assert final_of(planned, "WEB-12", "assignee-add") == "already-correct"
    assert len([c for c in api_calls(world, "assignees") if c[2] == "DELETE"]) == 1
    assert shapes(world) == [
        CLEAN[0],
        ("DELETE", "repos/sample-org/web/issues/12/assignees"),
        *CLEAN[1:],
    ]


def test_a_removal_that_the_issue_ignores_is_failed(world, planned, capsys):
    planned.hub.mode["assignee-remove"] = "lost"
    add_ruling(planned, "assignee-remove", "WEB-12", "lou-sample", "R9")
    assert (
        run_live(planned, capsys)[0] == 0
        and verb(capsys, planned, "plan-writes")[0] == 0
    )
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "assignee-remove") == "failed"
    assert logins(world, 12) == ["lou-sample"]
    assert shapes(world) == [
        CLEAN[0],
        ("DELETE", "repos/sample-org/web/issues/12/assignees"),
        *without(LABELS12)[1:],
    ]


def test_the_trigger_label_is_added_once_to_each_story_and_a_second_run_adds_none(
    world, planned, capsys
):
    go(capsys, planned)
    assert (
        final_of(planned, "WEB-12", "trigger-label")
        == final_of(planned, "WEB-13", "trigger-label")
        == "verified"
    )
    assert len(api_calls(world, "labels")) == 2
    assert TRIGGER in [x["name"] for x in web_issue(world, 12)["labels"]]
    n = len(write_calls(world))
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    assert len(write_calls(world)) == n
    assert final_of(planned, "WEB-12", "trigger-label") == "already-correct"
    assert shapes(world) == CLEAN


def test_a_label_the_repository_lacks_is_failed_with_no_write_call(
    world, planned, capsys
):
    planned.hub.labels = set()
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "trigger-label") == "failed"
    assert [
        r["detail"]
        for r in rows_of(planned)
        if r["kind"] == "trigger-label"
        and r["story key"] == "WEB-12"
        and r["state"] == "failed"
    ] == ["label missing"]
    assert api_calls(world, "labels") == []
    assert (
        final_of(planned, "WEB-12", "pipeline") == "verified"
    )  # the Pipeline does not need the label row
    assert shapes(world) == without(LABELS12, LABELS13)


def test_pipeline_and_status_are_written_from_empty_and_none_is_never_written(
    world, planned, capsys
):
    go(capsys, planned)
    for key in ("WEB-12", "WEB-13"):
        assert (
            final_of(planned, key, "pipeline")
            == final_of(planned, key, "status")
            == "verified"
        )
    edits = [
        c for c in item_calls(world, "item-edit") if "--single-select-option-id" in c
    ]
    assert len(edits) == 4 and "P_none" not in " ".join(" ".join(c) for c in edits)
    assert {c[-1] for c in edits if "F_status" in c} == {"S_ready"}
    row = [
        r for r in tables.read(planned.p("apply-plan.tsv")) if r["kind"] == "pipeline"
    ][0]
    after = [
        r["observed after"]
        for r in rows_of(planned)
        if r["action id"] == row["action id"] and r["state"] == "verified"
    ]
    assert after == [row["desired"]]
    assert shapes(world) == CLEAN


@pytest.mark.parametrize(
    "world", [{"nodes": [single("Status", "Backlog")]}], indirect=True
)
def test_a_status_of_backlog_is_written_over(world, planned, capsys):
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "status") == "verified"
    assert shapes(world) == CLEAN


@pytest.mark.parametrize(
    "world", [{"nodes": [single("Status", "Research")]}], indirect=True
)
def test_a_status_that_is_set_to_another_word_is_left_alone_and_never_written(
    world, planned, capsys
):
    go(capsys, planned)
    assert final_of(planned, "WEB-12", "status") == "left-alone"
    assert final_of(planned, "WEB-13", "status") == "verified"
    assert not [
        c
        for c in item_calls(world, "item-edit")
        if c[3] == "PVTI_sample-org-web_12" and "F_status" in c
    ]
    assert shapes(world) == without(("item-edit", E12, "F_status", "S_ready"))


def test_the_pipeline_option_none_is_never_resolved_to_a_write(planned):
    reader = applymod.Reader(None, {"release": {}, "repositories": []})
    applier = applymod.Applier(
        planned,
        {"release": {"pipeline_field": "Pipeline"}},
        None,
        reader,
        {"fields": {"Pipeline": {"id": "F", "options": {"None": "X"}}}},
        [],
    )
    assert applier._field_option({"kind": "pipeline", "desired": "None"}) == (
        None,
        None,
    )


def test_a_story_approved_after_planning_gets_drift_on_every_watcher_row_and_no_write(
    world, planned, capsys
):
    web_issue(world, 12)["issue_field_values"] = (
        APPROVED_YES  # approved by someone since the plan was made
    )
    go(capsys, planned)
    mine = states_of(planned, "WEB-12")
    assert mine["trigger-label"] == mine["pipeline"] == mine["status"] == "drift"
    assert mine["iteration"] == "verified"  # not a watcher piece
    assert len([c for c in api_calls(world, "labels") if "issues/12/" in c[3]]) == 0
    assert not [
        c
        for c in item_calls(world, "item-edit")
        if c[3] == "PVTI_sample-org-web_12" and "--single-select-option-id" in c
    ]
    assert states_of(planned, "WEB-13")["trigger-label"] == "verified"
    why = [
        r["detail"]
        for r in rows_of(planned)
        if r["story key"] == "WEB-12" and r["kind"] == "trigger-label"
    ][0]
    assert "already approved" in why
    assert shapes(world) == without(
        LABELS12,
        ("item-edit", E12, "F_pipe", "P_tree"),
        ("item-edit", E12, "F_status", "S_ready"),
    )


def test_an_approval_that_cannot_be_read_counts_as_approved(world, planned, capsys):
    del web_issue(world, 12)["issue_field_values"]
    go(capsys, planned)
    assert states_of(planned, "WEB-12")["trigger-label"] == "drift"
    why = [
        r["detail"]
        for r in rows_of(planned)
        if r["story key"] == "WEB-12" and r["kind"] == "trigger-label"
    ][0]
    assert "cannot be read" in why
    assert shapes(world) == without(
        LABELS12,
        ("item-edit", E12, "F_pipe", "P_tree"),
        ("item-edit", E12, "F_status", "S_ready"),
    )
    assert (
        states_of(planned, "WEB-12")["pipeline"]
        == states_of(planned, "WEB-12")["status"]
        == "drift"
    )


def test_a_repeat_run_whose_journal_holds_a_verified_approved_action_reads_the_watcher_rows_again(
    world, planned, capsys
):
    go(capsys, planned)
    approved = [
        r
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["story key"] == "WEB-12" and r["kind"] == "approved"
    ]
    assert len(approved) == 1  # the story has an approved row in the plan
    journal.append(
        planned,
        {
            "action id": approved[0]["action id"],
            "story key": "WEB-12",
            "kind": "approved",
            "state": "verified",
        },
    )
    web_issue(world, 12)["issue_field_values"] = APPROVED_YES  # this run's own approval
    n = len(write_calls(world))
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    mine = states_of(planned, "WEB-12")
    assert (
        mine["trigger-label"] == mine["pipeline"] == mine["status"] == "already-correct"
    )
    assert len(write_calls(world)) == n
    assert shapes(world) == CLEAN


def test_a_clean_run_makes_exactly_these_write_calls_in_this_order(
    world, planned, capsys
):
    go(capsys, planned)
    assert shapes(world) == CLEAN
    n = len(write_calls(world))
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    assert (
        shapes(world) == CLEAN and len(write_calls(world)) == n
    )  # a second run writes nothing


def test_a_timed_out_assignee_call_is_judged_by_the_read_back_alone(
    world, planned, capsys
):
    planned.hub.mode["assignee-add"] = "timeout"
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "assignee-add") == "verified"
    assert logins(world, 13) == ["lou-sample"]
    assert (
        len(api_calls(world, "assignees")) == 1
    )  # the timed-out call is never tried again
    assert shapes(world) == CLEAN


def test_an_assignee_answer_with_nothing_in_it_is_failed_even_when_the_read_back_shows_the_login(
    world, planned, capsys
):
    planned.hub.mode["assignee-add"] = "empty"
    go(capsys, planned)
    assert final_of(planned, "WEB-13", "assignee-add") == "failed"
    detail = [
        r["detail"]
        for r in rows_of(planned)
        if r["kind"] == "assignee-add" and r["state"] == "failed"
    ][0]
    assert "no assignee list" in detail and len(api_calls(world, "assignees")) == 1
    assert shapes(world) == without(LABELS13)


def test_a_watcher_piece_the_repeat_run_finds_changed_is_drift_and_is_not_written_again(
    world, planned, capsys
):
    go(capsys, planned)
    approved = [
        r
        for r in tables.read(planned.p("apply-plan.tsv"))
        if r["story key"] == "WEB-12" and r["kind"] == "approved"
    ][0]
    journal.append(
        planned,
        {
            "action id": approved["action id"],
            "story key": "WEB-12",
            "kind": "approved",
            "state": "verified",
        },
    )
    web_issue(world, 12)["issue_field_values"] = APPROVED_YES
    web_issue(world, 12)[
        "labels"
    ] = []  # the watcher took the trigger label off after picking the story up
    n = len(write_calls(world))
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    assert states_of(planned, "WEB-12")["trigger-label"] == "drift"
    assert (
        len(write_calls(world)) == n
    )  # the label is not added again after the approval
    assert shapes(world) == CLEAN



Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the fix pass changed lib/apply.py (Applier._execute, approved_here, _landed, _write) and test_apply.py only. The context of the first review holds: no other module changed; the helpers used are the same. The medium finding F12.4 (assignee drift wording): the read-first check still reads any other assignee added since planning as `drift` (REQ 7.8 would call that no drift); `_landed` now journals a planned login that did not land as `failed`, not `drift`. Medium findings are recorded, not repaired. The Task 12 plan text gives no rule for the case where only a timed-out call has no answer; the read-back alone counts there (to name in refs/apply.md in Task 23). Acceptance run: artifacts/t12-test.log.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
index 7c9a54979..1a0bf4ceb 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
@@ -390,6 +390,16 @@ class Applier:
             )
         if d == "already-correct":
             return self.note(row, "already-correct", before=cur, after=cur)
+        if (
+            d == "write" and self.approved_here(row)
+        ):  # the repeat-run exception reads a watcher piece; it never writes one after the approval
+            return self.note(
+                row,
+                "drift",
+                before=cur,
+                after=cur,
+                detail="the story is approved by this run and the piece is not at its planned value; it is not written again",
+            )
         if d == "drift":
             return self.note(
                 row,
@@ -400,14 +410,22 @@ class Applier:
             )
         return self._write(row, cur)
 
+    def approved_here(self, row: dict) -> bool:
+        """The journal holds this story's own `approved` action as `verified`: a watcher piece may be read again and never written."""
+        done = self.approved_ids.get(row["story key"])
+        return (
+            bool(done)
+            and row["kind"] in WATCHER_PIECES
+            and self.states.get(done) == "verified"
+        )
+
     def approved_since_planning(self, row: dict, issue: dict) -> str:
         """The reason a watcher piece is not written: the issue is approved (a trigger label added after an approval voids it), or its approval cannot be read.
 
         The exception is a story whose own `approved` action this journal already holds as `verified`: a repeat run reads its pieces again."""
         if row["kind"] not in WATCHER_PIECES:
             return ""
-        done = self.approved_ids.get(row["story key"])
-        if done and self.states.get(done) == "verified":
+        if self.approved_here(row):
             return ""
         value = live.approved_value(
             issue, (self.cfg.get("release") or {}).get("approved_field", "")
@@ -500,7 +518,14 @@ class Applier:
         )
 
     def _landed(
-        self, row: dict, cur: str, before: list, res, after_issue: dict, after: str
+        self,
+        row: dict,
+        cur: str,
+        before: list,
+        res,
+        after_issue: dict,
+        after: str,
+        timed_out: bool = False,
     ) -> tuple:
         """(state, detail) once the call is over and the value was read again: the set rule for assignees, the value for the rest."""
         kind, login = (
@@ -514,20 +539,23 @@ class Applier:
             }
             was = {a.lower() for a in before}
             if kind == "assignee-add":
-                told = _response_logins(res)
-                if login.lower() in now and (told is None or login.lower() in told):
+                told = _response_logins(res)  # None: there is no answer to read
+                if told is None and not timed_out:
+                    return "failed", "GitHub's answer holds no assignee list to check"
+                if (
+                    login.lower() in now
+                    and (timed_out and told is None or login.lower() in told)
+                ):  # only a call that timed out has no answer: the read-back alone then counts
                     return "verified", ""
                 if login.lower() in now:
                     return (
                         "failed",
                         "the login is in the read-back but not in GitHub's answer",
                     )
-                if now == was:
-                    return (
-                        "failed",
-                        "GitHub did not assign the login (it may not be assignable)",
-                    )
-                return "drift", "the assignees changed, and the login is not among them"
+                return (
+                    "failed",
+                    "GitHub did not assign the login (it may not be assignable)",
+                )
             if login.lower() not in now and now == was - {login.lower()}:
                 return "verified", ""
             if now == was:
@@ -579,7 +607,9 @@ class Applier:
         after = self.reader.current(
             row, fresh=True
         )  # a timeout is re-read, never tried again
-        st, why = self._landed(row, cur, before, res, self.reader.issue(row), after)
+        st, why = self._landed(
+            row, cur, before, res, self.reader.issue(row), after, timed_out
+        )
         if st == "failed" and timed_out and not why.startswith("GitHub did not"):
             why = "the call timed out and the value did not change"
         return self.note(row, st, before=cur, after=after, detail=why)
diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
index 8a582f3d2..98b0bd901 100644
--- a/tests/skills/iteration_plan/test_apply.py
+++ b/tests/skills/iteration_plan/test_apply.py
@@ -271,7 +271,7 @@ class Hub:
                 issue["assignees"] = [
                     a for a in issue["assignees"] if a["login"].lower() not in gone
                 ]
-        return self.raised(name) or ghmod.Result(0, json.dumps(issue), "")
+        return self.raised(name) or self.reply(name, issue)
 
     def handle(self, args):
         if args[:1] == ["api"] and "-X" in args:
@@ -304,6 +304,12 @@ class Hub:
             return ghmod.Result(1, "", "gh: boom")
         return None
 
+    def reply(self, name, issue):
+        """The answer to an applied issue write: the issue as GitHub returns it (`empty`: an answer with nothing in it)."""
+        if self.mode.get(name) == "empty":
+            return ghmod.Result(0, "", "")
+        return ghmod.Result(0, json.dumps(issue), "")
+
     def raised(self, name):
         """After a write was applied: the way the call then goes wrong (`timeout` raises, `connection` is a plain failure)."""
         mode = self.mode.get(name)
@@ -678,6 +684,40 @@ def go(capsys, run, aid="A1", **kw):
     return line
 
 
+def shapes(world):
+    """Every write call, by what it does: (the call, the thing it writes to, the field and value for an item edit)."""
+    out = []
+    for c in write_calls(world):
+        if c[0] == "api":
+            out.append((c[2], c[3]))
+        elif c[1] == "item-add":
+            out.append(("item-add", c[-1].split("github.com/")[1]))
+        else:
+            out.append(("item-edit", c[3], c[7], c[9]))
+    return out
+
+
+E12, E13 = "PVTI_sample-org-web_12", "PVTI_sample-org-web_13"
+LABELS12 = ("POST", "repos/sample-org/web/issues/12/labels")
+LABELS13 = ("POST", "repos/sample-org/web/issues/13/labels")
+CLEAN = [  # a whole run on the fixture, in the order of the plan: WEB-12 then WEB-13
+    ("item-edit", E12, "F_iter", "IT4"),
+    LABELS12,
+    ("item-edit", E12, "F_pipe", "P_tree"),
+    ("item-edit", E12, "F_status", "S_ready"),
+    ("item-add", "sample-org/web/issues/13"),
+    ("item-edit", E13, "F_iter", "IT4"),
+    ("POST", "repos/sample-org/web/issues/13/assignees"),
+    LABELS13,
+    ("item-edit", E13, "F_pipe", "P_tree"),
+    ("item-edit", E13, "F_status", "S_ready"),
+]
+
+
+def without(*gone):
+    return [c for c in CLEAN if c not in gone]
+
+
 def project_writes(world):
     return [c for c in write_calls(world) if c[0] == "project"]
 
@@ -1049,6 +1089,7 @@ def test_an_assignee_is_added_once_and_verified_by_the_set_rule(world, planned,
         if r["kind"] == "assignee-add" and r["story key"] == "WEB-13"
     ]
     assert mine == ["intent", "verified"]
+    assert shapes(world) == CLEAN
 
 
 def test_a_login_github_does_not_assign_is_failed_not_verified(world, planned, capsys):
@@ -1063,6 +1104,7 @@ def test_a_login_github_does_not_assign_is_failed_not_verified(world, planned, c
         if r["kind"] == "assignee-add" and r["state"] == "failed"
     ][0]
     assert "did not assign" in detail and logins(world, 13) == []
+    assert shapes(world) == without(LABELS13)  # the label row requires the assignee row
 
 
 @pytest.mark.parametrize(
@@ -1086,6 +1128,11 @@ def test_a_ruled_removal_is_read_back_and_leaves_the_other_assignee(
     ]  # the owner stays; only the ruled login went
     assert final_of(planned, "WEB-12", "assignee-add") == "already-correct"
     assert len([c for c in api_calls(world, "assignees") if c[2] == "DELETE"]) == 1
+    assert shapes(world) == [
+        CLEAN[0],
+        ("DELETE", "repos/sample-org/web/issues/12/assignees"),
+        *CLEAN[1:],
+    ]
 
 
 def test_a_removal_that_the_issue_ignores_is_failed(world, planned, capsys):
@@ -1098,6 +1145,11 @@ def test_a_removal_that_the_issue_ignores_is_failed(world, planned, capsys):
     go(capsys, planned)
     assert final_of(planned, "WEB-12", "assignee-remove") == "failed"
     assert logins(world, 12) == ["lou-sample"]
+    assert shapes(world) == [
+        CLEAN[0],
+        ("DELETE", "repos/sample-org/web/issues/12/assignees"),
+        *without(LABELS12)[1:],
+    ]
 
 
 def test_the_trigger_label_is_added_once_to_each_story_and_a_second_run_adds_none(
@@ -1115,6 +1167,7 @@ def test_the_trigger_label_is_added_once_to_each_story_and_a_second_run_adds_non
     assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
     assert len(write_calls(world)) == n
     assert final_of(planned, "WEB-12", "trigger-label") == "already-correct"
+    assert shapes(world) == CLEAN
 
 
 def test_a_label_the_repository_lacks_is_failed_with_no_write_call(
@@ -1134,6 +1187,7 @@ def test_a_label_the_repository_lacks_is_failed_with_no_write_call(
     assert (
         final_of(planned, "WEB-12", "pipeline") == "verified"
     )  # the Pipeline does not need the label row
+    assert shapes(world) == without(LABELS12, LABELS13)
 
 
 def test_pipeline_and_status_are_written_from_empty_and_none_is_never_written(
@@ -1160,6 +1214,7 @@ def test_pipeline_and_status_are_written_from_empty_and_none_is_never_written(
         if r["action id"] == row["action id"] and r["state"] == "verified"
     ]
     assert after == [row["desired"]]
+    assert shapes(world) == CLEAN
 
 
 @pytest.mark.parametrize(
@@ -1168,6 +1223,7 @@ def test_pipeline_and_status_are_written_from_empty_and_none_is_never_written(
 def test_a_status_of_backlog_is_written_over(world, planned, capsys):
     go(capsys, planned)
     assert final_of(planned, "WEB-12", "status") == "verified"
+    assert shapes(world) == CLEAN
 
 
 @pytest.mark.parametrize(
@@ -1184,6 +1240,7 @@ def test_a_status_that_is_set_to_another_word_is_left_alone_and_never_written(
         for c in item_calls(world, "item-edit")
         if c[3] == "PVTI_sample-org-web_12" and "F_status" in c
     ]
+    assert shapes(world) == without(("item-edit", E12, "F_status", "S_ready"))
 
 
 def test_the_pipeline_option_none_is_never_resolved_to_a_write(planned):
@@ -1225,6 +1282,11 @@ def test_a_story_approved_after_planning_gets_drift_on_every_watcher_row_and_no_
         if r["story key"] == "WEB-12" and r["kind"] == "trigger-label"
     ][0]
     assert "already approved" in why
+    assert shapes(world) == without(
+        LABELS12,
+        ("item-edit", E12, "F_pipe", "P_tree"),
+        ("item-edit", E12, "F_status", "S_ready"),
+    )
 
 
 def test_an_approval_that_cannot_be_read_counts_as_approved(world, planned, capsys):
@@ -1237,6 +1299,16 @@ def test_an_approval_that_cannot_be_read_counts_as_approved(world, planned, caps
         if r["story key"] == "WEB-12" and r["kind"] == "trigger-label"
     ][0]
     assert "cannot be read" in why
+    assert shapes(world) == without(
+        LABELS12,
+        ("item-edit", E12, "F_pipe", "P_tree"),
+        ("item-edit", E12, "F_status", "S_ready"),
+    )
+    assert (
+        states_of(planned, "WEB-12")["pipeline"]
+        == states_of(planned, "WEB-12")["status"]
+        == "drift"
+    )
 
 
 def test_a_repeat_run_whose_journal_holds_a_verified_approved_action_reads_the_watcher_rows_again(
@@ -1266,3 +1338,75 @@ def test_a_repeat_run_whose_journal_holds_a_verified_approved_action_reads_the_w
         mine["trigger-label"] == mine["pipeline"] == mine["status"] == "already-correct"
     )
     assert len(write_calls(world)) == n
+    assert shapes(world) == CLEAN
+
+
+def test_a_clean_run_makes_exactly_these_write_calls_in_this_order(
+    world, planned, capsys
+):
+    go(capsys, planned)
+    assert shapes(world) == CLEAN
+    n = len(write_calls(world))
+    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
+    assert (
+        shapes(world) == CLEAN and len(write_calls(world)) == n
+    )  # a second run writes nothing
+
+
+def test_a_timed_out_assignee_call_is_judged_by_the_read_back_alone(
+    world, planned, capsys
+):
+    planned.hub.mode["assignee-add"] = "timeout"
+    go(capsys, planned)
+    assert final_of(planned, "WEB-13", "assignee-add") == "verified"
+    assert logins(world, 13) == ["lou-sample"]
+    assert (
+        len(api_calls(world, "assignees")) == 1
+    )  # the timed-out call is never tried again
+    assert shapes(world) == CLEAN
+
+
+def test_an_assignee_answer_with_nothing_in_it_is_failed_even_when_the_read_back_shows_the_login(
+    world, planned, capsys
+):
+    planned.hub.mode["assignee-add"] = "empty"
+    go(capsys, planned)
+    assert final_of(planned, "WEB-13", "assignee-add") == "failed"
+    detail = [
+        r["detail"]
+        for r in rows_of(planned)
+        if r["kind"] == "assignee-add" and r["state"] == "failed"
+    ][0]
+    assert "no assignee list" in detail and len(api_calls(world, "assignees")) == 1
+    assert shapes(world) == without(LABELS13)
+
+
+def test_a_watcher_piece_the_repeat_run_finds_changed_is_drift_and_is_not_written_again(
+    world, planned, capsys
+):
+    go(capsys, planned)
+    approved = [
+        r
+        for r in tables.read(planned.p("apply-plan.tsv"))
+        if r["story key"] == "WEB-12" and r["kind"] == "approved"
+    ][0]
+    journal.append(
+        planned,
+        {
+            "action id": approved["action id"],
+            "story key": "WEB-12",
+            "kind": "approved",
+            "state": "verified",
+        },
+    )
+    web_issue(world, 12)["issue_field_values"] = APPROVED_YES
+    web_issue(world, 12)[
+        "labels"
+    ] = []  # the watcher took the trigger label off after picking the story up
+    n = len(write_calls(world))
+    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
+    assert states_of(planned, "WEB-12")["trigger-label"] == "drift"
+    assert (
+        len(write_calls(world)) == n
+    )  # the label is not added again after the approval
+    assert shapes(world) == CLEAN
Earlier blocking findings of this start (empty on the first review): F12.1 ac=T12.AC1 at=tests/skills/iteration_plan/test_apply.py:1230 anchor="`FakeGh.write_calls()` is exact for each" chk=y,n,n,n family=write-calls-exactness fix=Give each new case an equality assertion on the whole write call list: three cases check no write calls and the others check counts or filtered subsets
F12.2 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py:410 anchor="the exception is a story whose journal already holds this run's `verified` `approved` action, where the watcher rows are read and journaled `already-correct`" chk=n,n,n,y family=watcher-piece-written-after-approval fix=Read each watcher piece of such a story and never reach the write step: a changed piece is drift
F12.3 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py:518 anchor="an assignee counts only when the login is in the response and in the read-back" chk=n,n,n,y family=assignee-response-rule fix=Mark assignee-add verified only when GitHub's answer holds the login, and only a call that timed out may rest on the read-back alone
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
