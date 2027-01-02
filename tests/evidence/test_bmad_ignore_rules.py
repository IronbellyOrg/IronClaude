"""BMad planning documents reach git, noise stays hidden, even under the old blanket lines."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
# What the setup skill appends to .git/info/exclude.
OLD_LINES = "/_bmad/\n/_bmad-output/\n/.claude/skills/bmad-*/\n"
# A test run started from a git hook must not point the throwaway repository at this one,
# and a person's global ignore file must not change the result.
ENV = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
ENV.update(
    GIT_CONFIG_GLOBAL=os.devnull,
    GIT_CONFIG_SYSTEM=os.devnull,
    XDG_CONFIG_HOME=os.devnull,  # git reads $XDG_CONFIG_HOME/git/ignore by default
)

SHARED = (
    "_bmad-output/project-context.md",
    "_bmad-output/specs/s/spec.md",
    "_bmad-output/planning-artifacts/prds/p/prd.md",
    "_bmad-output/implementation-artifacts/1-2-story.md",
    "_bmad-output/implementation-artifacts/1-3-validation-report.md",
    "_bmad-output/brainstorming/b.md",
    "_bmad-output/forge/idea.md",
    "_bmad-output/implementation-artifacts/sprint-status.yaml",
    "_bmad/custom/config.toml",
    "_bmad/custom/bmad-agent-dev.toml",
)
HIDDEN = (
    "_bmad/run.log",
    "_bmad/config.toml",
    "_bmad/_config/manifest.yaml",
    "_bmad/bmm/config.yaml",
    "_bmad/scripts/memlog.py",
    "_bmad/config.user.toml",
    "_bmad/custom/config.user.toml",
    "_bmad/custom/bmad-agent-dev.user.toml",
    "_bmad/custom/notes.md",
    "_bmad-output/notes.md",
    "_bmad-output/party-mode/p.md",
    "_bmad-output/run.log",
    "_bmad-output/specs/s/run.log",
    "_bmad-output/specs/s/logs/a.txt",
    "_bmad-output/specs/s/reports/a.md",
    "_bmad-output/planning-artifacts/prds/p/validation-report.html",
    "_bmad-output/planning-artifacts/prds/p/validation-report.md",
    "_bmad-output/planning-artifacts/prds/p/review-adversarial.md",
    "_bmad-output/planning-artifacts/implementation-readiness-report-2027-01-02.md",
    "_bmad-output/specs/s/cache/a.md",
    "_bmad-output/specs/s/.cache/a.md",
    "_bmad-output/specs/s/__pycache__/a.md",
    "_bmad-output/specs/s/transcripts/a.md",
    "_bmad-output/specs/s/session.jsonl",
    "_bmad-output/specs/s/.memlog.md",
    "_bmad-output/planning-artifacts/.env",
    "_bmad-output/specs/s/.env.production",
    "_bmad-output/specs/s/config.user.toml",
    "_bmad-output/planning-artifacts/prds/p/validation-report-prd.html",
    "_bmad-output/planning-artifacts/prds/p/validation-report-prd.md",
    "_bmad-output/specs/s/.netrc",
    "_bmad-output/specs/s/.npmrc",
    "_bmad-output/specs/s/id_rsa",
    "_bmad-output/specs/s/credentials.json",
    "_bmad-output/planning-artifacts/prod.tfvars",
    "_bmad-output/forge/service-account.json",
    "_bmad-output/brainstorming/secrets.yaml",
)


def git(repo: Path, *argv: str) -> str:
    done = subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *argv],
        cwd=repo,
        env=ENV,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert done.returncode == 0, done.stderr
    return done.stdout


def write(repo: Path, *paths: str) -> None:
    for rel in paths:
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (repo / rel).write_text("x\n")


def ignored(repo: Path, rel: str) -> bool:
    # no -v: with it git also exits 0 for a re-include match
    code = subprocess.run(
        ["git", "check-ignore", "-q", "--", rel], cwd=repo, env=ENV, timeout=60
    ).returncode
    assert code in (0, 1), f"git check-ignore failed on {rel}"
    return code == 0


def assert_split(repo: Path) -> None:
    write(repo, *SHARED, *HIDDEN)
    assert [p for p in SHARED if ignored(repo, p)] == []
    assert [p for p in HIDDEN if not ignored(repo, p)] == []
    status = git(repo, "status", "--porcelain", "--untracked-files=all")
    untracked = {line[3:] for line in status.splitlines()}
    assert set(SHARED) <= untracked
    assert not untracked & set(HIDDEN)


def exclude(repo: Path) -> Path:
    return repo / ".git" / "info" / "exclude"


@pytest.fixture
def repo(tmp_path) -> Path:
    if shutil.which("git") is None:
        pytest.skip("git is not installed")
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    shutil.copy(ROOT / ".gitignore", repo / ".gitignore")
    git(repo, "add", ".gitignore")
    git(repo, "commit", "-q", "-m", "rules")
    return repo


def test_an_existing_clone_with_the_old_lines(repo):
    exclude(repo).write_text(OLD_LINES)
    assert_split(repo)


def test_a_second_clone(repo, tmp_path):
    clone = tmp_path / "clone"
    git(tmp_path, "clone", "-q", str(repo), str(clone))
    assert_split(clone)


def test_a_linked_worktree_sharing_the_old_lines(repo, tmp_path):
    exclude(repo).write_text(OLD_LINES)
    linked = tmp_path / "linked"
    git(repo, "worktree", "add", "-q", str(linked))
    assert_split(linked)


def test_folders_hidden_everywhere_stay_hidden_in_the_shared_folders(repo):
    # Every folder rule without a fixed place, read from the file so a new one cannot be missed.
    rules = (ROOT / ".gitignore").read_text().split("\n# BMad (issue 1224)")[0]
    names = [
        line.rstrip("/").replace("*", "x")
        for line in rules.splitlines()
        if line.endswith("/")
        and not line.startswith(("#", "!", "/"))
        # a slash inside the rule anchors it to the root, except the share/ one above
        and ("/" not in line[:-1] or line.startswith("share/"))
    ]
    assert {"secrets", "private", "node_modules"} <= set(names)
    # rules without a trailing slash that also hide folders
    names += [".ipynb_checkpoints", "._meta"]
    samples = [f"_bmad-output/specs/s/{name}/a.md" for name in names]
    write(repo, *samples)
    assert [p for p in samples if not ignored(repo, p)] == []


def test_tracked_files_and_unrelated_exclusions_stay(repo):
    text = OLD_LINES + "mine.txt\n"
    exclude(repo).write_text(text)
    tracked = "_bmad-output/specs/s/old.log"
    write(repo, tracked, "mine.txt")
    git(repo, "add", "-f", tracked)
    assert git(repo, "ls-files", "_bmad-output").split() == [tracked]
    assert ignored(repo, "mine.txt")
    assert exclude(repo).read_text() == text
