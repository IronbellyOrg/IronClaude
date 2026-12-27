"""Wave 11, `apply`: the dry run, the refusals before any write and the rows of
`apply --approved <approval id>`.

`apply-plan.tsv` is read here and never rewritten. A row is read, never written over
a value someone set, written once, read back, and logged in `apply-log.tsv` with its
outcome (written, already-correct, left-alone, skipped-closed, restricted, failed).
`Approved` is the last row of a story. A repeat skips rows already written or correct.
"""

from __future__ import annotations

import json
import re
from dataclasses import replace
from datetime import datetime
from urllib.parse import quote

from . import brief, intake, live, qa, render, snapshot, state, tables
from . import gh as ghmod
from . import keys as keymod

LOG, NOTES, DRY = "apply-log.tsv", "apply-notes.md", "apply-dry.md"
GOOD = ("written", "already-correct")  # a repeat run skips these
GOOD_REQUIRES = GOOD + ("left-alone",)
BOARD_KEYS = ("written", "unchanged", "closed", "restricted", "mismatches")
BOARD_COUNT = {
    "written": "written",
    "already-correct": "unchanged",
    "skipped-closed": "closed",
    "restricted": "restricted",
    "failed": "mismatches",
}
WATCHER_PIECES = ("trigger-label", "pipeline", "status")  # read before `Approved`
PROJECT = "write access to the organization Project"
REPO = "write access to the repository"
NEEDS = {k: PROJECT for k in ("board-add", "iteration", "pipeline", "status")} | {
    "assignee-add": f"{REPO} (assign issues)",
    "assignee-remove": f"{REPO} (assign issues)",
    "trigger-label": f"{REPO} (label issues)",
    "approved": f"{REPO}, and the writer's approver rule for it",
}
REFUSED = re.compile(r"\b(403|404)\b")
TIMEOUT = re.compile(
    r"time[sd]? ?out|deadline exceeded|connection (?:reset|refused|closed)"
    r"|unexpected eof|no such host|network is unreachable|i/o timeout",
    re.IGNORECASE,
)  # a transport error gh reports as a plain failure: read again, never repeated
WAIT_TRIES, WAIT_SECONDS = 6, 0.5  # for the next whole second of GitHub's clock
READ_ERRORS = (ghmod.GhError, snapshot.SnapshotError)
SENT = "the call was sent"  # the first words of the detail of an `Approved` row whose call may have landed
UNREAD = {True: "the approval cannot be read", False: "the issue is already approved"}


def _time(text: str) -> datetime:
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


# ---------------------------------------------------------------- the log
def last_rows(run: state.Run) -> dict:
    """The last line of each action id: its outcome now."""
    rows = tables.read(run.p(LOG)) if run.p(LOG).is_file() else []
    return {r["action id"]: r for r in rows}


def scope_log(run: state.Run) -> None:
    """Receipts belong to the plan they were written for: after a refresh and a rebuild (a new plan code) the old log is kept as
    `apply-log.<old code>.tsv` and the new plan starts a new one, so a settled action id of the old plan is read again, not skipped."""
    mark, code = run.p("apply-log.code"), state.plan_code(run)
    old = mark.read_text(encoding="utf-8").strip() if mark.is_file() else ""
    if old and old != code and run.p(LOG).is_file():
        run.p(LOG).rename(run.p(f"apply-log.{old}.tsv"))
    state.write_file(mark, code + "\n")


def outcomes(run: state.Run) -> dict:
    return {a: r["outcome"] for a, r in last_rows(run).items()}


def board_counts(run: state.Run) -> dict:
    """The five counts from the last outcome of each action; `left-alone` counts nowhere."""
    counts = dict.fromkeys(BOARD_KEYS, 0)
    for o in outcomes(run).values():
        if o in BOARD_COUNT:
            counts[BOARD_COUNT[o]] += 1
    return counts


def notes(run: state.Run, text: str) -> None:
    """Append to `apply-notes.md` (never rewritten)."""
    p = run.p(NOTES)
    head = "" if p.exists() else "# Apply notes\n"  # asked before open() makes the file
    with open(p, "a", encoding="utf-8") as fh:
        fh.write(head + text.rstrip("\n") + "\n")


