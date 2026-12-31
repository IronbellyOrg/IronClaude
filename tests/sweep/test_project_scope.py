"""Two-project tests of the sweep project filter (issue 1103).

Project Alpha is the checkout root of the fixture (``sweep_root.root``) and project Zed is
another project on the same machine. Every Zed object carries a marker, an id or a path that
must never reach the report of an Alpha sweep, and the guard row ``scope guard`` must stay
absent whenever the collection itself kept to the project (``assert_no_guard_row``).
"""

from __future__ import annotations

import json
import os
import re
import shutil
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from superclaude.cli.sweep import commands, probes, sweep_group
from superclaude.cli.sweep.ledger import compute_counts
from tests.sweep.test_cli_contract import (
    RUN,
    RUN2,
    RUN_CURRENT,
    STEM,
    _bind,
    _canned,
    _orca_calls,
    _payload,
    _run,
    _source,
    _task_list,
    _task_list_ready,
    _worker_list,
    _worker_show,
)

RUN_Z = "run_dddddddddddd"
RUN_Z2 = "run_eeeeeeeeeeee"
D_A1, T_A1 = "ctx_a1a1a1a1a1a1", "task_a1a1a1a1a1a1"
D_A2, T_A2 = "ctx_a2a2a2a2a2a2", "task_a2a2a2a2a2a2"
D_Z, T_Z = "ctx_dddddddddddd", "task_dddddddddddd"
T_READY = "task_a0a0a0a0a0a0"
D_PATHLESS, T_PATHLESS = "ctx_b0b0b0b0b0b0", "task_b0b0b0b0b0b0"
REPO_A, REPO_Z = "repo-alpha", "repo-zed"


@pytest.fixture
def env(sweep_root, patch_orca, patch_git, monkeypatch, fixed_now):
    """The checkout stand-in of ``test_cli_contract.py``'s ``env`` (same recipe, own fixture)."""
    monkeypatch.setattr(probes, "read_orca_version", lambda: None)
    monkeypatch.delenv("ORCA_CLI_COMMAND", raising=False)
    patch_git.default = "## main\0"

    class _Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            return fixed_now

    monkeypatch.setattr(commands, "datetime", _Clock)
    root = sweep_root.root.resolve()
    return SimpleNamespace(
        sweep_root=sweep_root,
        root=root,
        sweeps=root / ".dev" / "sweeps",
        orca=patch_orca,
        git=patch_git,
        now=fixed_now,
        tmp=root.parent,
    )


# --- The two-project layout -------------------------------------------------------------


def assert_no_guard_row(payload: dict) -> None:
    """The collection kept to the project by itself: the backstop removed nothing."""
    assert [s for s in payload["sources"] if s["name"] == "scope guard"] == []


def _markdown(payload: dict) -> str:
    return Path(payload["report_path"]).read_text("utf-8")


def _linked(folder: Path, gitdir: Path) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / ".git").write_text(f"gitdir: {gitdir}\n", encoding="utf-8")
    return folder


def _worker(dispatch, task, run, folder, repo=REPO_A) -> dict:
    return {
        "dispatchId": dispatch,
        "taskId": task,
        "runId": run,
        "dispatchStatus": "dispatched",
        "resource": {"worktreeId": f"{repo}::{folder}"},
    }


def _show(dispatch, task, folder, show_path=None, waiting=False) -> dict:
    """A ``worker-show`` answer; ``waiting`` makes the row print its worktree path."""
    where = folder if show_path is None else show_path
    show = {
        "dispatch": {"id": dispatch, "taskId": task, "status": "dispatched"},
        "worker": {"dispatchId": dispatch, "worktreeId": f"x::{folder}"},
        "terminal": {"worktreePath": str(where)},
    }
    if waiting:
        show["observation"] = {"agentWait": {"kind": "question"}}
    return show


def _ps_rows(*rows: dict, truncated: bool = False) -> dict:
    data: dict = {"worktrees": list(rows)}
    if truncated:
        data["truncated"] = True
    return data


def _row_of(path: Path, repo_id: str = REPO_A, repo: str = "Alpha") -> dict:
    return {"path": str(path), "repoId": repo_id, "repo": repo}


