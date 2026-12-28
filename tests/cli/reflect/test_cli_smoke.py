"""CLI smoke tests for ``superclaude reflect`` -- help/flags/dry-run/print-command.

The dry-run and print-command paths must never construct ``ClaudeProcess`` (FR-12),
asserted via ``assert_not_called``.
"""

from __future__ import annotations

import os
import subprocess
import sys
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest
import yaml

import superclaude.cli.reflect.config as config_mod
from superclaude.cli.reflect.commands import _build_inner_command, reflect_group
from superclaude.cli.reflect.config import resolve_config
from superclaude.cli.reflect.runner import ReflectRunner
from superclaude.cli.swarm.commands import ModelPoolTooSmallError
from superclaude.cli.swarm.transports.openai_compat import TransportEnvError

from .conftest import _FAKE_BASE, _FAKE_HEAD

_SPEC9_FLAGS = [
    "--tmux",
    "--print-command",
    "--no-promote",
    "--promote",
    "--timeout",
    "--depth",
    "--output",
    "--allow-single-vendor",
    "--dry-run",
    "--resume",
    # Auto-fix evolution flags (D1/D3/D6).
    "--fix",
    "--no-fix",
    "--max-fix-iterations",
    "--base",
    # FR-RH1 reachability gate flag-pair.
    "--reachability",
    "--no-reachability",
]


def test_group_help_shows_run(cli_runner) -> None:
    result = cli_runner.invoke(reflect_group, ["--help"])
    assert result.exit_code == 0
    assert "run" in result.output


def test_run_help_shows_all_spec9_flags(cli_runner) -> None:
    result = cli_runner.invoke(reflect_group, ["run", "--help"])
    assert result.exit_code == 0
    for flag in _SPEC9_FLAGS:
        assert flag in result.output, f"missing option in help: {flag}"


@pytest.mark.usefixtures("patch_runner_env")
def test_dry_run_never_launches(cli_runner, temp_tasklist, patch_git) -> None:
    """--dry-run derives + previews but never constructs ClaudeProcess (case 9)."""
    with patch("superclaude.cli.reflect.runner.ClaudeProcess") as mock_cls:
        result = cli_runner.invoke(
            reflect_group, ["run", str(temp_tasklist), "--dry-run"]
        )
    assert result.exit_code == 0
    mock_cls.assert_not_called()


@pytest.mark.usefixtures("patch_runner_env")
@pytest.mark.usefixtures("single_process_route")
def test_print_command_prints_and_never_launches(
    cli_runner, temp_tasklist, patch_git
) -> None:
    """--print-command prints the composed command and never launches (case 13)."""
    with patch("superclaude.cli.reflect.runner.ClaudeProcess") as mock_cls:
        result = cli_runner.invoke(
            reflect_group, ["run", str(temp_tasklist), "--print-command"]
        )
    assert result.exit_code == 0
    assert "/sc:reflect --mode post" in result.output
    assert "claude --print" in result.output
    mock_cls.assert_not_called()


def test_nonexistent_tasklist_is_nonzero(cli_runner) -> None:
    """A nonexistent tasklist path exits non-zero (Click exists=True guard)."""
    result = cli_runner.invoke(reflect_group, ["run", "/no/such/tasklist-xyz.md"])
    assert result.exit_code != 0


@pytest.mark.usefixtures("patch_runner_env")
def test_print_command_argv_preview_matches_build_command(
    cli_runner, temp_tasklist, patch_git
) -> None:
    """F6: the --print-command argv preview byte-matches the RESTRICTED
    ``build_command()`` for the Tier-1 review child (L1b, reviewer_profile=True),
    and still never constructs ClaudeProcess (FR-12).

    Post-Phase-3 the restricted preview DROPS ``--tools default`` and
    ``--dangerously-skip-permissions`` (the write/permission tokens) and keeps
    ``--no-session-persistence``, mirroring the restricted ``build_command()``.
    ``--max-turns`` precedes ``--output-format stream-json``.
    """
    with patch("superclaude.cli.reflect.runner.ClaudeProcess") as mock_cls:
        result = cli_runner.invoke(
            reflect_group, ["run", str(temp_tasklist), "--print-command"]
        )
    assert result.exit_code == 0
    out = result.output
    # --no-session-persistence is still emitted in the restricted preview.
    assert "--no-session-persistence" in out
    # The restricted preview OMITS the write/permission tokens.
    assert "--tools default" not in out
    assert "--dangerously-skip-permissions" not in out
    # --output-format stream-json follows --max-turns (real builder order).
    assert "--max-turns" in out
    assert "--output-format stream-json" in out
    assert out.index("--max-turns") < out.index("--output-format stream-json")
    # FR-12: the preview must NOT construct ClaudeProcess.
    mock_cls.assert_not_called()


