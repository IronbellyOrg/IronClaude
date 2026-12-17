"""``superclaude contract keep``: keep a worker's return contract before its worktree is removed.

The coordinator runs ``keep`` at admit. It copies the worker's ``return-contract.yaml`` byte for byte
into ``<root>/.dev/run-contracts/<dispatch id>/`` and writes ``receipt.yaml`` beside it last, so the
sweep (``superclaude sweep run``) can still read the contract by dispatch id after the worktree is gone.
Only the coordinator writes a kept copy; the sweep stays read-only.

The dispatch id and the run id come from Orca (the caller passes them); nothing is ever taken from an
identity field inside the contract file. Reasons are fixed words, never text copied from a file.
"""

from __future__ import annotations

import hashlib
import os
import re
import stat
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import click
import yaml

from superclaude.cli.sweep import probes
from superclaude.cli.sweep.commands import _check_root
from superclaude.cli.sweep.models import (
    CONTRACT_FILE,
    RECEIPT_FILE,
    RECEIPT_KEYS,
    RUN_CONTRACTS_DIR,
)


def _refuse(reason: str) -> click.ClickException:
    return click.ClickException(f"contract keep refused: {reason}")


def _read_bounded(path: Path) -> bytes:
    """Read a file once, at most ``CONTRACT_LIMIT`` bytes; a longer file is refused by the caller."""
    with open(path, "rb") as handle:
        return handle.read(probes.CONTRACT_LIMIT + 1)


def _atomic_write(dest: Path, data: bytes) -> None:
    """Write through a temporary name in the same folder, then ``os.replace`` it into place."""
    fd, tmp = tempfile.mkstemp(dir=dest.parent, prefix=f".{dest.name}.")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, dest)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def _receipt_is_complete(path: Path) -> bool:
    """True when ``receipt.yaml`` is a regular file holding a mapping with every receipt key."""
    try:
        if not path.is_file() or path.is_symlink():
            return False
        data = yaml.safe_load(_read_bounded(path))
    except (OSError, yaml.YAMLError, ValueError, RecursionError):
        return False
    return isinstance(data, dict) and all(key in data for key in RECEIPT_KEYS)


def _check_destination(root: Path, dispatch: str) -> Path:
    """``<root>/.dev/run-contracts/<dispatch>`` with no symlink on the way and inside the root."""
    folder = root / RUN_CONTRACTS_DIR / dispatch
    probe = root
    for part in Path(RUN_CONTRACTS_DIR, dispatch).parts:
        probe = probe / part
        if probe.is_symlink():
            raise _refuse("a symlink on the kept-copy path")
    try:
        inside = folder.resolve().is_relative_to(root)
    except (OSError, RuntimeError):
        inside = False
    if not inside:
        raise _refuse("kept-copy folder is outside the root")
    return folder


def _fail(reason: str) -> click.ClickException:
    return click.ClickException(f"contract keep --check failed: {reason}")


def _check_file(path: Path, name: str) -> None:
    """The kept file must exist, not be a symlink, be a regular file and fit the sweep's size limit."""
    try:
        info = os.lstat(path)
    except OSError:
        raise _fail(f"{name} is missing") from None
    if stat.S_ISLNK(info.st_mode):
        raise _fail(f"{name} is a symlink")
    if not stat.S_ISREG(info.st_mode):
        raise _fail(f"{name} is not a regular file")
    if (
        info.st_size > probes.CONTRACT_LIMIT
    ):  # the sweep refuses the same file as "too large"
        raise _fail(f"{name} is too large")


def _check_kept(root: Path, dispatch: str) -> None:
    """``--check``: read-only. Every reason is a fixed phrase, never text copied from a file.

    Necessary and not sufficient for the sweep to accept the copy: the Orca-side checks (run id,
    that ``source_path`` is named in the brief, the dispatch window) can only be made by the sweep.
    """
    probe = root
    for part in Path(RUN_CONTRACTS_DIR).parts:
        probe = probe / part
        if probe.is_symlink():
            raise _fail("a symlink above the kept folder")
    folder = root / RUN_CONTRACTS_DIR / dispatch
    try:
        info = os.lstat(folder)
    except OSError:
        raise _fail("kept folder is missing") from None
    if stat.S_ISLNK(info.st_mode):
        raise _fail("kept folder is a symlink")
    if not stat.S_ISDIR(info.st_mode):
        raise _fail("kept folder is not a folder")
    copy_path = folder / CONTRACT_FILE
    receipt_path = folder / RECEIPT_FILE
    _check_file(copy_path, CONTRACT_FILE)
    _check_file(receipt_path, RECEIPT_FILE)
    try:
        receipt = yaml.safe_load(_read_bounded(receipt_path))
    except (OSError, yaml.YAMLError, ValueError, RecursionError):
        raise _fail("receipt is not readable") from None
    if not isinstance(receipt, dict):
        raise _fail("receipt is not a mapping")
    if any(key not in receipt for key in RECEIPT_KEYS):
        raise _fail("receipt lacks a key")
    if receipt["dispatch_id"] != dispatch:
        raise _fail("receipt names another dispatch")
    try:
        copy = _read_bounded(copy_path)
    except OSError:
        raise _fail(f"{CONTRACT_FILE} is missing") from None
    if hashlib.sha256(copy).hexdigest() != receipt["sha256"]:
        raise _fail("copy hash differs from the receipt")
    original_path = receipt["source_path"]
    if not isinstance(original_path, str):
        raise _fail("receipt source_path is not a string")
    try:
        original = _read_bounded(Path(original_path))
    except OSError:
        raise _fail("original is missing") from None
    if hashlib.sha256(original).hexdigest() != receipt["sha256"]:
        raise _fail("original changed after admit")


