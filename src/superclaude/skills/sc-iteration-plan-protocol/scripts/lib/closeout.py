"""Wave 13 and the `status` verb (design section 12): the end checks, where a run resumes, what waits on a person, the status report and the
result block of nine keys that every stop and every `status` prints last. Standard library only.

The block never names an agent or a model. A usage stop and `E-ITER-NOT-A-PERSON-SESSION` print no block.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from types import SimpleNamespace

from . import gh as ghmod
from . import (
    journal,
    live,
    planrecord,
    render,
    review,
    rulings,
    selection,
    snapshot,
    state,
    tables,
)
from . import keys as keymod

TEMPLATES = state.SKILL_BASE / "templates" / "build"
BLOCK_KEYS = (
    "run",
    "wave",
    "outcome",
    "plan",
    "board",
    "published",
    "escalations",
    "stop",
    "next",
)
OUTCOMES = ("complete", "partial", "stopped")
NO_BLOCK = ("E-ITER-NOT-A-PERSON-SESSION", "E-ITER-USAGE")
BOARD_KEYS = ("written", "unchanged", "closed", "restricted", "mismatches")
# apply-journal.tsv state -> board count; `left-alone` is never written, unchanged or a mismatch, so it counts nowhere
JOURNAL_COUNT = {
    "verified": "written",
    "already-correct": "unchanged",
    "skipped-closed": "closed",
    "restricted": "restricted",
    "drift": "mismatches",
    "failed": "mismatches",
}
PROJECT_KINDS = (
    "board-add",
    "iteration",
    "pipeline",
    "status",
)  # the writes that need access to the Project
CLICKUP_LINE = "ClickUp: not called (not built in this version)"
NEXT_UNBUILT = "install a later increment of the skill, then resume this run"


with open(state.SKILL_BASE / "data" / "error-codes.json", encoding="utf-8") as _fh:
    CODES = {c["code"]: c for c in json.load(_fh)["codes"]}
WAIT_CODES = tuple(
    code for code, entry in CODES.items() if entry["exit"] == 5
)  # the waits that carry a code: they print no block


def prints_block(code: str | None) -> bool:
    """Every stop prints the block, last and once, except a usage stop, a session that is not a person's and a wait (a wait ends in one DECISION NEEDED line)."""
    return code not in NO_BLOCK and code not in WAIT_CODES


def wait_line(code: str) -> str:
    entry = CODES.get(code, {})
    return f"DECISION NEEDED: {code} waits for a person ({entry.get('when', 'see the error table')}): {entry.get('effect', 'wait for the approver')}."


# ---------------------------------------------------------------- what the run holds
def held_waves(run: state.Run) -> dict:
    """{wave: its end check holds}; a check that cannot read its files does not hold."""
    out = {}
    for w in state.WAVES:
        try:
            out[w] = bool(state.ENDS[w](run))
        except (state.StateError, tables.TablesError, OSError, ValueError, KeyError):
            out[w] = False
    return out


def last_wave(held: dict) -> int | None:
    """The last wave reached: the end checks of every wave up to it hold (a later wave that holds on its own, by an unbuilt line, does not count)."""
    last = None
    for w in state.WAVES:
        if not held[w]:
            break
        last = w
    return last


def unbuilt_waves(run: state.Run) -> list:
    return [w for w in state.UNBUILT_WAVES if state.has_unbuilt_line(run, w)]


def plan_code_or_none(run: state.Run) -> str | None:
    return state.plan_code(run) if run.p("plan", "map.json").is_file() else None


def published(run: state.Run) -> str | None:
    folder = run.p("publish")
    subs = (
        sorted(p.name for p in folder.iterdir() if p.is_dir())
        if folder.is_dir()
        else []
    )
    return f"publish/{subs[0]}" if subs else None


def board_counts(run: state.Run) -> dict:
    """The five counts of the apply journal, from the last state of each action: written, unchanged, closed, restricted and mismatches.
    A row `left-alone` or `intent` counts nowhere."""
    counts = dict.fromkeys(BOARD_KEYS, 0)
    for st in journal.last_states(
        run
    ).values():  # the last row of an action is its state
        if st in JOURNAL_COUNT:
            counts[JOURNAL_COUNT[st]] += 1
    return counts


def stop_of(run: state.Run, forced: str | None = None) -> str | None:
    if forced:
        return forced
    stopped = state.load_state(run).get("stopped")
    return stopped["code"] if stopped else None


