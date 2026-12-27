"""The row fixture of the lifecycle matrix: a private project, environment, shims and runner.

Every case gets its own ``Row`` under ``tmp_path``. The project is a linked checkout (the
sweep scope is ``{root, main, <main.parent>/worktrees/<main.name>}``, so a plain ``git init``
checkout would put its siblings outside the scope). The child environment is built from
scratch, never copied from the pytest process, and every write destination lies under the
case's ``tmp_path``; the selected source tree and the interpreter are read-only inputs.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.asks import store as ask_store
from superclaude.cli.sweep.ledger import compute_counts, iso_utc
from tests.asks.test_run_discovery import LEGACY_ROW, orca_row  # only these two names
from tests.lifecycle import jobs

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
LAUNCHER = HERE / "launch_superclaude.py"
FAKE_ORCA = HERE / "fake_orca.py"
FIXTURES = REPO / "tests" / "sweep" / "fixtures"
ORIGIN_URL = "https://github.com/IronbellyOrg/IronClaude.git"
PROC_TIMEOUT_S = 20
CASE_TIMEOUT_S = 60
EVIDENCE_ENV = "LIFECYCLE_EVIDENCE_DIR"

# Fixed Run ids: P is the project Run, Q another Run, X a Run of another project.
P, Q, X = "run_0123456789ab", "run_ffffffffffff", "run_111111111111"
SUBJECT = "Ask relay"  # `relay.SUBJECT`; the oracles check what was sent, not the tree's constant


def _captured(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


# `orchestration run-current` with no binding: the captured reply, verbatim.
NO_BINDING = _captured("captured-run-current.json")["stdout"]


def bound_reply(run_id: str) -> str:
    """SYNTHESIZED, not captured: no bound `run-current` capture exists.

    The sweep takes one text holding exactly one Run id as the binding (`probes.py:336-345`).
    """
    return f"Run {run_id} is bound to this terminal.\n"


@dataclass(frozen=True)
class ShimSpec:
    shim_id: str
    folder: str = "bin"


@dataclass(frozen=True)
class Proc:
    returncode: int
    stdout: str
    stderr: str


@dataclass(frozen=True)
class LedgerRun:
    """One Run of the Run ledger. ``tied`` puts its worker inside the project; ``outside_scope``
    makes the ledger entry name only worktrees outside the project scope."""

    id: str
    tied: bool = True
    outside_scope: bool = False


@dataclass(frozen=True)
class AskSpec:
    """One open ask in a transcript under ``where``: own, sibling, foreign or lookalike."""

    name: str
    where: str = "own"
    question: str = "Merge pull request 12 into integration?"


ASK_OWN = AskSpec("own")  # an open ask in the checkout's own project folder
# The names s-foreign, s-look and s-h are read by the evaluation runner (its defect signatures).
ASK_SIB = AskSpec("sib", "sibling", "Sibling checkout: rebase the branch?")
ASK_FOREIGN = AskSpec("foreign", "foreign", "Foreign project: deploy the release?")
ASK_LOOK = AskSpec("look", "lookalike", "Look-alike project: drop the table?")
ASK_H_ID = "ask1:s-h:rec:u-h#0"  # a pending ledger row of another Run (X), never in a transcript

DEFAULT_RUN_LIST = (
    LEGACY_ROW,
    orca_row(P, "COORD-IronClaude: relay"),
    orca_row(X, "COORD-Other: relay"),
)


@dataclass(frozen=True)
class World:
    """What one case starts from. ``run_list`` is a tuple of rows, or one raw reply (a dict
    with ``stdout`` and optionally ``exit``) for the unreadable cases."""

    run_current: tuple = (NO_BINDING,)
    run_list: tuple | dict = DEFAULT_RUN_LIST
    ledger_runs: tuple = ()
    ledger_present: bool = False
    asks: tuple = ()
    seeded_asks: tuple = ()
    shims: tuple = (ShimSpec("head", "bin"),)
    src: Path | None = None


def _inside(path: str, root: str) -> bool:
    return path == root or path.startswith(root + os.sep)


class Row:
    """One case: layout, environment, process runner and receipt reader."""

    def __init__(
        self,
        row_id: str,
        tmp_path: Path,
        shims: tuple[ShimSpec, ...] = (ShimSpec("head", "bin"),),
        src: Path | None = None,
        overrides: dict[str, str] | None = None,
    ) -> None:
        self.row_id = row_id
        self.root = Path(tmp_path).resolve()
        self.src = Path(src) if src else jobs.selected_src()
        self.proc_timeout = PROC_TIMEOUT_S
        self.elapsed = 0.0
        self.procs: list[tuple[list[str], Proc]] = []
        self.baseline: dict[str, bytes | None] = {}
        r = self.root
        self.main = r / "proj" / "IronClaude"
        self.checkout = r / "proj" / "worktrees" / "IronClaude" / "issue-1"
        self.sibling = self.checkout.parent / "issue-2"
        self.foreign = r / "other" / "worktrees" / "OtherProject" / "issue-5"
        self.lookalike = r / "other" / "worktrees" / "IronClaude-tools" / "issue-5"
        self.home, self.state = r / "home", r / "state"
        self.receipts = r / "receipts"
        self.state_file = self.receipts / "state.json"
        self.receipt_file = self.receipts / "receipt.jsonl"
        self.ask_ledger = self.state / "asks.json"
        self.run_ledger = self.state / "run-ledger.json"
        for folder in (self.home, self.state, self.receipts, r / "bin", r / "bin-old"):
            folder.mkdir(parents=True, exist_ok=True)
        self._build_layout()
        self._build_shims(shims)
        folders = []
        for spec in shims:
            if spec.folder not in folders:
                folders.append(spec.folder)
        if "bin" not in folders:
            folders.append("bin")
        self.env = {
            "PATH": os.pathsep.join(str(r / f) for f in folders),
            "HOME": str(self.home),
            "XDG_STATE_HOME": str(self.state),
            "SUPERCLAUDE_ASK_LEDGER": str(self.ask_ledger),
            "SUPERCLAUDE_RUN_LEDGER": str(self.run_ledger),
            "ORCA_CLI_COMMAND": str(r / "bin" / "orca"),
            "GIT_CONFIG_GLOBAL": str(r / "gitconfig-empty"),
            "GIT_CONFIG_NOSYSTEM": "1",
            "PYTHONDONTWRITEBYTECODE": "1",
            "LC_ALL": "C.UTF-8",
            "FAKE_ORCA_STATE": str(self.state_file),
            "LIFECYCLE_RECEIPT": str(self.receipt_file),
            "LIFECYCLE_SUPERCLAUDE_SRC": str(self.src),
            **(overrides or {}),
        }
        self._check_environment()

    # --- layout -----------------------------------------------------------------------------

    def _git(self, *args: str) -> None:
        env = {
            "PATH": str(Path(shutil.which("git") or "git").parent),
            "HOME": str(self.home),
            "GIT_CONFIG_GLOBAL": str(self.root / "gitconfig-empty"),
            "GIT_CONFIG_NOSYSTEM": "1",
            "LC_ALL": "C.UTF-8",
        }
        subprocess.run(["git", *args], env=env, check=True, capture_output=True)

    def _build_layout(self) -> None:
        (self.root / "gitconfig-empty").write_text("", encoding="utf-8")
        self._git("init", "-q", "-b", "main", "--template=", str(self.main))
        self._git("-C", str(self.main), "remote", "add", "origin", ORIGIN_URL)
        admin = self.main / ".git" / "worktrees" / "issue-1"
        admin.mkdir(parents=True)
        (admin / "HEAD").write_text("ref: refs/heads/main\n", encoding="utf-8")
        (admin / "commondir").write_text("../..\n", encoding="utf-8")
        (admin / "gitdir").write_text(f"{self.checkout}/.git\n", encoding="utf-8")
        for folder in (self.checkout, self.sibling, self.foreign, self.lookalike):
            folder.mkdir(parents=True)
        (self.checkout / ".git").write_text(f"gitdir: {admin}\n", encoding="utf-8")

    def _build_shims(self, shims: tuple[ShimSpec, ...]) -> None:
        launcher = (
            f'#!/bin/sh\nexec "{sys.executable}" -B "{LAUNCHER}" --shim-id %s "$@"\n'
        )
        for spec in shims:
            self._shim(self.root / spec.folder / "superclaude", launcher % spec.shim_id)
        self._shim(
            self.root / "bin" / "orca",
            f'#!/bin/sh\nexec "{sys.executable}" -B "{FAKE_ORCA}" "$@"\n',
        )
        for tool in ("git", "sh"):
            link = self.root / "bin" / tool
            if not link.exists():
                link.symlink_to(shutil.which(tool) or tool)

    @staticmethod
    def _shim(path: Path, text: str) -> None:
        path.write_text(text, encoding="utf-8")
        path.chmod(0o755)

    def _check_environment(self) -> None:
        root = str(self.root)
        for key, value in self.env.items():
            if key == "LIFECYCLE_SUPERCLAUDE_SRC":
                assert Path(value).is_dir(), f"{self.row_id}: {key} is not a directory"
            elif key == "PATH":
                for part in value.split(os.pathsep):
                    assert _inside(part, root), (
                        f"{self.row_id}: PATH part {part} outside"
                    )
            elif value.startswith("/"):
                assert _inside(value, root), f"{self.row_id}: {key}={value} outside"

    # --- running ----------------------------------------------------------------------------

    def configure(self, state: dict) -> None:
        self.state_file.write_text(json.dumps(state), encoding="utf-8")

    def run(self, argv_or_command, shell: bool = False) -> Proc:
        """Run one command in the checkout with the row environment; kill it on a timeout."""
        argv = argv_or_command
        if isinstance(argv, str):
            argv = ["/bin/sh", "-c", argv] if shell else shlex.split(argv)
        Path(str(self.state_file) + ".counters").unlink(missing_ok=True)
        started = time.monotonic()
        child = subprocess.Popen(
            argv,
            cwd=self.checkout,
            env=self.env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            start_new_session=True,
        )
        try:
            out, err = child.communicate(timeout=self.proc_timeout)
        except subprocess.TimeoutExpired:
            os.killpg(child.pid, signal.SIGKILL)
            child.communicate()
            pytest.fail(f"{self.explain()}\nkilled after {self.proc_timeout} s: {argv}")
        self.elapsed += time.monotonic() - started
        proc = Proc(child.returncode, out, err)
        self.procs.append((list(argv), proc))
        if self.elapsed > CASE_TIMEOUT_S:
            pytest.fail(f"{self.explain()}\ncase over {CASE_TIMEOUT_S} s")
        return proc

    def run_explicit(self, verb: str, run_id: str) -> Proc:
        """The one place ``--run`` is passed to ``asks relay``: the control case only."""
        return self.run(["superclaude", "asks", "relay", verb, "--run", run_id])

    def run_job(self, which: str) -> Proc:
        """Run one command of the shipped job: ``precheck`` or ``prompt`` (from ``jobs``)."""
        job = jobs.ASK_RELAY
        if which == "precheck":
            return self.run(job.precheck)  # argv through shlex.split
        return self.run(job.prompt_command, shell=True)  # through /bin/sh -c

    # --- the world --------------------------------------------------------------------------

    def place(self, where: str) -> Path:
        return {
            "own": self.checkout,
            "sibling": self.sibling,
            "foreign": self.foreign,
            "lookalike": self.lookalike,
        }[where]

    def apply(self, world: World) -> None:
        """Write the fake Orca state, the transcripts and the ledgers of ``world``."""
        runs = {P, Q, X} | {lr.id for lr in world.ledger_runs}
        replies: dict[str, dict] = {
            "worktree ps --json": reply_of(worktree_ps(self)),
            "terminal list --json --limit 10000": reply_of(
                {
                    "ok": True,
                    "result": {
                        "terminals": [],
                        "totalCount": 0,
                        "truncated": False,
                        "hostScope": {"hostIds": ["local"]},
                    },
                }
            ),
        }
        for run in sorted(runs):
            mine = [lr for lr in world.ledger_runs if lr.id == run]
            replies.update(sweep_replies(run, worker_rows(self, mine)))
            replies.update(worker_shows(self, mine))
        self.configure(
            {
                "run_current": [
                    r if isinstance(r, dict) else {"stdout": r}
                    for r in world.run_current
                ],
                "run_list": (
                    world.run_list
                    if isinstance(world.run_list, dict)
                    else {
                        "stdout": json.dumps(
                            {"ok": True, "result": {"runs": list(world.run_list)}}
                        )
                    }
                ),
                "replies": replies,
            }
        )
        for spec in world.asks:
            transcript(self, spec)
        if world.ledger_present:
            write_run_ledger(self, world.ledger_runs)
        if world.seeded_asks:
            seed_ask_ledger(self, world.seeded_asks)
        self.baseline = self.ledger_bytes()

    def ledger_bytes(self) -> dict[str, bytes | None]:
        return {
            p.name: p.read_bytes() if p.exists() else None
            for p in (self.ask_ledger, self.run_ledger)
        }

    def lock_sidecars(self) -> list[str]:
        return sorted(p.name for p in self.state.iterdir() if p.suffix == ".lock")

    # --- receipts ---------------------------------------------------------------------------

    def receipt(self) -> list[dict]:
        if not self.receipt_file.exists():
            return []
        lines = self.receipt_file.read_text(encoding="utf-8").splitlines()
        return [json.loads(line) for line in lines]

    def sends(self) -> list[dict]:
        """Every accepted ``orchestration send`` the fake Orca saw."""
        return [
            r
            for r in self.receipt()
            if r.get("kind") == "orca" and r["argv"][:2] == ["orchestration", "send"]
        ]

    def sweeps(self) -> list[dict]:
        """Every ``superclaude sweep run`` the launcher started."""
        return [
            r
            for r in self.receipt()
            if r.get("kind") == "superclaude" and r["argv"][:2] == ["sweep", "run"]
        ]

    def sweep_results(self) -> list[dict]:
        return [r for r in self.receipt() if r.get("kind") == "sweep-result"]

    def explain(self) -> str:
        tail = "\n".join(json.dumps(line) for line in self.receipt()[-12:])
        return f"[{self.row_id}] receipt tail:\n{tail}"

    def check_receipts(self) -> None:
        """Teardown check, run for every case: nothing escaped and nothing was rejected."""
        root = str(self.root)
        sources = [(line, line.get("kind")) for line in self.receipt()]
        for ledger in (self.ask_ledger, self.run_ledger):
            if ledger.exists():
                sources.append(
                    (json.loads(ledger.read_text(encoding="utf-8")), "ledger")
                )
        for found, kind in sources:
            for key, value in _strings(found):
                if key == "module_file":
                    assert _inside(value, str(self.src)), f"{self.explain()}\n{value}"
                elif value.startswith("/"):
                    assert _inside(value, root), (
                        f"{self.explain()}\noutside root: {value}"
                    )
        rejected = [
            r for r in self.receipt() if str(r.get("why", "")).startswith("rejected")
        ]
        assert not rejected, f"{self.explain()}\nrejected fake calls: {rejected}"


def _strings(node, key=""):
    if isinstance(node, dict):
        for k, v in node.items():
            yield from _strings(v, k)
    elif isinstance(node, list):
        for v in node:
            yield from _strings(v, key)
    elif isinstance(node, str):
        yield key, node


# --- builders ---------------------------------------------------------------------------------


def reply_of(envelope: dict) -> dict:
    return {"stdout": json.dumps(envelope)}


def _envelope(name: str, **result) -> dict:
    """A captured reply envelope of ``tests/sweep/fixtures`` with some result fields replaced."""
    captured = _captured(name)
    return {
        "id": captured["id"],
        "ok": True,
        "result": {**captured["result"], **result},
    }


def ask_id_of(spec: AskSpec) -> str:
    return f"ask1:s-{spec.name}:rec:u-{spec.name}#0"


def transcript(row: Row, spec: AskSpec) -> str:
    """Write one open ask (an assistant record with a marker line) and return its ask id."""
    folder = (
        row.home
        / ".claude"
        / "projects"
        / re.sub(r"[^A-Za-z0-9]", "-", str(row.place(spec.where).resolve()))
    )
    folder.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc) - timedelta(minutes=5)
    # The record shape of tests/paid/test_harness.py:164-170 (that module is skipped as a whole).
    record = {
        "type": "assistant",
        "uuid": f"u-{spec.name}",
        "sessionId": f"s-{spec.name}",  # a record needs this and a timestamp to be readable
        "timestamp": stamp.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
        "message": {
            "content": [
                {
                    "type": "text",
                    "text": f"The work is done.\n\nDECISION NEEDED: {spec.question}\n- A: Yes\n- B: No",
                }
            ]
        },
    }
    (folder / f"s-{spec.name}.jsonl").write_text(
        json.dumps(record) + "\n", encoding="utf-8"
    )
    return ask_id_of(spec)


def write_run_ledger(row: Row, ledger_runs: tuple[LedgerRun, ...]) -> None:
    """The Run ledger the sweep reads: ``tests/sweep/test_ledger_input.py:83-103``, same shape."""
    entries = []
    for lr in ledger_runs:
        entry: dict = {"id": lr.id, "source": "build", "reasons": ["new"]}
        if lr.outside_scope:
            entry["live_worktree_ids"] = [f"repo-1::{row.foreign}"]
        entries.append(entry)
    row.run_ledger.write_text(
        json.dumps(
            {
                "version": 1,
                "generated_at": iso_utc(datetime.now(timezone.utc)),
                "orca": {"runs_listed": 0, "worktrees_listed": 0},
                "counts": compute_counts(entries),
                "runs": entries,
            }
        ),
        encoding="utf-8",
    )


def seeded_ask(
    ask_id: str,
    run_id: str | None = None,
    question: str = "A seeded question?",
    delivery: str = "open",
) -> dict:
    """One pending row of the ask ledger (a row of another Run's backlog, for example)."""
    stamp = iso_utc(datetime.now(timezone.utc) - timedelta(hours=1))
    ask = {"kind": "marker", "question": question, "options": []}
    return {
        "ask_id": ask_id,
        **ask,
        "row_id": None,
        "payload_hash": ask_store.payload_hash(ask),
        "first_seen": stamp,
        "last_seen": stamp,
        "run_id": run_id,
        "delivery": delivery,
        "resolution": "pending",
    }


def seed_ask_ledger(row: Row, rows: tuple[dict, ...]) -> None:
    row.ask_ledger.write_text(
        json.dumps({"version": 1, "asks": {r["ask_id"]: r for r in rows}}),
        encoding="utf-8",
    )


def worker_rows(row: Row, ledger_runs: list[LedgerRun]) -> list[dict]:
    """One ``worker-list`` row per ledger Run, so the tie rule (``probes.py:1496``, ``1514-1525``)
    keeps a tied Run and drops one whose worker works outside the project."""
    return [
        {
            "dispatchId": f"ctx_{lr.id[4:]}",
            "taskId": f"task_{lr.id[4:]}",
            "runId": lr.id,
            "dispatchStatus": "completed",
            "resource": {
                "worktreeId": f"repo-1::{row.checkout if lr.tied else row.foreign}"
            },
        }
        for lr in ledger_runs
    ]


def worker_shows(row: Row, ledger_runs: list[LedgerRun]) -> dict[str, dict]:
    """The ``worker-show`` the sweep makes for each worker row (a missing reply is a rejected
    call). It is the captured ``captured-worker-show-1.json`` with the ids and the worktree
    path of the row substituted, so every join inside it still holds."""
    text = (FIXTURES / "captured-worker-show-1.json").read_text(encoding="utf-8")
    captured = json.loads(text)
    old = {
        captured["result"]["dispatch"]["id"]: None,
        captured["result"]["dispatch"]["runId"]: None,
        captured["result"]["dispatch"]["taskId"]: None,
        "/home/user/workspaces/worktrees/IronClaude/issue-504": None,
    }
    replies = {}
    for lr in ledger_runs:
        new = [
            f"ctx_{lr.id[4:]}",
            lr.id,
            f"task_{lr.id[4:]}",
            str(row.checkout if lr.tied else row.foreign),
        ]
        body = text
        for before, after in zip(old, new):
            body = body.replace(before, after)
        replies[f"orchestration worker-show --dispatch {new[0]} --json --full"] = {
            "stdout": json.dumps(json.loads(body))
        }
    return replies


def worktree_ps(row: Row) -> dict:
    """The ``worktree ps`` envelope: the main checkout, the checkout, its sibling and two
    folders of other projects (the sweep reads worktrees host-wide)."""
    paths = [row.main, row.checkout, row.sibling, row.foreign, row.lookalike]
    rows = [
        {"path": str(p), "worktreeId": f"repo-1::{p}", "displayName": p.name}
        for p in paths
    ]
    return _envelope(
        "captured-worktree-ps.json",
        worktrees=rows,
        totalCount=len(rows),
        truncated=False,
    )


def sweep_replies(run: str, workers: list[dict]) -> dict[str, dict]:
    """The three reads of one Run, keyed as the fake Orca keys ``replies`` (argv joined)."""
    n = len(workers)
    listing = _envelope(
        "captured-worker-list.json",
        workers=workers,
        counts={"completed": n},
        page={"limit": 100, "total": n, "hasMore": False, "nextCursor": None},
        scope={"run": run, "source": "flag"},
    )
    none = {"runId": run, "tasks": [], "count": 0}
    return {
        f"orchestration worker-list --run {run} --json": reply_of(listing),
        f"orchestration task-list --ready --run {run} --json": reply_of(
            _envelope("captured-task-list-ready.json", **none)
        ),
        f"orchestration task-list --run {run} --json": reply_of(
            _envelope("captured-task-list.json", **none)
        ),
    }


# --- oracles: written once, used by every row; they check meaning, never full sentences -------


def _ensure(row: Row, ok: object, message: str) -> None:
    if not ok:
        raise AssertionError(f"{row.explain()}\n{message}")


def _summary(row: Row, send: Proc) -> dict:
    try:
        summary = json.loads(send.stdout)
    except ValueError:
        summary = None
    _ensure(row, isinstance(summary, dict), f"--send printed no JSON: {send.stdout!r}")
    return summary


def deliver(row: Row, check: Proc, send: Proc, run_id: str, ask_ids: list[str]) -> None:
    """DELIVER: every expected ask reaches the Run's coordinator exactly once."""
    results = row.sweep_results()
    _ensure(row, results, "no sweep-result receipt: the sweep child never ran")
    missing = sorted(set(ask_ids) - set(results[-1].get("ask_ids", [])))
    _ensure(row, not missing, f"the sweep did not surface {missing}")
    _ensure(
        row,
        check.returncode == 0 and check.stdout == "",
        f"--check: want exit 0 and no stdout, got {check.returncode} {check.stdout!r}",
    )
    summary = _summary(row, send)
    _ensure(
        row,
        send.returncode == 0 and summary.get("scan") == "complete",
        f"--send: want exit 0 and scan complete, got {send.returncode} {summary}",
    )
    _ensure(
        row,
        sorted(summary.get("relayed", [])) == sorted(ask_ids)
        and summary.get("failed") == [],
        f"--send: relayed {summary.get('relayed')} failed {summary.get('failed')}, want {ask_ids}",
    )
    sends = row.sends()
    _ensure(row, len(sends) == len(ask_ids), f"{len(sends)} sends, want {len(ask_ids)}")
    heads = ["orchestration", "send", "--to", f"run:{run_id}", "--type", "status"]
    bodies = []
    for call in sends:
        argv = call["argv"]
        _ensure(
            row,
            argv[:6] == heads and argv[6:8] == ["--subject", SUBJECT],
            f"a send went to the wrong place: {argv[:8]}",
        )
        bodies.append(argv[argv.index("--body") + 1].splitlines()[0])
    _ensure(
        row,
        sorted(bodies) == sorted(f"[ASK-RELAY] {a}" for a in ask_ids),
        f"send bodies {bodies} do not name {ask_ids}",
    )
    stored = json.loads(row.ask_ledger.read_text(encoding="utf-8"))["asks"]
    for ask in ask_ids:
        state = stored.get(ask, {}).get("delivery")
        _ensure(row, state == "delivered", f"ledger delivery of {ask} is {state!r}")


def stop(
    row: Row, check: Proc, send: Proc, kind: str, ids: tuple[str, ...] = ()
) -> None:
    """STOP(kind): no Run is chosen, so nothing is scanned, sent or written."""
    _ensure(
        row,
        check.returncode == 0 and check.stdout == "" and check.stderr.strip(),
        f"--check: want exit 0, no stdout, a stderr reason; got {check.returncode} "
        f"{check.stdout!r} {check.stderr!r}",
    )
    summary = _summary(row, send)
    shape = {k: summary.get(k) for k in ("scan", "relayed", "failed", "skipped")}
    _ensure(
        row,
        send.returncode == 1
        and shape == {"scan": "failed", "relayed": [], "failed": [], "skipped": []},
        f"--send: want exit 1 and a failed scan, got {send.returncode} {summary}",
    )
    reason = str(summary.get("reason", ""))
    if kind == "missing":
        wanted = ["COORD-IronClaude", "pass --run <id> to choose the Run"]
    elif kind == "ambiguous":
        wanted = [f"{len(ids)} Runs have", *ids, "pass --run <id> to choose one"]
    else:  # kind "reason": ``ids`` holds the texts the reason must contain
        wanted = list(ids)
    _ensure(row, all(w in reason for w in wanted), f"reason {reason!r} lacks {wanted}")
    if kind == "ambiguous":
        spots = [reason.index(i) for i in ids]
        _ensure(row, spots == sorted(spots), f"ids not in producer order: {reason!r}")
    stale = "no single Run to send to"
    _ensure(row, stale not in reason + check.stderr, f"stale reason text: {stale}")
    _ensure(
        row,
        not row.sweeps() and not row.sends(),
        "a sweep or a send ran with no Run chosen",
    )
    _ensure(row, row.ledger_bytes() == row.baseline, "a ledger changed")
    _ensure(row, not row.lock_sidecars(), f"lock sidecars: {row.lock_sidecars()}")


def idle(row: Row, check: Proc, send: Proc, sends_before: int = 0) -> None:
    """IDLE: a complete scan found nothing new, so nothing is sent."""
    _ensure(row, check.returncode == 1, f"--check: want exit 1, got {check.returncode}")
    summary = _summary(row, send)
    _ensure(
        row,
        send.returncode == 0
        and summary.get("scan") == "complete"
        and summary.get("relayed") == [],
        f"--send: want exit 0, complete, nothing relayed; got {send.returncode} {summary}",
    )
    _ensure(row, len(row.sends()) == sends_before, "a send ran on an idle scan")


# --- evidence ---------------------------------------------------------------------------------


def save_evidence(nodeid: str, rows: list[Row]) -> None:
    """With ``LIFECYCLE_EVIDENCE_DIR`` set, copy each row's receipts and process outputs to
    ``<dir>/<test node id>/``; with it unset, copy nothing."""
    base = os.environ.get(EVIDENCE_ENV)
    if not base:
        return
    safe = re.sub(r"[^A-Za-z0-9_.-]", "_", nodeid)
    for n, made in enumerate(rows):
        dest = Path(base) / safe / (str(n) if len(rows) > 1 else "")
        shutil.copytree(made.receipts, dest / "receipts", dirs_exist_ok=True)
        for i, (argv, proc) in enumerate(made.procs):
            entry = {"argv": argv, "exit": proc.returncode}
            entry.update(stdout=proc.stdout, stderr=proc.stderr)
            (dest / f"proc-{i}.json").write_text(json.dumps(entry), encoding="utf-8")


def teardown_rows(nodeid: str, rows: list[Row]) -> None:
    """What the ``make_row`` fixture runs after every case: keep the evidence, then check it."""
    try:
        for made in rows:
            made.check_receipts()
    finally:
        save_evidence(nodeid, rows)


@pytest.fixture(scope="module", autouse=True)
def _real_sweeps_untouched():
    folder = REPO / ".dev" / "sweeps"
    before = sorted(p.name for p in folder.iterdir()) if folder.is_dir() else []
    yield
    after = sorted(p.name for p in folder.iterdir()) if folder.is_dir() else []
    assert after == before, (
        f"the real checkout's .dev/sweeps changed: {set(after) ^ set(before)}"
    )


@pytest.fixture
def make_row(request, tmp_path):
    rows: list[Row] = []

    def factory(world: World | None = None, **kwargs) -> Row:
        world = world or World()
        kwargs.setdefault("shims", world.shims)
        kwargs.setdefault("src", world.src)
        made = Row(request.node.name, tmp_path, **kwargs)
        made.apply(world)
        rows.append(made)
        return made

    yield factory
    teardown_rows(request.node.nodeid, rows)


@pytest.fixture
def row(make_row):
    return make_row()
