"""The shared safe writer and the writers moved onto it (issue 1773)."""

from __future__ import annotations

import os
import stat
from pathlib import Path

import pytest

from superclaude.cli.engine import atomic


def mode_of(path: Path) -> int:
    return stat.S_IMODE(path.stat().st_mode)


@pytest.fixture
def events(monkeypatch, tmp_path):
    """The fsync and rename calls under ``tmp_path``, in order, whichever module makes them.

    Other paths are ignored: in a CI worker, code left running by an earlier test also renames.
    """
    seen: list[str] = []
    real_fsync, real_replace = os.fsync, os.replace
    root = os.path.realpath(tmp_path) + os.sep

    def inside(path) -> bool:
        return (os.path.realpath(path) + os.sep).startswith(root)

    def fsync(fd):
        if inside(f"/proc/self/fd/{fd}"):
            seen.append("dir" if stat.S_ISDIR(os.fstat(fd).st_mode) else "fsync")
        real_fsync(fd)

    def replace(src, dst):
        if inside(dst):
            seen.append("replace")
        real_replace(src, dst)

    monkeypatch.setattr(os, "fsync", fsync)
    monkeypatch.setattr(os, "replace", replace)
    return seen


def test_flushes_before_the_rename(tmp_path, events):
    target = tmp_path / "f"
    assert atomic.write_bytes(target, b"new") == 3
    assert target.read_bytes() == b"new"
    assert events == ["fsync", "replace"]


@pytest.mark.parametrize("name", ["n" * 250, "é" * 120, "漢" * 42])
def test_a_long_target_name_still_writes(tmp_path, monkeypatch, name):
    temporary = []
    real = os.replace

    def replace(src, dst):
        temporary.append(os.fsencode(Path(src).name))
        real(src, dst)

    monkeypatch.setattr(os, "replace", replace)
    atomic.write_bytes(tmp_path / name, b"x")
    assert (tmp_path / name).read_bytes() == b"x"
    # 54 bytes: fits filesystems whose name limit is far below the usual 255.
    assert len(temporary[-1]) <= 54


def test_sync_dir_flushes_the_folder_after_the_rename(tmp_path, events):
    atomic.write_bytes(tmp_path / "f", b"x", sync_dir=True)
    assert events == ["fsync", "replace", "dir"]


@pytest.mark.parametrize("error", [OSError("boom"), KeyboardInterrupt()])
def test_a_failure_keeps_the_old_file_and_leaves_nothing(tmp_path, monkeypatch, error):
    target = tmp_path / "f"
    target.write_bytes(b"old")

    def fail(src, dst):
        raise error

    monkeypatch.setattr(os, "replace", fail)
    with pytest.raises(type(error)):
        atomic.write_bytes(target, b"new")
    assert target.read_bytes() == b"old"
    assert [p.name for p in tmp_path.iterdir()] == ["f"]


def test_default_mode_is_the_mode_of_a_plain_write(tmp_path):
    old = os.umask(0o027)
    try:
        (tmp_path / "plain").write_bytes(b"x")
        atomic.write_bytes(tmp_path / "ours", b"x")
    finally:
        os.umask(old)
    assert mode_of(tmp_path / "ours") == mode_of(tmp_path / "plain") == 0o640


def test_exact_mode_is_private_until_the_content_is_complete(tmp_path, monkeypatch):
    seen = []
    real_chmod = os.chmod

    def chmod(path, mode):
        seen.append((mode_of(Path(path)), Path(path).read_bytes()))
        real_chmod(path, mode)

    monkeypatch.setattr(os, "chmod", chmod)
    atomic.write_bytes(tmp_path / "f", b"secret", exact_mode=0o644)
    assert seen == [(0o600, b"secret")]
    assert mode_of(tmp_path / "f") == 0o644


def _assert_flushed_then_renamed(events):
    assert events == ["fsync", "replace"]


def test_manifest_save_flushes(tmp_path, events):
    from superclaude.cli.review import manifest

    manifest.save(tmp_path / "m.json", {"a": 1})
    _assert_flushed_then_renamed(events)


def test_decide_cases_write_flushes(tmp_path, events):
    from superclaude.cli.review.decide.eval import cases

    cases.write_text(tmp_path / "c", "x")
    _assert_flushed_then_renamed(events)


