"""T07.13 -- ``reduce.emit_done_sentinel`` (DM-017 / FR-027) writer tests.

Pins the IMM-5 reduce-path ``done.json`` emitter exposed by
:func:`superclaude.cli.swarm.reduce.emit_done_sentinel`:

1. **Co-location.** The sentinel lands at ``contract_path.parent /
   "done.json"`` so detached / tmux callers polling with
   ``until [ -f done.json ]`` find it next to ``return-contract.yaml``
   without threading two paths through the executor.
2. **Atomic write.** The writer routes through the tmp + ``os.replace``
   idiom (IMM-6 / NFR-002) so a mid-write SIGKILL leaves either no
   file or the prior file -- never a half-written sentinel that the
   ``-f`` poll would treat as complete. The cross-module IMM-6 sweep
   (``tests/swarm/test_imm6_atomic_write.py``) also guards this; here
   we pin the on-disk behaviour by reading the file back.
3. **Field set.** The sentinel carries exactly the three DM-017
   fields (``atomic_write``, ``terminal_status``, ``contract_path``)
   with the dataclass-default ``atomic_write=True`` and the stringified
   contract path stamped onto the marker.
4. **Polling pattern.** The acceptance criterion's
   ``until [ -f done.json ]`` pattern works against a fixture: before
   the call the file is absent, after the call it is present and
   parseable JSON.
5. **Terminal-status enum.** Only IMM-5 verdicts
   (``success`` / ``partial`` / ``failed``) round-trip cleanly;
   arbitrary strings are rejected by the :class:`DoneSentinel`
   dataclass guard before the bytes hit disk.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from superclaude.cli.swarm.reduce import (
    DONE_SENTINEL_FILENAME,
    emit_done_sentinel,
)

# ---------------------------------------------------------------------------
# Co-location + return value.
# ---------------------------------------------------------------------------


def test_emit_done_sentinel_lands_next_to_contract(tmp_path: Path) -> None:
    """``done.json`` is written to ``contract_path.parent``."""
    contract = tmp_path / "return-contract.yaml"
    contract.write_text("status: success\n", encoding="utf-8")

    target = emit_done_sentinel("success", contract)

    assert target == tmp_path / DONE_SENTINEL_FILENAME
    assert target.is_file()


def test_emit_done_sentinel_accepts_str_contract_path(tmp_path: Path) -> None:
    """The signature accepts ``str`` -- callers that store contract path
    as a string (e.g. the rendered :class:`Artifacts` bundle) need not
    re-wrap in :class:`Path`."""
    contract = tmp_path / "return-contract.yaml"
    contract.write_text("status: success\n", encoding="utf-8")

    target = emit_done_sentinel("partial", str(contract))

    assert target == tmp_path / DONE_SENTINEL_FILENAME


# ---------------------------------------------------------------------------
# Field set (DM-017).
# ---------------------------------------------------------------------------


def test_emit_done_sentinel_payload_carries_dm017_fields(tmp_path: Path) -> None:
    """The emitted JSON has exactly ``atomic_write`` + ``terminal_status``
    + ``contract_path`` -- the three DM-017 fields, nothing more."""
    contract = tmp_path / "return-contract.yaml"
    contract.write_text("status: success\n", encoding="utf-8")

    target = emit_done_sentinel("success", contract)
    payload = json.loads(target.read_text(encoding="utf-8"))

    assert set(payload) == {"atomic_write", "terminal_status", "contract_path"}
    assert payload["atomic_write"] is True
    assert payload["terminal_status"] == "success"
    assert payload["contract_path"] == str(contract)


@pytest.mark.parametrize("status", ["success", "partial", "failed"])
def test_emit_done_sentinel_round_trips_every_imm5_verdict(
    tmp_path: Path, status: str
) -> None:
    """Every IMM-5 terminal status round-trips through JSON intact."""
    contract = tmp_path / "return-contract.yaml"
    contract.write_text("status: " + status + "\n", encoding="utf-8")

    target = emit_done_sentinel(status, contract)  # type: ignore[arg-type]
    payload = json.loads(target.read_text(encoding="utf-8"))

    assert payload["terminal_status"] == status


# ---------------------------------------------------------------------------
# Atomic write (IMM-6).
# ---------------------------------------------------------------------------


def test_emit_done_sentinel_leaves_no_tmp_sibling(tmp_path: Path) -> None:
    """After a successful write, no ``.tmp`` sibling remains.

    The tmp + ``os.replace`` idiom must clean up the temporary file via
    the atomic swap; a stranded ``.tmp`` would mean the writer leaked
    on the happy path. The IMM-6 sweep
    (``tests/swarm/test_imm6_atomic_write.py``) already pins the
    static-source contract; this is the dynamic complement.
    """
    contract = tmp_path / "return-contract.yaml"
    contract.write_text("status: success\n", encoding="utf-8")

    emit_done_sentinel("success", contract)

    siblings = [p for p in tmp_path.iterdir() if p.name != "return-contract.yaml"]
    assert siblings == [tmp_path / DONE_SENTINEL_FILENAME], (
        f"Expected only done.json next to the contract; got {siblings!r}"
    )


def test_emit_done_sentinel_overwrites_prior_sentinel(tmp_path: Path) -> None:
    """A second emit replaces the first sentinel's bytes via ``os.replace``.

    The reduce path is **not** idempotent the way the kill path is --
    the kill writer preserves the first sentinel byte-for-byte because
    ``swarm kill`` is operator-initiated and re-runnable; the reduce
    writer is always called exactly once per terminal classification,
    so an overwrite would only happen if the executor re-ran reduce,
    in which case the second result must win.
    """
    contract = tmp_path / "return-contract.yaml"
    contract.write_text("status: partial\n", encoding="utf-8")

    emit_done_sentinel("partial", contract)
    target = emit_done_sentinel("success", contract)

    payload = json.loads(target.read_text(encoding="utf-8"))
    assert payload["terminal_status"] == "success"


# ---------------------------------------------------------------------------
# Polling pattern (acceptance criterion).
# ---------------------------------------------------------------------------


def test_emit_done_sentinel_supports_until_f_polling_pattern(
    tmp_path: Path,
) -> None:
    """``until [ -f done.json ]`` poll resolves only after emission.

    Mirrors the AC for T07.13: "Polling pattern ``until [ -f done.json ]``
    works against fixture". Before the call the file is absent (the
    poll would keep spinning); after the call the file is present and
    parseable JSON (the poll exits and the caller proceeds to read the
    contract).
    """
    contract = tmp_path / "return-contract.yaml"
    contract.write_text("status: success\n", encoding="utf-8")
    target = tmp_path / DONE_SENTINEL_FILENAME

    assert not target.exists()

    emit_done_sentinel("success", contract)

    assert target.is_file()
    # Re-parse to confirm the post-poll caller can extract terminal status.
    payload = json.loads(target.read_text(encoding="utf-8"))
    assert payload["terminal_status"] == "success"


# ---------------------------------------------------------------------------
# Enum guard -- arbitrary strings rejected by DoneSentinel.
# ---------------------------------------------------------------------------


def test_emit_done_sentinel_rejects_unknown_terminal_status(tmp_path: Path) -> None:
    """Out-of-enum ``terminal_status`` raises before any file is written.

    The :class:`DoneSentinel` ``__post_init__`` guard fires inside
    :func:`emit_done_sentinel`, so the writer never reaches
    ``_atomic_write_bytes`` and no partial sentinel hits disk.
    """
    contract = tmp_path / "return-contract.yaml"
    contract.write_text("status: success\n", encoding="utf-8")

    with pytest.raises(ValueError, match="terminal_status"):
        emit_done_sentinel("killed", contract)  # type: ignore[arg-type]

    assert not (tmp_path / DONE_SENTINEL_FILENAME).exists()


# ---------------------------------------------------------------------------
# DM-017 alignment -- payload mirrors DoneSentinel.to_dict().
# ---------------------------------------------------------------------------


def test_emit_done_sentinel_payload_mirrors_dataclass(tmp_path: Path) -> None:
    """The on-disk JSON equals :func:`to_dict` of a :class:`DoneSentinel`
    built with the same inputs -- no extra fields, no rename, no
    serialization drift between the dataclass and the writer."""
    from superclaude.cli.swarm.models import DoneSentinel, to_dict

    contract = tmp_path / "return-contract.yaml"
    contract.write_text("status: failed\n", encoding="utf-8")

    target = emit_done_sentinel("failed", contract)

    on_disk = json.loads(target.read_text(encoding="utf-8"))
    expected = to_dict(
        DoneSentinel(
            atomic_write=True,
            terminal_status="failed",
            contract_path=str(contract),
        )
    )
    assert on_disk == expected


# ---------------------------------------------------------------------------
# Issue 1765, part 04 -- a new run whose transport cannot be built ends with
# a failed result, the final state and the completion file.
# ---------------------------------------------------------------------------

_PROXY_NAMES = ("T2ProxyUrl", "T2ProxyKey")


def _start_job(tmp_path: Path, monkeypatch, *, kind: str = "stub", done: bool = True):
    """A practice job file and its (not yet created) output folder."""
    from superclaude.cli.swarm.commands import _build_spec_from_lens

    home = tmp_path / "home"
    home.mkdir(exist_ok=True)
    monkeypatch.setenv("HOME", str(home))
    spec = _build_spec_from_lens("bare-review")
    spec["job_id"] = "failed-start"
    target = tmp_path / "target.txt"
    target.write_text("Review this practice target for a failed start.\n" * 10)
    spec["target"]["path"] = str(target)
    out = tmp_path / "out"
    spec["output"]["dir"] = str(out)
    spec["transport"]["kind"] = kind
    if kind == "openai_compat":
        # Real names, so the first checks do not need the proxy variables.
        spec["workers"]["models"] = [
            f"practice-model-{index}" for index in range(spec["workers"]["count"])
        ]
    spec["runtime"]["on_completion"]["write_done_sentinel"] = done
    return spec, out


def _start(tmp_path: Path, spec):
    from click.testing import CliRunner

    from superclaude.cli.swarm import swarm_group

    path = tmp_path / "job.json"
    path.write_text(json.dumps(spec))
    result = CliRunner().invoke(swarm_group, ["run", str(path)])
    if result.exception and not isinstance(result.exception, SystemExit):
        raise result.exception
    return result


def _no_dispatch(monkeypatch) -> list:
    called: list = []

    def forbidden(*args, **kwargs):
        called.append(True)
        return []

    monkeypatch.setattr("superclaude.cli.swarm.dispatch.dispatch_wave1", forbidden)
    return called


def _result_file(out: Path) -> dict:
    import yaml

    return yaml.safe_load((out / "return-contract.yaml").read_text())


@pytest.mark.parametrize("done", [True, False])
def test_failed_transport_build_ends_with_a_failed_result(
    tmp_path: Path, monkeypatch, done: bool
) -> None:
    import superclaude.cli.swarm.commands as commands
    from superclaude.cli.swarm.transports.openai_compat import TransportEnvError

    spec, out = _start_job(tmp_path, monkeypatch, done=done)
    count = spec["workers"]["count"]

    def fail(*args, **kwargs):
        raise TransportEnvError(("T2ProxyUrl",))

    monkeypatch.setattr(commands, "_resolve_run_transport_factory", fail)
    called = _no_dispatch(monkeypatch)
    result = _start(tmp_path, spec)

    assert result.exit_code == 1, result.output
    assert "cannot construct" in result.output
    assert called == []
    contract = _result_file(out)
    assert contract["status"] == "failed"
    assert contract["workers_requested"] == count
    assert contract["workers_failed"] == count
    assert contract["workers_succeeded"] == 0
    records = contract["output_files"]
    assert [record["index"] for record in records] == list(range(count))
    assert {record["status"] for record in records} == {"proxy_error"}
    assert {record["attempts"] for record in records} == {0}
    assert contract["recommended_next_command"] == ""
    # The cause is on disk too: a background run's printed line is lost.
    assert contract["reason"] == "transport-unavailable"
    assert "T2ProxyUrl" in contract["detail"]
    assert json.loads((out / ".swarm-state.json").read_text())["state"] == "terminal"
    assert (out / DONE_SENTINEL_FILENAME).exists() is done
    if done:
        marker = json.loads((out / DONE_SENTINEL_FILENAME).read_text())
        assert marker["terminal_status"] == "failed"
        assert Path(marker["contract_path"]) == (out / "return-contract.yaml").resolve()
    _assert_failed_status_line(result, out, count)


def _assert_failed_status_line(result, out: Path, count: int) -> None:
    """Issue 1765, part 05: a failed start prints the one status line after
    its own message, and the result file the line names was written."""
    path = (out / "return-contract.yaml").resolve()
    line = f"swarm run: status=failed succeeded=0/{count}; see {path}"
    assert result.stderr.splitlines()[-1] == line, result.stderr
    assert result.stderr.count("status=") == 1
    assert path.is_file()


def test_empty_model_list_ends_with_a_failed_result_and_the_status_line(
    tmp_path: Path, monkeypatch
) -> None:
    spec, out = _start_job(tmp_path, monkeypatch)
    spec["workers"]["models"] = []
    count = spec["workers"]["count"]
    called = _no_dispatch(monkeypatch)
    result = _start(tmp_path, spec)

    assert result.exit_code == 1, result.output
    assert called == []
    contract = _result_file(out)
    assert contract["status"] == "failed"
    assert contract["workers_requested"] == count
    assert contract["workers_succeeded"] == 0
    _assert_failed_status_line(result, out, count)


def test_missing_proxy_settings_end_a_first_run_with_a_failed_result(
    tmp_path: Path, monkeypatch
) -> None:
    """The real builder refuses; the run still leaves its three files."""
    from click.testing import CliRunner

    from superclaude.cli.swarm import swarm_group

    spec, out = _start_job(tmp_path, monkeypatch, kind="openai_compat")
    for name in _PROXY_NAMES:
        monkeypatch.delenv(name, raising=False)
    called = _no_dispatch(monkeypatch)
    result = _start(tmp_path, spec)

    assert result.exit_code == 1, result.output
    assert "cannot construct" in result.output
    assert called == []
    assert _result_file(out)["status"] == "failed"
    marker = json.loads((out / DONE_SENTINEL_FILENAME).read_text())
    assert marker["terminal_status"] == "failed"
    assert Path(marker["contract_path"]).is_file()
    status = CliRunner().invoke(swarm_group, ["status", "--output", str(out)])
    assert "phase=terminal" in status.output, status.output
    assert "terminal_status=failed" in status.output, status.output


def test_failed_start_in_a_reused_folder_names_no_older_log_file(
    tmp_path: Path, monkeypatch
) -> None:
    spec, out = _start_job(tmp_path, monkeypatch, kind="openai_compat")
    for name in _PROXY_NAMES:
        monkeypatch.delenv(name, raising=False)
    out.mkdir()
    for name in ("execution-log.jsonl", "execution-log.md"):
        (out / name).write_text("older-job-marker\n")
    called = _no_dispatch(monkeypatch)
    result = _start(tmp_path, spec)

    assert result.exit_code == 1, result.output
    assert called == []
    contract = _result_file(out)
    assert contract["status"] == "failed"
    assert "execution-log" not in (out / "return-contract.yaml").read_text()
    assert contract["artifacts"]["manifest_path"] == str(
        (out / "manifest.json").resolve()
    )
    assert contract["artifacts"]["state_path"] == str(
        (out / ".swarm-state.json").resolve()
    )


def test_failed_start_for_too_few_models_writes_no_key_and_no_address(
    tmp_path: Path, monkeypatch
) -> None:
    """The real builder: the job names no real model and the environment
    offers one model for several workers."""
    spec, out = _start_job(tmp_path, monkeypatch)
    spec["transport"]["kind"] = "openai_compat"
    monkeypatch.setenv("T2ProxyUrl", "http://marker-address.example.test/v1")
    monkeypatch.setenv("T2ProxyKey", "marker-key-value")
    monkeypatch.setenv("T2Model01", "only-one-model")
    for index in range(2, 10):
        monkeypatch.delenv(f"T2Model0{index}", raising=False)
    called = _no_dispatch(monkeypatch)
    result = _start(tmp_path, spec)

    assert result.exit_code == 1, result.output
    assert "cannot construct" in result.output
    assert "model pool has 1 model(s)" in result.output
    assert called == []
    assert _result_file(out)["status"] == "failed"
    for name in ("return-contract.yaml", ".swarm-state.json", DONE_SENTINEL_FILENAME):
        text = (out / name).read_text()
        assert "marker-address" not in text, name
        assert "marker-key-value" not in text, name


# Issue 1765, part 04 -- an accepted new run removes an older completion file.


def _older_done(out: Path) -> Path:
    out.mkdir()
    older = out / DONE_SENTINEL_FILENAME
    older.write_text("older-job-marker")
    return older


def test_accepted_run_removes_an_older_completion_file_before_dispatch(
    tmp_path: Path, monkeypatch
) -> None:
    import superclaude.cli.swarm.dispatch as dispatch

    spec, out = _start_job(tmp_path, monkeypatch)
    older = _older_done(out)
    real = dispatch.dispatch_wave1
    seen: list = []

    def observe(*args, **kwargs):
        seen.append(older.exists())
        return real(*args, **kwargs)

    monkeypatch.setattr(dispatch, "dispatch_wave1", observe)
    result = _start(tmp_path, spec)

    assert result.exit_code == 0, result.output
    assert seen == [False]
    assert "older-job-marker" not in older.read_text()
    assert json.loads(older.read_text())["contract_path"]


def test_failed_start_without_completion_file_removes_an_older_one(
    tmp_path: Path, monkeypatch
) -> None:
    import superclaude.cli.swarm.commands as commands
    from superclaude.cli.swarm.transports.openai_compat import TransportEnvError

    spec, out = _start_job(tmp_path, monkeypatch, done=False)
    older = _older_done(out)

    def fail(*args, **kwargs):
        raise TransportEnvError(("T2ProxyUrl",))

    monkeypatch.setattr(commands, "_resolve_run_transport_factory", fail)
    called = _no_dispatch(monkeypatch)
    result = _start(tmp_path, spec)

    assert result.exit_code == 1, result.output
    assert called == []
    assert _result_file(out)["status"] == "failed"
    assert not older.exists()


def test_refused_run_keeps_an_older_completion_file(
    tmp_path: Path, monkeypatch
) -> None:
    spec, out = _start_job(tmp_path, monkeypatch)
    older = _older_done(out)
    Path(spec["target"]["path"]).write_text("x")  # too small: refused
    called = _no_dispatch(monkeypatch)
    result = _start(tmp_path, spec)

    assert result.exit_code == 1, result.output
    assert called == []
    assert older.read_bytes() == b"older-job-marker"
    assert not (out / ".swarm-state.json").exists()


@pytest.mark.parametrize("empty_model_list", [False, True])
def test_older_completion_file_that_is_a_folder_refuses_before_any_write(
    tmp_path: Path, monkeypatch, empty_model_list: bool
) -> None:
    """Both later removals would fail on a folder, after the checks had
    already replaced the older job record or the older result file."""
    spec, out = _start_job(tmp_path, monkeypatch)
    if empty_model_list:
        spec["workers"]["models"] = []
    out.mkdir()
    (out / DONE_SENTINEL_FILENAME).mkdir()
    older = {
        "manifest.json": b"older-manifest-marker",
        "return-contract.yaml": b"older-contract-marker",
    }
    for name, content in older.items():
        (out / name).write_bytes(content)
    called = _no_dispatch(monkeypatch)
    result = _start(tmp_path, spec)

    assert result.exit_code == 1, result.output
    assert "cannot remove" in result.output
    assert called == []
    for name, content in older.items():
        assert (out / name).read_bytes() == content, name
    assert (out / DONE_SENTINEL_FILENAME).is_dir()
    assert not (out / ".swarm-state.json").exists()


# Issue 1765, part 05 -- a run that did not succeed still writes its three
# files in order, and only then exits with the code of its status.


@pytest.mark.parametrize("successes,code", [(2, 3), (0, 1)])
def test_partial_or_failed_run_writes_result_state_done_in_order_then_exits(
    tmp_path: Path, monkeypatch, successes: int, code: int
) -> None:
    import superclaude.cli.swarm.commands as commands
    import superclaude.cli.swarm.dispatch as dispatch
    import superclaude.cli.swarm.reduce as reducer

    spec, out = _start_job(tmp_path, monkeypatch)
    real_dispatch = dispatch.dispatch_wave1

    def workers(*args, **kwargs):
        results = real_dispatch(*args, **kwargs)
        for worker in results[successes:]:
            worker.status = "timeout"
            worker.body = ""  # as the proxy transport reports a timeout
        return results

    monkeypatch.setattr(dispatch, "dispatch_wave1", workers)
    events: list = []
    real_result = reducer.emit_contract
    real_state = commands._write_swarm_state
    real_done = reducer.emit_done_sentinel

    def result_file(*args, **kwargs):
        events.append("result")
        return real_result(*args, **kwargs)

    def state(root, value, job_id):
        if value == "terminal":
            events.append("terminal")
        return real_state(root, value, job_id)

    def done(*args, **kwargs):
        events.append("done")
        return real_done(*args, **kwargs)

    monkeypatch.setattr(reducer, "emit_contract", result_file)
    monkeypatch.setattr(commands, "_write_swarm_state", state)
    monkeypatch.setattr(reducer, "emit_done_sentinel", done)
    result = _start(tmp_path, spec)

    assert events == ["result", "terminal", "done"]
    assert result.exit_code == code, result.output
