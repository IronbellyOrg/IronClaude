"""`.dev` is skipped unless asked for, so a git-address install needs no private repository (issue 1442)."""

import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENV = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
ENV.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)


def git(where: Path, *args: str) -> str:
    return subprocess.run(
        [
            "git",
            "-C",
            str(where),
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.invalid",
            "-c",
            "protocol.file.allow=always",
            *args,
        ],
        env=ENV,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def test_repository_skips_dev_by_default():
    assert git(ROOT, "config", "-f", ".gitmodules", "submodule..dev.update") == "none"


def test_only_the_documented_command_fetches(tmp_path):
    dev, code, clone = (tmp_path / name for name in ("dev", "code", "clone"))
    for repo in (dev, code):
        repo.mkdir()
        git(repo, "init", "-q")
    (dev / "record.md").write_text("r\n")
    git(dev, "add", "-A")
    git(dev, "commit", "-q", "-m", "c")
    git(code, "submodule", "add", "-q", str(dev), ".dev")
    git(code, "config", "-f", ".gitmodules", "submodule..dev.update", "none")
    git(code, "commit", "-q", "-a", "-m", "c")
    git(tmp_path, "clone", "-q", "--recurse-submodules", str(code), str(clone))

    git(clone, "submodule", "update", "--init", ".dev")  # the old documented command
    git(clone, "submodule", "update", "--init", "--recursive")  # what installers run
    assert not (clone / ".dev/record.md").exists()
    git(clone, "submodule", "update", "--init", "--checkout", ".dev")
    assert (clone / ".dev/record.md").exists()