@pytest.mark.parametrize("preview_flag", ["--dry-run", "--print-command"])
def test_tmux_preview_launches_nothing(
    cli_runner, temp_tasklist, monkeypatch, patch_git, patch_runner_env, preview_flag
) -> None:
    """A preview with --tmux opens no window and runs no inner command."""
    import superclaude.cli.reflect.commands as commands_mod

    launched = []
    monkeypatch.setattr(commands_mod, "_is_tmux_available", lambda: True)
    monkeypatch.setattr(
        commands_mod, "_launch_tmux", lambda config: launched.append(config) or 0
    )
    before = temp_tasklist.read_bytes()
    with patch("superclaude.cli.reflect.runner.ClaudeProcess") as mock_cls:
        result = cli_runner.invoke(
            reflect_group, ["run", str(temp_tasklist), "--tmux", preview_flag]
        )
    assert result.exit_code == 0, result.output
    assert launched == []
    mock_cls.assert_not_called()
    assert temp_tasklist.read_bytes() == before


def _window_config(tmp_path):
    return SimpleNamespace(
        tasklist_path=tmp_path / "TASK.md",
        output_dir=tmp_path / "reflect-out",
        depth="deep",
        timeout_seconds=600,
        transport="stub",
        reviewers=3,
        promote=True,
        allow_single_vendor=False,
        isolate_reviewers=False,
        reachability=True,
        resume=False,
        base_override=None,
        tier2_fallback_enabled=False,
        fix=False,
        max_fix_iterations=2,
    )


def _fake_window_run(monkeypatch, *, session_exists=False, start_fails=False):
    """Stub every window call; the inner run "fails" without writing a code."""
    import superclaude.cli.reflect.commands as commands_mod

    calls = []

    def fake_run(argv, **kwargs):
        calls.append(argv[1])
        if argv[1] == "has-session":
            return SimpleNamespace(returncode=0 if session_exists else 1)
        if argv[1] == "new-session" and start_fails:
            raise subprocess.CalledProcessError(1, argv)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr(commands_mod.subprocess, "run", fake_run)
    return commands_mod, calls


def test_tmux_never_reports_an_old_result(tmp_path, monkeypatch) -> None:
    commands_mod, _ = _fake_window_run(monkeypatch)
    config = _window_config(tmp_path)
    config.output_dir.mkdir()
    (config.output_dir / ".reflect-exitcode").write_text("0", encoding="utf-8")

    assert commands_mod._launch_tmux(config) == 2


@pytest.mark.parametrize("failure", ["session_exists", "start_fails", "unlink"])
def test_tmux_launch_problems_are_blocked_with_a_message(
    tmp_path, monkeypatch, capsys, failure
) -> None:
    commands_mod, calls = _fake_window_run(
        monkeypatch,
        session_exists=failure == "session_exists",
        start_fails=failure == "start_fails",
    )
    config = _window_config(tmp_path)
    config.output_dir.mkdir()
    sentinel = config.output_dir / ".reflect-exitcode"
    if failure == "unlink":
        sentinel.mkdir()  # unlink() of a directory raises OSError
    else:
        sentinel.write_text("0", encoding="utf-8")

    assert commands_mod._launch_tmux(config) == 2
    assert capsys.readouterr().err.startswith("reflect: ")
    assert "kill-session" not in calls
    if failure != "start_fails":
        assert "new-session" not in calls
    if failure == "session_exists":
        assert sentinel.read_text(encoding="utf-8") == "0"


def test_tmux_inner_command_runs_this_interpreter(tmp_path) -> None:
    cmd = _build_inner_command(_window_config(tmp_path))
    assert cmd[:2] == [sys.executable, "-c"]
    assert cmd[3:5] == ["reflect", "run"]


