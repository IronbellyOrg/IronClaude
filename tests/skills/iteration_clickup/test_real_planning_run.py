"""The C-1 verbs on a planning run folder made by the real planning skill (design section 18, C-1 acceptance 5; B8).

``planrun.build_real_i1_run`` replays the planning skill's first increment offline in a child process and records the plan
approval with that skill's own ``ruling approve`` verb. This file runs ``intake``, ``read``, ``derive``, ``texts`` (the
stand-in worker of ``replay_kit``, with the fake planning driver answering ``ok``), ``preview`` and ``finish`` on a copy
of that folder, on the fake ClickUp and a fake GitHub reader, and asserts a pass: Task 7 recorded that the real folder
passes the intake test, so a refusal here would be a change of the planning skill that this skill must follow.

The replay takes about fifteen seconds, so the folder is made once for the module. When it cannot be made offline the
module skips with the exact reason (``RealRunUnavailable``), as ``test_inputs_contract.py`` does. Every id, name and url
is made up (the planning skill's replay data is invented).
"""

import hashlib
import json
import shutil
import sys

import pytest
import yaml

from . import planrun
from .loader import load_lib
from .replay_kit import Replay

inputs = load_lib("inputs")


@pytest.fixture(scope="module")
def real_run(tmp_path_factory):
    base = tmp_path_factory.mktemp("real-i1")
    try:
        return planrun.build_real_i1_run(base)
    except planrun.RealRunUnavailable as exc:
        pytest.skip(str(exc))


def iteration_id(run):
    return json.loads((run / "facts.json").read_text(encoding="utf-8"))["iteration"][
        "id"
    ]


def copy_of(run, tmp_path):
    """A copy of the folder under the same name (the approval line holds the run's folder name)."""
    target = tmp_path / "copy" / run.name
    shutil.copytree(run, target)
    return target


def hashes(root):
    return {
        p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(root.rglob("*"))
        if p.is_file()
    }


def lib_modules():
    return {
        name: id(module)
        for name, module in sys.modules.items()
        if name == "lib" or name.startswith("lib.")
    }


def test_the_real_folder_passes_the_intake_test_because_it_carries_the_plan_approval(
    real_run, tmp_path
):
    iid = iteration_id(real_run)
    assert inputs.intake_test(real_run, iid) is None
    rows = (real_run / "approvals.tsv").read_text(encoding="utf-8").splitlines()
    head, *data = [r.split("\t") for r in rows]
    line = data[-1][head.index("line")]
    assert line == f"approved ap-{real_run.name}-plan-{inputs.plan_hash(real_run)[:12]}"
    assert (
        data[-1][head.index("approver")] and data[-1][head.index("channel")] == "chat"
    )
    # the paired negatives: no approval row, and another iteration id
    bare = copy_of(real_run, tmp_path)
    (bare / "approvals.tsv").write_text(rows[0] + "\n", encoding="utf-8")
    assert inputs.intake_test(bare, iid) == inputs.COND_APPROVED
    assert inputs.intake_test(real_run, iid + "-other") == inputs.COND_ITERATION


def test_intake_read_derive_texts_preview_and_finish_pass_on_the_real_folder(
    real_run, tmp_path, capsys, monkeypatch
):
    run = copy_of(real_run, tmp_path)
    iid = iteration_id(run)
    plan = inputs.plan_projection(run, iid)
    wanted = len(plan["tasks"]) + len(plan["features"])
    assert (len(plan["features"]), len(plan["tasks"])) == (5, 12)
    before, modules = hashes(run), lib_modules()
    work = tmp_path / "work"
    work.mkdir()
    replay = Replay(work, capsys, monkeypatch, plan_run=run, iteration_id=iid)

    intake = replay.intake()
    assert intake.code == 0 and intake.line.startswith("ITERCLICK intake ok run=")
    assert replay.verb("read").code == 0
    derive = replay.verb("derive")
    assert derive.code == 0 and "features=5 tasks=12 issues=129" in derive.line
    assert replay.verb("texts", "--prepare").code == 0
    replay.fill_stub()
    checked = replay.verb("texts", "--check")
    assert checked.code == 0 and checked.line.endswith(f"result=pass items={wanted}")
    preview = replay.verb("preview")
    assert preview.code == 0 and f"items={wanted} creates={wanted}" in preview.line
    assert len(replay.desired()["items"]) == wanted

    done = replay.finish()
    assert done.code == 5 and done.line.startswith("ITERCLICK finish wait ")
    block = done.block
    assert block["outcome"] == "awaiting-approval" and block["step"] == "S9"
    assert sum(block["counts"][k] for k in ("create", "unchanged")) == wanted
    assert block["counts"]["create"] == wanted

    # the contract file is the one thing written in the planning run folder
    contract = run / "clickup" / "return-contract.yaml"
    assert contract.is_file()
    written = yaml.safe_load(contract.read_text(encoding="utf-8"))
    assert written["iteration_clickup_return"] == block
    assert written["worker_status"] == "partial"
    after = hashes(run)
    assert set(after) - set(before) == {"clickup/return-contract.yaml"}
    assert {k: after[k] for k in before} == before
    # reads only, and the planning skill's package `lib` is the one it was
    assert {m for m, _ in replay.requests()} == {"GET"}
    assert replay.fake.writes() == []
    assert lib_modules() == modules
