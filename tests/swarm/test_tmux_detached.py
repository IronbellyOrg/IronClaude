"""T07.02 -- ``cli/swarm/tmux.py`` detached-run wrapper contract.

Covers the acceptance criteria from
``.dev/releases/Current/MultiModelSwarm/tasklist/phase-7-tasklist.md``:

* ``session_name`` derives ``swarm-<job_id>`` and rejects tmux-illegal
  characters (``:`` / ``.`` / whitespace).
* ``is_tmux_available`` returns False when tmux is missing OR when the
  caller is already inside a tmux session.
* ``has_session`` / ``list_swarm_sessions`` return safe defaults when
  tmux is missing.
* ``attach`` / ``kill`` raise ``TmuxUnavailableError`` when tmux is
  missing; ``attach`` raises ``TmuxSessionMissingError`` for unknown
  job_ids; ``kill`` is idempotent on missing sessions.
* When tmux IS available: ``launch_detached`` spawns a background
  session that survives the launcher exit (verified by killing the
  launching subprocess and confirming ``has_session`` stays True);
  ``kill`` tears it down.
* Module exposes the names required by T07.07 / T07.08 / T07.11.

Tests that require an actual tmux binary are gated on
``shutil.which('tmux')`` -- the suite is "passes or skips cleanly" per
the task's verification clause.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path

import pytest
import yaml

from superclaude.cli.swarm import tmux as swarm_tmux

TMUX_PRESENT = shutil.which("tmux") is not None
NOT_NESTED = "TMUX" not in os.environ

requires_tmux = pytest.mark.skipif(
    not TMUX_PRESENT,
    reason="tmux binary not installed; detached swarm mode unavailable",
)


# ---------------------------------------------------------------------------
# Pure-Python contract -- runs unconditionally
# ---------------------------------------------------------------------------


def test_session_name_prefix_and_round_trip() -> None:
    assert swarm_tmux.SESSION_PREFIX == "swarm-"
    assert swarm_tmux.session_name("abc123") == "swarm-abc123"


@pytest.mark.parametrize(
    "bad_id",
    ["", "has space", "with:colon", "with.dot", "tab\there", "new\nline"],
)
def test_session_name_rejects_illegal_chars(bad_id: str) -> None:
    with pytest.raises(ValueError):
        swarm_tmux.session_name(bad_id)


def test_exported_surface_matches_consumer_tasks() -> None:
    """T07.07 / T07.08 / T07.11 call these names -- pin the surface."""
    for name in (
        "SESSION_PREFIX",
        "TmuxUnavailableError",
        "TmuxSessionMissingError",
        "is_tmux_available",
        "session_name",
        "has_session",
        "launch_detached",
        "attach",
        "kill",
        "list_swarm_sessions",
    ):
        assert hasattr(swarm_tmux, name), f"public surface missing {name!r}"
        assert name in swarm_tmux.__all__, f"{name!r} not exported in __all__"


def test_is_tmux_available_reflects_path_and_nesting() -> None:
    """Mirrors sprint behavior: True iff tmux on PATH AND not inside tmux."""
    actual = swarm_tmux.is_tmux_available()
    expected = TMUX_PRESENT and NOT_NESTED
    assert actual is expected


def test_error_class_hierarchy() -> None:
    assert issubclass(swarm_tmux.TmuxUnavailableError, RuntimeError)
    assert issubclass(swarm_tmux.TmuxSessionMissingError, LookupError)


def test_launch_detached_rejects_empty_command(monkeypatch) -> None:
    """Empty command must raise before any subprocess call."""
    # Force the tmux-availability branch open so the empty-command
    # ValueError is what actually fires (rather than the missing-tmux
    # guard) on hosts without tmux.
    monkeypatch.setattr(swarm_tmux.shutil, "which", lambda _: "/usr/bin/tmux")
    monkeypatch.setattr(swarm_tmux, "has_session", lambda _job_id: False)
    with pytest.raises(ValueError):
        swarm_tmux.launch_detached("job-x", [])


# ---------------------------------------------------------------------------
# tmux-missing path -- exercised when tmux is genuinely absent
# ---------------------------------------------------------------------------


@pytest.mark.skipif(TMUX_PRESENT, reason="this branch only fires when tmux is absent")
def test_no_tmux_paths_are_safe() -> None:
    assert swarm_tmux.is_tmux_available() is False
    assert swarm_tmux.has_session("anything") is False
    assert swarm_tmux.list_swarm_sessions() == []
    with pytest.raises(swarm_tmux.TmuxUnavailableError):
        swarm_tmux.launch_detached("job-x", ["sleep", "1"])
    with pytest.raises(swarm_tmux.TmuxUnavailableError):
        swarm_tmux.attach("job-x")
    with pytest.raises(swarm_tmux.TmuxUnavailableError):
        swarm_tmux.kill("job-x")


@pytest.mark.skipif(
    TMUX_PRESENT, reason="patched-tmux path covers monkeypatched absence"
)
def test_no_tmux_paths_via_monkeypatch(monkeypatch) -> None:
    """Force the no-tmux branch even when tmux IS installed."""
    monkeypatch.setattr(swarm_tmux.shutil, "which", lambda _: None)
    assert swarm_tmux.is_tmux_available() is False
    assert swarm_tmux.has_session("anything") is False
    assert swarm_tmux.list_swarm_sessions() == []
    with pytest.raises(swarm_tmux.TmuxUnavailableError):
        swarm_tmux.launch_detached("job-x", ["sleep", "1"])
    with pytest.raises(swarm_tmux.TmuxUnavailableError):
        swarm_tmux.attach("job-x")
    with pytest.raises(swarm_tmux.TmuxUnavailableError):
        swarm_tmux.kill("job-x")


# When tmux IS available, still exercise the monkeypatched-no-tmux path so
# the no-tmux branches are covered on CI machines that ship tmux.
@requires_tmux
def test_no_tmux_paths_via_monkeypatch_when_tmux_present(monkeypatch) -> None:
    monkeypatch.setattr(swarm_tmux.shutil, "which", lambda _: None)
    assert swarm_tmux.is_tmux_available() is False
    assert swarm_tmux.has_session("anything") is False
    assert swarm_tmux.list_swarm_sessions() == []
    with pytest.raises(swarm_tmux.TmuxUnavailableError):
        swarm_tmux.launch_detached("job-x", ["sleep", "1"])
    with pytest.raises(swarm_tmux.TmuxUnavailableError):
        swarm_tmux.attach("job-x")
    with pytest.raises(swarm_tmux.TmuxUnavailableError):
        swarm_tmux.kill("job-x")


# ---------------------------------------------------------------------------
# Live-tmux integration -- skipped when tmux missing
# ---------------------------------------------------------------------------


def _unique_job_id() -> str:
    return f"t702-{uuid.uuid4().hex[:10]}"


@pytest.fixture
def live_job_id():
    """Yield a unique job_id and guarantee its tmux session is killed."""
    job_id = _unique_job_id()
    try:
        yield job_id
    finally:
        # Best-effort cleanup; ignore errors so a failed launch does not
        # mask the underlying assertion.
        if TMUX_PRESENT and swarm_tmux.has_session(job_id):
            swarm_tmux.kill(job_id)


@requires_tmux
def test_has_session_false_when_missing(live_job_id: str) -> None:
    assert swarm_tmux.has_session(live_job_id) is False


@requires_tmux
def test_kill_missing_is_idempotent(live_job_id: str) -> None:
    assert swarm_tmux.kill(live_job_id) is False
    assert swarm_tmux.kill(live_job_id) is False


@requires_tmux
def test_attach_missing_raises_session_missing(live_job_id: str) -> None:
    with pytest.raises(swarm_tmux.TmuxSessionMissingError):
        # The "attach" itself never blocks because has_session returns
        # False first; no PTY required.
        swarm_tmux.attach(live_job_id)


@requires_tmux
def test_launch_detached_creates_session_and_kill_tears_down(
    live_job_id: str,
) -> None:
    name = swarm_tmux.launch_detached(live_job_id, ["sleep", "30"])
    assert name == f"swarm-{live_job_id}"
    assert swarm_tmux.has_session(live_job_id) is True
    assert name in swarm_tmux.list_swarm_sessions()

    # Idempotent guard: a second launch_detached with the same job_id
    # must refuse rather than clobber.
    with pytest.raises(RuntimeError):
        swarm_tmux.launch_detached(live_job_id, ["sleep", "30"])

    assert swarm_tmux.kill(live_job_id) is True
    # Give tmux a beat to remove the session record.
    for _ in range(20):
        if not swarm_tmux.has_session(live_job_id):
            break
        time.sleep(0.05)
    assert swarm_tmux.has_session(live_job_id) is False
    # Second kill -> no-op.
    assert swarm_tmux.kill(live_job_id) is False


@requires_tmux
def test_detached_session_survives_caller_exit(tmp_path) -> None:
    """AC-008 / FR-014 -- detached session must outlive the launching process.

    We spawn a short-lived Python subprocess that calls
    ``launch_detached`` and immediately exits. After the subprocess is
    gone, the tmux session must still be live until we kill it.
    """
    job_id = _unique_job_id()
    launcher = subprocess.run(
        [
            "python",
            "-c",
            (
                "from superclaude.cli.swarm import tmux as t;"
                f"print(t.launch_detached({job_id!r}, ['sleep', '30']))"
            ),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    try:
        assert launcher.returncode == 0, (
            f"launcher failed: stdout={launcher.stdout!r} stderr={launcher.stderr!r}"
        )
        assert launcher.stdout.strip() == f"swarm-{job_id}"
        # Launching process has exited; session must still be live.
        assert swarm_tmux.has_session(job_id) is True
    finally:
        if swarm_tmux.has_session(job_id):
            swarm_tmux.kill(job_id)


def _completion_spec(tmp_path, enabled=True):
    from superclaude.cli.swarm.commands import _build_spec_from_lens

    spec = _build_spec_from_lens("bare-review")
    spec["job_id"] = "completion-" + uuid.uuid4().hex[:12]
    target = tmp_path / "target with spaces.txt"
    target.write_text("Review this isolated completion test target.\n" * 10)
    spec["target"]["path"] = str(target.resolve())
    spec["output"]["dir"] = str(tmp_path / "out")
    spec["transport"]["kind"] = "stub"
    spec["runtime"]["on_completion"]["write_done_sentinel"] = enabled
    path = tmp_path / "spec with spaces.json"
    path.write_text(json.dumps(spec))
    return spec, path


def _child_env(tmp_path):
    """Forward no caller credentials or configuration to a real child."""
    home = tmp_path / "child home"
    home.mkdir(exist_ok=True)
    tool_dirs = [str(Path(sys.executable).parent)]
    for tool in ("uv", "tmux"):
        executable = shutil.which(tool)
        if executable:
            tool_dirs.append(str(Path(executable).parent))
    return {
        "HOME": str(home),
        "PATH": os.pathsep.join(dict.fromkeys([*tool_dirs, os.defpath])),
        "PYTHONPATH": str(Path(__file__).resolve().parents[2] / "src"),
        "PYTHONDONTWRITEBYTECODE": "1",
        "UV_OFFLINE": "1",
        "UV_NO_MANAGED_PYTHON": "1",
    }


def _assert_completion_bundle(root, out, spec, *, bundle_root=None):
    """Check real contents and inventory, including a relocated test-owned copy."""
    out = out.resolve()
    bundle_root = (bundle_root or out).resolve()
    expected = set()

    def artifact(relative):
        path = bundle_root / relative
        assert path.is_file(), f"missing required artifact: {path}"
        assert path.stat().st_size > 0, f"empty required artifact: {path}"
        expected.add(path.resolve())
        return path

    def recorded(value):
        path = Path(value)
        assert path.is_absolute(), value
        relative = path.resolve().relative_to(out)
        return artifact(relative)

    staged = json.loads(artifact(".swarm-detached-spec.json").read_text())
    manifest = json.loads(artifact("manifest.json").read_text())
    state = json.loads(artifact(".swarm-state.json").read_text())
    contract = yaml.safe_load(artifact("return-contract.yaml").read_text())
    count = spec["workers"]["count"]
    indices = set(range(count))
    assert count > 0
    assert (
        staged["job_id"]
        == manifest["job_id"]
        == state["job_id"]
        == contract["job_id"]
        == spec["job_id"]
    )
    assert Path(staged["output"]["dir"]).resolve() == out
    assert staged["workers"] == spec["workers"]
    assert (
        staged["transport"]["kind"] == manifest["preflight"]["transport_kind"] == "stub"
    )
    assert (
        staged["lens"]
        == manifest["resolved_lens_entry"]["name"]
        == contract["lens"]
        == spec["lens"]
    )
    assert (
        staged["caller"] == manifest["caller"] == contract["caller"] == spec["caller"]
    )
    assert state["state"] == "terminal"
    assert contract["status"] == "success"
    assert (
        manifest["preflight"]["workers_requested"]
        == contract["workers_requested"]
        == contract["workers_succeeded"]
        == count
    )
    assert contract["workers_failed"] == 0
    target_bytes = Path(spec["target"]["path"]).read_bytes()
    # This fixture fits the line cap, so the whole input must be hashed.
    assert len(target_bytes.splitlines()) < spec["target"]["truncation"]["line_cap"]
    checksum = hashlib.sha256(target_bytes).hexdigest()
    assert manifest["preflight"]["target_checksum"] == checksum
    assert contract["target"]["checksum"] == checksum[:12]
    assert contract["target"]["path"] == spec["target"]["path"]
    assert contract["target"]["truncated"] is False

    jsonl = artifact("execution-log.jsonl").read_text().splitlines()
    markdown = artifact("execution-log.md").read_text().splitlines()
    events = [json.loads(line) for line in jsonl]
    assert len(events) == len(markdown) > 0
    for event, line in zip(events, markdown):
        assert event["timestamp"]
        worker = event["worker_index"]
        payload = " ".join(f"{k}={v}" for k, v in sorted(event["payload"].items()))
        assert (
            line
            == (
                f"- [{event['timestamp']}] {event['event_type']} worker={worker if worker is not None else '-'}: {payload}"
            ).rstrip()
        )
        if "job_id" in event["payload"]:
            assert event["payload"]["job_id"] == spec["job_id"]
    shared_model = spec["workers"]["models"][0]
    for event_type in ("worker_start", "worker_done"):
        selected = [e for e in events if e["event_type"] == event_type]
        assert len(selected) == count
        assert {e["worker_index"] for e in selected} == indices
        if event_type == "worker_done":
            for event in selected:
                assert event["payload"]["status"] == "success"
                assert (
                    event["payload"]["model_id"]
                    == event["payload"]["model_label"]
                    == shared_model
                )
    for event in events:
        if event["event_type"] == "terminal":
            assert event["payload"]["status"] == "success"

    user = spec["prompt"]["user_template"].replace(
        "{target_content}", target_bytes.decode()
    )
    prompt = "\n\n".join(p for p in (spec["prompt"]["system"], user) if p)
    digest = hashlib.sha256(f"{shared_model}\0{prompt}".encode()).hexdigest()[:16]
    raw_body = f"stub:{shared_model}:{digest}\n"
    results = contract["output_files"]
    assert len(results) == count
    assert {r["index"] for r in results} == indices
    for field in ("final_path", "meta_path", "raw_path"):
        assert len({recorded(result[field]) for result in results}) == count, (
            f"worker output paths are not distinct: {field}"
        )
    merged = recorded(contract["merged_path"])
    assert merged == bundle_root / "merged.md"
    merged_body = merged.read_text()
    sections = []
    for result in sorted(results, key=lambda r: r["index"]):
        assert result["status"] == "success"
        assert result["model_id"] == result["model_label"] == shared_model
        final = recorded(result["final_path"])
        if result["path"]:
            assert recorded(result["path"]) == final
        assert recorded(result["raw_path"]).read_text() == raw_body
        body = final.read_text()
        frontmatter = yaml.safe_load(body.split("---", 2)[1])
        assert frontmatter["target"] == spec["target"]["path"]
        assert frontmatter["target_checksum"] == checksum
        assert frontmatter["finding_count"] == 0
        assert "## Verdict\n" + raw_body.strip() in body
        meta = json.loads(recorded(result["meta_path"]).read_text())
        assert meta["recipe"] == spec["normalization"]["recipe"] == "bare-review-v1"
        assert meta["schema_version"] == spec["normalization"]["schema_version"]
        assert meta["status"] == "success"
        assert meta["bytes"] == result["bytes"] == len(final.read_bytes())
        sections.append(
            f"## From {shared_model} ({result['elapsed_ms']}ms)\n\n{body.rstrip()}\n"
        )
    assert merged_body == "\n".join(sections)
    enabled = spec["runtime"]["on_completion"]["write_done_sentinel"]
    assert staged["runtime"]["on_completion"]["write_done_sentinel"] is enabled
    assert (bundle_root / "done.json").exists() is enabled
    if enabled:
        marker = json.loads(artifact("done.json").read_text())
        # DoneSentinel carries no job_id; its absolute contract reference binds it.
        assert marker["terminal_status"] == "success"
        assert marker["contract_path"] == str(out / "return-contract.yaml")
        assert marker["atomic_write"] is True
    # Inventory the entire isolated tree, not just the requested destination.
    names = {p.name for p in expected}
    actual = {p.resolve() for p in root.rglob("*") if p.is_file() and p.name in names}
    assert actual == expected, f"misplaced or duplicate artifacts: {actual ^ expected}"


@pytest.mark.parametrize("enabled", [False, True])
@pytest.mark.parametrize("relative_output", [False, True])
@pytest.mark.parametrize("override", [False, True])
def test_detached_parent_defers_completion_to_actual_child(
    tmp_path, monkeypatch, enabled, relative_output, override
):
    from click.testing import CliRunner

    from superclaude.cli.swarm.commands import run_cmd

    env = _child_env(tmp_path)
    monkeypatch.setenv("HOME", env["HOME"])
    spec, path = _completion_spec(tmp_path, enabled)
    out = tmp_path / "requested output"
    destination = out.name if relative_output else str(out)
    spec["output"]["dir"] = "rejected spec output" if override else destination
    path.write_text(json.dumps(spec))
    requests = []
    monkeypatch.setattr(swarm_tmux, "is_tmux_available", lambda: True)

    def launch(job_id, argv, **kwargs):
        assert job_id == spec["job_id"]
        assert not (out / "done.json").exists()
        requests.append((argv, kwargs["cwd"]))
        return swarm_tmux.session_name(job_id)

    monkeypatch.setattr(swarm_tmux, "launch_detached", launch)
    monkeypatch.chdir(tmp_path)
    args = [str(path), "--detached"]
    if override:
        args += ["--output", destination]
    parent = CliRunner().invoke(run_cmd, args)
    assert parent.exit_code == 0, parent.output
    assert not (out / "done.json").exists()
    assert len(requests) == 1
    argv, cwd = requests[0]
    assert Path(cwd).resolve() == out.resolve()
    assert argv[5:7] == ["--output", str(out.resolve())]
    snapshot = Path(argv[-1])
    assert snapshot.is_absolute()
    assert snapshot == out / ".swarm-detached-spec.json"
    # Execute the entire emitted request, without slicing or repairing it.
    child = subprocess.run(
        argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=30
    )
    assert child.returncode == 0, child.stdout + child.stderr
    _assert_completion_bundle(tmp_path, out, spec)
    assert not (tmp_path / "rejected spec output").exists()

    # A test-owned damaged copy proves required-file checks cannot pass vacuously.
    control_root = tmp_path / "sensitivity control"
    copied = control_root / "bundle"
    shutil.copytree(out, copied)
    _assert_completion_bundle(control_root, out, spec, bundle_root=copied)
    copied_contract = copied / "return-contract.yaml"
    original_contract = copied_contract.read_bytes()
    aliased = yaml.safe_load(original_contract)
    aliased["output_files"][1]["raw_path"] = aliased["output_files"][0]["raw_path"]
    copied_contract.write_text(yaml.safe_dump(aliased))
    with pytest.raises(AssertionError, match="worker output paths are not distinct"):
        _assert_completion_bundle(control_root, out, spec, bundle_root=copied)
    copied_contract.write_bytes(original_contract)
    (copied / "merged.md").unlink()
    with pytest.raises(AssertionError, match="missing required artifact"):
        _assert_completion_bundle(control_root, out, spec, bundle_root=copied)


def _patch_launch(monkeypatch, tmp_path):
    """Patch tmux so the parent records its launch request and starts nothing."""
    env = _child_env(tmp_path)
    monkeypatch.setenv("HOME", env["HOME"])
    requests = []
    monkeypatch.setattr(swarm_tmux, "is_tmux_available", lambda: True)

    def launch(job_id, argv, **kwargs):
        requests.append((argv, kwargs["cwd"]))
        return swarm_tmux.session_name(job_id)

    monkeypatch.setattr(swarm_tmux, "launch_detached", launch)
    return env, requests


def _invoke_run(args):
    from click.testing import CliRunner

    from superclaude.cli.swarm.commands import run_cmd

    return CliRunner().invoke(run_cmd, args)


def _lens_target(tmp_path):
    target = tmp_path / "lens-target.txt"
    target.write_text("Review this isolated detached option target.\n" * 10)
    return target


def test_detached_lens_run_carries_the_four_job_options(tmp_path, monkeypatch):
    env, requests = _patch_launch(monkeypatch, tmp_path)
    out = tmp_path / "out"
    parent = _invoke_run(
        [
            "--lens",
            "bare-review",
            "--detached",
            "--transport",
            "stub",
            "--target",
            str(_lens_target(tmp_path)),
            "--output",
            str(out),
            "--reviewers",
            "4",
            "--target-line-cap",
            "100",
            "--timeout-sec",
            "30",
            "--label",
            "L",
        ]
    )
    assert parent.exit_code == 0, parent.output
    staged = json.loads((out / ".swarm-detached-spec.json").read_text())
    assert staged["workers"]["count"] == 4
    assert len(staged["workers"]["models"]) == 4
    assert staged["target"]["truncation"]["line_cap"] == 100
    assert staged["workers"]["timeout_sec"] == 30
    assert staged["caller"]["invocation_label"] == "L"
    assert staged["normalization"]["recipe_args"]["caller_label"] == "L"
    assert len(requests) == 1
    argv, cwd = requests[0]
    # Run the recorded request as it is: the child must see the same job.
    child = subprocess.run(
        argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=30
    )
    assert child.returncode == 0, child.stdout + child.stderr
    manifest = json.loads((out / "manifest.json").read_text())
    assert manifest["preflight"]["workers_requested"] == 4


def test_detached_job_file_without_options_keeps_job_values(tmp_path, monkeypatch):
    _, requests = _patch_launch(monkeypatch, tmp_path)
    spec, path = _completion_spec(tmp_path)
    parent = _invoke_run([str(path), "--detached"])
    assert parent.exit_code == 0, parent.output
    assert len(requests) == 1
    staged = json.loads(
        (Path(spec["output"]["dir"]) / ".swarm-detached-spec.json").read_text()
    )
    assert staged["workers"] == spec["workers"]
    assert staged["target"]["truncation"] == spec["target"]["truncation"]
    assert staged["caller"] == spec["caller"]
    assert staged["normalization"] == spec["normalization"]


def test_detached_reviewers_out_of_range_is_refused_before_launch(
    tmp_path, monkeypatch
):
    _, requests = _patch_launch(monkeypatch, tmp_path)
    out = tmp_path / "out"
    parent = _invoke_run(
        [
            "--lens",
            "bare-review",
            "--detached",
            "--transport",
            "stub",
            "--target",
            str(_lens_target(tmp_path)),
            "--output",
            str(out),
            "--reviewers",
            "9",
        ]
    )
    assert parent.exit_code == 2, parent.output
    assert requests == []
    assert not (out / ".swarm-detached-spec.json").exists()


def test_detached_relative_target_is_staged_absolute_and_found(tmp_path, monkeypatch):
    env, requests = _patch_launch(monkeypatch, tmp_path)
    spec, path = _completion_spec(tmp_path)
    out = tmp_path / "out"
    monkeypatch.chdir(tmp_path)
    parent = _invoke_run(
        [str(path), "--detached", "--target", "target with spaces.txt"]
        + ["--output", str(out)]
    )
    assert parent.exit_code == 0, parent.output
    absolute = str(tmp_path / "target with spaces.txt")
    staged = json.loads((out / ".swarm-detached-spec.json").read_text())
    assert staged["target"]["path"] == absolute
    argv, cwd = requests[0]
    # The child starts in the output folder, where the relative name is absent.
    child = subprocess.run(
        argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=30
    )
    assert child.returncode == 0, child.stdout + child.stderr
    contract = yaml.safe_load((out / "return-contract.yaml").read_text())
    assert contract["status"] == "success"
    manifest = json.loads((out / "manifest.json").read_text())
    assert manifest["target"]["path"] == absolute


def test_detached_absolute_target_is_staged_as_given(tmp_path, monkeypatch):
    _, requests = _patch_launch(monkeypatch, tmp_path)
    spec, path = _completion_spec(tmp_path)
    out = tmp_path / "out"
    monkeypatch.chdir(tmp_path)
    given = str(tmp_path / "target with spaces.txt")
    parent = _invoke_run(
        [str(path), "--detached", "--target", given, "--output", str(out)]
    )
    assert parent.exit_code == 0, parent.output
    assert len(requests) == 1
    staged = json.loads((out / ".swarm-detached-spec.json").read_text())
    assert staged["target"]["path"] == given


def _tree(root):
    return sorted(str(p) for p in root.rglob("*"))


def _refused_before_launch(tmp_path, monkeypatch, change):
    """Run a changed job with --detached; return the result after the no-trace checks."""
    _, requests = _patch_launch(monkeypatch, tmp_path)
    spec, path = _completion_spec(tmp_path)
    change(spec)
    path.write_text(json.dumps(spec))
    assert not Path(spec["output"]["dir"]).exists()
    before = _tree(tmp_path)
    parent = _invoke_run([str(path), "--detached"])
    assert parent.exit_code == 1, parent.output
    assert requests == []
    assert _tree(tmp_path) == before
    return parent


def test_detached_parent_refuses_a_too_small_target(tmp_path, monkeypatch):
    def change(spec):
        Path(spec["target"]["path"]).write_text("tiny\n")

    parent = _refused_before_launch(tmp_path, monkeypatch, change)
    assert "imm4.target_too_small" in parent.output


def test_detached_parent_refuses_a_job_the_schema_refuses(tmp_path, monkeypatch):
    def change(spec):
        spec["not_a_job_field"] = 1

    _refused_before_launch(tmp_path, monkeypatch, change)


@pytest.mark.parametrize(
    ("key", "value", "rule"),
    [
        ("recipe", "no-such-recipe", "normalization.recipe"),
        (
            "recommended_next_command_template",
            "sc:reflect on {job_id",
            "recommended_next_command_template",
        ),
    ],
)
def test_detached_parent_refuses_a_bad_recipe_or_next_command_template(
    tmp_path, monkeypatch, key, value, rule
):
    # Issue 1765, part 04: refused by the parent, before anything is staged.
    def change(spec):
        (spec["normalization"] if key == "recipe" else spec)[key] = value

    parent = _refused_before_launch(tmp_path, monkeypatch, change)
    assert rule in parent.output


def test_detached_parent_refuses_an_empty_model_list(tmp_path, monkeypatch):
    def change(spec):
        spec["transport"]["kind"] = "openai_compat"
        spec["workers"]["models"] = []

    parent = _refused_before_launch(tmp_path, monkeypatch, change)
    assert "inv007.env_missing" in parent.output
    assert list(tmp_path.rglob("return-contract.yaml")) == []


def test_detached_parent_refuses_a_model_list_with_no_usable_name(
    tmp_path, monkeypatch
):
    """Issue 1812: only skipped names means no model can be handed out."""

    def change(spec):
        spec["transport"]["kind"] = "openai_compat"
        spec["workers"]["models"] = ["GLM-5", "glm-6"]

    parent = _refused_before_launch(tmp_path, monkeypatch, change)
    assert "inv007.env_missing" in parent.output


@pytest.mark.parametrize("field", ["base_url_env", "api_key_env"])
def test_detached_parent_refuses_a_proxy_variable_name_that_is_not_a_name(
    tmp_path, monkeypatch, field
):
    """Issue 1812: a key typed into a name field is refused and never printed."""

    def change(spec):
        spec["transport"][field] = "sk-marker-value"

    parent = _refused_before_launch(tmp_path, monkeypatch, change)
    assert "sk-marker-value" not in parent.output


def test_detached_parent_check_does_not_write_into_the_staged_job(
    tmp_path, monkeypatch
):
    from superclaude.cli.swarm.schema import CANONICAL_INJECTION_GUARD_SENTENCE

    _, requests = _patch_launch(monkeypatch, tmp_path)
    spec, path = _completion_spec(tmp_path)
    prompts = tmp_path / "prompts"
    prompts.mkdir()
    (prompts / "system.txt").write_text(
        "Reviewer. " + CANONICAL_INJECTION_GUARD_SENTENCE
    )
    (prompts / "user.txt").write_text("Review: {{target}}")
    (prompts / "meta.yaml").write_text("variables: {}\n")
    spec["lens"] = "custom"
    spec["custom_prompt_dir"] = str(prompts)
    spec["prompt"]["system"] = ""
    spec["prompt"]["user_template"] = ""
    path.write_text(json.dumps(spec))
    parent = _invoke_run([str(path), "--detached"])
    assert parent.exit_code == 0, parent.output
    assert len(requests) == 1
    staged = json.loads(
        (Path(spec["output"]["dir"]) / ".swarm-detached-spec.json").read_text()
    )
    # The folder's text differs from the job's empty fields, so a check that
    # wrote into the staged job would show here.
    assert staged["prompt"]["system"] == ""
    assert staged["prompt"]["user_template"] == ""


def test_detached_staged_job_never_holds_the_server_key(tmp_path, monkeypatch):
    _, requests = _patch_launch(monkeypatch, tmp_path)
    marker = "marker-value-that-must-not-be-staged"
    monkeypatch.setenv("T2ProxyKey", marker)
    monkeypatch.setenv("T2ProxyUrl", "http://127.0.0.1:9")
    for index in (1, 2, 3):
        monkeypatch.setenv(f"T2Model0{index}", f"practice-model-{index}")
    spec, path = _completion_spec(tmp_path)
    spec["transport"]["kind"] = "openai_compat"
    path.write_text(json.dumps(spec))
    parent = _invoke_run([str(path), "--detached"])
    assert parent.exit_code == 0, parent.output
    assert len(requests) == 1
    staged_text = (
        Path(spec["output"]["dir"]) / ".swarm-detached-spec.json"
    ).read_text()
    assert marker not in staged_text


def test_detached_missing_server_settings_are_seen_only_by_the_child(
    tmp_path, monkeypatch
):
    """Pins today's limit: the parent check does not build the transport."""
    env, requests = _patch_launch(monkeypatch, tmp_path)
    for name in ("T2ProxyUrl", "T2ProxyKey"):
        monkeypatch.delenv(name, raising=False)
    spec, path = _completion_spec(tmp_path)
    spec["transport"]["kind"] = "openai_compat"
    path.write_text(json.dumps(spec))
    parent = _invoke_run([str(path), "--detached"])
    assert parent.exit_code == 0, parent.output
    argv, cwd = requests[0]
    # The child gets no server settings, so it stops before any request is made.
    child = subprocess.run(
        argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=30
    )
    assert child.returncode == 1, child.stdout + child.stderr
    assert "T2 proxy env contract incomplete" in child.stdout + child.stderr
    # Issue 1765, part 04: the child ends with a failed result, not with nothing.
    marker = json.loads((Path(spec["output"]["dir"]) / "done.json").read_text())
    assert marker["terminal_status"] == "failed"
    assert Path(marker["contract_path"]).is_file()