def orca_world(env, w: SimpleNamespace, *, zed: bool = True) -> None:
    """Answer the reads of Alpha's bound Run (and of Zed's Run when ``zed``)."""
    workers = [_worker(D_A1, T_A1, RUN, w.a1)]
    ready = [{"id": T_READY, "status": "ready", "spec": "alpha ready task"}]
    shows = {D_A1: _show(D_A1, T_A1, w.a1)}
    ps = [
        _row_of(w.m),
        _row_of(w.a1),
        _row_of(w.a2, "repo-stale"),  # a stale repo id, rescued by the repo name
        _row_of(w.w / "a3", "repo-other", "Other"),  # inside W, neither id matches
    ]
    if zed:
        workers.append(_worker(D_Z, T_Z, RUN, w.z1, REPO_Z))
        ready.append({"id": T_Z, "status": "ready", "spec": "ZED-MARKER-2"})
        shows[D_Z] = _show(D_Z, T_Z, w.z1)
        ps += [
            # Rows that carry Alpha's identity but name a Zed or look-alike folder: only the
            # path test keeps them out.
            _row_of(w.link),
            _row_of(w.trap),
            _row_of(w.z1, REPO_Z, "Zed"),
        ]
        _canned(
            env,
            RUN_Z,
            workers=[_worker(D_Z, T_Z, RUN_Z, w.z1, REPO_Z)],
            shows={D_Z: _show(D_Z, T_Z, w.z1)},
            ready=[
                {"id": "task_eeeeeeeeeeee", "status": "ready", "spec": "ZED-MARKER-2"}
            ],
        )
    _canned(env, RUN, workers=workers, shows=shows, ready=ready, tasks=ready)
    env.orca.respond(("worktree", "ps", "--json"), _ps_rows(*ps))
    _bind(env)


def build(env, *, zed: bool = True) -> SimpleNamespace:
    """Alpha with two worktrees, and (when ``zed``) project Zed with its own objects."""
    sr = env.sweep_root
    m = env.root
    w_dir = m.parent / "worktrees" / m.name
    a1 = _linked(w_dir / "a1", m / ".git" / "worktrees" / "a1")
    a2 = _linked(w_dir / "a2", m / ".git" / "worktrees" / "a2")
    sr.transcript("alpha-session", (env.now - timedelta(minutes=5),), worktree=a1)
    sr.tab_entry("taba+leafa", "alpha-tab-session", a1, "term_alpha")
    z_main = env.tmp / "ws" / "Zed"
    z1 = env.tmp / "ws" / "worktrees" / "Zed" / "z1"
    trap = env.tmp / "worktrees" / "root-x"  # a sibling whose name starts like Alpha's
    link = w_dir / "link"
    if zed:
        (z_main / ".git").mkdir(parents=True)
        _linked(z1, z_main / ".git" / "worktrees" / "z1")
        _linked(trap, z_main / ".git" / "worktrees" / "root-x")
        link.symlink_to(z1)
        sr.transcript("ZED-MARKER-5", (env.now - timedelta(minutes=5),), worktree=z1)
        sr.package("ZED-MARKER-1", worktree=z1)
        sr.tab_entry("tabz+leafz", "ZED-MARKER-4", z1, "term_zed")
        env.git.respond(z1, "## zed-branch\0")
    w = SimpleNamespace(
        m=m, w=w_dir, a1=a1, a2=a2, z_main=z_main, z1=z1, trap=trap, link=link
    )
    orca_world(env, w, zed=zed)
    return w


def foreign_needles(w: SimpleNamespace) -> list[str]:
    return [
        "ZED-MARKER",
        str(w.z_main),
        str(w.z1),
        probes._project_key(w.z1),
        probes._project_key(w.trap),
        "Zed",
        REPO_Z,
        RUN_Z,
        D_Z,
        T_Z,
        "term_zed",
        "zed-branch",
    ]


def _run_at(root: Path, *args: str):
    return CliRunner().invoke(
        sweep_group, ["run", *args, "--json-version", "1", "--root", str(root)]
    )


# --- Collection reads only the project --------------------------------------------------


def test_collect_reads_no_foreign_worktree(env):
    w = build(env)

    payload = _payload(_run(env))

    admitted = {w.m, w.a1, w.a2}
    assert {c["cwd"] for c in env.git.calls} == admitted
    seen = {c["cwd"] for c in env.git.calls} | {
        c["cwd"] for c in env.git.precheck_calls
    }
    assert seen <= admitted
    assert payload["scope"]["worktrees"] == len(admitted)  # the root counts as one
    assert_no_guard_row(payload)