def skipped_by_the_watcher(run: state.Run) -> list:
    """The stories of the section "Would be skipped by the watcher" of `ready-check.md`, as (story key, the rest of its line). The section
    "Start left to a person" is never read: those stories are not failures (design section 11.1)."""
    p = run.p("ready-check.md")
    if not p.is_file():
        return []
    out, inside = [], False
    for ln in p.read_text(encoding="utf-8").splitlines():
        if ln.startswith("## "):
            inside = ln[3:] == "Would be skipped by the watcher"
        elif inside and ln.startswith("- "):
            key, _, rest = ln[2:].partition(": ")
            out.append((key, rest))
    return out


def write_items(run: state.Run) -> list:
    """What the writes leave for a person, each with its one next step: a failed action (the story and why), a drifted one (the piece and the
    value now), a restricted one (who can make the write), each story the watcher would skip, and the board counts when any is not clean."""
    out: list = []
    rows = journal.last_rows(run)
    again = "run `apply --approved` again with the same approval id"
    for aid, r in rows.items():
        st, key, kind = r["state"], r.get("story key", "?"), r.get("kind", "row")
        detail = render.untrusted_title(r.get("detail", ""), 200)
        if st == "failed":
            action = f"fix what the reason names, then {again}"
            out.append(
                (
                    f"{key} {kind}: failed ({detail or 'no reason recorded'}): {action}.",
                    action,
                )
            )
        elif st == "intent":
            action = f"{again}: it reads the value first and settles the row"
            out.append(
                (
                    f"{key} {kind}: interrupted, its call was never settled: {action}.",
                    action,
                )
            )
        elif st == "drift":
            now = render.untrusted_title(
                r.get("observed after") or r.get("observed before") or "not set", 100
            )
            action = f"look at {key} on the board, decide it by hand, then {again}"
            out.append(
                (
                    f"{key} {kind}: drift, the value is now {now} and not the planned one: {action}.",
                    action,
                )
            )
        elif st == "restricted":
            who = (
                "an owner of the organization, or a member the Project grants write access"
                if kind in PROJECT_KINDS
                else "a collaborator with write access to the repository"
            )
            action = (
                f"ask {who} to make the write by hand (restricted-writes.md names who)"
            )
            out.append(
                (
                    f"{key} {kind}: the writer's account may not make this write: {action}.",
                    action,
                )
            )
    for key, rest in skipped_by_the_watcher(run):
        action = "make the change the skip word names, then run `ready-check` again"
        out.append(
            (
                f"{key}: the watcher would skip it ({render.untrusted_title(rest, 200)}): {action}.",
                action,
            )
        )
    counts = board_counts(run)
    if any(counts[k] for k in ("closed", "restricted", "mismatches")):
        action = "read apply-log.md and restricted-writes.md for each row"
        said = ", ".join(f"{k} {counts[k]}" for k in BOARD_KEYS)
        out.append((f"board counts: {said}: {action}.", action))
    return out


def escalations(run: state.Run, held: dict) -> list:
    """[(one sentence "<item>: <why it waits and the one next step>", the next action)] in the order a person meets them."""
    out: list = []
    wave, reason = state.next_wave(run)
    code = plan_code_or_none(run)
    if wave is not None and wave not in state.UNBUILT_WAVES:
        if wave == 10:
            action = "run `brief`, read it, then record the approver's exact line with `ruling approve`"
            out.append(
                (
                    f"approval: the approver has not answered plan code {code or 'none yet'}: {action}.",
                    action,
                )
            )
        else:
            action = f"run the verbs of wave {wave} and check again with `status`"
            out.append((f"wave {wave} has not ended ({reason}): {action}.", action))
    rows = review.blocking_rows(run) if run.p("qa").is_dir() else []
    if rows:
        names = ", ".join(f"{r['target']}:{r['lid']}" for r in rows)
        action = f"fix {names} with rulings and a rebuild, then run a new review round"
        out.append(
            (
                f"review rows {names} count as missing, safety or data-loss and are not resolved: {action}.",
                action,
            )
        )
    out += write_items(run)
    for n in unbuilt_waves(run):
        out.append(
            (
                f"wave {n} is not built: this version of the skill ends before it, so it waits for a later increment: {NEXT_UNBUILT}.",
                NEXT_UNBUILT,
            )
        )
    return out


def outcome_of(stop: str | None, items: list) -> str:
    return "stopped" if stop else ("partial" if items else "complete")