def test_tmux_inner_command_ignores_a_package_in_the_checkout(tmp_path) -> None:
    """A `superclaude` folder in the folder the window starts in must not run."""
    shadow = tmp_path / "superclaude"
    shadow.mkdir()
    (shadow / "__init__.py").write_text("raise SystemExit(7)\n", encoding="utf-8")

    cmd = _build_inner_command(_window_config(tmp_path))
    result = subprocess.run(
        [*cmd[:3], "--version"], cwd=tmp_path, capture_output=True, text=True
    )

    assert result.returncode == 0, result.stdout + result.stderr


def test_tmux_inner_command_forwards_isolate_reviewers(tmp_path) -> None:
    """--tmux inner reinvocation preserves explicit reviewer isolation."""
    config = SimpleNamespace(
        tasklist_path=tmp_path / "TASK.md",
        output_dir=tmp_path / "reflect-out",
        depth="deep",
        timeout_seconds=600,
        transport="stub",
        reviewers=3,
        promote=True,
        allow_single_vendor=False,
        isolate_reviewers=True,
        reachability=True,
        resume=False,
        base_override=None,
        tier2_fallback_enabled=True,
        fix=True,
        max_fix_iterations=4,
    )

    cmd = _build_inner_command(config)

    assert "--fix" in cmd
    assert cmd[cmd.index("--max-fix-iterations") + 1] == "4"
    assert "--isolate-reviewers" in cmd
    assert "--no-isolate-reviewers" not in cmd
    # The Tier-2 fallback state is forwarded explicitly so the inner foreground
    # reinvocation does not silently reset it ON.
    assert "--tier2-fallback" in cmd
    assert "--no-tier2-fallback" not in cmd


def test_tmux_inner_command_forwards_no_isolate_reviewers(tmp_path) -> None:
    """--tmux inner reinvocation preserves explicit reviewer-isolation opt-out."""
    config = SimpleNamespace(
        tasklist_path=tmp_path / "TASK.md",
        output_dir=tmp_path / "reflect-out",
        depth="deep",
        timeout_seconds=600,
        transport="stub",
        reviewers=3,
        promote=True,
        allow_single_vendor=False,
        isolate_reviewers=False,
        reachability=True,
        resume=False,
        base_override=None,
        tier2_fallback_enabled=False,
        fix=False,
        max_fix_iterations=2,
    )

    cmd = _build_inner_command(config)

    assert "--no-isolate-reviewers" in cmd
    # A disabled fallback state forwards --no-tier2-fallback explicitly.
    assert "--no-tier2-fallback" in cmd
    assert "--tier2-fallback" not in cmd
    assert "--isolate-reviewers" not in cmd


def test_config_stop_writes_blocked_sidecar(
    cli_runner, temp_tasklist, tmp_path
) -> None:
    """F4: a config/preflight STOP writes a BLOCKED wrapper-result.yaml sidecar
    when an output dir is resolvable (FR-7).

    The tasklist exists (so Click's exists=True guard passes and an output dir
    IS resolvable), and ``resolve_config`` is patched to raise ``ValueError``
    for a non-tasklist reason, exercising the config-STOP handler path. Pre-fix
    no sidecar was written; post-fix one exists with ``verdict: blocked``.
    """
    out_dir = tmp_path / "out"
    with patch(
        "superclaude.cli.reflect.config.resolve_config",
        side_effect=ValueError("config-error"),
    ):
        result = cli_runner.invoke(
            reflect_group,
            ["run", str(temp_tasklist), "--output", str(out_dir)],
        )
    assert result.exit_code == 2
    sidecar = out_dir / "wrapper-result.yaml"
    assert sidecar.exists()
    data = yaml.safe_load(sidecar.read_text(encoding="utf-8"))
    assert data["verdict"] == "blocked"