def test_collect_reads_no_foreign_transcript_or_contract(env, monkeypatch):
    w = build(env)
    seen: list[str] = []
    for name in ("_transcript", "_contract"):
        real = getattr(probes, name)

        def spy(path, *args, _real=real, **kwargs):
            seen.append(str(path))
            return _real(path, *args, **kwargs)

        monkeypatch.setattr(probes, name, spy)
    real_scandir = os.scandir

    def scan(path=".", *args, **kwargs):
        if "orca-tabs" not in str(path):  # the tab map is opened by design
            seen.append(str(path))
        return real_scandir(path, *args, **kwargs)

    monkeypatch.setattr(os, "scandir", scan)

    payload = _payload(_run(env))

    foreign = (str(w.z1), probes._project_key(w.z1), str(w.z_main))
    assert [s for s in seen if any(f in s for f in foreign)] == []
    assert any(probes._project_key(w.a1) in s for s in seen)  # the spy sees reads
    assert_no_guard_row(payload)


def test_bound_run_never_shows_foreign_worker(env):
    build(env)

    payload = _payload(_run(env))

    calls = _orca_calls(env)
    assert _worker_show(D_Z) not in calls
    assert _worker_show(D_A1) in calls
    ids = [r["row_id"] for r in payload["rows"]]
    assert f"orca:{D_Z}" not in ids
    assert f"orca:{T_Z}" not in ids  # the foreign worker's ready Task is no row either
    assert f"orca:{D_A1}" in ids
    assert_no_guard_row(payload)


def test_bound_run_keeps_its_ready_task_through_the_guard(env):
    build(env)

    payload = _payload(_run(env))

    assert f"orca:{T_READY}" in [r["row_id"] for r in payload["rows"]]
    assert_no_guard_row(payload)


def test_foreign_show_path_is_replaced_by_the_list_path(env):
    w = build(env)
    env.orca.respond(
        _worker_show(D_A1), _show(D_A1, T_A1, w.a1, show_path=w.z1, waiting=True)
    )

    payload = _payload(_run(env))

    text = _markdown(payload)
    dumped = json.dumps(payload)
    assert str(w.z1) not in text and str(w.z1) not in dumped
    assert f"worktree {w.a1}" in text
    assert_no_guard_row(payload)  # a replaced path is not a removed item


def test_relative_contract_is_read_through_the_admitted_path(env):
    # The show answer names a Zed folder; the brief names the report folder relatively.
    # The contract must be looked for in Alpha's own worktree, not under the foreign path.
    w = build(env)
    env.sweep_root.contract("reports/run", worktree=w.a1, worker_status="blocked")
    spec = "Do the work. --report-dir .dev/reports/run"
    task = {"id": T_A1, "status": "dispatched", "spec": spec}
    _canned(
        env,
        RUN,
        workers=[_worker(D_A1, T_A1, RUN, w.a1)],
        shows={D_A1: _show(D_A1, T_A1, w.a1, show_path=w.z1)},
        tasks=[task],
    )

    payload = _payload(_run(env))

    contract = w.a1 / ".dev" / "reports" / "run" / "return-contract.yaml"
    assert f"contract {contract} worker_status blocked" in json.dumps(payload["rows"])
    assert not [
        s for s in payload["sources"] if "outside root" in (s["unscanned"] or "")
    ]
    assert_no_guard_row(payload)


def test_symlinked_transcript_folder_of_another_project_is_not_read(env):
    w = build(env)
    projects = env.sweep_root.home / ".claude" / "projects"
    (projects / probes._project_key(w.a2)).symlink_to(
        projects / probes._project_key(w.z1)
    )

    payload = _payload(_run(env))

    row = _source(payload, f"claude project {probes._project_key(w.a2)}")
    assert row["unscanned"] == "project folder resolves elsewhere"
    assert "ZED-MARKER" not in json.dumps(payload) + _markdown(payload)
    assert_no_guard_row(payload)


def test_mixed_run_publishes_no_foreign_ready_task(env):
    build(env)

    payload = _payload(_run(env, "--run", RUN))  # tied to Alpha, but not bound

    ids = [r["row_id"] for r in payload["rows"] if r["row_id"].startswith("orca:")]
    assert ids == [f"orca:{D_A1}"]
    assert _source(payload, "orca ready Tasks")["coverage"] == "1 not shown"
    assert_no_guard_row(payload)