def values_for(run: state.Run | None, stop: str | None = None) -> dict:
    """The nine values of the block for a run (or for a stop before any run)."""
    if run is None:
        return {
            "run": None,
            "wave": None,
            "outcome": "stopped",
            "plan": None,
            "board": dict.fromkeys(BOARD_KEYS, 0),
            "published": None,
            "escalations": [],
            "stop": stop,
            "next": "fix the cause the message names, then run the command again",
        }
    held = held_waves(run)
    stop = stop_of(run, stop)
    items = [] if stop else escalations(run, held)
    nxt = None
    if stop:
        nxt = (
            "reinstall the skill if a file changed, then start a new run with intake"
            if stop == "E-ITER-OVERWRITE-REFUSED"
            else "fix the cause the message names, then resume"
        )
    elif items:
        nxt = next((a for t, a in items if a != NEXT_UNBUILT), items[0][1])
    return {
        "run": run.id,
        "wave": last_wave(held),
        "outcome": outcome_of(stop, items),
        "plan": plan_code_or_none(run),
        "board": board_counts(run),
        "published": published(run),
        "escalations": [t for t, _ in items],
        "stop": stop,
        "next": nxt,
    }


# ---------------------------------------------------------------- the block
def scalar(value) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    return json.dumps(str(value), ensure_ascii=False)


def render_block(values: dict) -> str:
    """The nine keys, in order, rendered from templates/build/result.md; no wide dash and no bare issue number leaves it."""
    tpl = (TEMPLATES / "result.md").read_text(encoding="utf-8")
    board = "{" + ", ".join(f"{k}: {int(values['board'][k])}" for k in BOARD_KEYS) + "}"
    fields = {
        "RUN": scalar(values["run"]),
        "WAVE": scalar(values["wave"]),
        "OUTCOME": values["outcome"],
        "PLAN": scalar(values["plan"]),
        "BOARD": board,
        "PUBLISHED": scalar(values["published"]),
        "ESCALATIONS": "[" + ", ".join(scalar(e) for e in values["escalations"]) + "]",
        "STOP": scalar(values["stop"]),
        "NEXT": scalar(values["next"]),
    }
    for k, v in fields.items():
        tpl = tpl.replace("{{%s}}" % k, v)
    return render.check_text(clean(tpl))


def clean(text: str) -> str:
    """Owner-facing text: no wide dash, no `#123`, no `PR 123` outside a full reference."""
    text = text.replace(render.EM_DASH, "-").replace(render.EN_DASH, "-")
    text = re.sub(r"(?<![A-Za-z0-9._/-])#(\d+)", r"number \1", text)
    return re.sub(r"(?<!/)\bPR (\d+)", r"pull request \1", text)


# ---------------------------------------------------------------- the status report
def end_check_table(run: state.Run, held: dict) -> str:
    rows = [
        [
            w,
            "yes" if held[w] else "no",
            "not built in this version" if state.has_unbuilt_line(run, w) else "",
        ]
        for w in state.WAVES
    ]
    return planrecord.table(["Wave", "End check holds", "Note"], rows)


def review_lines(run: state.Run) -> str:
    if not run.p("qa").is_dir():
        return "No review round has been prepared."
    out = []
    for target in review.TARGETS:
        info = review.loop_state(run, target)
        out.append(
            f"{target}: {review.status_word(run, target)}, {info['rounds']} rounds, open rows that count as missing, safety or data-loss: "
            f"{', '.join(b['lid'] for b in info['blocking']) or 'none'}"
        )
    return planrecord.bullets(out)


def approval_lines(run: state.Run) -> str:
    p = run.p("approvals.tsv")
    rows = tables.read(p) if p.is_file() else []
    current = [r for r in rows if r["plan_hash"] == state.plan_hash(run)]
    if not rows:
        return "No approval is recorded."
    if current:
        return f"Approved by {current[-1]['approver']} on {current[-1]['time']} for plan code {current[-1]['plan_code']}, which is the plan code now."
    return f"The last approval is for plan code {rows[-1]['plan_code']}; the plan code now is {state.plan_code(run)}, so it no longer matches."


