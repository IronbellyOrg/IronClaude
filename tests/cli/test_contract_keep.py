"""Tests for ``superclaude contract keep`` (issue 954): the writer, its receipt and its refusals."""

from __future__ import annotations

import hashlib
import os
import shutil
from pathlib import Path

import pytest
import yaml
from click.testing import CliRunner

from superclaude.cli.contract import contract_group
from superclaude.cli.sweep.models import RECEIPT_KEYS

DISPATCH = "ctx_000000000001"
RUN = "run_000000000001"
CONTRACT = "worker_contract_version: 1\nworker_status: succeeded\nreason: done\n"


@pytest.fixture
def root(tmp_path: Path) -> Path:
    checkout = tmp_path / "coordinator"
    (checkout / ".git").mkdir(parents=True)
    return checkout


@pytest.fixture
def source(tmp_path: Path) -> Path:
    folder = tmp_path / "worktree" / ".dev" / "report"
    folder.mkdir(parents=True)
    path = folder / "return-contract.yaml"
    path.write_text(CONTRACT, encoding="utf-8")
    return path


def _keep(
    root: Path, source: Path, *extra: str, dispatch: str = DISPATCH, run: str = RUN
):
    args = [
        "keep",
        "--root",
        str(root),
        "--dispatch",
        dispatch,
        "--run",
        run,
        "--from",
        str(source),
        *extra,
    ]
    return CliRunner().invoke(contract_group, args)


def _kept(root: Path, dispatch: str = DISPATCH) -> Path:
    return root / ".dev" / "run-contracts" / dispatch


def test_keep_copies_the_bytes_and_writes_every_receipt_field(root, source):
    result = _keep(root, source, "--task", "task_000000000001")

    assert result.exit_code == 0, result.output
    folder = _kept(root)
    assert (folder / "return-contract.yaml").read_bytes() == source.read_bytes()
    receipt = yaml.safe_load((folder / "receipt.yaml").read_text(encoding="utf-8"))
    assert tuple(receipt) == RECEIPT_KEYS
    assert receipt["dispatch_id"] == DISPATCH
    assert receipt["run_id"] == RUN
    assert receipt["task_id"] == "task_000000000001"
    assert receipt["source_path"] == os.path.normpath(str(source))
    assert receipt["sha256"] == hashlib.sha256(source.read_bytes()).hexdigest()
    assert receipt["source_mtime_ns"] == source.stat().st_mtime_ns
    assert receipt["admitted_status"] == "succeeded"


def test_receipt_kept_at_is_a_string_and_source_mtime_ns_an_int(root, source):
    _keep(root, source)

    receipt = yaml.safe_load((_kept(root) / "receipt.yaml").read_text(encoding="utf-8"))
    assert isinstance(receipt["kept_at"], str)
    assert receipt["kept_at"].endswith("Z") and "T" in receipt["kept_at"]
    assert isinstance(receipt["source_mtime_ns"], int)
    assert receipt["task_id"] is None  # no --task


def test_the_first_output_line_names_the_root(root, source):
    result = _keep(root, source)

    assert result.output.splitlines()[0] == f"root: {root.resolve()}"


def test_the_default_root_is_found_from_a_sub_folder(root, source, monkeypatch):
    sub = root / "src" / "deep"
    sub.mkdir(parents=True)
    monkeypatch.chdir(sub)

    result = CliRunner().invoke(
        contract_group,
        ["keep", "--dispatch", DISPATCH, "--run", RUN, "--from", str(source)],
    )

    assert result.exit_code == 0, result.output
    assert result.output.splitlines()[0] == f"root: {root.resolve()}"
    assert (_kept(root) / "return-contract.yaml").is_file()


def test_a_repeat_with_the_same_bytes_changes_nothing(root, source):
    _keep(root, source)
    before = {p.name: p.read_bytes() for p in _kept(root).iterdir()}

    result = _keep(root, source)

    assert result.exit_code == 0, result.output
    assert {p.name: p.read_bytes() for p in _kept(root).iterdir()} == before


