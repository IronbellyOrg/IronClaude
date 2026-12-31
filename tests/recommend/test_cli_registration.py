"""CLI registration surface test for the `recommend` group (CliRunner, no subprocess)."""

from __future__ import annotations

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main


@pytest.fixture
def runner() -> CliRunner:
    return CliRunner()


def test_recommend_group_registered(runner: CliRunner) -> None:
    """`superclaude --help` exposes `recommend` as a top-level group."""
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0, result.output
    assert "recommend" in result.output


def test_recommend_help_lists_subcommands(runner: CliRunner) -> None:
    """`superclaude recommend --help` is reachable and lists the helper subcommands."""
    result = runner.invoke(main, ["recommend", "--help"])
    assert result.exit_code == 0, result.output
    for name in ("cache", "telemetry", "eval", "dispatch"):
        assert name in result.output, (
            f"expected `{name}` in recommend --help:\n{result.output}"
        )


def test_recommend_eval_run_exposes_mode_choice(runner: CliRunner) -> None:
    """The `--eval`-bearing `eval run` subcommand exposes the constrained mode choice."""
    result = runner.invoke(main, ["recommend", "eval", "run", "--help"])
    assert result.exit_code == 0, result.output
    assert "--mode" in result.output
    for mode in ("none", "quick", "normal", "deep"):
        assert mode in result.output


def test_recommend_help_shows_the_form_that_runs(runner: CliRunner) -> None:
    """Issue 545: the package has no __main__.py, so `python -m` cannot run it."""
    result = runner.invoke(main, ["recommend", "--help"])
    assert result.exit_code == 0, result.output
    help_text = " ".join(result.output.split())
    assert "uv run superclaude recommend" in help_text
    assert "python -m superclaude.cli.recommend" not in help_text


def test_cache_put_with_bad_json_exits_1_with_one_line(tmp_path):
    args = ["cache", "put", "--cache-path", str(tmp_path / "c.yaml"), "--row-json", "{"]
    result = CliRunner().invoke(main, ["recommend", *args])
    assert result.exit_code == 1 and isinstance(result.exception, SystemExit)
    assert "not valid JSON" in result.output
