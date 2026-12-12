"""Definition checks of the job reader (``tests/lifecycle/jobs.py``)."""

from __future__ import annotations

import pytest

from superclaude.cli.asks import net
from tests.lifecycle import jobs


def test_reader_matches_the_shipped_constants():
    # Reads the checkout's own tree, whatever tree the matrix is selected against.
    job = jobs.job_from_net_source(jobs.DEFAULT_SRC)
    assert job.precheck == net.PRECHECK
    assert job.prompt_command in net.PROMPT
    assert job.precheck.endswith("--check")
    assert job.prompt_command.endswith("--send")


def test_commands_start_with_the_relay_and_pass_no_run():
    job = jobs.job_from_net_source(jobs.DEFAULT_SRC)
    for command in (job.precheck, job.prompt_command):
        assert command.startswith("superclaude asks relay")
        assert "--run" not in command


@pytest.mark.parametrize(
    "prompt",
    [
        "Report its output. Change nothing else.",
        "Run: superclaude one. Then Run: superclaude two.",
    ],
    ids=["zero-matches", "two-matches"],
)
def test_prompt_with_zero_or_two_commands_raises(tmp_path, prompt):
    pkg = tmp_path / "superclaude" / "cli" / "asks"
    pkg.mkdir(parents=True)
    (pkg / "net.py").write_text(
        f'PRECHECK = "placeholder precheck"\nPROMPT = ({prompt!r})\n',
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="want 1"):
        jobs.job_from_net_source(tmp_path)
