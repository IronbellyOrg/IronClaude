"""Opt-in live smoke tests against the real GitHub, in a subprocess. Two tests, two switches.

`test_the_read_verbs_run_against_the_real_github` is skipped unless ITERPLAN_LIVE_CONFIG names a team file (the same file `intake --config`
takes) and the machine's `gh` is signed in. It only reads GitHub (intake, pull, carryover, ongoing) and writes only a run folder under a
temporary run_root; nothing in the checkout, the home folder or any board changes.

`test_apply_live_smoke_on_a_throwaway_item` WRITES to GitHub (the board row, the label, the Pipeline and Status values and, only when the
owner allows it, `approved`) on one throwaway issue. It is skipped unless ITERPLAN_LIVE_CONFIG and ITERPLAN_LIVE_WRITE_ITEM are both set,
and it needs the owner's yes. A subprocess is used so the fake transport of conftest.py does not apply.
"""

import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
from lib import state, tables

from .test_select import card_text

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
        [sys.executable, "-I", str(DRIVER), *argv, "--session", "live-smoke"],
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


@needs_throwaway_item
def test_apply_live_smoke_on_a_throwaway_item(tmp_path):
    """The one test that WRITES to GitHub, on one throwaway issue the owner names. Not run by this build: it was written against the
    fixture shapes and has never touched a real board, so its first run is the owner's, with the owner's yes.

    It refuses when the item's repository has the issue watcher enabled (an `approved` there would start an agent), builds a plan
    that holds only that item, and runs `apply --approved` with `without approved` in the approval unless the owner also sets
    ITERPLAN_LIVE_WRITE_APPROVED_OK for a repository whose watcher is not enabled."""
    assert shutil.which("gh"), "gh is not installed"
    item = os.environ[WRITE_ITEM]
    team = json.loads(Path(os.environ[ENV_VAR]).read_text(encoding="utf-8"))
    team["run_root"] = str(tmp_path / "runs")
    config = tmp_path / "team.json"
    config.write_text(json.dumps(team), encoding="utf-8")
    assert " intake ok " in _driver("intake", "--config", str(config), cwd=tmp_path)
    (run_dir,) = sorted((tmp_path / "runs").iterdir())
    run = state.open_run(run_dir)
    facts = json.loads(run.p("facts.json").read_text(encoding="utf-8"))
    prefix = item.split("-")[0]
    repo = (facts.get("repositories") or {}).get(prefix)
    assert repo is not None, f"{item} is not in a repository of the team file"
    if repo.get("watched"):
        pytest.fail(
            f"refused: the repository of {item} has the issue watcher enabled; `approved` there would start an agent"
        )
    for verb in ("pull", "carryover", "ongoing"):
        _driver(verb, "--run", str(run_dir), cwd=tmp_path)
    cfg = json.loads(run.p("config.lock.json").read_text(encoding="utf-8"))
    owner = next(
        (p["id"] for p in cfg["people"] if p["role"] != "approver"),
        cfg["people"][0]["id"],
    )
    # a plan that holds only this item (the shapes the fixtures use)
    run.p("plan").mkdir(exist_ok=True)
    run.p("cards").mkdir(exist_ok=True)
    run.p("cards", "batch-01.md").write_text(
        "Status: complete\n\n" + card_text(item, **{"hard-depends-on": "none"}),
        encoding="utf-8",
    )
    tables.write(
        run.p("plan", "selection.tsv"),
        [
            {
                "key": item,
                "in_out": "in",
                "reason": "ready",
                "detail": "",
                "fit": "ready",
                "size": "S",
                "priority": "Medium",
                "theme": "T",
                "title": "throwaway",
            }
        ],
    )
    tables.write(
        run.p("manifest.tsv"),
        [{"key": item, "input_file": f"inputs/{item}.md", "batch": "01"}],
    )
    tables.write(
        run.p("plan", "themes.tsv"),
        [
            {
                "theme": "T",
                "feature": "other",
                "feature_reason": "none",
                "owner": owner,
                "basis": "most-held",
                "stories": item,
            }
        ],
    )
    tables.write(
        run.p("plan", "assignment.tsv"),
        [
            {
                "key": item,
                "person": owner,
                "rule": "theme-owner",
                "theme": "T",
                "split_rule": "",
                "start_check": "no",
                "detail": "",
            }
        ],
    )
    run.p("plan", "map.json").write_text(
        json.dumps({"stories": {item: {"owner": owner, "rank": 0}}}), encoding="utf-8"
    )
    _driver("live", "--run", str(run_dir), cwd=tmp_path)
    _driver("plan-writes", "--run", str(run_dir), cwd=tmp_path)
    without = "" if os.environ.get(APPROVED_OK) else "approved"
    at = datetime.now(timezone.utc).replace(microsecond=0) - timedelta(seconds=1)
    tables.append(
        run.p("approvals.tsv"),
        {
            "id": "A1",
            "time": at.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "approver": cfg["writer"],
            "plan_code": state.plan_code(run),
            "plan_hash": state.plan_hash(run),
            "line": f"live smoke test of {item}"
            + (f" without {without}" if without else ""),
            "channel": "chat",
            "relayed_by": "",
            "without": without,
            "no_publish": "yes",
            "accept_findings": "",
        },
    )
    time.sleep(2)  # the newest live read has to be later than the approval
    _driver("live", "--run", str(run_dir), cwd=tmp_path)
    _driver("plan-writes", "--run", str(run_dir), cwd=tmp_path)
    assert " apply ok " in _driver(
        "apply", "--approved", "A1", "--run", str(run_dir), cwd=tmp_path
    )
    assert {
        r["state"]
        for r in tables.read(run.p("apply-journal.tsv"))
        if r["state"] != "intent"
    } <= {
        "verified",
        "already-correct",
        "left-alone",
        "restricted",
    }