def test_config_error_sidecar_carries_error_detail(
    cli_runner, temp_tasklist, tmp_path
) -> None:
    """B2: a config STOP records the real cause in the sidecar ``error_detail``
    while ``reason`` stays byte-stable ``config-error`` and ``error_detail`` never
    leaks into the committable tasklist frontmatter.

    Patches ``resolve_config`` to raise the post-C2 actionable message; the
    config-STOP handler must surface that cause (truncated) via the sidecar-only
    ``error_detail`` field. Pre-fix the field did not exist.
    """
    out_dir = tmp_path / "out"
    with patch(
        "superclaude.cli.reflect.config.resolve_config",
        side_effect=ValueError(
            "base-unresolved: 'master' did not resolve; "
            "pass --base <ref> or set frontmatter start_commit"
        ),
    ):
        result = cli_runner.invoke(
            reflect_group,
            ["run", str(temp_tasklist), "--output", str(out_dir)],
        )
    assert result.exit_code == 2
    sidecar = out_dir / "wrapper-result.yaml"
    assert sidecar.exists()
    data = yaml.safe_load(sidecar.read_text(encoding="utf-8"))
    assert data["verdict"] == "blocked"
    # The real cause is carried in the sidecar-only error_detail field...
    assert "base-unresolved" in data["error_detail"]
    # ...while reason stays byte-stable.
    assert data["reason"] == "config-error"
    # error_detail must NEVER reach the committable tasklist frontmatter.
    tasklist_after = temp_tasklist.read_text(encoding="utf-8")
    assert "error_detail" not in tasklist_after
    # Explicitly pin that no frontmatter writeback ran on the config-STOP path:
    # the config STOP exits (sys.exit(2)) before write_reflect_post, so the
    # reflect_post block stays the empty stub — a leak is structurally impossible
    # here because _build_reflect_post_value never executes on this path. Parse
    # the frontmatter and assert reflect_post is still empty/falsy (robust to
    # harmless fixture formatting changes, unlike a brittle exact-literal match).
    frontmatter_after = yaml.safe_load(tasklist_after.split("---", 2)[1])
    assert not frontmatter_after.get("reflect_post")


def test_base_unresolved_message_is_actionable(temp_tasklist, monkeypatch) -> None:
    """C2: the master-only resolve path is byte-identical (exactly ONE merge-base
    call, no extra git call), and the main-only STOP raises an ACTIONABLE
    ``base-unresolved`` naming the ``--base`` / ``start_commit`` remediation.
    """
    # Strip frontmatter start_commit so both blocks exercise the merge-base branch.
    text = temp_tasklist.read_text(encoding="utf-8").replace(
        f'start_commit: "{_FAKE_BASE}"', 'start_commit: ""'
    )
    temp_tasklist.write_text(text, encoding="utf-8")
    # The default branch is the development role of the roles file committed on origin/HEAD.
    roles_text = "[roles]\n\tdevelopment = integration\n"

    # ---- master-only path: resolution unchanged, exactly ONE merge-base call ----
    def _fake_git_master(cwd, *args):
        if args == ("show", "refs/remotes/origin/HEAD:.github/branch-roles.conf"):
            return roles_text
        if args[:2] == ("rev-parse", "--verify"):
            return args[2].removesuffix("^{commit}")
        if args and args[0] == "rev-parse":
            return _FAKE_HEAD
        if args and args[0] == "merge-base":
            return _FAKE_BASE
        return ""

    mock = MagicMock(side_effect=_fake_git_master)
    monkeypatch.setattr(config_mod, "_git", mock)
    config = resolve_config(str(temp_tasklist), depth="standard", model="test-model")
    assert config.base == _FAKE_BASE
    # Count merge-base SPECIFICALLY (the same mock also records show and rev-parse
    # HEAD and pinning the base, so total call_count == 4). Proves no EXTRA merge-base git call was added.
    # The fake is invoked as _git(cwd, *args) so "merge-base" is in c.args.
    merge_base_calls = [c for c in mock.call_args_list if "merge-base" in c.args]
    assert len(merge_base_calls) == 1
    assert (
        merge_base_calls[0].args[-1] == "integration"
    )  # the roles file's development value
    # Exactly FOUR git calls: show, merge-base, pin the base, rev-parse HEAD.
    assert mock.call_count == 4

    # ---- main-only path: master doesn't exist -> actionable base-unresolved ----
    def _fake_git_main_only(cwd, *args):
        if args == ("show", "refs/remotes/origin/HEAD:.github/branch-roles.conf"):
            return roles_text
        if args and args[0] == "rev-parse":
            return _FAKE_HEAD
        if args and args[0] == "merge-base":
            raise subprocess.CalledProcessError(128, ["git", "merge-base"])
        return ""

    monkeypatch.setattr(config_mod, "_git", MagicMock(side_effect=_fake_git_main_only))
    with pytest.raises(ValueError, match="base-unresolved") as excinfo:
        resolve_config(str(temp_tasklist), depth="standard", model="test-model")
    # The C2 actionable guidance names the remediation path.
    assert "pass --base" in str(excinfo.value)
    assert "start_commit" in str(excinfo.value)


