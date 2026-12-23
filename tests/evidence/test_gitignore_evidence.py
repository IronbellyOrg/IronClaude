"""The spool is ignored, and ``.dev/tasks/`` evidence is still always staged."""

from __future__ import annotations

import subprocess

import pytest

from .cli_repo import ROOT, repo_fixture  # noqa: F401  (the ``repo`` fixture)

IGNORE = (ROOT / ".gitignore").read_text()
SPOOL_LINE = ".dev/evidence/\n"
TASK_LOGS = (".dev/tasks/pkg/artifacts/t1.log", ".dev/tasks/pkg/artifacts/logs/a.txt")
FIXTURE_LOG = ".dev/releases/r/artifacts/a/fixture-1.log"


def _ignored(repo, rel: str) -> bool:
    done = subprocess.run(
        ["git", "-C", str(repo.path), "check-ignore", "-q", "--", rel],
        capture_output=True,
    )
    assert done.returncode in (0, 1), done.stderr
    return done.returncode == 0


def test_the_spool_is_ignored_and_task_evidence_is_not(repo):
    repo.write(".gitignore", IGNORE)
    assert _ignored(repo, ".dev/evidence/x/y.log")
    assert _ignored(repo, ".dev/evidence/x/y.txt")
    for rel in (*TASK_LOGS, FIXTURE_LOG):
        repo.write(rel, "x\n")
        assert not _ignored(repo, rel), rel
    repo.git("add", ".dev/tasks")
    assert repo.git("ls-files", ".dev/tasks").split() == sorted(TASK_LOGS)


@pytest.mark.parametrize(
    "line",
    [
        "!.dev/releases/**/artifacts/**/fixture-*.log",
        "!.dev/tasks/**/logs/",
        "!.dev/tasks/**/*.log",
    ],
)
def test_the_re_allow_lines_stay(line):
    assert line in IGNORE.splitlines()


def test_the_spool_ignores_itself_without_the_root_line(repo):
    assert SPOOL_LINE in IGNORE
    repo.write(".gitignore", IGNORE.replace(SPOOL_LINE, ""))
    assert not _ignored(repo, ".dev/evidence/x/y.txt")
    result = repo.run(
        "capture", "--kind", "command", "--owner", "x", "--out", "s.md", "--", "true"
    )
    assert result.exit_code == 0, result.output
    assert _ignored(repo, ".dev/evidence/x/y.txt")
