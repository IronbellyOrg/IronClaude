"""Fake engine modules for the worker tests (issue 1210).

The worker loads a module by ``"fake_modules:M_<behavior>"`` and a spec by
``"fake_modules:S_<behavior>"``; the tests put this folder on ``PYTHONPATH`` of the child process.
Every fake writes its process id to ``<state_dir>/pid`` first, so a test can find the worker.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import time
from pathlib import Path

from superclaude.cli.engine.contract import (
    Allowlist,
    ModuleContext,
    ModuleOutput,
    ModuleSpec,
    call_timeout,
    remaining_s,
)

BEHAVIORS = (
    "ok",
    "not_ok",
    "raises",
    "degraded",
    "hang",
    "prints",
    "caps",
    "torn_latest",
    "sleepy",
    "slow_raise",
    "raw_reason",
    "where",
    "spawns",
    "tools",
    "runs",
    "runs_control",
    "orca_where",
    "reports",
)
HANG_S = 600.0
CASE_ENV = "SC1330_CASE"  # the test names the case of the `runs` behavior here


def _attempt(ctx: ModuleContext, case: str) -> None:
    """Try one way a relative name or startup file in the checkout could run (issue 1330).

    Writes ``<state_dir>/runs.json``: the case, whether it was attempted, the outcome (a return
    code or an exception class name), the working folder, the root and the resolved Orca path.
    """
    from superclaude.cli.engine.orca import orca_binary_path, orca_runner

    argv = ["sc1330probe"]
    kw: dict = {"stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
    if case in ("relative_executable", "control"):
        argv = ["bin/sc1330probe"]
    if case == "control":
        kw["cwd"] = ctx.root  # the module's own choice: the plant must be live
    elif case == "module_built_path":
        kw["env"] = {**os.environ, "PATH": "bin"}  # built after the controller cleaned
    elif case == "bash_env":
        argv = ["bash", "-c", ":"]
    elif case == "node_options":
        argv = ["node", "-e", "0"]
    attempted, outcome = True, None
    if argv[0] in ("bash", "node") and shutil.which(argv[0]) is None:
        attempted, outcome = False, "missing"
    else:
        try:
            if case == "relative_orca_command":
                outcome = orca_runner(["x"])[0]
            else:
                outcome = subprocess.run(argv, check=False, **kw).returncode
        except OSError as exc:
            outcome = type(exc).__name__
    record = {
        "case": case,
        "attempted": attempted,
        "outcome": outcome,
        "cwd": os.getcwd(),
        "root": str(ctx.root),
        "orca": orca_binary_path(),
    }
    (Path(ctx.state_dir) / "runs.json").write_text(json.dumps(record))


class Fake:
    def __init__(self, behavior: str) -> None:
        self.behavior = behavior

    def gather(self, ctx: ModuleContext):
        (Path(ctx.state_dir) / "pid").write_text(str(os.getpid()))
        b = self.behavior
        if b == "hang":
            time.sleep(HANG_S)
        elif b == "spawns":
            # a module's own child (Orca, Git), which a bare os._exit leaves running
            child = subprocess.Popen(["sleep", str(HANG_S)])
            (Path(ctx.state_dir) / "child_pid").write_text(str(child.pid))
            child.wait()
        elif b == "sleepy":
            time.sleep(1.5)
        elif b == "prints":
            print("raw module text on stdout")
            os.write(1, b"")  # a direct write of nothing: the worker stdout stays empty
        elif b == "raises":
            raise RuntimeError("secret raw text from the module")
        elif b == "slow_raise":
            time.sleep(0.6)
            raise RuntimeError("late")
        elif b == "torn_latest":
            latest = Path(ctx.root) / ".dev" / "sweeps" / "latest.json"
            latest.parent.mkdir(parents=True, exist_ok=True)
            latest.write_text('{"schema_version": 1, "rows": [')  # half a rewrite
            time.sleep(HANG_S)
        elif b == "tools":
            from superclaude.cli.engine.orca import orca_binary_path

            seen = {
                "probe": shutil.which("probe"),
                "orca": orca_binary_path(),
                "ld_library_path": os.environ.get("LD_LIBRARY_PATH"),
                "ld_preload": os.environ.get("LD_PRELOAD"),
            }
            (Path(ctx.state_dir) / "tools.json").write_text(json.dumps(seen))
        elif b == "where":
            seen = {"root": str(ctx.root), "cwd": os.getcwd()}
            (Path(ctx.state_dir) / "where.json").write_text(json.dumps(seen))
        elif b == "runs":
            _attempt(ctx, os.environ.get(CASE_ENV, ""))
        elif b == "runs_control":
            _attempt(ctx, "control")
        elif b == "orca_where":
            from superclaude.cli.engine.orca import orca_runner

            code, _ = orca_runner(["x"])
            (Path(ctx.state_dir) / "orca_where.json").write_text(
                json.dumps({"returncode": code, "cwd": os.getcwd()})
            )
        elif (
            b == "reports"
        ):  # what the real sweep does: one report folder in its own checkout (issue 1561)
            report = Path(ctx.root) / ".dev" / "sweeps" / "latest.json"
            report.parent.mkdir(parents=True, exist_ok=True)
            report.write_text(json.dumps({"root": str(ctx.root)}))
        elif b == "caps":
            seen = {
                "wanted": 100.0,
                "granted": call_timeout(ctx, 100.0),
                "remaining": remaining_s(ctx),
            }
            (Path(ctx.state_dir) / "caps.json").write_text(json.dumps(seen))
        return None

    def ingest(self, raw, ctx: ModuleContext):
        return raw

    def process(self, rows, ctx: ModuleContext):
        return rows

    def output(self, result, ctx: ModuleContext) -> ModuleOutput:
        b = self.behavior
        if b == "not_ok":
            return ModuleOutput(ok=False, payload=None, reason="bad_input", exit_code=1)
        if b == "degraded":
            return ModuleOutput(
                ok=True, payload=None, reason="coverage_incomplete", exit_code=0
            )
        if b == "raw_reason":
            return ModuleOutput(
                ok=True, payload=None, reason="Traceback: raw text!", exit_code=0
            )
        return ModuleOutput(ok=True, payload=None, reason=None, exit_code=0)


def spec_for(behavior: str, timeout_s: float = 5.0) -> ModuleSpec:
    return ModuleSpec(
        name="fake",
        module=f"fake_modules:M_{behavior}",
        trigger="engine-tick",
        cadence_s=300.0,
        timeout_s=timeout_s,
        allowlist=Allowlist(),
    )


for _b in BEHAVIORS:
    globals()[f"M_{_b}"] = Fake(_b)
    globals()[f"S_{_b}"] = spec_for(_b)
globals()["S_slow_raise"] = spec_for("slow_raise", timeout_s=0.3)

# --- modules that hand output on (issue 1347, Task 3) -------------------------------------------------
# ``need`` is the module whose output the ``dep`` module reads from ``ctx.upstream``. The payload of
# ``need`` holds MARKER so a test can show it never reaches a ``state.json``.

MARKER = "payload-marker-7f3a"


class Need:
    def __init__(self, behavior: str) -> None:
        self.behavior = behavior

    def gather(self, ctx: ModuleContext):
        (Path(ctx.state_dir) / "pid").write_text(str(os.getpid()))

    def ingest(self, raw, ctx: ModuleContext):
        return raw

    def process(self, rows, ctx: ModuleContext):
        return rows

    def output(self, result, ctx: ModuleContext) -> ModuleOutput:
        if self.behavior == "fail":
            return ModuleOutput(ok=False, payload=None, reason="need_bad", exit_code=1)
        reason = "need_degraded" if self.behavior == "degraded" else None
        return ModuleOutput(
            ok=True, payload={"marker": MARKER}, reason=reason, exit_code=0
        )


class Dep:
    """Writes what it saw in ``ctx.upstream`` to ``<state_dir>/seen.json``."""

    def gather(self, ctx: ModuleContext):
        up = ctx.upstream.get("need")
        seen = {
            "keys": sorted(ctx.upstream),
            "marker": None if up is None else up.payload["marker"],
        }
        (Path(ctx.state_dir) / "seen.json").write_text(json.dumps(seen))

    def ingest(self, raw, ctx: ModuleContext):
        return raw

    def process(self, rows, ctx: ModuleContext):
        return rows

    def output(self, result, ctx: ModuleContext) -> ModuleOutput:
        return ModuleOutput(ok=True, payload=None, reason=None, exit_code=0)


def need_spec(behavior: str) -> ModuleSpec:
    return ModuleSpec(
        name="need",
        module=f"fake_modules:M_need_{behavior}",
        trigger="engine-tick",
        cadence_s=300.0,
        timeout_s=5.0,
        allowlist=Allowlist(),
    )


def dep_spec() -> ModuleSpec:
    return ModuleSpec(
        name="dep",
        module="fake_modules:M_dep",
        trigger="engine-tick",
        cadence_s=300.0,
        timeout_s=5.0,
        allowlist=Allowlist(),
        needs=("need",),
    )


for _b in ("ok", "fail", "degraded"):
    globals()[f"M_need_{_b}"] = Need(_b)
    globals()[f"S_need_{_b}"] = need_spec(_b)
globals()["M_dep"] = Dep()
globals()["S_dep"] = dep_spec()

# --- a stand-in for the sweep module (issue 1347, Task 10) ----------------------------------------------
# Named ``sweep`` so the real ``coord_watch`` module can need it. Its payload holds a complete sweep
# JSON whose rows come from the JSON file named by SC1347_ROWS_FILE (a list of [row_id, class,
# waiting_kind] triples, or a dict with ``rows``, an optional ``observed_at`` and an optional ``fail``
# flag), so a test changes what the watcher sees between ticks. A triple may carry a 4th item, a dict
# with ``rule``, ``notes`` and ``lifecycle`` for that row, and the dict a ``sources`` list of
# ``{"name", "unscanned"?}`` entries (issue 1347, stage 2, Task 3); a script that sets none of them
# gives the payload it always gave.

ROWS_ENV = "SC1347_ROWS_FILE"
STUB_RUN = "run_0123456789ab"


def _stub_row(row_id, cls, kind, more: dict) -> dict:
    """One payload row. ``more`` may set ``rule``, ``notes`` and ``lifecycle`` (the 4th item of a row triple)."""
    dims: dict = {"result": None}
    if "lifecycle" in more:  # absent unless set: a payload with no lifecycle, as before
        dims["lifecycle"] = more["lifecycle"]
    return {
        "row_id": row_id,
        "class": cls,
        "waiting_kind": kind,
        "rule": more.get("rule", "running"),
        "policy": None,
        "person_started": False,
        "detail": {"dimensions": dims},
        "notes": list(more.get("notes", [])),
    }


class SweepStub:
    def gather(self, ctx: ModuleContext):
        (Path(ctx.state_dir) / "pid").write_text(str(os.getpid()))
        from superclaude.cli.engine.clock import iso_utc
        from superclaude.cli.sweep.models import JSON_SCHEMA_VERSION

        script = json.loads(Path(os.environ[ROWS_ENV]).read_text())
        # a bare list is the rows; a dict may also set ``observed_at`` and ``fail`` (a failed scan)
        if not isinstance(script, dict):
            script = {"rows": script}
        if script.get("fail"):
            raise RuntimeError("the stand-in sweep was told to fail")
        triples = script["rows"]
        # ``sources`` entries ({"name", optional "unscanned"}) follow the ``incomplete`` worker-list entry;
        # one without a reason is a clean source, such as a worker list read without a gap
        extra_sources = [
            {
                "name": entry["name"],
                "coverage": "read" if entry.get("unscanned") is None else "unscanned",
                "age_seconds": None,
                "unscanned": entry.get("unscanned"),
            }
            for entry in script.get("sources", [])
        ]
        return {
            "schema_version": JSON_SCHEMA_VERSION,
            "observed_at": script.get("observed_at") or iso_utc(ctx.now),
            "window": "6h",
            # ``scope_root`` makes the payload unusable for the watcher (a scan of another checkout)
            "scope": {
                "root": script.get("scope_root") or str(ctx.root),
                "runs": [STUB_RUN],
            },
            # ``incomplete`` leaves the Run-level worker list unread: the scan is usable, not complete
            "sources": (
                [{"name": "orca worker-list", "unscanned": "timed out"}]
                if script.get("incomplete")
                else []
            )
            + extra_sources,
            "rows": [
                _stub_row(row_id, cls, kind, *(extra or ({},)))
                for row_id, cls, kind, *extra in triples
            ],
        }

    def ingest(self, raw, ctx: ModuleContext):
        return raw

    def process(self, rows, ctx: ModuleContext):
        return rows

    def output(self, result, ctx: ModuleContext) -> ModuleOutput:
        return ModuleOutput(
            ok=True, payload={"sweep": result}, reason=None, exit_code=0
        )


globals()["M_sweepstub"] = SweepStub()
globals()["S_sweepstub"] = ModuleSpec(
    name="sweep",
    module="fake_modules:M_sweepstub",
    trigger="engine-tick",
    cadence_s=300.0,
    timeout_s=5.0,
    allowlist=Allowlist(),
)