def test_runner_crash_writes_blocked_runner_error_sidecar(
    cli_runner, temp_tasklist, tmp_path, patch_git
) -> None:
    """D2: a non-ValueError raised inside ``ReflectRunner.run()`` writes a BLOCKED
    ``reason="runner-error"`` sidecar carrying ``error_detail`` then re-raises, so
    the crash still yields a non-zero exit (no bare traceback swallow).

    ``patch_git`` is REQUIRED: without it ``resolve_config`` calls the real
    ``config._git`` in a non-git tmp dir and STOPs with a ``config-error`` sidecar
    BEFORE ``run`` is reached — which would make ``reason == "runner-error"`` fail.
    Stubbing git lets ``resolve_config`` resolve cleanly so control reaches the
    patched ``run`` and the D2 wrap produces the ``runner-error`` sidecar.
    """
    out_dir = tmp_path / "out"
    with patch.object(ReflectRunner, "run", side_effect=RuntimeError("boom")):
        result = cli_runner.invoke(
            reflect_group,
            ["run", str(temp_tasklist), "--output", str(out_dir)],
        )
    assert result.exit_code != 0
    sidecar = out_dir / "wrapper-result.yaml"
    assert sidecar.exists()
    data = yaml.safe_load(sidecar.read_text(encoding="utf-8"))
    assert data["verdict"] == "blocked"
    assert "error_detail" in data
    assert "boom" in data["error_detail"]
    # runner-error distinguishes a crash sidecar from a config-STOP (config-error).
    assert data["reason"] == "runner-error"
    # D2 re-raises the original crash (bare ``raise``); under the default
    # catch_exceptions=True the CliRunner CAPTURES it into result.exception, proving
    # the wrapper wrote the sidecar AND re-raised rather than swallowing via sys.exit.
    assert isinstance(result.exception, RuntimeError)


# Issue 564: missing T2 proxy settings and a too-small model pool are expected
# configuration failures. They must end as a blocked result (exit code 2), not as
# a crash (exit code 1 with a traceback), while every other exception still
# propagates. ``SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE`` is cleared in each test: a
# test run inside a reflect child would otherwise exit 0 at the group callback.
_WRAPPER_MARKER_ENV = "SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE"


@pytest.mark.parametrize(
    ("raised", "expected_fragments"),
    [
        (
            TransportEnvError(("T2ProxyUrl", "T2ProxyKey", "T2Model01..9")),
            ("T2ProxyUrl", "T2ProxyKey"),
        ),
        (ModelPoolTooSmallError(1, 3), ("T2Model0N", "1 model(s)", "3 worker(s)")),
    ],
    ids=["transport-env-error", "model-pool-too-small"],
)
def test_expected_config_error_exits_blocked_with_sidecar(
    cli_runner,
    temp_tasklist,
    tmp_path,
    patch_git,
    monkeypatch,
    raised,
    expected_fragments,
) -> None:
    """Issue 564: an expected configuration error raised inside ``run()`` exits 2."""
    monkeypatch.delenv(_WRAPPER_MARKER_ENV, raising=False)
    out_dir = tmp_path / "out"
    with patch.object(ReflectRunner, "run", side_effect=raised):
        result = cli_runner.invoke(
            reflect_group,
            ["run", str(temp_tasklist), "--output", str(out_dir)],
        )
    assert result.exit_code == 2
    # A SystemExit, not the crash: the exception is not the raised class.
    assert not isinstance(result.exception, type(raised))
    first_line = result.output.splitlines()[0]
    assert first_line.startswith("reflect: blocked (runner-error)")
    assert "Traceback" not in result.output
    for fragment in expected_fragments:
        assert fragment in first_line
    data = yaml.safe_load((out_dir / "wrapper-result.yaml").read_text(encoding="utf-8"))
    assert data["verdict"] == "blocked"
    assert data["reason"] == "runner-error"
    assert data["error_detail"]
    for fragment in expected_fragments:
        assert fragment in data["error_detail"]
    assert (out_dir / ".reflect-exitcode").read_text(encoding="utf-8").strip() == "2"