def test_a_repeat_with_different_bytes_fails_and_keeps_the_first_copy(root, source):
    _keep(root, source)
    first = (_kept(root) / "return-contract.yaml").read_bytes()
    source.write_text(CONTRACT + "command: changed\n", encoding="utf-8")

    result = _keep(root, source)

    assert result.exit_code != 0
    assert "different bytes" in result.output
    assert (_kept(root) / "return-contract.yaml").read_bytes() == first


def test_a_copy_without_a_receipt_gets_its_receipt_on_a_rerun(root, source):
    _keep(root, source)
    (_kept(root) / "receipt.yaml").unlink()

    result = _keep(root, source)

    assert result.exit_code == 0, result.output
    receipt = yaml.safe_load((_kept(root) / "receipt.yaml").read_text(encoding="utf-8"))
    assert tuple(receipt) == RECEIPT_KEYS


def test_an_incomplete_receipt_is_rewritten_on_a_rerun(root, source):
    _keep(root, source)
    (_kept(root) / "receipt.yaml").write_text(
        "dispatch_id: ctx_000000000001\n", encoding="utf-8"
    )

    result = _keep(root, source)

    assert result.exit_code == 0, result.output
    receipt = yaml.safe_load((_kept(root) / "receipt.yaml").read_text(encoding="utf-8"))
    assert tuple(receipt) == RECEIPT_KEYS


def _refused(result, root, fragment):
    assert result.exit_code != 0, result.output
    assert fragment in result.output
    assert not (root / ".dev" / "run-contracts").exists()  # nothing written


def test_refuses_a_bad_dispatch_id(root, source):
    _refused(_keep(root, source, dispatch="ctx_zzz"), root, "bad dispatch id")


def test_refuses_a_bad_run_id(root, source):
    _refused(_keep(root, source, run="run_zzz"), root, "bad run id")


def test_refuses_a_relative_source_path(root, source, monkeypatch):
    monkeypatch.chdir(source.parent)

    result = CliRunner().invoke(
        contract_group,
        [
            "keep",
            "--root",
            str(root),
            "--dispatch",
            DISPATCH,
            "--run",
            RUN,
            "--from",
            "return-contract.yaml",
        ],
    )

    _refused(result, root, "not absolute")


def test_refuses_a_symlink_source(root, source, tmp_path):
    link = tmp_path / "linked" / "return-contract.yaml"
    link.parent.mkdir()
    link.symlink_to(source)

    _refused(_keep(root, link), root, "symlink")


def test_refuses_a_source_with_the_wrong_file_name(root, source):
    other = source.with_name("other.yaml")
    other.write_text(CONTRACT, encoding="utf-8")

    _refused(_keep(root, other), root, "not named return-contract.yaml")


def test_refuses_an_oversize_source(root, source):
    source.write_text(
        "worker_status: succeeded\n" + "#" * (1024 * 1024), encoding="utf-8"
    )

    _refused(_keep(root, source), root, "too large")


@pytest.mark.parametrize(
    "text",
    [
        "worker_status: [unclosed\n",
        "- worker_status: succeeded\n",
        "reason: no status\n",
    ],
    ids=["invalid-yaml", "list-document", "missing-worker-status"],
)
def test_refuses_a_source_without_a_usable_status(root, source, text):
    source.write_text(text, encoding="utf-8")

    _refused(_keep(root, source), root, "no usable worker_status")


def test_refuses_a_missing_source(root, tmp_path):
    _refused(
        _keep(root, tmp_path / "gone" / "return-contract.yaml"), root, "not readable"
    )


def test_refuses_a_kept_path_that_is_a_symlink(root, source, tmp_path):
    (root / ".dev").mkdir()
    outside = tmp_path / "elsewhere"
    outside.mkdir()
    (root / ".dev" / "run-contracts").symlink_to(outside)

    result = _keep(root, source)

    assert result.exit_code != 0
    assert "symlink" in result.output
    assert list(outside.iterdir()) == []  # nothing written through the link