# ---------------------------------------------------------------- the refusals
def check_approved(run: state.Run, cfg: dict, g, approval_id: str) -> dict:
    """Every precondition of `apply --approved`, in order; returns the approval row."""
    path = run.p("approvals.tsv")
    rows = tables.read(path) if path.is_file() else []
    row = next((r for r in rows if r["id"] == approval_id), None)
    if row is None:
        msg = f"no approval {approval_id!r} is recorded in approvals.tsv"
        raise brief.BriefError("E-ITER-NOT-APPROVED", msg, 4)
    if row["plan_code"] != state.plan_code(run):
        msg = f"approval {approval_id} was given for another plan"
        raise brief.BriefError("E-ITER-APPROVAL-STALE", msg, 4)
    stale = live.stale_reason(run) or qa.plan_stale(run)
    if stale:
        raise brief.BriefError("E-ITER-LIVE-STALE", stale, 4)
    newest = json.loads(live.reads_in_order(run)[-1].read_text(encoding="utf-8"))
    approved_at = _time(row["time"])
    if approved_at.tzinfo is None:  # which moment it was cannot be known
        msg = f"approval {approval_id} holds a time without Z or an offset: record it again"
        raise brief.BriefError("E-ITER-APPROVAL-REFUSED", msg, 4)
    if not _time(newest.get("read_at", "1970-01-01T00:00:00Z")) > approved_at:
        msg = f"the newest live read is not later than approval {approval_id}"
        raise brief.BriefError("E-ITER-LIVE-STALE", msg, 4)
    intake.read_writer(g, cfg)  # E-ITER-WRITER, exit 4
    return row


def plan_rows(run: state.Run) -> list:
    p = run.p("apply-plan.tsv")
    return tables.read(p) if p.is_file() else []


def filtered(rows: list, cfg: dict, approval: dict | None) -> tuple:
    """(rows to run, [(row, reason)] taken out): kinds the approval dropped or the config switched off."""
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
    """Current values by read calls only: a story's issue and the Project board."""

    def __init__(self, g, cfg: dict):
        self.g, self.cfg = g, cfg
        self._repo_keys = {r["repo"].lower(): r["key"] for r in cfg["repositories"]}
        self._issues: dict = {}
        self._board = None
        self._item_ids: dict = {}

    def issue(self, row: dict, fresh: bool = False) -> dict:
        k = row["story key"]
        if fresh or k not in self._issues:
            path = f"repos/{row['repository']}/issues/{row['issue']}"
            self._issues[k] = self.g.api_json(path) or {}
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
        """Read one story's Project item again (the whole board when its id is unknown)."""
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
        """The row's value now, in the form of the plan's `observed before`; empty when unset."""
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
            if kind in ("iteration", "status"):
                return item[kind]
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
            if [a.lower() for a in now] == [row["desired"].lower()]:
                return row["desired"]
            return ",".join(now)
        field = (self.cfg.get("release") or {}).get("approved_field", "")
        return live.approved_value(issue, field)  # kind `approved`


def decide(row: dict, current: str) -> str:
    """`left-alone`, `already-correct`, `write` (the plan-time value is there) or `drift`."""
    if row["blocks approved"]:
        return "left-alone"
    if current == row["desired"]:
        return "already-correct"
    return "write" if current == row["observed before"] else "drift"


def dry_run(run: state.Run, cfg: dict, g, now: datetime) -> dict:
    """Read every row's value and write `apply-dry.md`; nothing goes to GitHub or the log."""
    rows = plan_rows(run)
    keep, out = filtered(rows, cfg, None)
    reader, verdicts = Reader(g, cfg), [(r, "off", "") for r, _ in out]
    for r in keep:
        if reader.issue(r).get("state") == "closed":
            verdicts.append((r, "closed", ""))
            continue
        cur = reader.current(r)
        d = decide(r, cur)
        verdicts.append(
            (r, "restricted" if d == "write" and r["restricted"] == "yes" else d, cur)
        )
    order = {r["action id"]: n for n, r in enumerate(rows)}
    lines = [f"# Apply dry run, run {run.id}", "", f"Read at {state.iso(now)}.", ""]
    title = lambda t: render.untrusted_title(t) or "not set"  # noqa: E731
    for r, d, cur in sorted(verdicts, key=lambda v: order[v[0]["action id"]]):
        extra = f"now {title(cur)}" if d in ("drift", "left-alone") else ""
        if d == "write":
            extra = f"{title(r['observed before'])} -> {title(r['desired'])}"
        lines.append(f"- {r['action id']} {r['story key']} {r['kind']}: {d} {extra}")
    kinds = "write already-correct left-alone drift restricted closed off".split()
    counts = {k: sum(v[1] == k for v in verdicts) for k in kinds}
    state.write_file(run.p(DRY), "\n".join(lines) + "\n")
    return {"rows": len(rows), **{k.replace("-", "_"): v for k, v in counts.items()}}


