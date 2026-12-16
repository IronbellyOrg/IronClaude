"""``coordinator-standing owned``: which worktrees of the project have a worker under the Run (issue 1399).

A measured, read-only report. It attaches nothing, restarts nothing and never gates ``decide``. The coordinator
rules decide which listed worktrees get a new agent; no existing agent or terminal is attached to a Run.

The Run is found the way the ask relay finds it: the Run bound to this terminal (``probes.bind_run``), and only
when none is bound the one project Run (``relay.discover_project_run``). With neither giving exactly one Run the
report says ``unknown`` and guesses nothing. The report then reads ``orchestration worker-list`` for that Run and
``worktree list`` through a checked runner that admits only the argv of ``OWNED_ORCA``. ``bind_run`` and
``discover_project_run`` keep the policies of their own callers (the sweep's and the ask net's read policies).
"""

from __future__ import annotations

import json
import subprocess
from pathlib import PurePosixPath

from superclaude.cli.asks import relay
from superclaude.cli.asks.policy import checked_runner
from superclaude.cli.engine.allowlist import Policy
from superclaude.cli.engine.orca import orca_runner
from superclaude.cli.sweep import probes

SCHEMA = "coordinator-standing-owned/1"
NO_BINDING_PREFIX = "no Run bound"
PAGE_LIMIT = 100
MAX_PAGES = 50
LIMIT_NOTE = (
    "Measured report only: the coordinator rules decide which listed worktrees get a new agent, "
    "and no existing agent or terminal is attached to a Run."
)

# The Orca argv this report runs, and no other.
OWNED_ORCA = Policy(
    (
        ("worktree", "list", "--json"),
        (
            "orchestration",
            "worker-list",
            "--run",
            "<run>",
            "--json",
            "--limit",
            "<limit>",
        ),
        (
            *("orchestration", "worker-list", "--run", "<run>", "--json"),
            *("--limit", "<limit>", "--cursor", "<cursor>"),
        ),
    ),
    {
        "<run>": probes.RUN_ID_RE,
        "<limit>": probes.LIMIT_RE,
        "<cursor>": probes.CURSOR_RE,
    },
)
owned_runner = checked_runner(OWNED_ORCA, lambda: orca_runner)


class OwnedFailure(Exception):
    """An Orca read of the report failed; the message says which and why."""


def resolve_run() -> tuple[str | None, str]:
    """``(run id, how)``; ``(None, reason)`` when the Run cannot be named without guessing."""
    try:
        return probes.bind_run(probes.Budget()), "bound to this terminal"
    except probes.BindingError as exc:
        if not str(exc).startswith(NO_BINDING_PREFIX):
            return None, str(exc)
    found = relay.discover_project_run()
    if found.kind == "found" and found.run_id:
        return found.run_id, "the one project Run"
    return None, found.message or f"project Run lookup: {found.kind}"


def _call(runner, args: list[str]) -> dict:
    shown = "orca " + " ".join(args[:3])
    try:
        code, out = runner(args)
    except FileNotFoundError:
        raise OwnedFailure("the Orca CLI was not found") from None
    except subprocess.TimeoutExpired:
        raise OwnedFailure(f"`{shown}` timed out") from None
    except OSError as exc:
        raise OwnedFailure(f"`{shown}` did not run ({type(exc).__name__})") from None
    if code != 0:
        raise OwnedFailure(f"`{shown}` exited {code}")
    try:
        data = json.loads(out)
    except ValueError:
        raise OwnedFailure(f"`{shown}` did not return JSON") from None
    result = data.get("result") if isinstance(data, dict) else None
    if (
        not isinstance(data, dict)
        or data.get("ok") is not True
        or not isinstance(result, dict)
    ):
        raise OwnedFailure(f"`{shown}` did not return an ok reply")
    return result


