"""Wave 11, `apply` (design section 11): the dry run, and the refusals that stand before any write of `apply --approved <approval id>`.

`apply-plan.tsv` is read here and never rewritten. The dry run reads each row's current value from GitHub (read calls only) and writes
`apply-dry.md`. An approved run checks the approval first (each failed check is a refusal with its code, exit 4, and nothing written);
kinds the approval dropped and kinds the config switched off are taken out of the run and listed in `apply-log.md`, never journaled.
Standard library only.
"""

from __future__ import annotations

import json
import re
from dataclasses import replace
from datetime import datetime
from urllib.parse import quote

from . import (
    brief,
    closeout,
    intake,
    journal,
    live,
    qa,
    render,
    review,
    rulings,
    selection,
    snapshot,
    state,
    tables,
)
from . import gh as ghmod
from . import keys as keymod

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
    BOARD_KINDS + ISSUE_KINDS + FIELD_KINDS + ("approved",)
)  # the eight kinds this build writes; the two blocked-by kinds stay off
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
    "approved": "write access to the repository, and the writer's approver rule for it",
}
WAIT_TRIES = (
    6  # the bounded wait for the next whole second of GitHub's clock (condition b)
)
WAIT_SECONDS = 0.5


def _v(text) -> str:
    """A journal value: the real text, with any line break or tab folded into one space."""
    return snapshot.cell(text)