@click.group("contract")
def contract_group() -> None:
    """Keep worker return contracts for the sweep."""


@contract_group.command("keep")
@click.option(
    "--dispatch", "dispatch", default=None, help="Orca dispatch id (ctx_ plus 12 hex)."
)
@click.option("--run", "run", default=None, help="Orca Run id (run_ plus 12 hex).")
@click.option(
    "--from",
    "source",
    default=None,
    help="Absolute path of the worker's return-contract.yaml, built from the brief.",
)
@click.option(
    "--root",
    default=None,
    help="Coordinator checkout. Always pass it: the default walks up to the first .git, which is a file inside a child worktree.",
)
@click.option(
    "--task",
    "task",
    default=None,
    help="Orca task id, recorded in the receipt (optional).",
)
@click.option(
    "--check",
    "check",
    is_flag=True,
    help="Read-only gate for the coordinator: exit 0 only when the kept copy and its receipt are sound. Run it before removing the worktree. A pass is necessary and not sufficient for the sweep to accept the copy.",
)
def keep(
    dispatch: str | None,
    run: str | None,
    source: str | None,
    root: str | None,
    task: str | None,
    check: bool,
) -> None:
    """Copy a worker's return contract and a receipt into .dev/run-contracts/<dispatch id>/."""
    root_path = _check_root(root)
    click.echo(f"root: {root_path}")
    if check:
        if run is not None or source is not None or task is not None:
            raise click.UsageError("--check takes only --dispatch and --root")
        if dispatch is None:
            raise click.UsageError("--dispatch is required")
        if re.fullmatch(probes.DISPATCH_ID_RE, dispatch) is None:
            raise click.UsageError("--dispatch is not a dispatch id")
        _check_kept(root_path, dispatch)
        click.echo("ok")
        return
    if dispatch is None or run is None or source is None:
        raise click.UsageError("--dispatch, --run and --from are required")
    if re.fullmatch(probes.DISPATCH_ID_RE, dispatch) is None:
        raise _refuse("bad dispatch id")
    if re.fullmatch(probes.RUN_ID_RE, run) is None:
        raise _refuse("bad run id")
    if not os.path.isabs(source):
        raise _refuse("source path is not absolute")
    src = Path(source)
    try:
        info = os.lstat(src)
    except OSError:
        raise _refuse("source is not readable") from None
    if os.path.islink(src):
        raise _refuse("source is a symlink")
    if not os.path.isfile(src):
        raise _refuse("source is not a regular file")
    if src.name != CONTRACT_FILE:
        raise _refuse(f"source is not named {CONTRACT_FILE}")
    if info.st_size > probes.CONTRACT_LIMIT:
        raise _refuse("source is too large")
    try:
        data = _read_bounded(src)
    except OSError:
        raise _refuse("source is not readable") from None
    if len(data) > probes.CONTRACT_LIMIT:
        raise _refuse("source is too large")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raise _refuse("source has no usable worker_status") from None
    status = probes.contract_status(text)
    if status is None:
        raise _refuse("source has no usable worker_status")

    folder = _check_destination(root_path, dispatch)
    os.makedirs(folder, mode=0o700, exist_ok=True)
    copy_path = folder / CONTRACT_FILE
    receipt_path = folder / RECEIPT_FILE

    if os.path.lexists(copy_path):
        if copy_path.is_symlink() or not copy_path.is_file():
            raise _refuse("kept copy is not a regular file")
        try:
            existing = _read_bounded(copy_path)
        except OSError:
            raise _refuse("kept copy is not readable") from None
        if existing != data:
            raise _refuse("a kept copy with different bytes exists for this dispatch")
        if _receipt_is_complete(receipt_path):
            click.echo(f"unchanged: {copy_path}")
            return
    else:
        _atomic_write(copy_path, data)

    receipt = {
        "dispatch_id": dispatch,
        "run_id": run,
        "task_id": task,
        "source_path": os.path.normpath(source),
        "sha256": hashlib.sha256(data).hexdigest(),
        "source_mtime_ns": int(info.st_mtime_ns),
        "kept_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "admitted_status": status,
    }
    _atomic_write(
        receipt_path,
        yaml.safe_dump(receipt, sort_keys=False, allow_unicode=False).encode("utf-8"),
    )
    click.echo(f"kept: {copy_path}")