def test_unexpected_runtime_error_still_propagates_after_blocked_exit_change(
    cli_runner, temp_tasklist, tmp_path, patch_git, monkeypatch
) -> None:
    """Issue 564 negative control: a ``RuntimeError`` that is neither expected class
    still propagates (non-zero exit, exception captured) and still writes the sidecar."""

    class _OtherRuntimeError(RuntimeError):
        pass

    monkeypatch.delenv(_WRAPPER_MARKER_ENV, raising=False)
    out_dir = tmp_path / "out"
    with patch.object(ReflectRunner, "run", side_effect=_OtherRuntimeError("boom")):
        result = cli_runner.invoke(
            reflect_group,
            ["run", str(temp_tasklist), "--output", str(out_dir)],
        )
    assert result.exit_code != 0
    assert isinstance(result.exception, _OtherRuntimeError)
    data = yaml.safe_load((out_dir / "wrapper-result.yaml").read_text(encoding="utf-8"))
    assert data["verdict"] == "blocked"
    assert data["reason"] == "runner-error"
    # The crash path writes no exit-code sentinel (only the blocked exit does).
    assert not (out_dir / ".reflect-exitcode").exists()


# Issue 564, end to end: ``ReflectRunner.run`` and ``ClaudeProcess`` stay unpatched, so
# the real eager T2 environment check runs. ``patch_runner_env`` only lets the
# ``claude`` binary preflight pass, so these tests do not depend on ``claude`` being
# installed (the CI ``test`` job does not install it). No model call is made.
_KEY_MARKER = "not-a-real-key-marker"
_T2_ENV_NAMES = ("T2ProxyUrl", "T2ProxyKey", *(f"T2Model0{i}" for i in range(1, 10)))


def _invoke_run_with_t2_env(cli_runner, temp_tasklist, out_dir, monkeypatch, env):
    """Invoke the real ``reflect run`` with exactly ``env`` as the T2 settings."""
    monkeypatch.delenv(_WRAPPER_MARKER_ENV, raising=False)
    for name in _T2_ENV_NAMES:
        monkeypatch.delenv(name, raising=False)
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    return cli_runner.invoke(
        reflect_group,
        ["run", str(temp_tasklist), "--output", str(out_dir)],
    )


def test_missing_t2_env_exits_blocked_end_to_end(
    cli_runner, temp_tasklist, tmp_path, patch_git, patch_runner_env, monkeypatch
) -> None:
    """Issue 564: no T2 proxy settings at all ends as a blocked result, exit code 2."""
    out_dir = tmp_path / "out"
    result = _invoke_run_with_t2_env(
        cli_runner, temp_tasklist, out_dir, monkeypatch, {}
    )
    assert result.exit_code == 2
    assert not isinstance(result.exception, TransportEnvError)
    assert result.output.splitlines()[0].startswith("reflect: blocked (runner-error)")
    data = yaml.safe_load((out_dir / "wrapper-result.yaml").read_text(encoding="utf-8"))
    assert data["verdict"] == "blocked"
    assert data["reason"] == "runner-error"
    assert "T2ProxyUrl" in data["error_detail"]
    assert "T2ProxyKey" in data["error_detail"]
    assert (out_dir / ".reflect-exitcode").read_text(encoding="utf-8").strip() == "2"


def test_t2_key_value_never_appears_in_blocked_output(
    cli_runner, temp_tasklist, tmp_path, patch_git, patch_runner_env, monkeypatch
) -> None:
    """Issue 564: a set key is never echoed; the message names only what is missing."""
    out_dir = tmp_path / "out"
    result = _invoke_run_with_t2_env(
        cli_runner, temp_tasklist, out_dir, monkeypatch, {"T2ProxyKey": _KEY_MARKER}
    )
    assert result.exit_code == 2
    sidecar = (out_dir / "wrapper-result.yaml").read_text(encoding="utf-8")
    data = yaml.safe_load(sidecar)
    assert data["reason"] == "runner-error"
    # The key is set, so it is not in the missing list; URL and models are.
    assert "missing: T2ProxyUrl, T2Model01..9" in data["error_detail"]
    sentinel = (out_dir / ".reflect-exitcode").read_text(encoding="utf-8")
    for text in (result.output, sidecar, sentinel):
        assert _KEY_MARKER not in text


