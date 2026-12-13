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
