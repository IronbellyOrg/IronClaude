"""Real git repositories for the /sc:post-release resolver tests (issue 1386).

A bare `origin`, a seed clone that pushes to it, and a `work` clone that the resolver runs in. No
network and no GitHub: `origin` is a local path. The default branch is `prod`, not a name the
skill or the resolver could guess. Git runs with no global or system configuration.
"""

import os
import shlex
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-post-release-protocol"
    / "scripts"
    / "resolve.py"
)
TEMPLATES = SCRIPT.parent.parent / "templates"

DEFAULT_BRANCH = "prod"

_GIT_ENV = {
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_SYSTEM": os.devnull,
    "GIT_TERMINAL_PROMPT": "0",
    "GIT_AUTHOR_NAME": "Fixture",
    "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
    "GIT_COMMITTER_NAME": "Fixture",
    "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
}


def env() -> dict:
    return {**os.environ, **_GIT_ENV}


def git(cwd: Path, *args: str, check: bool = True) -> str:
    result = subprocess.run(
        ["git", *args], cwd=cwd, env=env(), text=True, capture_output=True
    )
    if check and result.returncode != 0:
        raise AssertionError(f"git {args} failed in {cwd}: {result.stderr}")
    return result.stdout.strip()


@dataclass
class Repos:
    root: Path
    origin: Path
    seed: Path
    work: Path

    def commit(self, repo: Path, name: str, text: str = "x\n") -> str:
        (repo / name).write_text(text, encoding="utf-8")
        git(repo, "add", name)
        git(repo, "commit", "-q", "-m", f"add {name}")
        return git(repo, "rev-parse", "HEAD")

    def push_seed(self) -> None:
        git(self.seed, "push", "-q", "origin", f"HEAD:refs/heads/{DEFAULT_BRANCH}")

    def sync_work(self) -> None:
        git(self.work, "fetch", "-q", "origin")
        git(self.work, "reset", "-q", "--hard", f"origin/{DEFAULT_BRANCH}")

    def tag_seed(self, name: str, annotated: bool = True) -> str:
        """Tag the seed's HEAD and push the tag; returns the commit."""
        if annotated:
            git(self.seed, "tag", "-a", name, "-m", f"release {name}")
        else:
            git(self.seed, "tag", name)
        git(self.seed, "push", "-q", "origin", f"refs/tags/{name}")
        return git(self.seed, "rev-parse", "HEAD")

    def tag_work(self, name: str, commit: str, annotated: bool = True) -> None:
        """Make a LOCAL tag in the work clone only."""
        if annotated:
            git(self.work, "tag", "-a", name, commit, "-m", f"local {name}")
        else:
            git(self.work, "tag", name, commit)

    def break_origin(self) -> None:
        """Point the work clone's origin at a path that does not exist."""
        git(self.work, "remote", "set-url", "origin", str(self.root / "gone.git"))


def make_repos(tmp_path: Path) -> Repos:
    """origin (bare) <- seed (pushes) ; work (clone of origin, where the resolver runs)."""
    origin = tmp_path / "origin.git"
    seed = tmp_path / "seed"
    work = tmp_path / "work"
    git(tmp_path, "init", "-q", "--bare", "-b", DEFAULT_BRANCH, str(origin))
    git(tmp_path, "init", "-q", "-b", DEFAULT_BRANCH, str(seed))
    git(seed, "remote", "add", "origin", str(origin))
    repos = Repos(tmp_path, origin, seed, work)
    repos.commit(seed, "a.txt")
    repos.push_seed()
    git(origin, "symbolic-ref", "HEAD", f"refs/heads/{DEFAULT_BRANCH}")
    git(tmp_path, "clone", "-q", str(origin), str(work))
    return repos


def run_resolve(cwd: Path, *args: str) -> tuple[str, str, dict, int]:
    """Run the resolver; returns (subcommand, word, key=value fields, exit code)."""
    result = subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=cwd,
        env=env(),
        text=True,
        capture_output=True,
    )
    lines = [ln for ln in result.stdout.splitlines() if ln.strip()]
    assert len(lines) == 1, (
        f"expected one result line, got {result.stdout!r} / {result.stderr!r}"
    )
    parts = shlex.split(lines[0])  # a path with spaces is one quoted value
    assert parts[0] == "RESOLVE", lines[0]
    fields = dict(p.split("=", 1) for p in parts[3:] if "=" in p)
    return parts[1], parts[2], fields, result.returncode


def run_resolve_lines(cwd: Path, *args: str) -> tuple[list[str], int]:
    """Run the resolver; returns (every non-empty output line, exit code).

    For the one subcommand that prints a list, `drift`: `run_resolve` asserts one line per call.
    """
    result = subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=cwd,
        env=env(),
        text=True,
        capture_output=True,
    )
    return [ln for ln in result.stdout.splitlines() if ln.strip()], result.returncode


def snapshot(repo: Path) -> tuple[str, str]:
    """Every ref and every tag name: what a read-only subcommand must leave alone."""
    return (
        git(repo, "for-each-ref", "--format=%(refname) %(objectname)"),
        git(repo, "tag", "--list"),
    )
