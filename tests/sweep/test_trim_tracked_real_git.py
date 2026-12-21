"""``superclaude sweep run`` leaves a committed report alone, with real git (issue 1278).

``test_trim_tracked.py`` fakes git. This file runs the real command over a real ``git init``
checkout whose ``.dev/sweeps/`` holds an old report that is committed and one that is not, and
checks that the run removes only the one git does not track. Only git is real: Orca is faked
and the clock is fixed, as in ``test_cli_contract.py``.
"""

from __future__ import annotations

import shutil
import subprocess
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from superclaude.cli.sweep import commands, probes, sweep_group

from .test_cli_contract import RUN, RUN_CURRENT, _world

integration = pytest.mark.integration
# The autouse guard in conftest.py reads only a test function's own marks, so the test
# carries ``@integration`` itself.

COMMITTED = "20200101-000000-sweep"  # old and committed: must survive the run
UNCOMMITTED = "20200102-000000-sweep"  # old and not committed: must be removed
NEW_STEM = "20261108-120000-sweep"  # fixed_now is 2026-11-08 12:00:00 UTC


@pytest.fixture(autouse=True)
def _isolated_git(monkeypatch):
    """No host config, no inherited GIT_CONFIG_* keys, a fixed identity (as test_git_config_hole)."""
    for key in (
        "GIT_CONFIG_COUNT",
        "GIT_CONFIG_PARAMETERS",
        "GIT_DIR",
        "GIT_INDEX_FILE",
    ):
        monkeypatch.delenv(key, raising=False)
    for n in range(8):
        monkeypatch.delenv(f"GIT_CONFIG_KEY_{n}", raising=False)
        monkeypatch.delenv(f"GIT_CONFIG_VALUE_{n}", raising=False)
    for key, value in {
        "GIT_CONFIG_GLOBAL": "/dev/null",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_NAME": "Sweep Test",
        "GIT_AUTHOR_EMAIL": "sweep-test@example.com",
        "GIT_COMMITTER_NAME": "Sweep Test",
        "GIT_COMMITTER_EMAIL": "sweep-test@example.com",
        "GIT_TERMINAL_PROMPT": "0",
        "LC_ALL": "C",
    }.items():
        monkeypatch.setenv(key, value)


def git(cwd: Path, *args: str) -> str:
    proc = subprocess.run(
        ["git", "-C", str(cwd), *args],
        capture_output=True,
        text=True,
        timeout=60,
        check=True,
    )
    return proc.stdout


@integration
@pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")
def test_a_sweep_run_keeps_a_committed_old_report_and_removes_an_uncommitted_one(
    tmp_path, sweep_home, patch_orca, fixed_now, monkeypatch
):
    # A fresh checkout with no .gitignore, so .dev/sweeps/ is not ignored.
    checkout = tmp_path / "checkout"
    sweeps = checkout / ".dev" / "sweeps"
    sweeps.mkdir(parents=True)
    git(checkout, "init", "-q", "-b", "main")
    for ext in ("md", "json"):
        (sweeps / f"{COMMITTED}.{ext}").write_text("{}")
    git(checkout, "add", ".dev/sweeps")
    git(checkout, "commit", "-q", "-m", "an old report a person committed")
    for ext in ("md", "json"):
        (sweeps / f"{UNCOMMITTED}.{ext}").write_text("{}")
    assert git(checkout, "status", "--porcelain", ".dev/sweeps").count("??") == 2

    # Orca is faked, the clock is fixed, git stays real (``probes._git`` is not patched).
    monkeypatch.setattr(probes, "read_orca_version", lambda: None)
    monkeypatch.delenv("ORCA_CLI_COMMAND", raising=False)

    class _Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            return fixed_now

    monkeypatch.setattr(commands, "datetime", _Clock)
    patch_orca.respond(RUN_CURRENT, RUN)  # bind the Run, so the sweep takes no --run
    _world(SimpleNamespace(orca=patch_orca), RUN)

    result = CliRunner().invoke(sweep_group, ["run", "--root", str(checkout)])

    assert result.exit_code == 0, result.stderr
    for ext in ("md", "json"):
        assert (sweeps / f"{COMMITTED}.{ext}").is_file()
        assert not (sweeps / f"{UNCOMMITTED}.{ext}").exists()
    status = git(checkout, "status", "--porcelain", ".dev/sweeps").splitlines()
    assert sorted(status) == sorted(
        f"?? .dev/sweeps/{name}"
        for name in (f"{NEW_STEM}.md", f"{NEW_STEM}.json", "latest.json")
    )