def live_text(run: state.Run, cfg: dict | None, facts: dict | None, stamp: str) -> str:
    """One fresh read of GitHub against the plan; a read that cannot run says so and the report is still written."""
    if cfg is None or not run.p("keys.tsv").is_file() or live.missing_plan_files(run):
        return "No live read: the plan files it compares with are not built yet."
    try:
        got = live.read(run, cfg, facts, ghmod.Gh(cfg), stamp)
        baseline = live.previous_projection(run)
        keys = [r["key"] for r in got["rows"]]
        lines = live.drift(
            baseline if baseline is not None else live.snapshot_projection(run, keys),
            got["rows"],
            got["new_issues"],
            frozenset(selection.iteration_moves(rulings.read_effective(run), cfg)),
            skip=live.lacked_columns(run),
        )
        # a drift that no rebuild of the map and no ruling has answered is still a difference, as `live` reports it
        lines = live.with_unanswered(lines, live.unanswered_drift(run))
    except (
        ghmod.GhError,
        snapshot.SnapshotError,
        tables.TablesError,
        keymod.KeysError,
        OSError,
        KeyError,
        ValueError,
    ) as exc:
        return f"The live read failed: {getattr(exc, 'message', None) or exc}"
    return (
        f"{len(keys)} stories read now; {len(lines)} differences from what the plan stands on.\n\n"
        + planrecord.bullets(lines)
    )


def status_text(
    run: state.Run,
    cfg: dict | None,
    facts: dict | None,
    values: dict,
    held: dict,
    stamp: str,
    read_at: str,
) -> str:
    wave, reason = state.next_wave(run)
    where = (
        "Nothing is left to resume."
        if wave is None
        else f"Resume at wave {wave} ({reason})."
    )
    tpl = (TEMPLATES / "status.md").read_text(encoding="utf-8")
    shown = {
        "RUN_ID": run.id,
        "READ_AT": read_at,
        "OUTCOME": values["outcome"],
        "WHERE": where,
        "CHECKS": end_check_table(run, held),
        "REVIEWS": review_lines(run),
        "APPROVAL": approval_lines(run),
        "LIVE": live_text(run, cfg, facts, stamp),
        "ESCALATIONS": planrecord.bullets(values["escalations"]),
    }
    for k, v in shown.items():
        tpl = tpl.replace("{{%s}}" % k, v)
    text = clean(tpl)
    try:
        shim = SimpleNamespace(
            cfg=cfg,
            keys={r["key"]: r for r in tables.read(run.p("keys.tsv"))}
            if run.p("keys.tsv").is_file()
            else {},
        )
        return planrecord.finish(shim, text) if cfg else render.check_text(text)
    except render.RenderError as exc:
        return clean(text) + f"\n\n(owner-facing check: {exc.message})\n"


def new_status_path(run: state.Run, now) -> tuple[Path, str]:
    """`status/<stamp>.md`, one new file per call: a second call in the same second takes the next number."""
    folder = run.p("status")
    folder.mkdir(exist_ok=True)
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    n, name = 1, stamp
    while (folder / f"{name}.md").exists():
        n += 1
        name = f"{stamp}-{n}"
    return folder / f"{name}.md", name


# ---------------------------------------------------------------- closing the run
def check_lock(run: state.Run, session: str) -> None:
    """Another session's lock refuses `status --final` (E-ITER-RUN-LOCKED, exit 4), before any file of the close is written."""
    holder = state.lock_holder(run)
    if (
        holder is not None
        and holder["session"] != session
        and not state.load_state(run).get("stopped")
    ):
        raise state.StateError(
            "E-ITER-RUN-LOCKED",
            "another session holds this run; resume with --take-over",
            4,
        )


def close(run: state.Run, session: str) -> None:
    """`status --final`: the ClickUp line (once), then the record's first line last, then the lock. The caller writes `result.md` before and after."""
    holder = state.lock_holder(run)
    if holder is None:
        return
    check_lock(run, session)
    if not any(ln.startswith("ClickUp:") for ln in state.record_text(run).split("\n")):
        state.append_record(run, CLICKUP_LINE)
    text = state.record_text(run)
    head, sep, rest = text.partition("\n")
    if head != "Status: complete":
        run.p("record.md").write_text("Status: complete" + sep + rest, encoding="utf-8")
    state.release_lock(run)


def parse_block(text: str) -> dict:
    """The nine keys of the last yaml block of a text (a small reader for the block this module writes, used by tests and the contract)."""
    blocks = re.findall(r"```yaml\n(.*?)```", text, re.S)
    if not blocks:
        raise ValueError("no yaml block")
    lines = blocks[-1].splitlines()
    if lines[0] != "iteration_plan_return:":
        raise ValueError("the block needs the single root key")
    out = {}
    for ln in lines[1:]:
        k, _, v = ln.strip().partition(": ")
        out[k] = v
    return out