# ---------------------------------------------------------------- the rows of an approved run
class Applier:
    """One story after another: read, decide, write once, read back, log the outcome."""

    def __init__(self, run, cfg, g, reader, project, facts, approval, all_rows):
        self.run, self.cfg, self.g = run, cfg, g
        self.reader, self.project, self.facts = reader, project, facts
        self.approval, self.all_rows = approval, all_rows
        self.states = outcomes(run)  # what earlier runs left
        self._edges = None

    def note(self, row: dict, outcome: str, before="", after="", detail="") -> str:
        tables.append(
            self.run.p(LOG),
            {
                "action id": row["action id"],
                "kind": row["kind"],
                "story key": row["story key"],
                "desired": snapshot.cell(row["desired"]),
                "outcome": outcome,
                "read back": snapshot.cell(after or before),
                "detail": render.untrusted_title(detail, 300),
            },
        )
        self.states[row["action id"]] = outcome
        return outcome

    def requires(self, row: dict):
        """None when every required action allows this row, else (outcome, reason)."""
        for rid in filter(None, row["requires"].split(",")):
            st = self.states.get(rid)
            if st in ("restricted", "skipped-closed"):
                return st, f"requires {rid}"
            if st not in GOOD_REQUIRES:
                return "failed", f"requires {rid} ({st or 'not run'})"
        return None

    def execute(self, row: dict) -> None:
        if self.states.get(row["action id"]) in GOOD:  # an earlier run settled it
            return
        try:
            self._execute(row)
        except READ_ERRORS as exc:  # decided again by a later run
            self.note(row, "failed", detail=f"{exc.code}: {exc.message}")

    def _approved_field(self) -> str:
        return (self.cfg.get("release") or {}).get("approved_field", "")

    def _execute(self, row: dict) -> str:
        issue = self.reader.issue(row, fresh=True)
        blocked, kind = self.requires(row), row["kind"]
        if issue.get("state") == "closed":  # no read of the value, no call
            why = "the issue is closed"
            if blocked and blocked[0] == "skipped-closed":
                why = blocked[1]
            return self.note(row, "skipped-closed", detail=why)
        if kind == "approved":
            return self._approve(row, issue, blocked)
        approved = live.approved_value(issue, self._approved_field())
        if kind in WATCHER_PIECES and approved != "":  # a label after approval voids it
            return self.note(row, "failed", detail=UNREAD[approved == "unknown"])
        if blocked:
            return self.note(row, blocked[0], detail=blocked[1])
        cur = self.reader.current(row, fresh=True)
        d = decide(row, cur)
        title = lambda t: render.untrusted_title(t) or "not set"  # noqa: E731
        field = row["field"]
        if d == "left-alone":
            why = (
                f"{field} is now {title(cur)}; the plan wanted {title(row['desired'])}"
            )
            why += f"; blocks approved: {row['blocks approved']}"
            return self.note(row, "left-alone", before=cur, detail=why)
        if d == "already-correct":
            return self.note(row, "already-correct", before=cur)
        if d == "drift":  # a value someone set since planning is never written over
            why = f"{field} was {title(row['observed before'])} when planned and is now {title(cur)}"
            return self.note(row, "failed", before=cur, detail=why)
        return self._write(row, cur)

    def _approve(self, row: dict, issue: dict, blocked) -> str:
        """The `approved` row, last of a story: guarded, written once, read back."""
        option = (self.cfg.get("release") or {}).get("approved_option", "")
        value = live.approved_value(issue, self._approved_field())
        prev = last_rows(self.run).get(row["action id"], {})
        if (
            value == option
            and prev.get("outcome") == "failed"
            and prev.get("detail", "").startswith(SENT)
        ):  # our own call landed and only its read-back failed: settle it, send nothing
            return self.note(
                row, "written", after=value, detail="settled from the value read again"
            )
        if value != "":  # approved since planning, or unreadable: never written over
            return self.note(
                row, "failed", before=value, detail=UNREAD[value == "unknown"]
            )
        if blocked:
            return self.note(row, blocked[0], detail=blocked[1])
        if row["restricted"] == "yes":
            return self.note(row, "restricted", detail=f"needs {NEEDS['approved']}")
        ctx = self._context(row, issue)
        refusals = ghmod.approved_refusals(replace(ctx, login=self.g.login()))
        if refusals:
            return self.note(row, "failed", detail=": ".join(refusals[0]))
        self.run.p("tmp").mkdir(exist_ok=True)
        try:
            res = ghmod.set_approved(self.g, ctx, self.run.p("tmp"))
        except ghmod.GhError as exc:  # the guard read the account again and refused
            return self.note(row, "failed", detail=f"{exc.code}: {exc.message}")
        return self._after(row, res, "", option, issue)

    def _after(self, row: dict, res, cur: str, option: str, issue: dict) -> str:
        """Settle a row after its call: a refused call is restricted, a failed one failed,
        the rest by the value read back (a timed out call is read again, never repeated)."""
        timed_out = res.rc in (124, 125) or bool(TIMEOUT.search(res.err))
        err = render.untrusted_title(res.err, 200)
        if res.rc != 0 and not timed_out:
            if REFUSED.search(res.err):
                why = f"needs {NEEDS[row['kind']]}; GitHub refused: {err}"
                return self.note(row, "restricted", before=cur, detail=why)
            why = f"the call failed: {err}"
            return self.note(row, "failed", before=cur, detail=why)
        if row["kind"] == "approved":
            try:
                fresh = self.reader.issue(row, fresh=True)
            except READ_ERRORS as exc:  # the call may have landed
                why = f"{SENT}; its read-back failed: {exc.code}"
                return self.note(row, "failed", detail=why)
            after = live.approved_value(fresh, self._approved_field())
            if after == option:
                return self.note(row, "written", after=after)
            why = SENT + (
                "; it timed out" if timed_out else "; the read-back is not the option"
            )
            return self.note(row, "failed", after=after, detail=why)
        after = self.reader.current(row, fresh=True)
        outcome, why = self._landed(row, cur, issue, after)
        if outcome == "failed" and timed_out:
            why = "the call timed out and the value did not change"
        return self.note(row, outcome, before=cur, after=after, detail=why)

    def _landed(self, row: dict, cur: str, before: dict, after: str) -> tuple:
        """(outcome, detail) from the value read back: the set rule for assignees."""
        kind = row["kind"]
        if kind not in ("assignee-add", "assignee-remove"):
            if after == row["desired"]:
                return "written", ""
            if after == cur:
                return "failed", "the read-back still shows the old value"
            return (
                "failed",
                f"the read-back is {render.untrusted_title(after) or 'not set'}",
            )
        add = kind == "assignee-add"
        login = row["desired" if add else "observed before"].lower()
        names = lambda i: {a.get("login", "").lower() for a in i.get("assignees") or []}  # noqa: E731
        now, was = names(self.reader.issue(row)), names(before)
        if kind == "assignee-add" and login in now:
            return "written", ""
        if kind == "assignee-remove" and now == was - {login}:
            return "written", ""
        return "failed", "the assignees are not what the plan asked for after the call"

    # ------------------------------------------------------------ the guard of `Approved`
    def _clock_after(self, row: dict, label_time):
        """GitHub's clock; in the second of the label's event it waits, a bounded number of tries."""
        path = f"repos/{row['repository']}/issues/{row['issue']}/events?per_page=1"
        clock = self.g.read_with_date(path)[1]
        for _ in range(WAIT_TRIES):
            if label_time is None or int(clock.timestamp()) > int(
                label_time.timestamp()
            ):
                break
            self.g.sleep(WAIT_SECONDS)
            clock = self.g.read_with_date(path)[1]
        return clock

    def _prereqs(self, key: str, repo: str, found) -> list:
        """`KEY:open` or `KEY:closed` for each hard prerequisite of the story, read now."""
        if self._edges is None:
            self._edges = live.hard_edges(self.run, self.cfg, self.facts)
        repos = {r["key"]: r["repo"] for r in self.cfg["repositories"]}
        out = []
        for a, b in (e for e in self._edges if e[0] == key):
            ext = keymod.RE_EXTERNAL.fullmatch(b)
            if ext:  # no display key: the fresh blocked-by read says whether it is open
                open_now = found is None or any(
                    snapshot.blocker_repo(x or {}, repo) == ext.group(1).lower()
                    and str((x or {}).get("number")) == ext.group(2)
                    and (x or {}).get("state", "open") != "closed"
                    for x in found
                )
            else:
                prefix, n = keymod.parse_key(b)
                got = self.g.api_json(f"repos/{repos[prefix]}/issues/{n}") or {}
                open_now = got.get("state", "open") != "closed"
            out.append(f"{b}:{'open' if open_now else 'closed'}")
        return out

    def _context(self, row: dict, issue: dict) -> "ghmod.ApprovedCtx":
        """Every read the guard judges, made now (the account is read inside set_approved)."""
        cfg, key = self.cfg, row["story key"]
        repo, number = row["repository"], int(row["issue"])
        people = {p["id"]: p for p in cfg["people"]}
        data = json.loads(self.run.p("plan", "map.json").read_text(encoding="utf-8"))
        owner = people.get((data["stories"].get(key) or {}).get("owner", ""), {})
        writer = people[cfg["writer"]]
        label = (cfg.get("release") or {}).get("trigger_label", "")
        stamp = live.trigger_time(self.g, repo, number, label)
        label_time = None if stamp in ("", "unknown") else _time(stamp)
        found = snapshot.read_blocked_by(self.g, repo, number)
        field_id = ((self.facts.get("release") or {}).get("approved") or {}).get(
            "field_id", ""
        )
        return ghmod.ApprovedCtx(
            login="",
            writer_login=writer["login"],
            writer_role=writer["role"],
            writer_person=writer["id"],
            owner_person=owner.get("id", ""),
            owner_login=owner.get("login", ""),
            plan_code=state.plan_code(self.run),
            approval=self.approval,
            kind_on=bool(cfg.get("writes", {}).get("approved", True)),
            story_rows=[
                {
                    "action id": r["action id"],
                    "kind": r["kind"],
                    "blocks approved": r["blocks approved"],
                }
                for r in self.all_rows
                if r["story key"] == key and r["kind"] != "approved"
            ],
            states=dict(self.states),
            approved_value=live.approved_value(issue, self._approved_field()),
            label_time=label_time,
            clock=self._clock_after(row, label_time),
            open_blockers=[
                b for b in found or [] if (b or {}).get("state", "open") == "open"
            ],
            hard_prereqs=self._prereqs(key, repo, found),
            blocker_read="unknown" if found is None else "ok",
            assignees=[
                (a or {}).get("login", "") for a in issue.get("assignees") or []
            ],
            repo=repo,
            number=number,
            field_id=field_id,
        )

    # ------------------------------------------------------------ the other writes
    def _build(self, row: dict, cur: str):
        """(call name, args, input text), or the outcome of a row that cannot be written."""
        kind, want = row["kind"], row["desired"]
        fail = lambda why: self.note(row, "failed", before=cur, detail=why)  # noqa: E731
        self.run.p("tmp").mkdir(exist_ok=True)
        where = dict(repo=row["repository"], number=row["issue"])
        where["tmp_dir"] = self.run.p("tmp")
        build = self.g.build_write
        if kind == "board-add":
            url = f"https://github.com/{row['repository']}/issues/{row['issue']}"
            return ("board-add",) + build("board-add", url=url)
        if kind in ("assignee-add", "assignee-remove"):
            login = want if kind == "assignee-add" else row["observed before"]
            return (kind,) + build(kind, body={"assignees": [login]}, **where)
        if kind == "trigger-label":
            name = quote(want, safe="")  # a path part for the read, never agent text
            if (
                self.g.api_json_optional(f"repos/{row['repository']}/labels/{name}")
                is None
            ):
                return fail("label missing")
            return ("trigger-label",) + build(
                "trigger-label", body={"labels": [want]}, **where
            )
        item = self.reader.item_id(row["story key"])
        if not item:
            return fail("the issue is not on the board")
        if kind == "iteration":
            found = [i for i in self.project["iterations"] if i["title"] == want]
            if not found:
                return fail("iteration not on the board")
            field_id = self.project["fields"][self.cfg["iteration_field"]]["id"]
            edit = dict(field_id=field_id, iteration_id=found[0]["id"])
        else:
            name = (self.cfg.get("release") or {}).get(f"{kind}_field")
            node = self.project["fields"].get(name) or {}
            option = None if want == "None" else (node.get("options") or {}).get(want)
            if not node.get("id") or not option:  # `None` is never written
                return fail(
                    f"{kind} value {render.untrusted_title(want)} is not an option"
                )
            edit = dict(field_id=node["id"], option_id=option)
        project = self.project["id"]
        return ("item-edit",) + build(
            "item-edit", item_id=item, project_id=project, **edit
        )

    def _write(self, row: dict, cur: str) -> str:
        if row["restricted"] == "yes":
            return self.note(
                row, "restricted", before=cur, detail=f"needs {NEEDS[row['kind']]}"
            )
        before = self.reader.issue(row)
        built = self._build(row, cur)
        if isinstance(built, str):  # the row was settled while it was built
            return built
        call, args, text = built
        res = self.g.write(call, args, text, self.run.p("tmp"))
        return self._after(row, res, cur, "", before)