# --- ``--check``: the read-only gate before a worktree is removed ---------------------------------------


def _check(root: Path, *extra: str, dispatch: str = DISPATCH):
    args = ["keep", "--check", "--root", str(root), "--dispatch", dispatch, *extra]
    return CliRunner().invoke(contract_group, args)


def _snapshot(root: Path) -> dict[str, bytes]:
    return {
        str(p.relative_to(root)): p.read_bytes()
        for p in sorted((root / ".dev").rglob("*"))
        if p.is_file()
    }


def test_check_passes_right_after_a_keep_and_names_the_root_first(root, source):
    _keep(root, source)

    result = _check(root)

    assert result.exit_code == 0, result.output
    lines = result.output.splitlines()
    assert lines[0] == f"root: {root.resolve()}"
    assert lines[-1] == "ok"


def test_check_leaves_the_kept_folder_unchanged(root, source):
    _keep(root, source)
    before = _snapshot(root)
    listing = sorted(p.name for p in _kept(root).iterdir())

    _check(root)

    assert _snapshot(root) == before
    assert sorted(p.name for p in _kept(root).iterdir()) == listing


def _drop_copy(root, source):
    (_kept(root) / "return-contract.yaml").unlink()


def _drop_receipt(root, source):
    (_kept(root) / "receipt.yaml").unlink()


def _symlink_copy(root, source):
    copy = _kept(root) / "return-contract.yaml"
    copy.unlink()
    copy.symlink_to(source)


def _symlink_receipt(root, source):
    receipt = _kept(root) / "receipt.yaml"
    moved = receipt.with_name("receipt.real")
    receipt.rename(moved)
    receipt.symlink_to(moved)


def _symlink_folder(root, source):
    folder = _kept(root)
    moved = folder.with_name("ctx_aside")
    folder.rename(moved)
    folder.symlink_to(moved, target_is_directory=True)


def _file_at_folder(root, source):
    shutil.rmtree(_kept(root))
    _kept(root).write_text("not a folder", encoding="utf-8")


def _symlink_above(root, source):
    runs = root / ".dev" / "run-contracts"
    moved = root / ".dev" / "run-contracts-real"
    shutil.move(str(runs), str(moved))
    runs.symlink_to(moved, target_is_directory=True)


def _receipt_without_key(root, source):
    path = _kept(root) / "receipt.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    del data["sha256"]
    path.write_text(yaml.safe_dump(data), encoding="utf-8")


def _receipt_other_dispatch(root, source):
    path = _kept(root) / "receipt.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    data["dispatch_id"] = "ctx_000000000002"
    path.write_text(yaml.safe_dump(data), encoding="utf-8")


def _change_copy(root, source):
    copy = _kept(root) / "return-contract.yaml"
    copy.write_bytes(copy.read_bytes() + b"# changed\n")


def _oversize_receipt(root, source):
    # Still valid YAML with every key: comment padding past the limit the sweep enforces.
    receipt = _kept(root) / "receipt.yaml"
    receipt.write_bytes(receipt.read_bytes() + b"#" * (1024 * 1024))


def _oversize_copy(root, source):
    copy = _kept(root) / "return-contract.yaml"
    copy.write_bytes(copy.read_bytes() + b"#" * (1024 * 1024))


def _change_original(root, source):
    source.write_text(CONTRACT + "command: changed\n", encoding="utf-8")


def _drop_original(root, source):
    source.unlink()