def test_decide_run_state_flushes(tmp_path, events, monkeypatch):
    from superclaude.cli.review.decide.eval import calls

    monkeypatch.setattr(calls, "validate_run_state", lambda state: [])
    calls.write_run_state(tmp_path / "s.json", {})
    _assert_flushed_then_renamed(events)
    assert mode_of(tmp_path / "s.json") == 0o600


def test_decide_score_json_flushes(tmp_path, events):
    from superclaude.cli.review.decide.eval import score

    score._write_json(tmp_path / "s.json", {})
    _assert_flushed_then_renamed(events)
    assert mode_of(tmp_path / "s.json") == 0o600


def test_decide_report_write_flushes(tmp_path, events):
    from superclaude.cli.review.decide.eval import report

    report._write(tmp_path / "r.md", "x")
    _assert_flushed_then_renamed(events)
    assert mode_of(tmp_path / "r.md") == 0o600


def test_publish_step_flushes_all_three_before_renaming(tmp_path, events):
    from superclaude.cli.review import manifest

    path = tmp_path / "m.json"
    manifest.save(path, {"state": "validated", "stages": {}})
    events.clear()
    contents = {name: b"x" for name in manifest.PUBLISH_FILES}
    manifest.publish_files(tmp_path, contents, path, commit=lambda *_: None)
    assert events == ["fsync"] * 3 + ["replace"] * 3


def test_init_lite_scaffold_flushes(tmp_path, events, monkeypatch):
    from superclaude.cli import init_lite

    target = tmp_path / "d" / "f.md"
    monkeypatch.setattr(init_lite, "_scaffold_targets", lambda root: [(target, "x")])
    before = os.umask(0o027)
    try:
        init_lite._write_scaffold(tmp_path, False)
    finally:
        os.umask(before)
    assert events == ["fsync", "replace"]
    assert mode_of(target) == 0o640


def test_settings_writer_flushes(tmp_path, events):
    from superclaude.cli.install_hooks import write_user_json

    write_user_json(tmp_path / "settings.json", {})
    assert events == ["fsync", "replace"]
    assert mode_of(tmp_path / "settings.json") == 0o600


def test_codegraph_private_writer_flushes(tmp_path, events):
    from superclaude.cli.install_codegraph import _write_private

    _write_private(tmp_path / "d" / "f", "x")
    assert events == ["fsync", "replace"]
    assert mode_of(tmp_path / "d" / "f") == 0o600


def _assert_private_and_flushed(path, events):
    assert events == ["fsync", "replace"]
    assert mode_of(path) == 0o600


@pytest.mark.parametrize(
    "writer,arg,name",
    [
        ("_write_rotation", 1, "_rotation_path"),
        ("_write_rate_wait", None, "_rate_wait_path"),
    ],
)
def test_dispatch_writers_flush(tmp_path, events, writer, arg, name):
    from datetime import datetime, timezone
    from types import SimpleNamespace

    from superclaude.cli.issue_watch import dispatch

    base = SimpleNamespace(state_dir=tmp_path)
    getattr(dispatch, writer)(base, arg or datetime.now(timezone.utc))
    _assert_private_and_flushed(getattr(dispatch, name)(base), events)


def test_launch_prompt_note_flushes(tmp_path, events):
    from superclaude.cli.issue_watch import cycle

    cycle._remember_prompt(tmp_path, 1, "p")
    _assert_private_and_flushed(tmp_path / cycle.PROMPTS_FILE, events)


def test_cancelled_note_flushes(tmp_path, events):
    from datetime import datetime, timezone

    from superclaude.cli.issue_watch import notice

    assert notice.remember_cancelled(tmp_path, 1, 2, datetime.now(timezone.utc))
    _assert_private_and_flushed(tmp_path / notice.CANCELLED_FILE, events)


def test_first_run_enable_flushes(tmp_path, events, monkeypatch):
    from superclaude.cli.issue_watch import first_run

    monkeypatch.setattr(first_run.cycle, "load_config", lambda path: None)
    config = tmp_path / "c.json"
    assert first_run._enable(config, {})
    _assert_private_and_flushed(config, events)


@pytest.fixture
def umask_027():
    before = os.umask(0o027)
    yield
    os.umask(before)


def test_swarm_state_flushes(tmp_path, events, umask_027):
    from superclaude.cli.swarm.models import SwarmState
    from superclaude.cli.swarm.state import write_state

    write_state(tmp_path / "s.json", SwarmState(job_id="j"))
    assert events == ["fsync", "replace"]
    assert mode_of(tmp_path / "s.json") == 0o640


