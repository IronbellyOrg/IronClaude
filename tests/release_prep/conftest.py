"""Shared stubs for the tests of scripts/release_prep.py.

The script runs git and gh only through ``_run``; these tests replace ``_run`` (and the
working-tree reader ``_read``) with a fake world, so no real git or gh runs and no file
is written outside pytest's temporary folder.
"""

import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "release_prep.py"

# The script imports its sibling generator by name, as it does when it is run as a file.
sys.path.insert(0, str(ROOT / "scripts"))

_spec = importlib.util.spec_from_file_location("release_prep", SCRIPT)
rp = importlib.util.module_from_spec(_spec)
sys.modules["release_prep"] = rp
_spec.loader.exec_module(rp)

# The writer imports release_prep by name, so it is loaded after the line above.
_spec = importlib.util.spec_from_file_location(
    "release_prep_write", ROOT / "scripts" / "release_prep_write.py"
)
writer = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(writer)

DEV, STG, REL = "dev-branch", "stg-branch", "rel-branch"
SHA = "a" * 40


def git_listing(paths: list[str], argv: list[str]) -> str:
    """What git prints for a path listing: NUL-separated raw names with -z, otherwise one per
    line, and a name with a non-ASCII character in double quotes with octal escapes."""
    if "-z" in argv:
        return "".join(f"{path}\0" for path in paths)

    def quoted(path: str) -> str:
        if path.isascii():
            return path
        escaped = "".join(
            ch if ch.isascii() else "".join(f"\\{b:03o}" for b in ch.encode())
            for ch in path
        )
        return f'"{escaped}"'

    return "".join(f"{quoted(path)}\n" for path in paths)


CHANGELOG_PREP_OPEN = "# Changelog\n\n## [Unreleased]\n\n### New: a thing\n- an entry\n\n## [6.1.0] - 2026-11-01\n- old\n"


class World:
    """A fake checkout, origin and GitHub. Every field is a plain dict or value."""

    def __init__(self):
        self.calls: list[list[str]] = []
        self.roles = {"development": DEV, "staging": STG, "release": REL}
        self.origin = "https://github.com/IronbellyOrg/IronClaude"
        self.tag_text: str | None = (
            "a\trefs/tags/v6.1.0\nb\trefs/tags/v6.0.0\nc\trefs/tags/v3.9\n"
        )
        self.prs: list[dict] = []
        self.gh_fails = False
        self.head = "work-branch"
        self.merged_back = True
        self.has_dev_tip = True
        self.status = ""
        # How many parents the merge commit has: 2 is a merge commit, 1 a squash or rebase merge.
        self.parents = 2
        # Named git reads that fail, each with its exit code. Keys: fetch, rev-parse, status,
        # rev-list (the parent read), merge-base-back (release into development) and merge-base-tip (development into HEAD).
        self.fail: dict[str, int] = {}
        # The exit code of the retire-data generator run with --check: 0 up to date, 1 out of
        # date, 2 or more could not run. The fake never runs it; a test sets the code.
        self.generator_exit = 0
        # The shipped (commands, skills, agents) names per ref; a ref not listed ships nothing.
        self.shipped: dict[str, tuple[set, set, set]] = {}
        # Paths the index holds (diff --cached) and paths a merge commit changed (diff <c>^1 <c>).
        self.staged: list[str] = []
        self.merge_paths: list[str] = []
        self.working = {
            "pyproject.toml": 'version = "6.1.0"\n',
            "CHANGELOG.md": CHANGELOG_PREP_OPEN,
        }
        self.at_ref = {
            f"origin/{DEV}": {"CHANGELOG.md": CHANGELOG_PREP_OPEN},
            "HEAD": {
                "pyproject.toml": 'version = "6.1.0"\n',
                "CHANGELOG.md": CHANGELOG_PREP_OPEN,
            },
        }

    def run(self, argv):
        self.calls.append(list(argv))
        if argv[0] == sys.executable:  # the one command that is neither git nor gh
            return self.generator_exit, ""
        verb = argv[1]
        if argv[0] == "gh":
            if self.gh_fails:
                return 1, ""
            if argv[2] == "view":
                number = int(argv[argv.index("--repo") + 2])
                row = next((p for p in self.prs if p["number"] == number), None)
                return (0, json.dumps(row)) if row else (1, "")
            state = argv[argv.index("--state") + 1] if "--state" in argv else "all"
            rows = [
                p for p in self.prs if state == "all" or p["state"].lower() == state
            ]
            return 0, json.dumps(rows)
        named = verb
        if verb == "merge-base":
            named = "merge-base-tip" if argv[-1] == "HEAD" else "merge-base-back"
        if argv[0] == "git" and named in self.fail:
            return self.fail[named], ""
        if verb == "config":
            return (
                (0, self.roles[argv[-1].split(".")[-1]] + "\n")
                if self.roles
                else (1, "")
            )
        if verb == "remote":
            return 0, self.origin + "\n"
        if verb == "ls-remote":
            return (0, self.tag_text) if self.tag_text is not None else (1, "")
        if verb == "rev-parse":
            return 0, self.head + "\n"
        if verb == "merge-base":
            return (
                (0, "")
                if (self.has_dev_tip if argv[-1] == "HEAD" else self.merged_back)
                else (1, "")
            )
        if verb == "show":
            ref, _, path = argv[2].partition(":")
            files = self.at_ref.get(ref, {})
            return (0, files[path]) if path in files else (1, "")
        if verb == "rev-list":
            return 0, " ".join([argv[-1], *["b" * 40] * self.parents]) + "\n"
        if verb == "diff":
            paths = self.staged if "--cached" in argv else self.merge_paths
            return 0, git_listing(paths, argv)
        if verb == "status":
            return 0, self.status
        return 0, ""

    def generator_calls(self) -> list[list[str]]:
        return [c for c in self.calls if c[0] == sys.executable]

    def pr(self, number, version, state):
        row = {
            "number": number,
            "title": f"chore(release): prepare {version}",
            "state": state,
            "mergeCommit": {"oid": SHA} if state == "MERGED" else None,
            "baseRefName": DEV,
        }
        self.prs.append(row)
        return row