@pytest.mark.parametrize(
    ("mutate", "reason"),
    [
        (_drop_copy, "return-contract.yaml is missing"),
        (_drop_receipt, "receipt.yaml is missing"),
        (_symlink_copy, "return-contract.yaml is a symlink"),
        (_symlink_receipt, "receipt.yaml is a symlink"),
        (_symlink_folder, "kept folder is a symlink"),
        (_file_at_folder, "kept folder is not a folder"),
        (_symlink_above, "a symlink above the kept folder"),
        (_receipt_without_key, "receipt lacks a key"),
        (_receipt_other_dispatch, "receipt names another dispatch"),
        (_oversize_receipt, "receipt.yaml is too large"),
        (_oversize_copy, "return-contract.yaml is too large"),
        (_change_copy, "copy hash differs from the receipt"),
        (_change_original, "original changed after admit"),
        (_drop_original, "original is missing"),
    ],
    ids=[
        "missing-copy",
        "missing-receipt",
        "symlinked-copy",
        "symlinked-receipt",
        "symlinked-folder",
        "file-at-folder-path",
        "symlink-above",
        "receipt-missing-key",
        "receipt-other-dispatch",
        "oversize-receipt",
        "oversize-copy",
        "changed-copy",
        "changed-original",
        "missing-original",
    ],
)
def test_check_fails_with_its_own_reason(root, source, mutate, reason):
    _keep(root, source)
    mutate(root, source)

    result = _check(root)

    assert result.exit_code != 0
    assert f"contract keep --check failed: {reason}" in result.output


def test_check_fails_when_the_kept_folder_is_missing(root):
    result = _check(root)

    assert result.exit_code != 0
    assert "kept folder is missing" in result.output


def test_check_with_a_run_option_is_a_usage_error(root, source):
    _keep(root, source)

    result = _check(root, "--run", RUN)

    assert result.exit_code == 2
    assert "--check takes only --dispatch and --root" in result.output


@pytest.mark.parametrize("flag", ["--from", "--task"])
def test_check_with_from_or_task_is_a_usage_error(root, source, flag):
    result = _check(root, flag, str(source))

    assert result.exit_code == 2


@pytest.mark.parametrize("bad", ["..", "ctx_zzz", "../ctx_000000000001"])
def test_check_validates_the_dispatch_id_before_building_a_path(root, bad):
    result = _check(root, dispatch=bad)

    assert result.exit_code == 2
    assert "not a dispatch id" in result.output


def test_check_needs_a_dispatch(root):
    result = CliRunner().invoke(
        contract_group, ["keep", "--check", "--root", str(root)]
    )

    assert result.exit_code == 2
    assert "--dispatch is required" in result.output


# --- registration on the main CLI and the ignore rule ---------------------------------------------------


def test_the_contract_group_is_registered_on_the_main_cli():
    from superclaude.cli.main import main

    assert "contract" in main.commands
    assert "sweep" in main.commands  # the neighbouring registration is untouched
    result = CliRunner().invoke(main, ["contract", "keep", "--help"])
    assert result.exit_code == 0
    for option in ("--dispatch", "--run", "--from", "--root", "--task", "--check"):
        assert option in result.output


def _gitignore_rules() -> list[str]:
    path = Path(__file__).resolve().parents[2] / ".gitignore"
    lines = path.read_text(encoding="utf-8").splitlines()
    # Comment lines and negations (lines 83 to 85 of the file mention .dev/tasks) are not ignore rules.
    return [
        ln.strip()
        for ln in lines
        if ln.strip() and not ln.lstrip().startswith(("#", "!"))
    ]


def test_gitignore_ignores_the_kept_copy_folder_and_never_ignores_dev_tasks():
    rules = _gitignore_rules()

    assert ".dev/run-contracts/" in rules
    assert not [r for r in rules if r.rstrip("/") in {".dev/tasks", ".dev/tasks/**"}]
    assert not [r for r in rules if r.startswith(".dev/tasks")]


def test_the_kept_copy_and_receipt_are_owner_only(root, source):
    assert _keep(root, source).exit_code == 0

    for name in ("return-contract.yaml", "receipt.yaml"):
        assert (_kept(root) / name).stat().st_mode & 0o777 == 0o600