@requires_tmux
@pytest.mark.skipif(
    not NOT_NESTED, reason="nested tmux does not support detached launch"
)
@pytest.mark.parametrize("relative_output", [False, True], ids=["absolute", "relative"])
def test_detached_live_cli_child_publishes_completion(
    tmp_path, monkeypatch, relative_output
):
    spec, path = _completion_spec(tmp_path)
    out = tmp_path / "requested output with spaces"
    destination = out.name if relative_output else str(out)
    spec["output"]["dir"] = "rejected spec output"
    path.write_text(json.dumps(spec))
    env = _child_env(tmp_path)
    # Short, case-owned socket directory: Unix socket paths have a small limit.
    private_tmux = tmp_path / "tmux"
    private_tmux.mkdir(mode=0o700)
    env["TMUX_TMPDIR"] = str(private_tmux)
    command = [
        "uv",
        "run",
        "--offline",
        "--no-project",
        "--no-managed-python",
        "--python",
        sys.executable,
        "python",
        "-m",
        "superclaude.cli.main",
        "swarm",
        "run",
        str(path),
        "--detached",
        "--output",
        destination,
    ]
    parent = None
    stdout = stderr = ""

    def diagnostics():
        entries = sorted(p.name for p in out.iterdir())[:30] if out.is_dir() else []
        return (
            f"parent exit={parent.returncode if parent else None}; "
            f"stdout={stdout[:4000]!r}; stderr={stderr[:4000]!r}; "
            f"output entries (at most 30)={entries!r}"
        )

    # In-process has_session/kill must use the same private server as the CLI.
    with monkeypatch.context() as private_env:
        private_env.setenv("TMUX_TMPDIR", str(private_tmux))
        private_env.chdir(tmp_path)
        try:
            parent = subprocess.Popen(
                command,
                cwd=tmp_path,
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            deadline = time.monotonic() + 30
            names = set()
            # Inventory while the real parent/child are alive. Strip values in
            # the pipe, BEFORE the test process captures any environment output.
            while time.monotonic() < deadline:
                inventory = subprocess.run(
                    ["/bin/sh", "-c", "tmux show-environment -g | cut -d= -f1"],
                    env=env,
                    capture_output=True,
                    text=True,
                    timeout=2,
                )
                names = set(inventory.stdout.splitlines())
                if names or parent.poll() is not None:
                    break
                time.sleep(0.05)
            try:
                stdout, stderr = parent.communicate(
                    timeout=max(0.1, deadline - time.monotonic())
                )
            except subprocess.TimeoutExpired:
                parent.kill()
                stdout, stderr = parent.communicate(timeout=5)
                pytest.fail("launching parent timed out: " + diagnostics())
            assert parent.returncode == 0, diagnostics()
            assert names, "no private-server environment inventory: " + diagnostics()
            # Explicit credential-free input names, plus shell/interpreter/UV
            # runtime names. Never copy the caller environment or its values.
            allowed_names = set(env) | {
                "PWD",
                "LC_CTYPE",
                "VIRTUAL_ENV",
                "UV",
                "UV_RUN_RECURSION_DEPTH",
            }
            assert names <= allowed_names, sorted(names - allowed_names)
            print("private-server environment names: " + ", ".join(sorted(names)))
            deadline = time.monotonic() + 15
            while time.monotonic() < deadline and not (out / "done.json").exists():
                if not swarm_tmux.has_session(spec["job_id"]):
                    break
                time.sleep(0.1)
            assert (out / "done.json").is_file(), (
                "child lost or completion timed out: " + diagnostics()
            )
            _assert_completion_bundle(tmp_path, out, spec)
            assert not (tmp_path / "rejected spec output").exists()
        finally:
            if parent is not None and parent.poll() is None:
                parent.kill()
                parent.communicate(timeout=5)
            if swarm_tmux.has_session(spec["job_id"]):
                swarm_tmux.kill(spec["job_id"])