def test_t2_pool_smaller_than_reviewers_exits_blocked_end_to_end(
    cli_runner, temp_tasklist, tmp_path, patch_git, patch_runner_env, monkeypatch
) -> None:
    """Issue 564: one model for three reviewers is a blocked result too (no network)."""
    out_dir = tmp_path / "out"
    result = _invoke_run_with_t2_env(
        cli_runner,
        temp_tasklist,
        out_dir,
        monkeypatch,
        {
            "T2ProxyUrl": "not-a-real-url-marker",
            "T2ProxyKey": _KEY_MARKER,
            "T2Model01": "not-a-real-model-marker",
        },
    )
    assert result.exit_code == 2
    assert not isinstance(result.exception, ModelPoolTooSmallError)
    data = yaml.safe_load((out_dir / "wrapper-result.yaml").read_text(encoding="utf-8"))
    assert data["reason"] == "runner-error"
    assert "1 model(s)" in data["error_detail"]
    assert "3 worker(s)" in data["error_detail"]
    assert _KEY_MARKER not in result.output


@pytest.mark.parametrize(("claude", "code"), [(None, 2), ("/usr/bin/claude", 0)])
def test_preview_reports_a_preflight_blocker(
    cli_runner, temp_tasklist, patch_git, monkeypatch, claude, code
) -> None:
    import superclaude.cli.reflect.runner as runner_mod

    monkeypatch.setattr(runner_mod.shutil, "which", lambda name: claude)
    before = sorted(temp_tasklist.parent.iterdir())

    result = cli_runner.invoke(reflect_group, ["run", str(temp_tasklist), "--dry-run"])

    assert result.exit_code == code, result.output
    assert sorted(temp_tasklist.parent.iterdir()) == before


_FIX_WARNING = "--fix does nothing"


@pytest.mark.parametrize("fix_args", [["--fix"], []], ids=["fix", "no-fix"])
def test_fix_warns_and_the_preview_is_otherwise_unchanged(
    cli_runner, temp_tasklist, patch_git, patch_runner_env, fix_args
) -> None:
    """C-0451: ``--fix`` says it does nothing, and changes no exit code."""
    result = cli_runner.invoke(
        reflect_group, ["run", str(temp_tasklist), "--dry-run", *fix_args]
    )

    assert result.exit_code == 0, result.output
    assert (_FIX_WARNING in result.stderr) is bool(fix_args)


def test_fix_warns_and_the_review_still_launches(
    cli_runner,
    temp_tasklist,
    patch_git,
    patch_runner_env,
    single_process_route,
    make_claude_process_stub,
) -> None:
    factory = make_claude_process_stub("pass.yaml", rc=0)
    with patch(
        "superclaude.cli.reflect.runner.ClaudeProcess", side_effect=factory
    ) as mock_cls:
        result = cli_runner.invoke(reflect_group, ["run", str(temp_tasklist), "--fix"])

    assert result.exit_code == 0, result.output
    assert _FIX_WARNING in result.stderr
    assert mock_cls.call_count == 1


def test_fix_warns_before_a_tmux_window_opens(
    cli_runner, temp_tasklist, monkeypatch, patch_git, patch_runner_env
) -> None:
    import superclaude.cli.reflect.commands as commands_mod

    launched = []
    monkeypatch.setattr(commands_mod, "_is_tmux_available", lambda: True)
    monkeypatch.setattr(
        commands_mod, "_launch_tmux", lambda config: launched.append(config) or 0
    )

    result = cli_runner.invoke(
        reflect_group, ["run", str(temp_tasklist), "--tmux", "--fix"]
    )

    assert result.exit_code == 0, result.output
    assert _FIX_WARNING in result.stderr
    assert [config.fix for config in launched] == [True]


def test_run_help_says_fix_does_nothing(cli_runner) -> None:
    result = cli_runner.invoke(reflect_group, ["run", "--help"])

    text = " ".join(result.output.split())
    assert "Does nothing: nothing is fixed" in text


_NO_EFFECT_FLAGS = [
    ["--depth", "standard"],
    ["--depth", "deep"],
    ["--promote"],
    ["--no-promote"],
    ["--reachability"],
    ["--no-reachability"],
    ["--max-fix-iterations", "9"],
]


