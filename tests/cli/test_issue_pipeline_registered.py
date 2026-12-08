"""Task 1: the ``issue-pipeline`` group is registered on the main CLI."""

from __future__ import annotations

from click.testing import CliRunner

from superclaude.cli.main import main


def test_issue_pipeline_group_is_registered() -> None:
    assert "issue-pipeline" in main.commands
    assert "issue-watch" in main.commands  # the neighbouring registration is untouched
    result = CliRunner().invoke(main, ["issue-pipeline", "--help"])
    assert result.exit_code == 0
    assert "plan-hash" in result.output
    assert "publish-ok" in result.output  # issue 1147: the owner's publish order verb
    sub = CliRunner().invoke(main, ["issue-pipeline", "publish-ok", "--help"])
    assert sub.exit_code == 0
    for option in (
        "--head",
        "--package",
        "--evidence-id",
        "--actor",
        "--repo",
        "--revoke",
        "--store",
    ):
        assert option in sub.output
    assert "pending-list" in result.output  # issue 770: the read-only wake listing