def test_untied_run_reads_only_worker_list(env):
    build(env)

    payload = _payload(_run(env, "--run", RUN_Z))

    calls = _orca_calls(env)
    assert calls.count(_worker_list(RUN_Z)) == 1
    assert _task_list(RUN_Z) not in calls and _task_list_ready(RUN_Z) not in calls
    assert not [a for a in calls if a[:2] == ("orchestration", "worker-show")]
    assert _source(payload, f"orca Run {RUN_Z}")["coverage"] == (
        "not tied to this project"
    )
    assert [r for r in payload["rows"] if r["row_id"].startswith("orca:")] == []
    assert_no_guard_row(payload)


def test_unknown_run_id_keeps_the_run_not_confirmed_note(env):
    build(env, zed=False)
    unknown = "run_000000000000"
    env.orca.respond(_worker_list(unknown), {"workers": []})
    env.sweep_root.transcript(
        "old-session", (env.now - timedelta(hours=8),), worktree=env.root
    )

    payload = _payload(_run(env, "--run", unknown))

    (row,) = [r for r in payload["rows"] if r["row_id"] == "transcript:old-session"]
    assert row["notes"] == ["origin unknown: Run not confirmed"]
    assert _task_list(unknown) not in _orca_calls(env)
    assert_no_guard_row(payload)