def read_workers(runner, run_id: str) -> list[dict]:
    """Every worker row of the Run, paging ``worker-list`` by ``result.page``."""
    workers: list[dict] = []
    seen: set[str] = set()
    cursor: str | None = None
    for _ in range(MAX_PAGES):
        args = [
            "orchestration",
            "worker-list",
            "--run",
            run_id,
            "--json",
            "--limit",
            str(PAGE_LIMIT),
        ]
        if cursor is not None:
            args += ["--cursor", cursor]
        result = _call(runner, args)
        rows = result.get("workers")
        if not isinstance(rows, list):
            raise OwnedFailure(
                "`orca orchestration worker-list` returned no workers list"
            )
        workers += [r for r in rows if isinstance(r, dict)]
        page = result.get("page")
        if not (isinstance(page, dict) and page.get("hasMore") is True):
            return workers
        cursor = page.get("nextCursor")
        if not isinstance(cursor, str) or cursor in seen:
            raise OwnedFailure(
                "`orca orchestration worker-list` repeated or lost its cursor"
            )
        seen.add(cursor)
    raise OwnedFailure("`orca orchestration worker-list` needed too many pages")


def read_worktrees(runner) -> list[dict]:
    result = _call(runner, ["worktree", "list", "--json"])
    rows = result.get("worktrees")
    if not isinstance(rows, list):
        raise OwnedFailure("`orca worktree list` returned no worktrees list")
    if result.get("truncated") is True:
        raise OwnedFailure(
            "`orca worktree list` was cut short, so the report would be incomplete"
        )
    return [r for r in rows if isinstance(r, dict)]


def project_worktrees(rows: list[dict], repo: str) -> list[dict]:
    """The worktrees of the project ``repo``: rows of the repo id that its main checkout, or its folder, names."""
    ids: set[str] = set()
    for row in rows:
        path = row.get("path")
        if not isinstance(path, str) or not isinstance(row.get("repoId"), str):
            continue
        p = PurePosixPath(path)
        if (
            row.get("isMainWorktree") is True and p.name == repo
        ) or p.parent.name == repo:
            ids.add(row["repoId"])
    return [
        r
        for r in rows
        if r.get("repoId") in ids
        and isinstance(r.get("id"), str)
        and isinstance(r.get("path"), str)
        and r.get("isArchived") is not True
        and r.get("isBare") is not True
    ]


def worker_worktree_ids(workers: list[dict]) -> dict[str, int]:
    """``resource.worktreeId`` of each worker row, with the number of workers on it.

    A released worker stays in the list and keeps its worktree id, but it no longer owns the worktree:
    it is not counted, so a worktree that has only released workers is ``not_under_run``.
    """
    counts: dict[str, int] = {}
    for worker in workers:
        resource = worker.get("resource")
        wid = resource.get("worktreeId") if isinstance(resource, dict) else None
        released = worker.get("terminalState") == "released" or (
            isinstance(resource, dict) and resource.get("ownershipState") == "released"
        )
        if isinstance(wid, str) and not released:
            counts[wid] = counts.get(wid, 0) + 1
    return counts


def _entry(row: dict, workers: int) -> dict:
    return {
        "id": row["id"],
        "path": row["path"],
        "name": row.get("displayName"),
        "branch": row.get("branch"),
        "main": row.get("isMainWorktree") is True,
        "coordinator": row["path"].endswith("/Coordinator"),
        "workers": workers,
    }


def build_report(repo: str, resolve=None, runner=None) -> dict:
    """The report object. Raises ``OwnedFailure`` when an Orca read fails; never an empty report for that.

    ``resolve`` and ``runner`` default to this module's ``resolve_run`` and ``owned_runner``, looked up at call
    time so a test that patches them lands.
    """
    runner = runner or owned_runner
    run_id, how = (resolve or resolve_run)()
    report: dict = {"schema": SCHEMA, "repo": repo, "limit": LIMIT_NOTE}
    if run_id is None:
        return {
            **report,
            "run": "unknown",
            "reason": how,
            "under_run": None,
            "not_under_run": None,
        }
    counts = worker_worktree_ids(read_workers(runner, run_id))
    rows = project_worktrees(read_worktrees(runner), repo)
    under = [_entry(r, counts[r["id"]]) for r in rows if r["id"] in counts]
    others = [_entry(r, 0) for r in rows if r["id"] not in counts]
    return {
        **report,
        "run": run_id,
        "found": how,
        "under_run": under,
        "not_under_run": others,
    }
