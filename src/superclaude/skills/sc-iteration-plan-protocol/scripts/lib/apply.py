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