@pytest.mark.parametrize("flag_args", _NO_EFFECT_FLAGS, ids=" ".join)
def test_a_typed_flag_without_effect_is_named(
    cli_runner, temp_tasklist, patch_git, patch_runner_env, flag_args
) -> None:
    """C-0451: a flag that changes nothing on this route says so."""
    plain = cli_runner.invoke(reflect_group, ["run", str(temp_tasklist), "--dry-run"])
    result = cli_runner.invoke(
        reflect_group, ["run", str(temp_tasklist), "--dry-run", *flag_args]
    )

    assert f"Note: {flag_args[0]} has no effect" in result.stderr
    assert result.exit_code == plain.exit_code == 0, result.output
    assert "has no effect" not in plain.stderr


@pytest.mark.parametrize(
    ("flag_args", "noted"),
    [
        (["--transport", "stub", "--tier2-fallback"], True),
        (["--transport", "stub"], False),
        (["--tier2-fallback"], False),
    ],
)
def test_tier2_fallback_is_named_only_when_the_stub_turns_it_off(
    cli_runner, temp_tasklist, patch_git, patch_runner_env, flag_args, noted
) -> None:
    result = cli_runner.invoke(
        reflect_group, ["run", str(temp_tasklist), "--dry-run", *flag_args]
    )

    assert result.exit_code == 0, result.output
    assert ("--tier2-fallback has no effect" in result.stderr) is noted


@pytest.mark.parametrize("window_possible", [True, False])
def test_tmux_is_named_only_when_no_window_opens(
    cli_runner,
    temp_tasklist,
    monkeypatch,
    patch_git,
    patch_runner_env,
    single_process_route,
    make_claude_process_stub,
    window_possible,
) -> None:
    import superclaude.cli.reflect.commands as commands_mod

    monkeypatch.setattr(commands_mod, "_is_tmux_available", lambda: window_possible)
    monkeypatch.setattr(commands_mod, "_launch_tmux", lambda config: 0)
    factory = make_claude_process_stub("pass.yaml", rc=0)
    with patch("superclaude.cli.reflect.runner.ClaudeProcess", side_effect=factory):
        result = cli_runner.invoke(
            reflect_group,
            ["run", str(temp_tasklist), "--tmux", "--depth", "deep"],
        )

    assert result.exit_code == 0, result.output
    assert "Note: --depth has no effect" in result.stderr
    assert ("Note: --tmux has no effect" in result.stderr) is not window_possible


def test_the_window_run_notes_no_flag_the_user_did_not_type(
    tmp_path, tmp_path_factory, monkeypatch
) -> None:
    """The window run is given flags nobody typed; it must not report them."""
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.delenv("SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE", raising=False)
    task = tmp_path / "TASK.md"
    task.write_text('---\nid: "T"\n---\nbody\n', encoding="utf-8")
    ident = "-c user.name=t -c user.email=t@t -c commit.gpgsign=false".split()
    for args in (["init", "-q"], ["add", "."], ["commit", "-qm", "i"]):
        subprocess.run(["git", "-C", str(tmp_path), *ident, *args], check=True)
    config = resolve_config(
        str(task), depth="standard", model="m", base_override="HEAD", promote=True
    )
    # The second process only looks claude up; CI test jobs have none installed.
    fake_bin = tmp_path_factory.mktemp("bin")
    fake_claude = fake_bin / "claude"
    fake_claude.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
    fake_claude.chmod(0o755)
    monkeypatch.setenv("PATH", f"{fake_bin}{os.pathsep}{os.environ['PATH']}")

    done = subprocess.run(
        [*_build_inner_command(config), "--dry-run"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )

    assert done.returncode == 0, done.stderr
    assert "reviewer brief" in done.stdout
    assert "has no effect" not in done.stderr


@pytest.mark.parametrize("option", ["--depth", "--promote", "--reachability"])
def test_run_help_says_the_flag_has_no_effect(cli_runner, option) -> None:
    result = cli_runner.invoke(reflect_group, ["run", "--help"])

    text = result.output[result.output.index(f"\n  {option}") + 1 :]
    text = text[: text.index("\n  --")]
    assert "no effect" in " ".join(text.split())