class Applier:
    """The rows of one approved run, one story after another: read, decide, journal an intent, write once, read back."""

    def __init__(
        self,
        run: state.Run,
        cfg: dict,
        g,
        reader: Reader,
        project: dict,
        rows: list,
        facts: dict | None = None,
        approval: dict | None = None,
        all_rows: list | None = None,
    ):
        self.facts, self.approval = facts or {}, approval
        self.all_rows = all_rows if all_rows is not None else rows
        self._edges = None
        self.run, self.cfg, self.g, self.reader, self.project = (
            run,
            cfg,
            g,
            reader,
            project,
        )
        self.states = journal.last_states(run)
        self.prior = dict(
            self.states
        )  # what earlier runs left: a row they verified is never written again
        self.ever_verified = journal.ever_verified(
            run
        )  # an approval once verified stays known, whatever a later repeat run noted
        self.ever_settled = journal.ever_settled(
            run
        )  # the same for every row: one an earlier run settled is never written again
        self.settled: set = (
            set()
        )  # actions an interrupted run left open and this run settled by reading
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
        if st == "verified":
            self.ever_verified.add(row["action id"])
        if st in ("verified", "already-correct"):
            self.ever_settled.add(row["action id"])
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
        if row["kind"] == "approved":
            return self._approve(row, issue, blocked)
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
            d == "write" and row["action id"] in self.ever_settled
        ):  # a row an earlier run settled is not written again, whatever the value is now (and whatever a later run noted)
            return self.note(
                row,
                "drift",
                before=cur,
                after=cur,
                detail="an earlier run settled this row and the value has changed since; it is not written again",
            )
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

    # ------------------------------------------------------------ the Approved row
    def _approved_field(self) -> str:
        return (self.cfg.get("release") or {}).get("approved_field", "")

    def _approve(self, row: dict, issue: dict, blocked) -> str:
        """The `approved` row of a story, last of its rows: read again when an earlier run verified it, else guarded and written once."""
        option = (self.cfg.get("release") or {}).get("approved_option", "")
        value = live.approved_value(issue, self._approved_field())
        if (
            row["action id"] in self.ever_verified
        ):  # a repeat run reads it again, never trusts it
            if value == option:
                return self.note(row, "already-correct", before=value, after=value)
            return self.note(
                row,
                "drift",
                before=value,
                after=value,
                detail="an earlier run approved this issue and the approval is not there now",
            )
        if (
            value != ""
        ):  # approved by someone since planning, or unreadable: never written over
            return self.note(
                row,
                "drift",
                before=value,
                detail="the approval cannot be read"
                if value == "unknown"
                else "the issue is already approved; the skill never writes over a set value",
            )
        if blocked:
            return self.note(row, blocked[0], detail=blocked[1])
        if row["restricted"] == "yes":
            return self.note(
                row,
                "restricted",
                before=value,
                detail=f"needs {PERMISSION['approved']}; the plan marks the writer as lacking it",
            )
        ctx = self._context(row, issue)
        refusals = ghmod.approved_refusals(replace(ctx, login=self.g.login()))
        if refusals:
            code, reason = refusals[0]
            return self.note(row, "failed", before=value, detail=f"{code}: {reason}")
        self.note(row, "intent", before=value)
        tmp = self.run.p("tmp")
        tmp.mkdir(exist_ok=True)
        try:
            res = ghmod.set_approved(self.g, ctx, tmp)
        except (
            ghmod.GhError
        ) as exc:  # the guard read the account and the conditions again and refused
            return self.note(
                row, "failed", before=value, detail=f"{exc.code}: {exc.message}"
            )
        timed_out = res.rc in (124, 125) or bool(TIMEOUT.search(res.err))
        if res.rc != 0 and not timed_out:
            if REFUSED.search(res.err):
                return self.note(
                    row,
                    "restricted",
                    before=value,
                    detail=f"needs {PERMISSION['approved']}; GitHub refused: {render.untrusted_title(res.err, 200)}",
                )
            return self.note(
                row,
                "failed",
                before=value,
                detail=f"the call failed: {render.untrusted_title(res.err, 200)}",
            )
        after = live.approved_value(
            self.reader.issue(row, fresh=True), self._approved_field()
        )
        if after == option:
            return self.note(row, "verified", before=value, after=after)
        if after == "":
            why = (
                "the call timed out and the issue is not approved"
                if timed_out
                else "the read-back shows the issue is not approved"
            )
            return self.note(row, "failed", before=value, after=after, detail=why)
        return self.note(
            row,
            "drift",
            before=value,
            after=after,
            detail="the approval read back is not the configured option",
        )

    def _story_edges(self) -> list:
        if self._edges is None:
            self._edges = live.hard_edges(self.run, self.cfg, self.facts)
        return self._edges

    def _owner(self, key: str) -> str:
        data = json.loads(self.run.p("plan", "map.json").read_text(encoding="utf-8"))
        return (data["stories"].get(key) or {}).get("owner", "")

    def _clock_after(self, row: dict, label_time):
        """GitHub's clock from a fresh events read; when it is still in the second of the label's event it waits for the next one, a bounded number of tries."""
        path = f"repos/{row['repository']}/issues/{row['issue']}/events?per_page=1"
        clock = self.g.read_with_date(path)[1]
        for _ in range(WAIT_TRIES):
            if (
                label_time is None
                or int(clock.timestamp()) - int(label_time.timestamp()) >= 1
            ):
                break
            self.g.sleep(WAIT_SECONDS)
            clock = self.g.read_with_date(path)[1]
        return clock

    def _context(self, row: dict, issue: dict) -> "ghmod.ApprovedCtx":
        """Every read the guard judges, made now: the account is read again inside set_approved."""
        cfg, key = self.cfg, row["story key"]
        repo, number = row["repository"], int(row["issue"])
        people = {p["id"]: p for p in cfg["people"]}
        writer = people[cfg["writer"]]
        owner = people.get(self._owner(key), {})
        label = (cfg.get("release") or {}).get("trigger_label", "")
        stamp = live.trigger_time(self.g, repo, number, label)
        label_time = None if stamp in ("", "unknown") else _time(stamp)
        clock = self._clock_after(row, label_time)
        found = snapshot.read_blocked_by(self.g, repo, number)
        repos = {r["key"]: r["repo"] for r in cfg["repositories"]}
        prereqs = []
        for a, b in self._story_edges():
            if a == key:
                external = keymod.RE_EXTERNAL.fullmatch(b)
                if external:
                    # a blocker in a repository the team file does not list has no display key: the fresh blocked-by read of this
                    # story says whether it is still open (an unreadable list counts as open)
                    state_now = (
                        "open"
                        if found is None
                        or any(
                            snapshot.blocker_repo(blk or {}, repo)
                            == external.group(1).lower()
                            and str((blk or {}).get("number")) == external.group(2)
                            and (blk or {}).get("state", "open") != "closed"
                            for blk in found
                        )
                        else "closed"
                    )
                else:
                    prefix, n = keymod.parse_key(b)
                    state_now = (
                        self.g.api_json(f"repos/{repos[prefix]}/issues/{n}") or {}
                    ).get("state", "open")
                prereqs.append(f"{b}:{'open' if state_now != 'closed' else 'closed'}")
        release = (self.facts.get("release") or {}).get("approved") or {}
        return ghmod.ApprovedCtx(
            login="",
            writer_login=writer["login"],
            writer_role=writer["role"],
            writer_person=writer["id"],
            owner_person=owner.get("id", ""),
            owner_login=owner.get("login", ""),
            plan_hash=state.plan_hash(self.run),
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
            clock=clock,
            approver_rule=str(
                (
                    (self.facts.get("repositories") or {}).get(keymod.parse_key(key)[0])
                    or {}
                ).get("approver_rule", "")
            ),
            open_blockers=[]
            if found is None
            else [b for b in found if (b or {}).get("state", "open") == "open"],
            hard_prereqs=prereqs,
            blocker_read="unknown" if found is None else "ok",
            assignees=[
                (a or {}).get("login", "") for a in issue.get("assignees") or []
            ],
            repo=repo,
            number=number,
            field_id=release.get("field_id", ""),
        )

    def resume(self, rows: list) -> None:
        """Settle each action whose last journal row is `intent` by reading its value: the planned one is `verified`, a third one is `drift`;
        the plan-time value means the write did not happen, so the row stays open and is attempted again in its order."""
        by_id = {r["action id"]: r for r in rows}
        for aid in journal.open_intents(self.run):
            row = by_id.get(aid)
            if row is None:
                continue
            try:
                issue = self.reader.issue(row, fresh=True)
                if is_closed(issue):
                    continue  # the row is decided in its order: closed issues are skipped there
                cur = self.reader.current(row, fresh=True)
                done = cur == row["desired"] or self._set_rule(row, issue)
                d = "already-correct" if done else decide(row, cur)
            except (ghmod.GhError, snapshot.SnapshotError):
                continue  # unreadable now: the row is attempted in its order, which reads it again
            if done:
                self.note(
                    row,
                    "verified",
                    after=cur,
                    detail="settled after an interrupted run: the value is the planned one",
                )
            elif d == "drift":
                self.note(
                    row,
                    "drift",
                    before=cur,
                    after=cur,
                    detail="settled after an interrupted run: the value is neither the plan-time nor the planned one",
                )
            else:
                continue
            self.settled.add(aid)

    @staticmethod
    def _set_rule(row: dict, issue: dict) -> bool:
        """The set rule for assignees: the login is in the set (add) or gone from it (remove)."""
        now = {(a or {}).get("login", "").lower() for a in issue.get("assignees") or []}
        if row["kind"] == "assignee-add":
            return row["desired"].lower() in now
        if row["kind"] == "assignee-remove":
            return row["observed before"].lower() not in now
        return False

    def approved_here(self, row: dict) -> bool:
        """The journal holds this story's own `approved` action as `verified` in any of its rows: a watcher piece may be read again and never written."""
        done = self.approved_ids.get(row["story key"])
        return (
            bool(done) and row["kind"] in WATCHER_PIECES and done in self.ever_verified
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


WHO = {  # who can make a write the account was refused
    "board-add": "an owner of the organization, or a member the Project grants write access",
    "iteration": "an owner of the organization, or a member the Project grants write access",
    "pipeline": "an owner of the organization, or a member the Project grants write access",
    "status": "an owner of the organization, or a member the Project grants write access",
}
RESTRICTED = "restricted-writes.md"


def write_restricted(run: state.Run, now: datetime) -> None:
    """`restricted-writes.md`: one line for each action whose last journal state is `restricted`, with the permission it needs, the refusal seen
    and who can make the write. Only `apply` writes it, at the end of every approved run; the text from GitHub goes through `render.untrusted_title`."""
    final = journal.last_states(run)
    lines = [
        f"# Restricted writes, run {run.id}",
        "",
        f"Written at {state.iso(now)}: what the writer's account could not do, and who can.",
        "",
    ]
    seen = {}
    for r in journal.rows(run):
        if final.get(r["action id"]) == "restricted":
            seen[r["action id"]] = r  # the last row of the action is its restricted row
    if not seen:
        lines.append("No row was restricted.")
    for aid, r in seen.items():
        need = PERMISSION.get(r["kind"], "write access")
        who = WHO.get(r["kind"], "a collaborator with write access to the repository")
        refusal = (
            r["detail"].partition("; ")[2]
            if r["detail"].startswith("needs ")
            else r["detail"]
        )
        lines.append(
            f"- {r['story key']} {r['kind']} ({aid}): needs {need}; refusal seen: {render.untrusted_title(refusal, 200) or 'none'}; who can make the write: {who}"
        )
    run.p(RESTRICTED).write_text("\n".join(lines) + "\n", encoding="utf-8")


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


def start_left(run: state.Run) -> list:
    """The lines `plan-writes` recorded for the stories it planned no `approved` row for ("<key>: start left to a person: <reason>")."""
    done = [
        r
        for r in state.receipts(run)
        if r["verb"] == "plan-writes" and r["status"] == "ok"
    ]
    return list(done[-1]["extra"].get("start_left", [])) if done else []


def count_rule(
    run: state.Run,
    cfg: dict,
    facts: dict,
    reader: Reader,
    all_rows: list,
    approval: dict,
) -> list:
    """The read-back count rule (REQ 7.8), per target iteration: the planned stories whose board Iteration now equals their target must be the
    planned stories minus those with a `skipped-closed` row, an `iteration` row that is `restricted` or `left-alone`, or no iteration row because
    the approval dropped the kind or the config switched it off. A story's target is the run's iteration, or the title of its `move` ruling.
    Each subtraction is listed by key in `apply-log.md`. Returns the problems (empty when it adds up)."""
    default = (facts.get("iteration") or {}).get("title", "")
    targets = {k: default for k in {r["story key"] for r in all_rows}}
    targets.update(
        {
            k: t
            for k, t in selection.iteration_moves(
                rulings.read_effective(run), cfg
            ).items()
            if k in targets
        }
    )
    states = journal.last_states(run)
    off = set(filter(None, (approval or {}).get("without", "").split(",")))
    off |= {k for k, v in (cfg.get("writes") or {}).items() if not v}
    board, _fields = reader.board(fresh=True)
    problems = []
    for target in sorted(set(targets.values())):
        stories = sorted(
            (k for k, t in targets.items() if t == target), key=keymod.parse_key
        )
        expected, listed = [], []
        for key in stories:
            mine = [r for r in all_rows if r["story key"] == key]
            it = next((r for r in mine if r["kind"] == "iteration"), None)
            why = None
            if any(states.get(r["action id"]) == "skipped-closed" for r in mine):
                why = "it has a skipped-closed row"
            elif "iteration" in off or it is None:
                why = "its iteration kind was dropped by the approval or switched off"
            elif states.get(it["action id"]) == "restricted":
                why = "its iteration row is restricted"
            elif states.get(it["action id"]) == "left-alone":
                why = "its iteration row is left alone (a carried-over story keeps its old Iteration)"
            if why:
                listed.append(f"- count rule: {key} is not counted: {why}")
            else:
                expected.append(key)
        at_target = [
            k for k in expected if (board.get(k) or {}).get("iteration") == target
        ]
        name = render.untrusted_title(target)
        log(
            run,
            f"- count rule: {len(at_target)} of {len(expected)} counted stories are in {name} ({len(stories)} planned)",
        )
        for ln in listed:
            log(run, ln)
        problems += [
            f"{k} is not in {name} on the board" for k in expected if k not in at_target
        ]
    return problems


def verdict(run: state.Run, problems: list, current: set | None = None) -> tuple:
    """(exit code, error code, message): 0 when every action ends well and the counts add up; 1 with E-ITER-WRITE-DRIFT or E-ITER-WRITE-FAILED otherwise.
    `current` is the action ids of the plan this run applies: the journal keeps the actions of every earlier plan (a rebuilt map gives new ids),
    and those are history that nothing executes or settles, so they do not count."""
    final = {
        a: s
        for a, s in journal.last_states(run).items()
        if current is None or a in current
    }
    failed = sorted(a for a, s in final.items() if s in ("failed", "intent"))
    drifted = sorted(a for a, s in final.items() if s == "drift")
    if failed or problems:
        why = []
        if failed:
            why.append(f"{len(failed)} action(s) failed or are unsettled")
        if drifted:
            why.append(f"{len(drifted)} drifted")
        why += problems
        return 1, "E-ITER-WRITE-FAILED", "; ".join(why)
    if drifted:
        return (
            1,
            "E-ITER-WRITE-DRIFT",
            f"{len(drifted)} action(s) found a value that changed since planning",
        )
    return 0, "", ""


def approved_run(
    run: state.Run, cfg: dict, facts: dict, g, approval: dict, now: datetime
) -> dict:
    """An approved run: the Project is resolved first (a refusal writes nothing), rows taken out are listed, then each row is attempted,
    the count rule is applied and the exit code follows from the last journal state of every action."""
    all_rows = plan_rows(run)
    keep, out = filtered(all_rows, cfg, approval)
    project = project_of(g, cfg, facts)
    log(
        run,
        f"\n## {state.iso(now)} approval {approval['id']}\n\n"
        f"The approver's line: {render.fenced(approval['line'], 500)}\n",
    )
    for r, why in out:
        log(run, f"- not run: {r['action id']} {r['story key']} {r['kind']}: {why}")
    for line in start_left(
        run
    ):  # a story with no approved row is a person's to start, never a failure
        log(run, f"- {render.untrusted_title(line, 300)}")
    reader = Reader(g, cfg)
    reader.board()
    applier = Applier(run, cfg, g, reader, project, keep, facts, approval, all_rows)
    applier.resume(keep)
    for r in keep:
        if r["action id"] in applier.settled:
            continue
        if r["kind"] in EXECUTED:
            applier.execute(r)
        else:
            log(
                run,
                f"- not attempted: {r['action id']} {r['story key']} {r['kind']}: this version does not write it",
            )
    problems = count_rule(run, cfg, facts, reader, all_rows, approval)
    write_restricted(run, now)
    code, error, message = verdict(run, problems, {r["action id"] for r in all_rows})
    return {
        "rows": len(keep) + len(out),
        "run": len(keep),
        "not_run": len(out),
        "counts": applier.counts,
        "board": closeout.board_counts(run),
        "exit": code,
        "code": error,
        "message": message,
    }