@pytest.fixture
def world(monkeypatch):
    w = World()
    monkeypatch.setattr(rp, "_run", w.run)
    monkeypatch.setattr(rp, "_read", lambda path: w.working.get(path))
    monkeypatch.setattr(
        rp, "_shipped", lambda ref: w.shipped.get(ref, (set(), set(), set()))
    )
    return w


@pytest.fixture
def writer_repo(tmp_path, monkeypatch):
    """A small real repository with a bare origin, release tags and the generator, for the
    writer tests. The checker's GitHub-origin test is the only fake. Nothing leaves tmp_path."""
    for key, value in {
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@t",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@t",
    }.items():
        monkeypatch.setenv(key, value)
    origin, repo = tmp_path / "origin.git", tmp_path / "repo"
    subprocess.run(["git", "init", "-q", "--bare", "-b", DEV, str(origin)], check=True)
    subprocess.run(["git", "init", "-q", "-b", DEV, str(repo)], check=True)

    def git(*args):
        done = subprocess.run(
            ["git", *args], cwd=repo, check=True, capture_output=True, text=True
        )
        return done.stdout

    def put(path, text):
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_text(text, encoding="utf-8")

    git("remote", "add", "origin", str(origin))
    put(
        ".github/branch-roles.conf",
        f"[roles]\n\tdevelopment = {DEV}\n\tstaging = {STG}\n\trelease = {REL}\n",
    )
    put("pyproject.toml", '[project]\nname = "x"\nversion = "6.1.0"\n')
    put("src/superclaude/__init__.py", '__version__ = "6.1.0"\n')
    put(
        "CHANGELOG.md",
        "# Changelog\n\n## [Unreleased]\n\n## [6.1.0] - 2026-11-01\n- old\n",
    )
    put("src/superclaude/cli/install_retired_data.py", 'SOURCE_TAGS = ("v6.0.0",)\n')
    put("docs/old.md", "old\n")
    (repo / "scripts").mkdir()
    shutil.copy(ROOT / "scripts" / "gen_retired_install_data.py", repo / "scripts")
    git("add", ".")
    git("commit", "-qm", "release 6.1.0")
    git("tag", "v6.0.0")
    git("tag", "v6.1.0")
    git("branch", REL)
    git("branch", STG)
    put(
        "CHANGELOG.md",
        "# Changelog\n\n## [Unreleased]\n\n### New: a thing\n- an entry\n- an entry\n\n"
        "## [6.1.0] - 2026-11-01\n- old\n",
    )
    git("commit", "-qam", "an entry")
    git("push", "-q", "origin", DEV, REL, STG, "--tags")
    git("switch", "-qc", "prep")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(rp, "_origin", lambda: "o/r")
    return SimpleNamespace(
        repo=repo,
        git=git,
        put=put,
        base=f"origin/{DEV}",
        run=lambda *argv: writer.main(list(argv)),
    )


@pytest.fixture
def call(world, capsys):
    """Run main(argv); return (exit code, last output line, all output)."""

    def go(*argv):
        code = rp.main(list(argv))
        out = capsys.readouterr().out
        return code, out.strip().splitlines()[-1], out

    return go
