768152648f119eb59b62ee6c8b67416fd17bbf15
Review one task for spec compliance.

Task brief: ## Task 2: Add the `contract` group and the `keep` writer

Depends on: Task 1

Create `src/superclaude/cli/contract.py` with a click group `contract_group` (name `contract`) and the command `keep` taking `--dispatch <id>`, `--run <id>`, `--from <absolute path>`, `--root <path>` and `--task <id>` (optional, the receipt's `task_id`; the issue lists `task_id` in the receipt but gives the command no flag for it, so this option is an assumption to confirm in review, and a missing value is written as null). Reuse, do not rewrite: `_check_root` from `superclaude.cli.sweep.commands` for `--root`; `RUN_ID_RE`, `DISPATCH_ID_RE`, `CONTRACT_LIMIT` and `contract_status` from `superclaude.cli.sweep.probes`; the constants of Task 1. `--root` defaults to the checkout found by walking up from the current folder, which stops at the first `.git` and so stops inside a child worktree (its `.git` is a file): the documented coordinator command always passes `--root`, and every run prints one first output line `root: <resolved root>` so a wrong root is visible.

Write mode refuses (non-zero exit, one plain reason line, nothing written) when `--dispatch` or `--run` does not fullmatch its regex, `--from` is not absolute, is a symlink (checked with `lstat`, not resolved), is not a regular file, is not named `return-contract.yaml`, exceeds `CONTRACT_LIMIT`, or `contract_status(text)` is None (invalid YAML, a non-mapping, or no usable `worker_status`). Otherwise read the bytes once and create `<root>/.dev/run-contracts/<dispatch>/` (mode 0700). Write `return-contract.yaml` as an exact byte copy through a temporary name and `os.replace`; then write `receipt.yaml` last, the same way, with `yaml.safe_dump` of one mapping whose keys are exactly `RECEIPT_KEYS`: `dispatch_id`, `run_id` and `task_id` from the options (task_id null when absent), `source_path` the `--from` value normalized with `os.path.normpath` and not resolved (so it keeps the spelling of the absolute path the coordinator passed, which Task 9 builds from the brief), `sha256` of the bytes, `source_mtime_ns` an integer from the stat of the original, `kept_at` the current UTC time as a quoted ISO 8601 string ending in Z (for example 2026-12-04T05:40:03Z), `admitted_status` the helper's status. A rerun with identical bytes succeeds and changes nothing when the receipt is present and complete, and writes the missing or incomplete receipt when only the copy exists (a stop between the two writes is repaired by running keep again). A rerun with different bytes for an existing dispatch folder fails and leaves the earlier copy untouched. Never read `reportPath` or any identity field claimed inside the contract.

Add `tests/cli/test_contract_keep.py` (new) with CliRunner tests on `contract_group`: exact byte copy and every receipt field; the receipt loads with `yaml.safe_load` with `kept_at` a string and `source_mtime_ns` an int; the first output line names the root; default root found from a sub-folder; repeat with the same bytes; repeat with different bytes; repair of a copy that has no receipt; one refusal per validation above (bad dispatch id, bad run id, relative path, symlink source, wrong file name, oversize, invalid YAML, a list document, missing `worker_status`).

Acceptance criteria:
T2.AC1: `contract keep --root <root> --dispatch ctx_000000000001 --run run_000000000001 --from <abs path>` creates `.dev/run-contracts/ctx_000000000001/return-contract.yaml` identical byte for byte to the source and a `receipt.yaml` holding exactly the eight keys, and prints `root: <root>` first.
T2.AC2: Each refusal case exits non-zero with its own message and writes no file; the repeat and repair cases behave as described.
T2.AC3: `uv run pytest tests/cli/test_contract_keep.py -q` passes.
Global constraints: - Scope is the six items of the source: the `contract keep` command with its receipt, the `--check` gate, the ignore rule, the sweep fallback with its trust checks, the coordinator rule text, and the live check on a new Run. Not in scope: recovering the 194 contracts already lost on the measured Run (those rows stay "could not determine"), and reading removed worktrees' transcripts as a second proof.
- Route: this plan was built through `/sc:workflow` from the issue summary. The summary's own route line names `/sc:design`, and the saved issue names `/sc:workflow`; no design document exists, so every design choice is stated inside a task, and the owner decisions below are listed for confirmation.
- Reading of "the sweep writes no file": the sweep writes no file except the reports it already publishes under `.dev/sweeps/` (the report, its JSON pair, `latest.json` and the history trim), and the new fallback writes nothing. The issue's acceptance wording is literally unmeetable by any sweep run, so this is the plan's reading and is flagged for the owner.
- The sweep stays read-only apart from that publication. New string constants in `src/superclaude/cli/sweep/probes.py` must not equal any verb in `FORBIDDEN_VERBS` of `tests/sweep/test_probes_allowlist.py` (the test `test_probes_source_holds_no_write_verb_even_as_a_string` checks every string constant of the file).
- Only the coordinator writes a kept copy. The key is the dispatch id taken from Orca, never from the contract file; the Run id is also taken from Orca. No kept copy is ever written under `.dev/issues/` or `.dev/tasks/`; files a plan task writes under its own `./artifacts/` folder are plan artifacts and are not kept copies.
- Existing behaviour stays: `probes._read_contracts` keeps its positional signature (tests call it as `_read_contracts(rows, (root,), now, sources[, budget])`); a worktree-gone contract with no kept-copy folder still yields the source row `unscanned: worktree removed: contract gone`; a live original always wins over a copy; the guard-refused rule of `_rule_finished` is unchanged.
- New text in `src/superclaude/core/WORKER-CONTRACT.md` names the installed CLI (`superclaude contract keep`) and no `src/superclaude/...` path, because that file is installed into other projects. The sentence at line 292 and the guard sentence at line 293 stay byte-identical.
- Files under `.claude/` are generated copies and are never edited; edit only under `src/superclaude/`, `tests/`, `docs/memory/` if a skill writes there, and the repository root file `.gitignore`.
- Decisions this plan makes and flags for the owner: the slack between `dispatch_ended` and `kept_at` (Task 6 stops blocked until the owner states it); the reading of "writes no file" above; a kept `partial` copy with an Orca outcome of `partial` is treated as a conflict (the source is silent, Task 7); a child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check` (Task 9); and a second Orca Run for the live check, which the executor never creates and only the owner decides in chat (Task 10; src/superclaude/core/WORKER-CONTRACT.md lines 95 to 99 allow one Run per project, B2).
Start sha: 768152648f119eb59b62ee6c8b67416fd17bbf15
Diff against the start snapshot: 
--- new file src/superclaude/cli/contract.py (full contents) ---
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
def keep(
    dispatch: str | None,
    run: str | None,
    source: str | None,
    root: str | None,
    task: str | None,
) -> None:
    """Copy a worker's return contract and a receipt into .dev/run-contracts/<dispatch id>/."""
    root_path = _check_root(root)
    click.echo(f"root: {root_path}")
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

--- new file tests/cli/test_contract_keep.py (full contents) ---
"""Tests for ``superclaude contract keep`` (issue 954): the writer, its receipt and its refusals."""

from __future__ import annotations

import hashlib
import os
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


Codegraph context
index_state: fresh
checked_at: 2026-12-04T07:32:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-954
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-954
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: contract.py reuses _check_root (src/superclaude/cli/sweep/commands.py:91), RUN_ID_RE, DISPATCH_ID_RE, CONTRACT_LIMIT and contract_status (src/superclaude/cli/sweep/probes.py), and the Task 1 constants in src/superclaude/cli/sweep/models.py. No existing code calls contract.py; registration on the main CLI is Task 4 and the --check flag is Task 3, so neither belongs to this task.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
