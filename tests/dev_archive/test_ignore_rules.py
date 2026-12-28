"""The weekly archives pass the ignore rules, the large-file hook and the Evidence guard.

The hook test runs the real ``check-added-large-files`` hook in a throwaway repository
that holds copies of this repository's ``.gitignore`` and ``.pre-commit-config.yaml``.
When ``pre-commit`` cannot run here the test is skipped and says why; a skipped hook
test is not a passed one.
"""

from __future__ import annotations

import importlib.util
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from superclaude.cli.dev_archive import core
from tests.conftest import dev_ignore_target

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = f"{core.ARCHIVE_DIR}/2026-W01.zip"
INDEX = f"{core.ARCHIVE_DIR}/2026-W01.index.tsv"
ELSEWHERE = "elsewhere/big.zip"
BIG = 1_100_000  # bytes: above the hook's limit of 1,000 KB
EXCLUDE_LINE = "        exclude: '^\\.dev/tasks/done-archive/'\n"
# A test run started from a git hook must not point the throwaway repository at this one.
ENV = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def run(repo: Path, *argv: str, timeout: int = 60) -> subprocess.CompletedProcess:
    return subprocess.run(
        argv, cwd=repo, env=ENV, capture_output=True, text=True, timeout=timeout
    )


def ignored(repo: Path, path: str) -> bool:
    code = run(repo, "git", "check-ignore", "-q", path).returncode
    assert code in (0, 1), f"git check-ignore failed on {path}"
    return code == 0


@pytest.fixture
def repo(tmp_path) -> Path:
    if shutil.which("git") is None:
        pytest.skip("git is not installed")
    repo = tmp_path / "repo"
    repo.mkdir()
    assert run(repo, "git", "init", "-q").returncode == 0
    for name in (".gitignore", ".pre-commit-config.yaml"):
        shutil.copy(ROOT / name, repo / name)
    return repo


def test_an_archive_is_not_ignored_and_any_other_zip_is(repo):
    assert not ignored(repo, ARCHIVE)
    assert ignored(repo, "some/other/file.zip")
    assert ignored(repo, f"{core.ARCHIVE_DIR}/deeper/2026-W01.zip")
    # the rule of this checkout itself, not only of the copy
    if (ROOT / ".git").exists():
        assert ignored(ROOT, "some/other/file.zip")
        assert not ignored(*dev_ignore_target(ROOT, ARCHIVE))


def hook_runner() -> list[str] | None:
    """``pre-commit`` from PATH, else from uv's tool cache (never the network)."""
    found = shutil.which("pre-commit")
    if found:
        return [found]
    uvx = shutil.which("uvx")
    if uvx:
        probe = subprocess.run(
            [uvx, "--offline", "pre-commit", "--version"], capture_output=True
        )
        if probe.returncode == 0:
            return [uvx, "--offline", "pre-commit"]
    return None


def refused_files(repo: Path, runner: list[str]) -> str:
    """Output of the hook on the staged files; skips when the hook itself did not run."""
    done = run(repo, *runner, "run", "check-added-large-files", timeout=600)
    out = done.stdout + done.stderr
    # pre-commit prints this result line whenever the hook ran, passed or failed
    if "check for added large files" not in out:
        pytest.skip(
            "the check-added-large-files hook did not run here "
            f"(exit {done.returncode}): {out.strip()[:300]}"
        )
    assert done.returncode == 1 and "exceeds 1000 KB" in out, out
    return out


def test_the_hook_accepts_an_archive_and_refuses_the_same_file_elsewhere(repo):
    runner = hook_runner()
    if runner is None:
        pytest.skip(
            "pre-commit is not on PATH and not in uv's tool cache: hook not run"
        )
    data = os.urandom(BIG)
    for name in (ARCHIVE, ELSEWHERE):
        (repo / name).parent.mkdir(parents=True)
        (repo / name).write_bytes(data)
    # no force for the archive: an ignored path would make this `git add` fail
    assert run(repo, "git", "add", "--", ARCHIVE, ".").returncode == 0
    assert run(repo, "git", "add", "-f", "--", ELSEWHERE).returncode == 0

    out = refused_files(repo, runner)
    assert ELSEWHERE in out
    assert ARCHIVE not in out

    # without the exclusion the same archive is refused
    config = repo / ".pre-commit-config.yaml"
    text = config.read_text(encoding="utf-8")
    assert text.count(EXCLUDE_LINE) == 1
    config.write_text(text.replace(EXCLUDE_LINE, ""), encoding="utf-8")
    assert run(repo, "git", "add", "--", config.name).returncode == 0
    out = refused_files(repo, runner)
    assert ELSEWHERE in out
    assert ARCHIVE in out


@pytest.fixture(scope="module")
def policy():
    path = ROOT / "src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py"
    spec = importlib.util.spec_from_file_location("vcs_evidence_for_archive", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fact(policy, path: str, data: bytes):
    return policy.Fact(path, data.decode("utf-8", "replace"), len(data))


def test_the_evidence_guard_accepts_an_archive_and_a_full_index(policy):
    assert isinstance(
        policy.decide(fact(policy, ARCHIVE, os.urandom(BIG))), policy.Allow
    )
    # the largest index the packer writes stays inside the guard's limits
    assert core.INDEX_LINES <= policy.LINE_LIMIT
    assert core.INDEX_BYTES <= policy.BYTE_LIMIT
    rows = core.INDEX_LINES - 2  # with the head line: one line below the limit
    row = b"item\tpart\t" + b"0" * 150 + b"\n"
    index = core.INDEX_HEAD.encode() + row * rows
    assert index.count(b"\n") == core.INDEX_LINES - 1
    assert len(index) <= core.INDEX_BYTES
    assert isinstance(policy.decide(fact(policy, INDEX, index)), policy.Allow)
    # the limits are live for this path: a longer index is refused
    too_long = index + row * 2
    assert isinstance(policy.decide(fact(policy, INDEX, too_long)), policy.Refuse)
