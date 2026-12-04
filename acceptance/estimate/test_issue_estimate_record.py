"""Authentic shipped registry CLI-record acceptance."""

import shutil

from acceptance.estimate.inputs import evidence_root
from tests.skills.test_issue_estimate_apply import (
    _SHIPPED_CONSTANTS,
    _SHIPPED_TABLE,
    _cli_args,
    _run,
    _write_env,
)
from tests.skills.test_issue_estimate_record import _record


def test_cli_record_against_the_shipped_files_when_the_real_registry_exists(tmp_path):
    root = tmp_path / "checkout"
    registry = root / ".dev/estimation/subsystems.json"
    registry.parent.mkdir(parents=True)
    shutil.copy(evidence_root() / "subsystems.json", registry)
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    args = _cli_args(env, "--out", str(out))
    for flag, value in (
        ("--table", str(_SHIPPED_TABLE)),
        ("--constants", str(_SHIPPED_CONSTANTS)),
        ("--repo", "IronbellyOrg/IronClaude"),
        ("--root", str(root)),
    ):
        args[args.index(flag) + 1] = value
    assert _run(tmp_path, *args).returncode == 0
    record = _record(out)
    assert (record["projected_hours"] is None) == record["thin"]
    assert (record["working_time"] is None) == record["thin"]
    # phase 3: a class with no level at the floor starts with the fallback words
    rest = record["basis"].removeprefix(
        "no adopted reference class: worker breakdown total; "
    )
    assert (rest != record["basis"]) == record["thin"]
    assert rest.startswith(("reference class ", "thin evidence "))
    assert "owner values not set" not in record["basis"]
    assert "allowance total_share 0" in record["basis"]
    assert record["isolation"] == "guarded" and record["phase"] == 3