def _put_ledger(monkeypatch, tmp_path: Path, entries: list[dict]) -> None:
    path = tmp_path / "two-project-ledger.json"
    path.write_text(
        json.dumps(
            {
                "version": 1,
                "generated_at": "2026-11-08T11:30:00Z",
                "orca": {"runs_listed": 0, "worktrees_listed": 0},
                "counts": compute_counts(entries),
                "runs": entries,
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(path))


def _entry(run: str, ids: list[str] | None = None) -> dict:
    entry: dict = {"id": run, "source": "build", "reasons": ["new"]}
    if ids is not None:
        entry["live_worktree_ids"] = ids
    return entry


def test_ledger_fallback_keeps_own_runs_and_drops_foreign(env, monkeypatch, tmp_path):
    w = build(env)
    env.orca.responses.pop(RUN_CURRENT)
    env.orca.respond(RUN_CURRENT, kind="no_binding")
    _canned(
        env,
        RUN2,
        workers=[_worker(D_A2, T_A2, RUN2, w.a2)],
        shows={D_A2: _show(D_A2, T_A2, w.a2)},
    )
    # A Zed Run with no ids: it is asked about, found untied, and must leave no trace.
    _canned(
        env,
        RUN_Z2,
        workers=[
            _worker("ctx_eeeeeeeeeeee", "task_eeeeeeeeeeee", RUN_Z2, w.z1, REPO_Z)
        ],
    )
    _put_ledger(
        monkeypatch,
        tmp_path,
        [
            _entry(RUN, [f"{REPO_A}::{w.a1}"]),
            _entry(RUN_Z, [f"{REPO_Z}::{w.z1}"]),  # its ids lie outside: never asked
            _entry(RUN_Z2, []),  # no ids: judged by its workers
            _entry(RUN2, []),  # no ids: judged by its workers
        ],
    )

    payload = _payload(_run(env))

    assert RUN_Z not in str(_orca_calls(env))
    assert payload["scope"]["runs"] == [RUN, RUN2]
    text = _markdown(payload)
    header = [ln for ln in text.splitlines() if ln.startswith("Scope: Runs")]
    assert len(header) == 1
    for foreign in (RUN_Z, RUN_Z2):
        assert foreign not in header[0]
        assert foreign not in json.dumps(payload) and foreign not in text
        assert not [s for s in payload["sources"] if foreign in s["name"]]
    assert_no_guard_row(payload)


def test_own_ledger_run_without_workers_is_pruned_and_header_says_none(
    env, monkeypatch, tmp_path
):
    build(env, zed=False)
    env.orca.responses.pop(RUN_CURRENT)
    env.orca.respond(RUN_CURRENT, kind="no_binding")
    _canned(env, RUN, workers=[])
    _put_ledger(monkeypatch, tmp_path, [_entry(RUN, [])])

    payload = _payload(_run(env))

    assert payload["scope"]["runs"] == []
    assert "Scope: Runs none" in _markdown(payload)  # a documented limit
    assert not [s for s in payload["sources"] if RUN in s["name"]]
    assert payload["orca_available"] is True
    assert_no_guard_row(payload)


def test_failed_worker_list_of_ledger_run_gives_generic_row(env, monkeypatch, tmp_path):
    build(env, zed=False)
    env.orca.responses.pop(RUN_CURRENT)
    env.orca.respond(RUN_CURRENT, kind="no_binding")
    env.orca.respond(
        _worker_list(RUN), kind="unavailable", reason="orca is not running"
    )
    _put_ledger(monkeypatch, tmp_path, [_entry(RUN, [])])

    payload = _payload(_run(env))

    row = _source(payload, "orca worker-list (ledger Run)")
    assert row["coverage"] == "call failed"
    assert not [s for s in payload["sources"] if RUN in s["name"]]  # the only trace
    assert payload["orca_available"] is False
    assert_no_guard_row(payload)


def test_failed_worker_list_of_named_run_keeps_origin_note(env):
    build(env, zed=False)
    env.orca.respond(_worker_list(RUN2), kind="call_failed", reason="exit 1")
    env.sweep_root.transcript(
        "old-session", (env.now - timedelta(hours=8),), worktree=env.root
    )

    payload = _payload(_run(env, "--run", RUN2))

    (row,) = [r for r in payload["rows"] if r["row_id"] == "transcript:old-session"]
    # The failed call keeps the origin note it always had (here: the call failed).
    assert row["notes"] == ["origin unknown: Orca unavailable"]
    assert _source(payload, f"orca worker-list {RUN2}")["unscanned"] is not None
    assert_no_guard_row(payload)


def test_pathless_worker_is_foreign_and_counted(env):
    w = build(env, zed=False)
    pathless = {
        "dispatchId": D_PATHLESS,
        "taskId": T_PATHLESS,
        "runId": RUN,
        "dispatchStatus": "dispatched",
    }
    _canned(
        env,
        RUN,
        workers=[_worker(D_A1, T_A1, RUN, w.a1), pathless],
        shows={D_A1: _show(D_A1, T_A1, w.a1)},
    )

    payload = _payload(_run(env))

    assert f"orca:{D_PATHLESS}" not in [r["row_id"] for r in payload["rows"]]
    assert _worker_show(D_PATHLESS) not in _orca_calls(env)
    row = _source(payload, "orca worker rows")
    assert row["coverage"] == "1 without a worktree path"
    assert_no_guard_row(payload)


# --- Worktree admission -----------------------------------------------------------------


def test_stale_repo_id_is_rescued_by_name_and_mismatch_is_counted(env):
    w = build(env)

    payload = _payload(_run(env))

    paths = sorted(x["path"] for x in payload["worktrees"])
    assert paths == sorted(str(p) for p in (w.m, w.a1, w.a2))
    assert _source(payload, "project worktrees")["coverage"] == "1 not read"
    assert_no_guard_row(payload)


def test_root_without_listing_row_admits_by_path_and_says_so(env):
    w = build(env, zed=False)
    env.orca.respond(("worktree", "ps", "--json"), _ps_rows(_row_of(w.a1)))

    payload = _payload(_run(env))

    assert {c["cwd"] for c in env.git.calls} == {w.m, w.a1}
    row = _source(payload, "project scope")
    assert (row["coverage"], row["unscanned"]) == (
        "repo check not run",
        "root has no listing row",
    )
    assert_no_guard_row(payload)


def test_root_outside_main_and_worktree_folder_is_kept(env):
    main = env.tmp / "alpha-main"
    (main / ".git").mkdir(parents=True)
    x = _linked(env.tmp / "x", main / ".git" / "worktrees" / "x")
    env.sweep_root.transcript(
        "x-session", (env.now - timedelta(minutes=5),), worktree=x
    )
    env.sweep_root.tab_entry("tabx+leafx", "x-tab-session", x, "term_x")
    _canned(
        env,
        RUN,
        workers=[_worker(D_A1, T_A1, RUN, x)],
        shows={D_A1: _show(D_A1, T_A1, x)},
    )
    env.orca.respond(("worktree", "ps", "--json"), _ps_rows(_row_of(x)))

    payload = _payload(_run_at(x, "--run", RUN))

    assert [w["path"] for w in payload["worktrees"]] == [str(x.resolve())]
    ids = [r["row_id"] for r in payload["rows"]]
    assert f"orca:{D_A1}" in ids and "transcript:x-session" in ids
    assert _source(payload, "ccsession orca-tabs")["coverage"] == "1 entries"
    assert_no_guard_row(payload)


def test_truncated_listing_adds_scope_row(env):
    w = build(env, zed=False)
    env.orca.respond(
        ("worktree", "ps", "--json"),
        _ps_rows(_row_of(w.m), _row_of(w.a1), truncated=True),
    )

    payload = _payload(_run(env))

    rows = [s for s in payload["sources"] if s["name"] == "project scope"]
    assert [r["coverage"] for r in rows] == ["listing truncated"]
    assert_no_guard_row(payload)


def test_orca_unavailable_reads_root_and_shows_folders(env):
    w = build(env, zed=False)
    env.orca.respond(("worktree", "ps", "--json"), kind="unavailable", reason="down")

    payload = _payload(_run(env))

    assert {c["cwd"] for c in env.git.calls} == {w.m}
    text = _markdown(payload)
    assert f"Project folders: {w.m} . {w.w}" in text.splitlines()
    assert_no_guard_row(payload)


def test_unknown_identity_reads_root_only(env):
    lonely = _linked(env.tmp / "lonely", Path("/nonexistent"))
    _canned(env, RUN)
    env.orca.respond(("worktree", "ps", "--json"), _ps_rows(_row_of(lonely)))

    payload = _payload(_run_at(lonely, "--run", RUN))

    row = _source(payload, "project scope")
    assert row["coverage"] == "root only"
    assert row["unscanned"].startswith("identity unknown: ")
    header = [
        ln
        for ln in _markdown(payload).splitlines()
        if ln.startswith("Project folders:")
    ]
    assert header == [
        f"Project folders: {lonely.resolve()} only (identity unknown: "
        ".git pointer has an unexpected shape)"
    ]
    assert {c["cwd"] for c in env.git.calls} == {lonely.resolve()}
    assert_no_guard_row(payload)


def test_main_checkout_is_read_when_root_is_a_linked_worktree(env):
    w = build(env, zed=False)

    payload = _payload(_run_at(w.a1, "--run", RUN))

    assert {c["cwd"] for c in env.git.calls} == {w.m, w.a1, w.a2}
    assert_no_guard_row(payload)


def test_tab_map_filters_by_launch_dir(env):
    build(env)

    payload = _payload(_run(env))

    assert _source(payload, "ccsession orca-tabs")["coverage"] == "1 entries"
    assert_no_guard_row(payload)


# --- Nothing foreign in the output ------------------------------------------------------


def test_whole_payload_has_no_foreign_text(env):
    w = build(env)

    result = _run(env)
    payload = _payload(result)

    for text in (result.stdout, _markdown(payload)):
        for needle in foreign_needles(w):
            assert needle not in text, needle
    assert_no_guard_row(payload)


def _normal(payload: dict, text: str) -> tuple[str, str]:
    """Serialised JSON and Markdown without the report path and the clock times."""
    stable = {k: v for k, v in payload.items() if k != "report_path"}
    clock = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ")
    return (
        clock.sub("T", json.dumps(stable, sort_keys=True)),
        clock.sub("T", text.replace(payload["report_path"], "")),
    )


def test_invariance_when_foreign_objects_are_deleted(env):
    w = build(env)
    first = _payload(_run(env))
    with_zed = _normal(first, _markdown(first))

    w.link.unlink()
    shutil.rmtree(env.tmp / "ws")
    shutil.rmtree(w.trap)
    shutil.rmtree(
        env.sweep_root.home / ".claude" / "projects" / probes._project_key(w.z1)
    )
    (env.sweep_root.tabs / "tabz+leafz").unlink()
    env.orca.responses.clear()
    orca_world(env, w, zed=False)
    second = _payload(_run(env))
    without_zed = _normal(second, _markdown(second))

    assert second["report_path"] != first["report_path"]
    assert STEM in first["report_path"]
    assert with_zed == without_zed


def test_scope_guard_removes_a_leaked_item(env, monkeypatch):
    w = build(env)
    real = probes._worktree_paths

    def leaky(root, result, scope):
        paths, rows = real(root, result, scope)
        return (*paths, w.z1), rows

    monkeypatch.setattr(probes, "_worktree_paths", leaky)

    payload = _payload(_run(env))

    row = _source(payload, "scope guard")
    assert (row["coverage"], row["unscanned"]) == (
        "removed 1 items",
        "outside the project scope",
    )
    assert str(w.z1) not in json.dumps(payload["worktrees"])
    assert sorted(x["path"] for x in payload["worktrees"]) == sorted(
        str(p) for p in (w.m, w.a1, w.a2)
    )
