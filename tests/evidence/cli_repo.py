"""A temporary repository with the policy installed under a temporary home folder."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.evidence.cli import evidence_group

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = "skills/sc-git-protocol/scripts"
POLICY = ROOT / "src/superclaude" / SCRIPTS / "vcs_evidence.py"
# The command line as its own process, for signals and timing.
CLI = [sys.executable, "-c", "from superclaude.cli.main import main; main()"]


class Repo:
    def __init__(self, home: Path, path: Path):
        self.home, self.path = home, path

    def git(self, *args: str, data: bytes | None = None) -> str:
        done = subprocess.run(
            ["git", "-C", str(self.path), *args],
            input=data,
            capture_output=True,
            check=True,
        )
        return done.stdout.decode().strip()

    def write(self, rel: str, content: str | bytes) -> Path:
        path = self.path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode() if isinstance(content, str) else content)
        return path

    def commit(self, message: str = "c") -> str:
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", message)
        return self.git("rev-parse", "HEAD")

    def run(self, *args: str):
        return CliRunner().invoke(evidence_group, list(args))

    def spooled(self) -> list[Path]:
        return sorted((self.path / ".dev/evidence").glob("*/[!.]*"))

    def staging(self) -> list[Path]:
        return sorted((self.path / ".dev/evidence").glob("*/.staging/*"))


@pytest.fixture(name="repo")
def repo_fixture(tmp_path: Path, monkeypatch) -> Repo:
    home = tmp_path.resolve() / "home"
    (home / ".claude" / SCRIPTS).mkdir(parents=True)
    shutil.copy(POLICY, home / ".claude" / SCRIPTS)
    work = tmp_path.resolve() / "work"
    work.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    for who in ("AUTHOR", "COMMITTER"):
        monkeypatch.setenv(f"GIT_{who}_NAME", "t")
        monkeypatch.setenv(f"GIT_{who}_EMAIL", "t@example.invalid")
    monkeypatch.chdir(work)
    made = Repo(home, work)
    made.git("init", "-q", "-b", "main")
    return made
