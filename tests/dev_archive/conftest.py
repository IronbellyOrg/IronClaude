"""A throwaway git repository with dated ``.dev`` items."""

from __future__ import annotations

import hashlib
import os
import subprocess
from datetime import date
from pathlib import Path

import pytest

OLD = "2026-06-01T12:00:00+00:00"
TODAY = date(2027, 2, 1)
DONE = ".dev/tasks/done"


class Repo:
    def __init__(self, root: Path):
        self.root = root
        root.mkdir(parents=True)
        self.git("init", "-q", "-b", "work")
        self.git("config", "user.email", "t@example.invalid")
        self.git("config", "user.name", "t")
        self.git("config", "commit.gpgsign", "false")
        self.write("README.md", "x\n")
        self.commit("start")

    def git(self, *args: str, when: str | None = None) -> str:
        env = dict(os.environ)
        if when:
            env["GIT_COMMITTER_DATE"] = env["GIT_AUTHOR_DATE"] = when
        done = subprocess.run(
            ["git", "-C", str(self.root), *args],
            capture_output=True,
            text=True,
            env=env,
        )
        assert done.returncode == 0, done.stderr
        return done.stdout

    def write(self, path: str, data: str | bytes) -> Path:
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data.encode() if isinstance(data, str) else data)
        return target

    def commit(self, message: str, when: str = OLD) -> None:
        self.git("add", "-A")
        self.git("commit", "-q", "--no-verify", "-m", message, when=when)

    def item(
        self,
        name: str,
        files: dict[str, str | bytes] | None = None,
        *,
        when: str = OLD,
        folder: str = DONE,
    ) -> str:
        path = f"{folder}/{name}"
        for rel, data in (files or {"a.md": f"{name}\n", "sub/b.txt": "b\n"}).items():
            self.write(f"{path}/{rel}", data)
        self.commit(f"add {name}", when)
        return path

    def tree(self) -> dict[str, tuple[str, int, int]]:
        """Path -> (sha256, mode, mtime in ns) of every file outside .git."""
        out = {}
        for file in sorted(self.root.rglob("*")):
            if ".git" in file.relative_to(self.root).parts or not file.is_file():
                continue
            info = file.lstat()
            data = b"" if file.is_symlink() else file.read_bytes()
            out[file.relative_to(self.root).as_posix()] = (
                hashlib.sha256(data).hexdigest(),
                info.st_mode,
                info.st_mtime_ns,
            )
        return out

    @property
    def archive(self) -> Path:
        return self.root / ".dev/tasks/done-archive"


@pytest.fixture
def repo(tmp_path: Path) -> Repo:
    return Repo(tmp_path / "repo")
