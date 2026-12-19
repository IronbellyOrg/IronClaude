"""Opt-in live smoke test against the real GitHub, in a subprocess.

`test_the_read_verbs_run_against_the_real_github` is skipped unless ITERPLAN_LIVE_CONFIG names a team file (the same file `intake --config`
takes) and the machine's `gh` is signed in. It only reads GitHub (intake, pull, carryover, ongoing) and writes only a run folder under a
temporary run_root; nothing in the checkout, the home folder or any board changes. A subprocess is used so the fake transport of conftest.py
does not apply.
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ENV_VAR = "ITERPLAN_LIVE_CONFIG"
DRIVER = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
    / "scripts"
    / "iterplan.py"
)

WRITE_ITEM = "ITERPLAN_LIVE_WRITE_ITEM"
APPROVED_OK = "ITERPLAN_LIVE_WRITE_APPROVED_OK"

needs_config = pytest.mark.skipif(
    not os.environ.get(ENV_VAR),
    reason=f"opt-in: set {ENV_VAR} to a team file to read the real GitHub",
)
needs_throwaway_item = pytest.mark.skipif(
    not (os.environ.get(ENV_VAR) and os.environ.get(WRITE_ITEM)),
    reason=(
        f"opt-in and WRITES to GitHub: set {ENV_VAR} to a team file and {WRITE_ITEM} to the key of a throwaway issue; "
        "it needs the owner's yes and a throwaway item the owner names (and, only for a repository whose watcher is not enabled, "
        f"{APPROVED_OK} to let `approved` be written)"
    ),
)


def _driver(*argv, cwd):
    res = subprocess.run(
        [sys.executable, "-I", str(DRIVER), *argv],
        cwd=cwd,
        capture_output=True,
        text=True,
        timeout=300,
    )
    lines = [ln for ln in res.stdout.splitlines() if ln.startswith("ITERPLAN ")]
    assert res.returncode == 0 and len(lines) == 1, (
        f"{argv[0]} exited {res.returncode}\n{res.stdout[-1500:]}\n{res.stderr[-1500:]}"
    )
    return lines[0]


@needs_config
def test_the_read_verbs_run_against_the_real_github(tmp_path):
    assert shutil.which("gh"), "gh is not installed"
    team = json.loads(Path(os.environ[ENV_VAR]).read_text(encoding="utf-8"))
    team["run_root"] = str(tmp_path / "runs")
    config = tmp_path / "team.json"
    config.write_text(json.dumps(team), encoding="utf-8")
    assert " intake ok " in _driver("intake", "--config", str(config), cwd=tmp_path)
    (run,) = sorted((tmp_path / "runs").iterdir())
    for verb in ("pull", "carryover", "ongoing"):
        _driver(verb, "--run", str(run), cwd=tmp_path)
    # nothing but the run folder was written
    assert sorted(p.name for p in tmp_path.iterdir()) == ["runs", "team.json"]