def test_swarm_state_failure_keeps_the_old_file(tmp_path, monkeypatch):
    from superclaude.cli.swarm.models import SwarmState
    from superclaude.cli.swarm.state import write_state

    target = tmp_path / "s.json"
    target.write_text("old")

    def fail(src, dst):
        raise OSError("boom")

    monkeypatch.setattr(os, "replace", fail)
    with pytest.raises(OSError):
        write_state(target, SwarmState(job_id="j"))
    assert target.read_text() == "old"


def test_swarm_killed_sentinel_flushes(tmp_path, events, umask_027):
    from superclaude.cli.swarm import commands

    path = commands._emit_killed_done_sentinel(tmp_path)
    assert events == ["fsync", "replace"]
    assert mode_of(path) == 0o640


def test_swarm_detached_snapshot_flushes(tmp_path, events, umask_027, monkeypatch):
    import click

    from superclaude.cli.swarm import commands, preflight, tmux

    monkeypatch.setattr(tmux, "is_tmux_available", lambda: True)
    monkeypatch.setattr(tmux, "launch_detached", lambda *a, **k: "s")
    monkeypatch.setattr(preflight, "run_preflight", lambda *a, **k: None)
    spec = {"job_id": "j", "output": {"dir": str(tmp_path / "out")}}
    with pytest.raises(click.exceptions.Exit) as done:
        commands._launch_detached_run(spec_dict=spec, input_mode="m")
    assert done.value.exit_code == 0
    assert events == ["fsync", "replace"]
    snapshot = tmp_path / "out" / commands.DETACHED_SPEC_SNAPSHOT_FILENAME
    assert mode_of(snapshot) == 0o640


def test_swarm_scaffold_flushes(tmp_path, events):
    from superclaude.cli.swarm import commands

    commands._write_scaffold_atomic(tmp_path / "s.yaml", "x")
    assert events == ["fsync", "replace"]
    assert mode_of(tmp_path / "s.yaml") == 0o600


def test_reflect_sidecar_flushes(tmp_path, events, umask_027):
    from superclaude.cli.reflect import runner
    from superclaude.cli.reflect.models import ReflectResult, Verdict

    result = ReflectResult(list(Verdict)[0], None, None, "r", None, None)
    path = runner.write_sidecar(
        tmp_path / "out", result, env_alias_count=1, write_status="written"
    )
    assert events == ["fsync", "replace"]
    assert mode_of(path) == 0o640


def test_recommend_cache_flushes(tmp_path, events, umask_027):
    from superclaude.cli.recommend.cache import LookupCache

    LookupCache(path=tmp_path / "c.yaml", surface_hash="h").save()
    assert events == ["fsync", "replace"]
    assert mode_of(tmp_path / "c.yaml") == 0o640


def test_secret_scan_write_flushes(tmp_path, events):
    from superclaude.cli import secret_scan

    secret_scan._write(tmp_path / "f", b"x")
    assert events == ["fsync", "replace"]
    assert mode_of(tmp_path / "f") == 0o600


def test_sanitize_output_flushes(tmp_path, events, umask_027):
    import logging

    from superclaude.cli.pipeline.validation_text import sanitize_output

    target = tmp_path / "o.md"
    target.write_text("chatter\n---\na: 1\n---\n")
    assert sanitize_output(target, logger=logging.getLogger("t")) > 0
    assert events == ["fsync", "replace"]
    assert mode_of(target) == 0o640


def test_audit_checkpoint_flushes(tmp_path, events):
    from superclaude.cli.audit.checkpoint import CheckpointState, CheckpointWriter

    CheckpointWriter(tmp_path / "p.json").write(CheckpointState("r", 1))
    assert events == ["fsync", "replace"]
    assert mode_of(tmp_path / "p.json") == 0o600


def test_sweep_cache_flushes(tmp_path, events):
    from superclaude.cli.sweep.cache import Cache

    cache = Cache(tmp_path, scope=None)
    (tmp_path / "k").mkdir()
    cache.save("k", "key", {})
    assert events == ["fsync", "replace"]
    assert mode_of(cache._path("k", "key")) == 0o600


def test_run_log_snapshot_flushes(tmp_path, events, umask_027):
    from superclaude.pr_submit.run_log import RunLog

    log = RunLog(1, tmp_path)
    events.clear()
    log.materialize_snapshot()
    assert events == ["fsync", "replace"]
    assert mode_of(log.snapshot_path) == 0o640