def project_of(g, cfg: dict, facts: dict) -> dict:
    """The Project with its field and iteration ids, refused when it is not the one intake recorded."""
    project = intake.read_project(g, cfg)
    if project["id"] != (facts.get("project") or {}).get("id"):
        msg = "the configured Project does not resolve to the Project intake recorded"
        raise ghmod.GhError("E-ITER-REPO-REFUSED", msg, 4)
    g.set_project_id(project["id"])
    return project


def approved_run(
    run: state.Run, cfg: dict, facts: dict, g, approval: dict, now
) -> dict:
    """An approved run: the Project is resolved first (a refusal writes nothing), rows taken
    out are listed, each row is attempted, and the exit follows the outcome of every action."""
    all_rows = plan_rows(run)
    keep, out = filtered(all_rows, cfg, approval)
    project = project_of(g, cfg, facts)
    line = render.fenced(approval["line"], 500)
    state.clear_from(run, 11)  # the approval stays; the wave ends again on success
    notes(run, f"\n## {state.iso(now)} approval {approval['id']}\n\nThe line: {line}\n")
    for r, why in out:
        notes(run, f"- not run: {r['action id']} {r['story key']} {r['kind']}: {why}")
    left = run.p(
        "start-left.txt"
    )  # a story with no approved row is a person's to start
    for ln in left.read_text(encoding="utf-8").splitlines() if left.is_file() else []:
        notes(run, f"- {render.untrusted_title(ln, 300)}")
    scope_log(run)
    reader = Reader(g, cfg)
    reader.board()
    applier = Applier(run, cfg, g, reader, project, facts, approval, all_rows)
    for r in keep:
        if r["kind"] not in ("blocked-by", "blocked-by-remove"):  # not written here
            applier.execute(r)
    current, last = {r["action id"] for r in all_rows}, last_rows(run)
    failed = [a for a, r in last.items() if a in current and r["outcome"] == "failed"]
    for r in last.values():  # what did not end well, with what the person needs
        if r["outcome"] in ("failed", "restricted"):
            need = r["detail"] if r["outcome"] == "failed" else NEEDS[r["kind"]]
            who = f"{r['story key']} {r['kind']} ({r['action id']})"
            notes(run, f"- {who}: {r['outcome']}: {need}")
    return {
        "rows": len(keep) + len(out),
        "run": len(keep),
        "not_run": len(out),
        "board": board_counts(run),
        "exit": 1 if failed else 0,
        "code": "E-ITER-WRITE-FAILED" if failed else "",
        "message": f"{len(failed)} action(s) failed" if failed else "",
    }
