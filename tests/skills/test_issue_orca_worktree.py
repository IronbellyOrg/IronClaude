"""Tests for ``scripts/orca_worktree.py`` (the Orca step of ``/sc:issue --claim``).

No test calls a real ``orca``, ``gh``, the network or a real agent. A fake
``orca`` executable is put first on ``PATH``; it logs every argv and answers
from JSON files the test writes. ``HOME`` is a temporary directory.
"""

from __future__ import annotations

import atexit
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

import pytest

from tests.issue_pipeline.test_route_floor import ROWS

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = (
    REPO_ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-issue-protocol"
    / "scripts"
    / "orca_worktree.py"
)

# The fake logs one JSON argv per line to calls.jsonl and answers from
# "<subcommand words joined by ->.json" (for example "worktree-list.json").
# A response file holds {"responses": [{"stdout", "stderr", "rc", "sleep",
# "effect"}, ...]}; call number n gets responses[min(n, len - 1)], so a list
# called twice can answer differently the second time. "stdout" may be a string
# or any JSON value; "effect" is an argv run first (a real git command that
# makes the worktree the fake pretends Orca created).
FAKE_ORCA = textwrap.dedent(
    """\
    #!{python}
    import json, os, subprocess, sys, time
    d = os.environ["FAKE_ORCA_DIR"]
    argv = sys.argv[1:]
    with open(os.path.join(d, "calls.jsonl"), "a") as f:
        f.write(json.dumps(argv) + "\\n")
    pend = os.path.join(os.environ.get("HOME", ""), ".claude/state/launch-level/pending")
    with open(os.path.join(d, "pending-at-call.jsonl"), "a") as f:
        names = sorted(os.listdir(pend)) if os.path.isdir(pend) else None
        f.write(json.dumps({{"argv": argv, "pending": names}}) + "\\n")
    key = "status" if argv[:1] == ["status"] else "-".join(argv[:2])
    path = os.path.join(d, key + ".json")
    if not os.path.exists(path):
        sys.stderr.write("fake orca: no response for " + key + "\\n")
        sys.exit(1)
    counter = os.path.join(d, key + ".count")
    n = int(open(counter).read()) if os.path.exists(counter) else 0
    open(counter, "w").write(str(n + 1))
    responses = json.load(open(path))["responses"]
    r = responses[min(n, len(responses) - 1)]
    if r.get("effect"):
        subprocess.run(r["effect"], check=True, capture_output=True)
    time.sleep(r.get("sleep", 0))
    out = r.get("stdout", "")
    sys.stdout.write(out if isinstance(out, str) else json.dumps(out))
    sys.stderr.write(r.get("stderr", ""))
    sys.exit(r.get("rc", 0))
    """
)


# The ``superclaude`` stub. Route floor calls are logged to superclaude.jsonl and exit 0;
# with FAKE_SUPERCLAUDE_REAL=1 they run the real click group of the interpreter that runs
# the tests, so the real validator judges the worktree files. ``handoff-show`` and
# ``start-mark`` calls are logged to pipeline.jsonl and answered from handoff.json in the
# fake state directory (reserve and confirm succeed, no mark is shown); with
# FAKE_PIPELINE_REAL=1 they run the real CLI, with start marks under FAKE_ACCOUNT_HOME.
# FAKE_BROKEN=<verb>:<exit|garbage|sleep> breaks one of them; FAKE_CRASH=<before|after>:<verb>
# kills the calling script around it.
FAKE_SUPERCLAUDE = textwrap.dedent(
    """\
    #!{python}
    import json, os, signal, sys, time
    d = os.environ.get("FAKE_ORCA_DIR")
    args = sys.argv[1:]
    marks = args[1:2] == ["handoff-show"] or args[1:2] == ["start-mark"]
    verb = (args[2] if args[1:2] == ["start-mark"] else args[1]) if marks else ""
    if d:
        name = "pipeline.jsonl" if marks else "superclaude.jsonl"
        with open(os.path.join(d, name), "a") as f:
            f.write(json.dumps(args) + "\\n")
    broken, _, how = os.environ.get("FAKE_BROKEN", "").partition(":")
    if marks and broken == verb:
        if how == "sleep":
            time.sleep(30)
        if how == "garbage":
            sys.stdout.write("not json\\n")
            sys.exit(0)
        sys.exit(9)
    when, _, at = os.environ.get("FAKE_CRASH", "").partition(":")
    def crash(point):
        if marks and at == verb and when == point:
            os.kill(os.getppid(), signal.SIGKILL)
            sys.exit(0)
    crash("before")
    if marks and os.environ.get("FAKE_PIPELINE_REAL") != "1":
        path = os.path.join(d, "handoff.json")
        records = json.load(open(path)) if os.path.exists(path) else []
        for record in records:
            record["level"] = os.environ.get("FAKE_HANDOFF_LEVEL", record["level"])
        replies = dict(reserve=dict(status="reserved"), confirm=dict(status="settled"), show=dict(mark=None))
        replies["handoff-show"] = dict(handoffs=records)
        print(json.dumps(replies[verb]))
        crash("after")
        sys.exit(0)
    if not marks and os.environ.get("FAKE_SUPERCLAUDE_REAL") != "1":
        sys.exit(0)
    from pathlib import Path
    from superclaude.cli.issue_pipeline import start_mark
    start_mark._account_home = lambda: Path(os.environ["FAKE_ACCOUNT_HOME"])
    from superclaude.cli.main import main
    try:
        main(prog_name="superclaude")
    finally:
        sys.stdout.flush()
        crash("after")
    """
)


class FakeOrca:
    def __init__(self, root: Path, home: Path) -> None:
        self.dir = root / "orca-state"
        self.bin = root / "orca-bin"
        self.dir.mkdir()
        self.bin.mkdir()
        self.home = home
        exe = self.bin / "orca"
        exe.write_text(FAKE_ORCA.format(python=sys.executable))
        exe.chmod(0o755)
        # Known jq and uv stubs (the IR-4 preflight only looks them up on PATH).
        self.tools = root / "tool-bin"
        self.tools.mkdir()
        for name in ("jq", "uv"):
            stub = self.tools / name
            stub.write_text("#!/bin/sh\nexit 0\n")
            stub.chmod(0o755)
        # ``launch`` runs ``superclaude`` for the route floor, the handoff and the mark.
        stub = self.tools / "superclaude"
        stub.write_text(FAKE_SUPERCLAUDE.format(python=sys.executable))
        stub.chmod(0o755)

    def path_without(self, *names: str) -> str:
        """A PATH holding orca, git and the tool stubs, minus ``names``."""
        bare = self.bin.parent / ("bare-" + "-".join(names))
        bare.mkdir()
        (bare / "git").symlink_to(shutil.which("git"))
        for stub in self.tools.iterdir():
            if stub.name not in names:
                (bare / stub.name).symlink_to(stub)
        return f"{self.bin}{os.pathsep}{bare}"

    def respond(self, key: str, *responses: dict) -> None:
        """Set the answers for one orca subcommand (``status``, ``worktree-list``...)."""
        (self.dir / f"{key}.json").write_text(
            json.dumps({"responses": list(responses)})
        )

    def calls(self) -> list[list[str]]:
        log = self.dir / "calls.jsonl"
        if not log.exists():
            return []
        return [json.loads(line) for line in log.read_text().splitlines() if line]

    def superclaude_calls(self) -> list[list[str]]:
        log = self.dir / "superclaude.jsonl"
        if not log.exists():
            return []
        return [json.loads(line) for line in log.read_text().splitlines() if line]

    def pipeline_calls(self) -> list[list[str]]:
        """The ``handoff-show`` and ``start-mark`` calls, without ``issue-pipeline``."""
        log = self.dir / "pipeline.jsonl"
        if not log.exists():
            return []
        return [json.loads(x)[1:] for x in log.read_text().splitlines() if x]

    def pending_at_calls(self) -> list[dict]:
        """For each orca call: its argv and the names in the pending store then."""
        log = self.dir / "pending-at-call.jsonl"
        if not log.exists():
            return []
        return [json.loads(line) for line in log.read_text().splitlines() if line]

    def env(self, **extra: str) -> dict[str, str]:
        env = dict(os.environ)
        env["PATH"] = os.pathsep.join([str(self.bin), str(self.tools), env["PATH"]])
        env.pop("CLAUDE_CONFIG_DIR", None)
        env["FAKE_ORCA_DIR"] = str(self.dir)
        env["HOME"] = str(self.home)
        # a real CLI run by the stub never writes start marks to the real account home
        env["FAKE_ACCOUNT_HOME"] = str(self.dir.parent / "account-home")
        # Hermetic git: the script's own git calls ignore the user's config.
        env["GIT_CONFIG_GLOBAL"] = "/dev/null"
        env["GIT_CONFIG_SYSTEM"] = "/dev/null"
        env.update(extra)
        return env


@pytest.fixture
def home(tmp_path: Path) -> Path:
    path = tmp_path / "home"
    path.mkdir()
    return path


@pytest.fixture
def fake_orca(tmp_path: Path, home: Path) -> FakeOrca:
    return FakeOrca(tmp_path, home)


def run_script(
    *args: str, env: dict[str, str], cwd: Path | None = None
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        env=env,
        cwd=cwd,
        timeout=60,
        check=False,
    )


def run_json(*args: str, env: dict[str, str], cwd: Path | None = None) -> dict:
    proc = run_script(*args, env=env, cwd=cwd)
    assert proc.returncode == 0, proc.stderr
    lines = proc.stdout.strip().splitlines()
    assert len(lines) == 1, f"expected one JSON object on stdout, got {proc.stdout!r}"
    data = json.loads(lines[0])
    assert isinstance(data, dict)
    return data


def git(cwd: Path, *args: str) -> str:
    env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null")
    # GIT_CONFIG_GLOBAL does not cover git's default excludes file
    # ($XDG_CONFIG_HOME/git/ignore); a host rule for .claude/settings.local.json
    # there makes `git add` refuse the file the settings tests track.
    proc = subprocess.run(
        ["git", "-C", str(cwd), "-c", "core.excludesFile=/dev/null", *args],
        capture_output=True,
        text=True,
        env=env,
        check=True,
    )
    return proc.stdout.strip()


_GIT_SEED: dict = {}  # the seed origin and checkout: built once per process


def _git_seed() -> Path:
    if not _GIT_SEED:
        folder = Path(tempfile.mkdtemp(prefix="git-seed-"))
        atexit.register(shutil.rmtree, folder, ignore_errors=True)
        try:
            _build_git_repo(folder)
        except BaseException:
            shutil.rmtree(folder, ignore_errors=True)
            raise
        _GIT_SEED["folder"] = folder
    return _GIT_SEED["folder"]


@pytest.fixture
def git_repo(tmp_path: Path) -> Path:
    """A throwaway checkout whose ``origin`` is a local bare repository, copied from the seed."""
    seed = _git_seed()
    for name in ("origin.git", "main"):
        shutil.copytree(seed / name, tmp_path / name, symlinks=True)
    main = tmp_path / "main"
    git(main, "remote", "set-url", "origin", str(tmp_path / "origin.git"))
    return main


def _build_git_repo(folder: Path) -> None:
    bare = folder / "origin.git"
    subprocess.run(
        ["git", "init", "--bare", "-b", "master", str(bare)],
        capture_output=True,
        check=True,
    )
    main = folder / "main"
    subprocess.run(
        ["git", "init", "-b", "master", str(main)], capture_output=True, check=True
    )
    git(main, "config", "user.email", "test@example.invalid")
    git(main, "config", "user.name", "Test")
    git(main, "remote", "add", "origin", str(bare))
    (main / "README.md").write_text("fixture\n")
    git(main, "add", "README.md")
    git(main, "commit", "-m", "init")
    git(main, "push", "origin", "master")
    git(main, "fetch", "origin")


def test_fixture_git_repo_has_origin(git_repo: Path) -> None:
    assert git(git_repo, "rev-parse", "--verify", "origin/master")
    assert git(git_repo, "remote", "get-url", "origin").endswith("origin.git")


STATUS_OK = {"ok": True, "result": {"runtime": {"reachable": True}}}


def test_preflight_pf1_ok(fake_orca: FakeOrca) -> None:
    fake_orca.respond("status", {"stdout": STATUS_OK})
    data = run_json("preflight", env=fake_orca.env())
    assert data == {"ok": True}
    assert fake_orca.calls() == [["status", "--json"]]


@pytest.mark.parametrize(
    "response",
    [
        {"stdout": {"ok": True, "result": {"runtime": {"reachable": False}}}},
        {"stdout": {"ok": True, "result": {}}},
        {"stdout": {"ok": False, "result": {"runtime": {"reachable": True}}}},
        {"stdout": [1, 2]},
        {"stdout": "not json at all"},
        {"stdout": "", "stderr": "orca: runtime not running\nmore\n", "rc": 1},
    ],
    ids=[
        "unreachable",
        "no-runtime",
        "ok-false",
        "json-not-object",
        "invalid-json",
        "nonzero-exit",
    ],
)
def test_preflight_pf2_not_ok(fake_orca: FakeOrca, response: dict) -> None:
    fake_orca.respond("status", response)
    data = run_json("preflight", env=fake_orca.env())
    assert data["ok"] is False
    assert isinstance(data["detail"], str) and data["detail"].strip()


def test_preflight_pf2_nonzero_exit_detail_is_first_stderr_line(
    fake_orca: FakeOrca,
) -> None:
    fake_orca.respond(
        "status", {"stdout": "", "stderr": "orca: runtime not running\nmore\n", "rc": 1}
    )
    data = run_json("preflight", env=fake_orca.env())
    assert data == {"ok": False, "detail": "orca: runtime not running"}


def test_preflight_pf2_no_orca_on_path(tmp_path: Path, home: Path) -> None:
    empty = tmp_path / "empty-bin"
    empty.mkdir()
    env = dict(os.environ, PATH=str(empty), HOME=str(home))
    data = run_json("preflight", env=env)
    assert data["ok"] is False
    assert data["detail"].strip()


def test_preflight_hanging_orca_is_cut_by_the_timeout(fake_orca: FakeOrca) -> None:
    fake_orca.respond("status", {"stdout": STATUS_OK, "sleep": 30})
    data = run_json("preflight", env=fake_orca.env(SC_ORCA_TIMEOUT="0.5"))
    assert data == {"ok": False, "detail": "timed out"}


def test_arg1_bad_subcommand_and_missing_subcommand_exit_2(fake_orca: FakeOrca) -> None:
    assert run_script("nonsense", env=fake_orca.env()).returncode == 2
    assert run_script(env=fake_orca.env()).returncode == 2
    assert run_script("preflight", "--bogus", env=fake_orca.env()).returncode == 2
    assert fake_orca.calls() == []


# --- worktree ----------------------------------------------------------------

REPO = "IronbellyOrg/IronClaude"
NUMBER = 302
MARKER = f"sc:issue {REPO}#{NUMBER}"
FORBIDDEN_FLAGS = (
    "--issue",
    "--pr",
    "--reference",
    "--linear-issue",
    "--gitlab",
    "--agent",
    "--prompt",
    "--model",
    "--effort",
    "--surface",
    "--setup",
    "--branch",
    "--activate",
    "--run-hooks",
)


def row(
    path: Path | str,
    branch: str = "refs/heads/ironbelly/other",
    *,
    comment: str = "",
    main: bool = False,
    archived: bool = False,
    row_id: str | None = None,
) -> dict:
    """One row of ``orca worktree list --json`` (shape copied from a live run)."""
    return {
        "id": row_id or f"repo::{path}",
        "path": str(path),
        "branch": branch,
        "comment": comment,
        "isMainWorktree": main,
        "isArchived": archived,
    }


def listing(*rows: dict, truncated: bool = False, omitted: tuple = ()) -> dict:
    return {
        "ok": True,
        "result": {
            "worktrees": list(rows),
            "totalCount": len(rows),
            "truncated": truncated,
            "hostScope": {"omittedHostIds": list(omitted)},
        },
    }


def add_worktree(git_repo: Path, name: str, branch: str) -> Path:
    """A real linked worktree (the fake Orca only reports it)."""
    path = git_repo.parent / "wts" / name
    git(git_repo, "worktree", "add", "-b", branch, str(path), "origin/master")
    return path


@pytest.fixture
def issue_dir(tmp_path: Path) -> Path:
    path = tmp_path / "claim" / str(NUMBER)
    (path / "analysis").mkdir(parents=True)
    (path / "issue-summary.md").write_text("summary\n")
    (path / "next-steps.md").write_text("steps\n")
    (path / "analysis" / "notes.md").write_text("notes\n")
    return path


def main_row(git_repo: Path) -> dict:
    return row(git_repo, "refs/heads/master", main=True, row_id="main")


def run_wt(
    fake: FakeOrca,
    git_repo: Path,
    source: Path,
    base: str = "origin/master",
    **env: str,
) -> dict:
    return run_json(
        "worktree",
        "--repo",
        REPO,
        "--number",
        str(NUMBER),
        "--base",
        base,
        "--source",
        str(source),
        env=fake.env(**env),
        cwd=git_repo,
    )


def orca_calls(fake: FakeOrca, *words: str) -> list[list[str]]:
    return [c for c in fake.calls() if c[: len(words)] == list(words)]


def read_record(source: Path) -> dict:
    return json.loads((source / "worktree.json").read_text())


# An ok create reply with no setup and no default tabs (the envelope `--json` prints).
CREATE_OK = {"ok": True, "result": {"worktree": {"id": "wt-1"}}}
TAB_CLOSED = {"ok": True, "result": {"closed": 1}}


def terminal_row(handle: str = "term_plain", **extra: object) -> dict:
    return {"handle": handle, "title": None, "connected": True} | extra


def terminals(*rows: dict) -> dict:
    return {"ok": True, "result": {"terminals": list(rows)}}


def created_scene(
    fake: FakeOrca,
    git_repo: Path,
    *,
    effect: bool = True,
    name: str = "issue-302",
    reply: object = "opaque, not json",
) -> Path:
    """Orca lists only the main row, creates `name`, then lists the new row too.

    ``reply`` is the create's stdout: opaque text by default (no tab close can
    follow it), ``CREATE_OK`` for a reply the close step accepts.
    """
    wt = git_repo.parent / "wts" / name
    cmd = [
        "git", "-C", str(git_repo), "worktree", "add", "-b", f"ironbelly/{name}",
        str(wt), "origin/master",
    ]  # fmt: skip
    fake.respond(
        "worktree-create",
        {"stdout": reply} | ({"effect": cmd} if effect else {}),
    )
    fake.respond(
        "worktree-list",
        {"stdout": listing(main_row(git_repo))},
        {
            "stdout": listing(
                main_row(git_repo), row(wt, f"refs/heads/ironbelly/{name}")
            )
        },
    )
    return wt


def test_fo1_list_fails_with_guarded_record_reuses_it(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    (issue_dir / "worktree.json").write_text(
        json.dumps({"path": str(wt), "status": "created"})
    )
    fake_orca.respond("worktree-list", {"stdout": "", "stderr": "down\n", "rc": 1})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "reused"
    assert data["match_key"] == "record"
    assert data["warning"] == "W-ORCA-LIST-FAILED"
    assert "unverified" in data["detail"]
    assert data["path"] == str(wt)
    assert (wt / ".dev/issues/302/analysis/notes.md").read_text() == "notes\n"
    assert orca_calls(fake_orca, "worktree", "create") == []


def test_fo1_list_fails_without_a_usable_record_fails(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    fake_orca.respond("worktree-list", {"stdout": "", "stderr": "down\n", "rc": 1})
    assert run_wt(fake_orca, git_repo, issue_dir)["warning"] == "W-ORCA-LIST-FAILED"
    # A record whose path is a directory of some other repository is not trusted.
    other = tmp_path / "other"
    other.mkdir()
    subprocess.run(["git", "init", "-q", str(other)], check=True)
    (issue_dir / "worktree.json").write_text(json.dumps({"path": str(other)}))
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-ORCA-LIST-FAILED"
    assert orca_calls(fake_orca, "worktree", "create") == []
    assert not (other / ".dev").exists()


def test_fo2_marker_decides_before_basename(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    by_marker = add_worktree(git_repo, "renamed-by-hand", "ironbelly/renamed")
    by_name = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    fake_orca.respond(
        "worktree-list",
        {
            "stdout": listing(
                main_row(git_repo),
                row(by_name),
                row(by_marker, comment=f"hello {MARKER} bye"),
            )
        },
    )
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert (data["status"], data["match_key"], data["path"]) == (
        "reused",
        "marker",
        str(by_marker),
    )
    assert read_record(issue_dir) == {"path": str(by_marker), "status": "reused"}


def test_fo3_longer_issue_number_in_marker_does_not_match(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    fake_orca.respond(
        "worktree-list",
        {
            "stdout": listing(
                main_row(git_repo), row(wt, comment=f"{MARKER}0 and x{MARKER}")
            )
        },
    )
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert (data["status"], data["match_key"]) == ("reused", "basename")


@pytest.mark.parametrize("name", ["issue-302", "issue-302-2"])
def test_fo4_basename_with_and_without_suffix(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, name: str
) -> None:
    wt = add_worktree(git_repo, name, f"ironbelly/{name}")
    fake_orca.respond(
        "worktree-list", {"stdout": listing(main_row(git_repo), row(wt, comment=""))}
    )
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert (data["status"], data["match_key"], data["path"]) == (
        "reused",
        "basename",
        str(wt),
    )


def test_fo4_issue_3020_is_not_issue_302(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    other = add_worktree(git_repo, "issue-3020", "ironbelly/issue-3020")
    wt = created_scene(fake_orca, git_repo)
    fake_orca.respond(
        "worktree-list",
        {"stdout": listing(main_row(git_repo), row(other))},
        {"stdout": listing(main_row(git_repo), row(other), row(wt))},
    )
    assert run_wt(fake_orca, git_repo, issue_dir)["status"] == "created"


def test_fo13_prefixed_branch_matches_on_its_last_segment(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = add_worktree(git_repo, "picked-by-hand", "ironbelly/issue-302")
    fake_orca.respond(
        "worktree-list",
        {
            "stdout": listing(
                main_row(git_repo), row(wt, "refs/heads/ironbelly/issue-302")
            )
        },
    )
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert (data["status"], data["match_key"]) == ("reused", "branch")
    assert data["branch"] == "ironbelly/issue-302"


def test_fo8_two_live_hits_are_ambiguous_and_nothing_is_created(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    a = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    b = add_worktree(git_repo, "issue-302-2", "ironbelly/issue-302-2")
    fake_orca.respond(
        "worktree-list", {"stdout": listing(main_row(git_repo), row(a), row(b))}
    )
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-AMBIGUOUS"
    assert str(a) in data["detail"] and str(b) in data["detail"]
    assert orca_calls(fake_orca, "worktree", "create") == []
    assert not (issue_dir / "worktree.json").exists()


def test_fo10_stale_hit_only_fails_without_creating(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    gone = tmp_path / "wts" / "issue-302"
    fake_orca.respond(
        "worktree-list", {"stdout": listing(main_row(git_repo), row(gone))}
    )
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-STALE"
    assert orca_calls(fake_orca, "worktree", "create") == []


def test_fo9_archived_row_is_ignored_and_a_worktree_is_created(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    old = row(tmp_path / "wts" / "old-issue-302", archived=True, comment=MARKER)
    wt = created_scene(fake_orca, git_repo)
    fake_orca.respond(
        "worktree-list",
        {"stdout": listing(main_row(git_repo), old)},
        {"stdout": listing(main_row(git_repo), old, row(wt))},
    )
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "created"
    assert len(orca_calls(fake_orca, "worktree", "create")) == 1


def test_fo11_created_worktree_path_comes_from_the_list_not_the_create_json(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = created_scene(fake_orca, git_repo)
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "created" and data["match_key"] is None
    assert data["path"] == str(wt) and data["branch"] == "ironbelly/issue-302"
    # An opaque create reply is unknown: the plain first tab is left, nothing is closed.
    assert data["warning"] == "W-FIRST-TAB-LEFT"
    assert orca_calls(fake_orca, "terminal") == []
    assert (wt / ".dev/issues/302/issue-summary.md").read_text() == "summary\n"
    assert read_record(issue_dir) == {"path": str(wt), "status": "created"}


def test_fo11_create_that_never_shows_up_in_the_list_fails(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    created_scene(fake_orca, git_repo, effect=False)
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo))})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-CREATE-FAILED"
    assert "not listed" in data["detail"]
    assert not (issue_dir / "worktree.json").exists()
    assert len(orca_calls(fake_orca, "worktree", "create")) == 1


def test_fo11_two_new_rows_are_ambiguous_without_copy_or_record(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    a = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    b = add_worktree(git_repo, "issue-302-2", "ironbelly/issue-302-2")
    fake_orca.respond("worktree-create", {"stdout": "{}"})
    fake_orca.respond(
        "worktree-list",
        {"stdout": listing(main_row(git_repo))},
        {"stdout": listing(main_row(git_repo), row(a), row(b))},
    )
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-AMBIGUOUS"
    assert not (a / ".dev").exists() and not (b / ".dev").exists()
    assert not (issue_dir / "worktree.json").exists()


def test_fo11_create_nonzero_exit_is_failed_and_never_retried(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo))})
    fake_orca.respond(
        "worktree-create", {"stdout": "", "stderr": "no such base\nmore\n", "rc": 3}
    )
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-CREATE-FAILED"
    assert data["detail"] == "no such base"
    assert len(orca_calls(fake_orca, "worktree", "create")) == 1
    assert len(orca_calls(fake_orca, "worktree", "list")) == 1


def test_fo6_create_timeout_is_followed_by_the_second_list(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = created_scene(fake_orca, git_repo)
    cmd = [
        "git", "-C", str(git_repo), "worktree", "add", "-b", "ironbelly/issue-302",
        str(wt), "origin/master",
    ]  # fmt: skip
    fake_orca.respond("worktree-create", {"effect": cmd, "sleep": 30})
    data = run_wt(fake_orca, git_repo, issue_dir, SC_ORCA_TIMEOUT="3")
    assert data["status"] == "created" and data["path"] == str(wt)
    assert len(orca_calls(fake_orca, "worktree", "list")) == 2


def test_fo6_create_timeout_with_no_new_row_is_failed_not_a_crash(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo))})
    fake_orca.respond("worktree-create", {"sleep": 30})
    data = run_wt(fake_orca, git_repo, issue_dir, SC_ORCA_TIMEOUT="1")
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-CREATE-FAILED"
    assert "timed out" in data["detail"]
    assert len(orca_calls(fake_orca, "worktree", "list")) == 2


def test_fo7_copy_error_is_failed_and_writes_no_record(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    (wt / ".dev/issues/302").mkdir(parents=True)
    (wt / ".dev/issues/302/analysis").write_text("a file where a directory belongs\n")
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-COPY-FAILED"
    assert "analysis" in data["detail"]
    assert not (issue_dir / "worktree.json").exists()


@pytest.mark.parametrize(
    "payload",
    [
        {"ok": False, "result": {}},
        "truncated",
        "omitted",
        "zero",
        "no-main",
        "garbage",
    ],
)
def test_fo12_unusable_list_never_creates(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, payload: object
) -> None:
    main = main_row(git_repo)
    other = row("/nowhere/x")
    stdout: object = {
        "truncated": listing(main, other, truncated=True),
        "omitted": listing(main, other, omitted=("host-2",)),
        "zero": listing(),
        "no-main": listing(other),
        "garbage": "not json",
    }.get(payload if isinstance(payload, str) else "", payload)
    fake_orca.respond("worktree-list", {"stdout": stdout})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-ORCA-LIST-FAILED"
    assert data["detail"]
    assert orca_calls(fake_orca, "worktree", "create") == []


def test_fo12_unusable_list_after_the_create_is_failed_too(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    created_scene(fake_orca, git_repo)
    fake_orca.respond(
        "worktree-list",
        {"stdout": listing(main_row(git_repo))},
        {"stdout": listing(main_row(git_repo), truncated=True)},
    )
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-ORCA-LIST-FAILED"
    assert not (issue_dir / "worktree.json").exists()


def test_fo14_prev_files_and_tracked_files(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    dest = wt / ".dev/issues/302"
    (dest / "analysis").mkdir(parents=True)
    (dest / "issue-summary.md").write_text("an older, hand-edited summary\n")
    (dest / "issue-summary.md.prev").write_text("even older\n")
    (dest / "analysis/notes.md").write_text("notes\n")  # identical: untouched
    (dest / "next-steps.md").write_text("tracked on the branch\n")
    git(wt, "add", ".dev/issues/302/next-steps.md")
    git(wt, "commit", "-m", "track next-steps")
    (issue_dir / "extra.md").write_text("new file\n")
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "reused" and data["warning"] == "W-WORKTREE-COPY-FAILED"
    assert "issue-summary.md" in data["detail"] and "next-steps.md" in data["detail"]
    assert "analysis/notes.md" not in data["detail"]
    assert (dest / "issue-summary.md").read_text() == "summary\n"
    assert (
        dest / "issue-summary.md.prev"
    ).read_text() == "an older, hand-edited summary\n"
    assert (dest / "next-steps.md").read_text() == "tracked on the branch\n"
    assert (dest / "extra.md").read_text() == "new file\n"
    assert data["tracked_known"] is True
    assert data["tracked_files"] == [".dev/issues/302/next-steps.md"]


def test_fo14_when_git_cannot_say_what_is_tracked_nothing_is_overwritten(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    # git quotes an unusual file name in ls-files output, so the tracked set
    # cannot be trusted: copy only what is missing, rename or overwrite nothing.
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    dest = wt / ".dev/issues/302"
    dest.mkdir(parents=True)
    (dest / "café.md").write_text("tracked version\n")
    git(wt, "add", ".")
    git(wt, "commit", "-m", "track cafe")
    (dest / "issue-summary.md").write_text("different\n")
    (issue_dir / "café.md").write_text("source version\n")
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["tracked_known"] is False and data["tracked_files"] == []
    assert data["warning"] == "W-WORKTREE-COPY-FAILED"
    assert (dest / "café.md").read_text() == "tracked version\n"
    assert (dest / "issue-summary.md").read_text() == "different\n"
    assert not list(dest.rglob("*.prev"))
    assert (dest / "next-steps.md").read_text() == "steps\n"  # missing: copied


def test_fo15_source_inside_the_worktree_is_not_copied_onto_itself(
    fake_orca: FakeOrca, git_repo: Path, tmp_path: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    source = wt / ".dev/issues/302"
    source.mkdir(parents=True)
    (source / "next-steps.md").write_text("steps\n")
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    data = run_wt(fake_orca, git_repo, source)
    assert data["status"] == "reused" and data["warning"] is None
    assert sorted(p.name for p in source.iterdir()) == [
        "next-steps.md",
        "worktree.json",
    ]


def test_fo16_worktree_json_is_never_copied_and_keeps_its_launch_entry(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    launch = {"level": "full", "submit": False, "at": "2026-11-07T07:00:00Z"}
    (issue_dir / "worktree.json").write_text(
        json.dumps({"path": str(wt), "status": "created", "launch": launch})
    )
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "reused"
    assert not (wt / ".dev/issues/302/worktree.json").exists()
    assert read_record(issue_dir) == {
        "path": str(wt),
        "status": "reused",
        "launch": launch,
    }


def test_fo16_launch_result_file_is_never_copied_into_the_worktree(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    (issue_dir / "worktree.json").write_text(
        json.dumps({"path": str(wt), "status": "created"})
    )
    (issue_dir / "launch-result.json").write_text('{"status": "launched"}\n')
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "reused"
    dest = wt / ".dev/issues/302"
    assert not (dest / "launch-result.json").exists()
    assert not (dest / "launch-result.json.prev").exists()


def test_handoff_folder_is_never_copied_into_the_worktree(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    (issue_dir / "worktree.json").write_text(
        json.dumps({"path": str(wt), "status": "created"})
    )
    (issue_dir / "issue-summary.md").write_text("summary\n")
    (issue_dir / "handoff.md").write_text("top-level file\n")
    (issue_dir / "handoff/by-dispatch").mkdir(parents=True)
    (issue_dir / "handoff/abc.json").write_text("{}\n")
    (issue_dir / "handoff/lock").write_text("")
    (issue_dir / "handoff/by-dispatch/x").write_text("abc\n")
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "reused"
    dest = wt / ".dev/issues/302"
    assert not (dest / "handoff").exists()
    assert (dest / "issue-summary.md").read_text() == "summary\n"
    assert (dest / "next-steps.md").exists()
    assert (dest / "handoff.md").read_text() == "top-level file\n"


def test_fo17_missing_base_ref_means_no_create(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo))})
    data = run_wt(fake_orca, git_repo, issue_dir, base="origin/no-such-branch")
    assert data["status"] == "failed" and data["warning"] == "W-ORIGIN-BASE-MISSING"
    assert orca_calls(fake_orca, "worktree", "create") == []


def test_fo17_failed_fetch_with_the_ref_present_warns_and_creates(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    git(git_repo, "remote", "set-url", "origin", str(tmp_path / "gone.git"))
    created_scene(fake_orca, git_repo)
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "created" and data["warning"] == "W-ORIGIN-BASE-STALE"
    assert len(orca_calls(fake_orca, "worktree", "create")) == 1


def test_fo18_exact_commands_and_no_forbidden_flag(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = created_scene(fake_orca, git_repo, reply=CREATE_OK)
    fake_orca.respond(
        "terminal-list", {"stdout": terminals(terminal_row("term_plain"))}
    )
    fake_orca.respond("terminal-close", {"stdout": TAB_CLOSED})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "created" and data["warning"] is None
    main = os.path.realpath(git_repo)
    assert fake_orca.calls() == [
        ["worktree", "list", "--repo", f"path:{main}", "--limit", "500", "--json"],
        [
            "worktree",
            "create",
            "--repo",
            f"path:{main}",
            "--name",
            "issue-302",
            "--base-branch",
            "origin/master",
            "--no-parent",
            "--comment",
            MARKER,
            "--json",
        ],
        ["worktree", "list", "--repo", f"path:{main}", "--limit", "500", "--json"],
        ["terminal", "list", "--worktree", f"path:{wt}", "--json"],
        ["terminal", "close", "--terminal", "term_plain", "--tab", "--json"],
    ]
    for call in fake_orca.calls():
        for arg in call:
            assert not arg.startswith(FORBIDDEN_FLAGS), arg


def tab_scene(
    fake: FakeOrca,
    git_repo: Path,
    tab_list: dict | None = None,
    tab_close: dict | None = None,
    *,
    reply: object = CREATE_OK,
) -> Path:
    """A created worktree whose Orca answers the two ``terminal`` calls.

    Before each answer the fake runs ``test -f <copied file>``: a ``terminal`` call
    made before the issue directory was copied fails and shows up as a warning.
    """
    wt = created_scene(fake, git_repo, reply=reply)
    copied = ["test", "-f", str(wt / ".dev/issues/302/issue-summary.md")]
    answer_list = tab_list or {"stdout": terminals(terminal_row())}
    fake.respond("terminal-list", {"effect": copied} | answer_list)
    fake.respond(
        "terminal-close", {"effect": copied} | (tab_close or {"stdout": TAB_CLOSED})
    )
    return wt


def left_open(data: dict, fake: FakeOrca, *, closed: bool = False) -> None:
    """The create succeeded, only W-FIRST-TAB-LEFT is reported, and no tab was closed."""
    assert data["status"] == "created"
    assert data["warning"] == "W-FIRST-TAB-LEFT"
    assert data["detail"].startswith("the plain first tab was left open: ")
    assert "also" not in data["detail"]
    assert bool(orca_calls(fake, "terminal", "close")) is closed


@pytest.mark.parametrize("identity", ["absent", None, ""])
def test_ft1_a_created_worktree_gets_its_plain_first_tab_closed_after_the_copy(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, identity: str | None
) -> None:
    only = terminal_row("term_plain")
    if identity != "absent":
        only["agentIdentity"] = identity
    wt = tab_scene(fake_orca, git_repo, {"stdout": terminals(only)})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "created" and data["warning"] is None
    calls = fake_orca.calls()
    assert [c[:2] for c in calls] == [
        ["worktree", "list"],
        ["worktree", "create"],
        ["worktree", "list"],
        ["terminal", "list"],
        ["terminal", "close"],
    ]
    assert calls[3] == ["terminal", "list", "--worktree", f"path:{wt}", "--json"]
    assert calls[4] == [
        "terminal",
        "close",
        "--terminal",
        "term_plain",
        "--tab",
        "--json",
    ]
    assert (wt / ".dev/issues/302/issue-summary.md").read_text() == "summary\n"


@pytest.mark.parametrize(
    ("field", "value"),
    [("setup", {"ran": True}), ("defaultTabs", [{"title": "dev"}])],
)
def test_ft2_a_create_that_reports_setup_or_default_tabs_closes_nothing(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, field: str, value: object
) -> None:
    created_scene(fake_orca, git_repo, reply={"ok": True, "result": {field: value}})
    data = run_wt(fake_orca, git_repo, issue_dir)
    left_open(data, fake_orca)
    assert "setup or default tabs" in data["detail"]
    assert orca_calls(fake_orca, "terminal") == []


@pytest.mark.parametrize(
    "reply", ["not json", {"ok": False, "result": {}}, {"ok": True}, [], "null"]
)
def test_ft3_an_unknown_create_reply_never_leads_to_a_close(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, reply: object
) -> None:
    created_scene(fake_orca, git_repo, reply=reply)
    data = run_wt(fake_orca, git_repo, issue_dir)
    left_open(data, fake_orca)
    assert orca_calls(fake_orca, "terminal") == []


def test_ft4_a_timed_out_create_closes_nothing(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = tab_scene(fake_orca, git_repo)
    cmd = [
        "git", "-C", str(git_repo), "worktree", "add", "-b", "ironbelly/issue-302",
        str(wt), "origin/master",
    ]  # fmt: skip
    fake_orca.respond("worktree-create", {"effect": cmd, "sleep": 30})
    data = run_wt(fake_orca, git_repo, issue_dir, SC_ORCA_TIMEOUT="3")
    left_open(data, fake_orca)
    assert orca_calls(fake_orca, "terminal") == []


def test_ft5_a_failed_terminal_list_leaves_the_tab_and_names_the_reason(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    tab_scene(fake_orca, git_repo, {"rc": 1, "stderr": "boom\n"})
    data = run_wt(fake_orca, git_repo, issue_dir)
    left_open(data, fake_orca)
    assert "boom" in data["detail"]


@pytest.mark.parametrize(
    "payload",
    [
        "garbage",
        {"ok": True, "result": {}},
        {"ok": True, "result": {"terminals": "x"}},
        {"ok": True, "result": {"terminals": ["x"]}},
        {"ok": False, "result": {"terminals": []}},
    ],
)
def test_ft6_a_malformed_terminal_list_reply_leaves_the_tab(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, payload: object
) -> None:
    tab_scene(fake_orca, git_repo, {"stdout": payload})
    data = run_wt(fake_orca, git_repo, issue_dir)
    left_open(data, fake_orca)


@pytest.mark.parametrize(
    ("rows", "why"),
    [
        ([], "0 terminals"),
        ([terminal_row("a"), terminal_row("b")], "2 terminals"),
        ([terminal_row("a", agentIdentity="claude")], "runs an agent"),
        ([terminal_row("")], "no handle"),
    ],
)
def test_ft7_only_exactly_one_plain_terminal_is_closed(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, rows: list, why: str
) -> None:
    tab_scene(fake_orca, git_repo, {"stdout": terminals(*rows)})
    data = run_wt(fake_orca, git_repo, issue_dir)
    left_open(data, fake_orca)
    assert why in data["detail"]


def test_ft8_a_failed_close_is_a_warning_and_the_status_stays_created(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    tab_scene(fake_orca, git_repo, None, {"rc": 1, "stderr": "nope\n"})
    data = run_wt(fake_orca, git_repo, issue_dir)
    left_open(data, fake_orca, closed=True)
    assert "nope" in data["detail"]
    assert read_record(issue_dir)["status"] == "created"


def test_ft9_a_failed_copy_closes_nothing_and_keeps_its_own_warning(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    tab_scene(fake_orca, git_repo)
    data = run_wt(fake_orca, git_repo, tmp_path / "no-such-claim-dir")
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-COPY-FAILED"
    assert orca_calls(fake_orca, "terminal") == []


def test_ft10_a_new_row_of_another_repository_is_failed_with_no_terminal_call(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = created_scene(fake_orca, git_repo, effect=False, reply=CREATE_OK)
    fake_orca.respond(
        "worktree-create",
        {"stdout": CREATE_OK, "effect": ["git", "init", "-b", "master", str(wt)]},
    )
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-STALE"
    assert orca_calls(fake_orca, "terminal") == []


def test_ft11_a_reused_worktree_makes_no_terminal_call(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    fake_orca.respond(
        "worktree-list",
        {"stdout": listing(main_row(git_repo), row(wt, comment=MARKER))},
    )
    fake_orca.respond("terminal-list", {"stdout": terminals(terminal_row())})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "reused" and data["warning"] is None
    assert orca_calls(fake_orca, "terminal") == []
    assert orca_calls(fake_orca, "worktree", "create") == []


def test_ft12_the_tab_warning_ranks_below_a_copy_warning_and_never_raises(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (issue_dir / "linked").symlink_to(elsewhere, target_is_directory=True)
    tab_scene(fake_orca, git_repo, {"rc": 1, "stderr": "boom\n"})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "created"
    assert data["warning"] == "W-WORKTREE-COPY-FAILED"
    assert "also W-FIRST-TAB-LEFT" in data["detail"]


def test_arg1_worktree_bad_arguments_exit_2(
    fake_orca: FakeOrca, issue_dir: Path
) -> None:
    good = ["--repo", REPO, "--number", "302", "--base", "origin/master"]
    good += ["--source", str(issue_dir)]
    env = fake_orca.env()
    assert run_script("worktree", env=env).returncode == 2
    for flag in ("--repo", "--number", "--base", "--source"):
        i = good.index(flag)
        assert (
            run_script("worktree", *good[:i], *good[i + 2 :], env=env).returncode == 2
        )
    bad = {"--repo": "no-slash", "--number": "abc", "--base": "master"}
    for flag, value in bad.items():
        args = list(good)
        args[args.index(flag) + 1] = value
        assert run_script("worktree", *args, env=env).returncode == 2
    assert fake_orca.calls() == []


# --- prompt ------------------------------------------------------------------

TEMPLATE = SCRIPT.parents[1] / "templates" / "launch-prompt.md"
PR_TOKENS = ("/sc:pr-submit", "git push", "git commit", "--monitor")
PROMPT_NOT_RUN = (
    "Do not run `/sc:implement`, `/task`, `git commit`, `git push` or `/sc:pr-submit`."
)


def render(
    tmp_path: Path,
    level: str,
    *,
    submit: bool = False,
    template: Path = TEMPLATE,
    stage: str | None = None,
) -> tuple[subprocess.CompletedProcess[str], Path]:
    out = tmp_path / f"launch-prompt-{level}-{submit}-{stage}.md"
    args = ["prompt", "--template", str(template), "--level", level]
    args += ["--number", "302", "--repo", REPO, "--out", str(out)]
    if submit:
        args.append("--submit")
    if stage:
        args += ["--stage", stage]
    return run_script(*args, env=dict(os.environ)), out


def test_pr1_prompt_levels_keep_only_their_own_block(tmp_path: Path) -> None:
    worktree_proc, worktree_out = render(tmp_path, "worktree")
    full_proc, full_out = render(tmp_path, "full")
    for proc, out in ((worktree_proc, worktree_out), (full_proc, full_out)):
        assert proc.returncode == 0, proc.stderr
        assert json.loads(proc.stdout) == {"status": "written", "path": str(out)}
        text = out.read_text()
        assert "<!--" not in text and "block:" not in text
        assert "<N>" not in text and ".dev/issues/302/next-steps.md" in text
        assert "Never merge anything" in text  # the common block
    worktree, full = worktree_out.read_text(), full_out.read_text()
    assert "Level: worktree." in worktree and "Level: full." not in worktree
    assert "Level: full." in full and "Level: worktree." not in full
    wait_line = "DECISION NEEDED: approve the plan at <path>?"
    assert wait_line in worktree and wait_line not in full
    assert "owner asked for the commit" not in worktree + full


def test_pr2_prompt_submit_adds_the_submit_block(tmp_path: Path) -> None:
    proc, out = render(tmp_path, "full", submit=True)
    assert proc.returncode == 0, proc.stderr
    text = out.read_text()
    assert "Level: full." in text and "owner asked for the commit" in text
    assert "/sc:pr-submit --monitor 3" in text
    assert text.index("Level: full.") < text.index("owner asked for the commit")
    plain = render(tmp_path, "full")[1].read_text()
    # The submit block sits before the closing result step (R23), which both end with.
    body, result = plain.split("Last step, after every other step", 1)
    assert text.startswith(body.rstrip("\n"))
    assert text.rstrip("\n").endswith(result.rstrip("\n"))


def test_pr3_prompt_submit_with_worktree_level_is_a_bad_argument(
    tmp_path: Path,
) -> None:
    proc, out = render(tmp_path, "worktree", submit=True)
    assert proc.returncode == 2
    assert not out.exists()


def test_pr4_prompt_no_pr_tokens_outside_the_worktree_prohibition_and_submit(
    tmp_path: Path,
) -> None:
    full = render(tmp_path, "full")[1].read_text()
    worktree = render(tmp_path, "worktree")[1].read_text()
    for token in PR_TOKENS:
        assert token not in full, token
    assert PROMPT_NOT_RUN in worktree
    assert "--monitor" not in worktree
    common = worktree.split("Level: worktree.", 1)[0]
    for token in PR_TOKENS:
        assert token not in common, token


def test_pr16_worktree_prompt_never_tells_the_agent_to_wait_for_approved(
    tmp_path: Path,
) -> None:
    # Q39: the plain `approved` reply no longer releases a worktree-level agent.
    worktree = render(tmp_path, "worktree")[1].read_text()
    assert "`approved`" not in worktree and "replying approved" not in worktree
    assert "only by running the printed implement command" in worktree


def test_prompt_unusable_template_is_reported_not_raised(tmp_path: Path) -> None:
    proc, out = render(tmp_path, "full", template=tmp_path / "missing.md")
    data = json.loads(proc.stdout)
    assert proc.returncode == 0 and data["status"] == "failed" and data["detail"]
    assert not out.exists()
    short = tmp_path / "short.md"
    short.write_text("<!-- block:common -->\nonly the common block\n")
    proc, out = render(tmp_path, "full", template=short)
    assert json.loads(proc.stdout)["status"] == "failed"
    assert "full" in json.loads(proc.stdout)["detail"] and not out.exists()


def test_arg1_prompt_bad_arguments_exit_2(tmp_path: Path) -> None:
    env = dict(os.environ)
    good = ["--template", str(TEMPLATE), "--level", "full", "--number", "302"]
    good += ["--repo", REPO, "--out", str(tmp_path / "x.md")]
    assert run_script("prompt", env=env).returncode == 2
    for flag in ("--template", "--level", "--number", "--repo", "--out"):
        i = good.index(flag)
        assert run_script("prompt", *good[:i], *good[i + 2 :], env=env).returncode == 2
    for flag, value in {
        "--level": "none",
        "--number": "0",
        "--repo": "no-slash",
    }.items():
        args = list(good)
        args[args.index(flag) + 1] = value
        assert run_script("prompt", *args, env=env).returncode == 2
    assert not (tmp_path / "x.md").exists()


def test_pr425_prompt_renders_the_origin_repo_into_the_submit_block(
    tmp_path: Path,
) -> None:
    out = tmp_path / "p.md"
    args = ["prompt", "--template", str(TEMPLATE), "--level", "full", "--submit"]
    args += ["--number", "302", "--repo", "Acme/Widgets", "--out", str(out)]
    assert (
        json.loads(run_script(*args, env=dict(os.environ)).stdout)["status"]
        == "written"
    )
    text = out.read_text()
    assert "gh pr list --repo Acme/Widgets --head <branch> --state all" in text
    assert "<R>" not in text and "IronbellyOrg" not in text


def test_pr425_full_level_forbids_commit_push_and_pr_without_the_pinned_tokens(
    tmp_path: Path,
) -> None:
    full = render(tmp_path, "full")[1].read_text()
    assert "Make no commit" in full and "open no pull request" in full
    for token in PR_TOKENS:
        assert token not in full, token


def stage_text(tmp_path: Path, level: str, stage: str, *, submit: bool = False) -> str:
    proc, out = render(tmp_path, level, submit=submit, stage=stage)
    assert proc.returncode == 0, proc.stderr
    assert json.loads(proc.stdout)["status"] == "written"
    return out.read_text()


PLAN_PROHIBITION = "never run `/sc:implement` or `/task` for this stage"
CONTINUE_TEXT = "continue with the implement step of the chain"


def test_stage_plan_is_level_aware(tmp_path: Path) -> None:
    for level, submit in (("full", False), ("full", True)):
        text = stage_text(tmp_path, level, "plan", submit=submit)
        assert CONTINUE_TEXT in text and PLAN_PROHIBITION not in text
    worktree = stage_text(tmp_path, "worktree", "plan")
    assert PLAN_PROHIBITION in worktree and CONTINUE_TEXT not in worktree
    # M-05: the worktree plan stage writes result.md and prints no wait line.
    assert (
        "For the stage `plan`, the tasklist package is the last step: write "
        "`.dev/issues/302/result.md`, print no wait line and end your turn" in worktree
    )


def test_worktree_with_the_plan_stage_prints_no_wait_line(tmp_path: Path) -> None:
    plan = stage_text(tmp_path, "worktree", "plan")
    marker = "DECISION NEEDED: approve the plan at <path>?"
    # the wait marker is scoped to the other stages and to a claim with no stage block
    scope = (
        "For stages other than `plan` and `implement`, and for a claim with no stage "
        "block below, when the plan exists, print its path, then end the message with "
        "the marker line `" + marker + "`"
    )
    assert scope in plan and plan.count(marker) == 1
    assert "print no wait line and end your turn" in plan
    assert (
        "Any later Implement instruction is handled only under the coordinator's"
        in plan
    )
    assert "Continuation of Implement rule" in plan
    # the plan stage block itself still stops at the tasklist package
    assert PLAN_PROHIBITION in plan
    # a Full prompt carries neither the wait scope nor the no-wait sentence
    full = stage_text(tmp_path, "full", "plan")
    assert marker not in full and "print no wait line" not in full


def test_full_level_leaves_staging_to_the_commands_it_runs(tmp_path: Path) -> None:
    full = stage_text(tmp_path, "full", "plan")
    assert "Level: full. Run every step" in full
    assert (
        "Leave all changes in the working tree and stage nothing yourself; "
        "the commands you run may stage `.dev/tasks/`." in full
    )
    assert "and stage nothing. Make no commit" not in full


def test_stage_implement_blocks_by_level(tmp_path: Path) -> None:
    worktree = stage_text(tmp_path, "worktree", "implement")
    order = [
        "You were started by",
        "Level: worktree.",
        "Stage: implement.",
        "Last step, after every other step",
    ]
    positions = [worktree.index(part) for part in order]
    assert positions == sorted(positions)
    assert "`continue: implement`" in worktree
    assert "Waiting for the coordinator" in worktree
    assert "run `/sc:implement` on that tasklist" not in worktree
    full = stage_text(tmp_path, "full", "implement")
    assert "run `/sc:implement` on that tasklist through the Skill tool" in full
    assert "Level: full." in full and "continue: implement" not in full


def test_every_stage_prompt_has_the_stage_start_rules(tmp_path: Path) -> None:
    for level in ("worktree", "full"):
        for stage in ("research", "spec", "plan", "implement", "debug"):
            text = stage_text(tmp_path, level, stage)
            assert (
                "if `.dev/issues/302/result.md` exists, rename it to `result.done` "
                "when its `pull_request:` line holds a number, and delete it otherwise"
            ) in text
            assert "`stage: <research|spec|plan|implement|debug>`" in text
            assert "never post an issue comment" in text
            assert "a Project field" in text
            assert "<N>" not in text and "block:" not in text


def test_stage_argument_choices_follow_stages(tmp_path: Path) -> None:
    proc, _ = render(tmp_path, "full", stage="implement")
    assert proc.returncode == 0
    proc, _ = render(tmp_path, "full", stage="nonsense")
    assert proc.returncode == 2


# --- launch ------------------------------------------------------------------

LAUNCH_OK = {"ok": True, "result": {"terminal": {"handle": "term_abc"}}}
SCREEN_OK = {
    "ok": True,
    "result": {"terminal": {"handle": "term_abc", "tail": "[ccsession] shim up"}},
}
SCREEN_QUESTION = {
    "ok": True,
    "result": {
        "terminal": {
            "handle": "term_abc",
            "tail": "Session name (Enter or Ctrl+C = untagged; untagged after 30s):",
        }
    },
}
SCREEN_PLAIN = {
    "ok": True,
    "result": {"terminal": {"handle": "term_abc", "tail": "claude> welcome"}},
}
PROMPT_RE = re.compile(
    r"^\[sc-launch:v1:([0-9a-f]{32})\] Read \.dev/issues/302/launch-prompt\.md "
    r"and follow it\.$"
)


def launch_scene(
    fake: FakeOrca, git_repo: Path, issue_dir: Path, *, hook: str | None = "exec"
) -> Path:
    """A real worktree with a guarded record, an Orca that launches and the guard.

    ``hook="exec"`` installs what the IR-4 preflight needs: the versioned,
    executable guard and a user settings.json holding the shipped hooks.json
    registrations (both guard entries and the identity entry). ``"plain"`` is
    the same without the executable bit; ``None`` creates nothing in HOME.
    """
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    (issue_dir / "worktree.json").write_text(
        json.dumps({"path": str(wt), "status": "created"})
    )
    # the prompt rendered for this claim, already present in the worktree
    (issue_dir / "launch-prompt.md").write_text("the rendered prompt\n")
    (wt / ".dev/issues/302").mkdir(parents=True, exist_ok=True)
    (wt / ".dev/issues/302/launch-prompt.md").write_text("the rendered prompt\n")
    fake.respond("agent-launch", {"stdout": LAUNCH_OK})
    fake.respond("terminal-read", {"stdout": SCREEN_OK})
    fake.respond("terminal-list", {"stdout": terminals()})
    # the open manual-claim handoff that the fake ``handoff-show`` answers with
    (fake.dir / "handoff.json").write_text(
        json.dumps(
            [
                {
                    "handoff_id": "a" * 32,
                    "repo": REPO,
                    "outcome": "blocked",
                    "reason": "manual-claim",
                    "state": "handed-off",
                    "level": "full",
                    "worktree_path": str(wt),
                }
            ]
        )
    )
    if hook:
        script = fake.home / ".claude" / "hooks" / "launch-level-guard.sh"
        script.parent.mkdir(parents=True)
        script.write_text("#!/bin/sh\n# launch-level-guard-version: 14\n")
        script.chmod(0o755 if hook == "exec" else 0o644)
        user_settings(fake).write_text(HOOKS_JSON.read_text())
    return wt


HOOKS_JSON = REPO_ROOT / "src/superclaude/hooks/hooks.json"
GUARD = "~/.claude/hooks/launch-level-guard.sh"
IDENTITY = "~/.claude/hooks/launch-job-identity.sh"


def user_settings(fake: FakeOrca) -> Path:
    return fake.home / ".claude" / "settings.json"


def manual_claim(folder: Path, wt: Path, level: str = "full", **over: object) -> str:
    """Write the blocked manual-claim record a typed claim leaves; return its id."""
    from superclaude.cli.issue_pipeline import handoff
    from tests.issue_pipeline.test_hand_start import fields

    over = {"repo": REPO, "issue": NUMBER, "level": level, **over}
    res = handoff.create(folder, fields(worktree_path=str(wt), **over))
    assert res["status"] == "written", res
    return res["handoff_id"]


def real_scene(
    fake: FakeOrca, git_repo: Path, issue_dir: Path, *, level: str = "full"
) -> tuple[Path, dict[str, str]]:
    """``launch_scene`` with a real manual-claim record and a registered repository.

    Returns the worktree and the environment that makes the stub run the real handoff
    and start mark verbs against this test's temporary account home.
    """
    from superclaude.cli.issue_pipeline import approval_record, start_mark

    wt = launch_scene(fake, git_repo, issue_dir)
    manual_claim(issue_dir, wt, level)
    approvals = issue_dir.parent / "approvals"
    approval_record.init_dir(approvals)
    approval_record.register_start_marks(approvals, REPO)
    home = str(start_mark._account_home())
    return wt, {"FAKE_PIPELINE_REAL": "1", "FAKE_ACCOUNT_HOME": home}


def run_launch(
    fake: FakeOrca,
    git_repo: Path,
    source: Path,
    level: str = "full",
    *,
    submit: bool = False,
    **env: str,
) -> dict:
    args = ["launch", "--number", str(NUMBER), "--source", str(source)]
    args += ["--level", level] + (["--submit"] if submit else [])
    env.setdefault("FAKE_HANDOFF_LEVEL", level)
    return run_json(*args, env=fake.env(SC_ORCA_SHIM_INTERVAL="0", **env), cwd=git_repo)


def pending_dir(fake: FakeOrca) -> Path:
    return fake.home / ".claude/state/launch-level/pending"


def launch_calls(fake: FakeOrca) -> list[list[str]]:
    return orca_calls(fake, "agent", "launch")


def tree_listing(root: Path) -> list[str]:
    return sorted(
        str(p.relative_to(root))
        for p in root.rglob("*")
        if ".git" not in p.relative_to(root).parts
    )


def test_la1_launch_argument_list_is_exact(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "launched" and data["terminal"] == "term_abc"
    (argv,) = launch_calls(fake_orca)
    assert argv[:7] == [
        "agent",
        "launch",
        "--agent",
        "claude",
        "--worktree",
        f"path:{wt}",
        "--surface",
    ]
    assert argv[7] == "terminal" and argv[8] == "--prompt" and argv[10] == "--json"
    assert len(argv) == 11
    assert PROMPT_RE.match(argv[9]) and not argv[9].startswith("/")
    flags = {a for a in argv if a.startswith("--")}
    assert flags == {"--agent", "--worktree", "--surface", "--prompt", "--json"}
    for arg in argv:
        # Whole tokens only: "--prompt" must not trip the "--pr" link flag.
        assert arg not in ("--issue", "--pr", "--linear-issue"), arg
        assert not arg.startswith(("--reference", "--gitlab")), arg
        assert arg not in ("--model", "--effort")


@pytest.mark.parametrize(
    ("level", "submit", "word"),
    [
        ("worktree", False, "worktree"),
        ("full", False, "full"),
    ],
)
def test_la2_launch_record_is_private_and_published_before_the_launch(
    fake_orca: FakeOrca,
    git_repo: Path,
    issue_dir: Path,
    level: str,
    submit: bool,
    word: str,
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    run_launch(fake_orca, git_repo, issue_dir, level, submit=submit)
    (argv,) = launch_calls(fake_orca)
    nonce = PROMPT_RE.match(argv[9]).group(1)
    record = pending_dir(fake_orca) / nonce
    assert record.is_file() and not record.is_symlink()
    assert stat.S_IMODE(record.stat().st_mode) == 0o600
    assert record.read_text() == word
    for part in ("state", "state/launch-level", "state/launch-level/pending"):
        mode = stat.S_IMODE((fake_orca.home / ".claude" / part).stat().st_mode)
        assert mode == 0o700, part
    launch_call = next(c for c in fake_orca.pending_at_calls() if "launch" in c["argv"])
    assert launch_call["pending"] == [nonce]  # already published when orca ran
    assert sorted(p.name for p in pending_dir(fake_orca).iterdir()) == [nonce]


def test_la2_after_a_launch_nothing_starts_the_issue_again(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt, real = real_scene(fake_orca, git_repo, issue_dir)
    first = run_launch(fake_orca, git_repo, issue_dir, **real)
    assert first["status"] == "launched", first
    (nonce,) = [p.name for p in pending_dir(fake_orca).iterdir()]
    # IR-5: with the launch entry in place a re-run launches nothing and writes no
    # new pending record; the message offers no way to launch again.
    again = run_launch(fake_orca, git_repo, issue_dir, **real)
    assert again["status"] == "already_launched"
    assert "It was confirmed." in again["detail"]
    assert "No tool will start this issue again." in again["detail"]
    assert "remove the launch entry" not in again["detail"]
    record = json.loads((issue_dir / "worktree.json").read_text())
    del record["launch"]
    (issue_dir / "worktree.json").write_text(json.dumps(record))
    (
        Path(git(wt, "rev-parse", "--absolute-git-dir")) / "sc-issue-launch-302.json"
    ).unlink()
    # even with both entries removed by hand, the closed handoff allows no start
    third = run_launch(fake_orca, git_repo, issue_dir, **real)
    assert third["status"] == "failed"
    assert third["detail"].startswith("no-open-record:")
    (call,) = launch_calls(fake_orca)
    assert [p.name for p in pending_dir(fake_orca).iterdir()] == [nonce]
    assert not any("--resume" in arg or "--continue" in arg for arg in call)


@pytest.mark.parametrize(
    "answer",
    [
        {"stdout": "", "stderr": "agent crashed\nmore\n", "rc": 4},
        {"stdout": {"ok": False}},
        {"stdout": "not json"},
        {"sleep": 30},
    ],
    ids=["nonzero", "ok-false", "not-json", "timeout"],
)
def test_la3_an_unclear_launch_keeps_its_records_and_is_never_sent_again(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, answer: dict
) -> None:
    from superclaude.cli.issue_pipeline import handoff, start_mark

    wt, real = real_scene(fake_orca, git_repo, issue_dir)
    fake_orca.respond("agent-launch", answer)
    if "sleep" in answer:  # long enough for the real CLI calls before the send
        real["SC_ORCA_TIMEOUT"] = "8"
    data = run_launch(fake_orca, git_repo, issue_dir, **real)
    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
    assert len(list(pending_dir(fake_orca).iterdir())) == 1
    assert data["hand_command"] is None
    assert (
        "The reply was not clear" in data["detail"] and "check Orca" in data["detail"]
    )
    saved = (issue_dir / "launch-result.json").read_text()
    for text in (saved, data["detail"]):
        assert f"path:{wt}" not in text and "--worktree" not in text
    assert "launch" not in json.loads((issue_dir / "worktree.json").read_text())
    assert start_mark.read(REPO, NUMBER)["state"] == "sending"
    assert handoff.read_all(issue_dir)[0]["state"] == "handed-off"
    if answer.get("rc"):
        assert "agent crashed" in data["detail"]
    again = run_launch(fake_orca, git_repo, issue_dir, **real)
    assert again["status"] == "failed" and again["detail"].startswith("start-exists:")
    assert "so an agent may be running" in again["detail"]
    assert len(launch_calls(fake_orca)) == 1
    assert len(list(pending_dir(fake_orca).iterdir())) == 1


def test_la3_launch_with_an_unwritable_record_store_makes_no_launch_call(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)  # the IR-4 preflight passes
    (fake_orca.home / ".claude/state").write_text("a file where the store should be\n")
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
    assert "launch record" in data["detail"]
    assert launch_calls(fake_orca) == []


def test_la4_launch_entry_gives_already_launched_without_any_orca_call(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir, hook=None)
    entry = {"level": "full", "submit": False, "at": "2026-11-07T07:00:00Z"}
    (issue_dir / "worktree.json").write_text(
        json.dumps({"path": str(wt), "status": "created", "launch": entry})
    )
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "already_launched"
    assert data["launched_at"] == "2026-11-07T07:00:00Z"
    assert data["enforcement_hook"] is None and data["warning"] is None
    assert fake_orca.calls() == []
    assert not (fake_orca.home / ".claude").exists()


@pytest.mark.skipif(os.geteuid() == 0, reason="root can write to a read-only directory")
def test_la4_launch_record_update_failure_never_says_to_rerun_the_claim(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    issue_dir.chmod(0o500)  # the record can be read but not rewritten
    try:
        data = run_launch(fake_orca, git_repo, issue_dir)
    finally:
        issue_dir.chmod(0o755)
    # IR-7: the scene's worktree has no pre-push hook, so W-L2-ABSENT is the warning.
    assert data["status"] == "launched" and data["warning"] == "W-L2-ABSENT"
    assert data["launched_at"] and data["terminal"] == "term_abc"
    assert "the agent is running" in data["detail"]
    assert "do not re-run the claim" in data["detail"]
    assert "re-run the claim; the hand command" not in data["detail"]
    assert len(launch_calls(fake_orca)) == 1


def test_la4_launch_entry_is_written_even_when_the_shim_check_fails(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    fake_orca.respond("terminal-read", {"stdout": SCREEN_PLAIN})
    data = run_launch(fake_orca, git_repo, issue_dir, "worktree")
    assert data["status"] == "launched" and data["warning"] == "W-LAUNCH-NOT-CCSESSION"
    record = json.loads((issue_dir / "worktree.json").read_text())
    assert record["path"] == str(wt) and record["status"] == "created"
    assert set(record["launch"]) == {"level", "submit", "at"}
    assert (
        record["launch"]["level"] == "worktree" and record["launch"]["submit"] is False
    )
    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", record["launch"]["at"])
    assert data["launched_at"] == record["launch"]["at"]
    assert len(list(pending_dir(fake_orca).iterdir())) == 1  # the record stays
    again = run_launch(fake_orca, git_repo, issue_dir, "worktree")
    assert again["status"] == "already_launched"
    assert len(launch_calls(fake_orca)) == 1


@pytest.mark.parametrize(
    "screen", [SCREEN_OK, SCREEN_QUESTION], ids=["tag", "question"]
)
def test_la5_launch_shim_check_passes_on_either_text(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, screen: dict
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    fake_orca.respond("terminal-read", {"stdout": screen})
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "launched" and data["warning"] == "W-L2-ABSENT"
    assert orca_calls(fake_orca, "terminal", "read") == [
        ["terminal", "read", "--terminal", "term_abc", "--screen", "--json"]
    ]


def test_la5_launch_shim_check_retries_up_to_five_times(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    plain = {"stdout": SCREEN_PLAIN}
    fake_orca.respond("terminal-read", plain, plain, {"stdout": SCREEN_OK})
    assert run_launch(fake_orca, git_repo, issue_dir)["warning"] == "W-L2-ABSENT"
    assert len(orca_calls(fake_orca, "terminal", "read")) == 3


def show_title(title: object) -> dict:
    return {"stdout": {"ok": True, "result": {"terminal": {"title": title}}}}


def test_la5_launch_shim_check_passes_on_the_session_name_in_the_tab_title(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    """The shim's screen text can be gone in 2 seconds; its session name stays."""
    launch_scene(fake_orca, git_repo, issue_dir)
    fake_orca.respond("terminal-read", {"stdout": SCREEN_PLAIN})
    # a title copied from a live launch (issue 452, 2026-11-08)
    title = "issue-452-sc-launch-v1-904e19fa400a-1108-073544-5732 · Claude Code"
    fake_orca.respond("terminal-show", show_title(title))
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "launched" and data["warning"] == "W-L2-ABSENT"
    assert len(orca_calls(fake_orca, "terminal", "read")) == 1
    assert orca_calls(fake_orca, "terminal", "show") == [
        ["terminal", "show", "--terminal", "term_abc", "--json"]
    ]


@pytest.mark.parametrize(
    "title",
    [
        "CoderOrchestrator · Claude Code",
        "issue-452 · Claude Code",
        "issue-452-sc-launch-v1-904e19fa400a · Claude Code",
        "sc-launch-v1-xyz-1108-073544-5732",
        "my-sc-launch-v1-904e19fa-1108-073544-57320 · Claude Code",
        None,
        42,
    ],
    ids=[
        "other",
        "no-stamp",
        "no-clock",
        "nonce-not-hex",
        "stamp-too-long",
        "none",
        "int",
    ],
)
def test_la5_launch_shim_check_ignores_a_title_that_is_not_ccsessions(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, title: object
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    fake_orca.respond("terminal-read", {"stdout": SCREEN_PLAIN})
    fake_orca.respond("terminal-show", show_title(title))
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["warning"] == "W-LAUNCH-NOT-CCSESSION"
    assert len(orca_calls(fake_orca, "terminal", "read")) == 5
    assert len(orca_calls(fake_orca, "terminal", "show")) == 5


def test_la5_title_lookup_uses_the_short_terminal_timeout(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """PR 455 review: five stalled `terminal show` calls must not cost 5 x 120 s."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("orca_worktree_title", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, module)  # dataclasses need it
    spec.loader.exec_module(module)
    seen: list[float] = []

    def fake_run(argv, timeout=module.DEFAULT_TIMEOUT, cwd=None):
        seen.append(timeout)
        return module.Result(rc=1)

    monkeypatch.setattr(module, "run", fake_run)
    assert module.ccsession_title("term_abc") is False
    assert seen == [module.TERMINAL_READ_TIMEOUT]
    assert module.TERMINAL_READ_TIMEOUT < module.DEFAULT_TIMEOUT


def test_la5_launch_shim_check_title_may_appear_on_a_later_try(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    fake_orca.respond("terminal-read", {"stdout": SCREEN_PLAIN})
    fake_orca.respond(
        "terminal-show",
        show_title("Claude Code"),
        show_title("Claude Code"),
        show_title("x-sc-launch-v1-0a1b2c3d4e5f-1108-073544-5a5a · Claude Code"),
    )
    assert run_launch(fake_orca, git_repo, issue_dir)["warning"] == "W-L2-ABSENT"
    assert len(orca_calls(fake_orca, "terminal", "read")) == 3


@pytest.mark.parametrize(
    ("answer", "reads"),
    [
        ({"stdout": SCREEN_PLAIN}, 5),
        ({"stdout": "", "stderr": "no such terminal\n", "rc": 1}, 5),
        ({"stdout": {"ok": True, "result": {}}}, 5),
    ],
    ids=["no-match", "unreadable", "no-tail"],
)
def test_la5_launch_shim_check_failure_keeps_the_launch_and_warns(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, answer: dict, reads: int
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    fake_orca.respond("terminal-read", answer)
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "launched"
    assert data["warning"] == "W-LAUNCH-NOT-CCSESSION" and "close it" in data["detail"]
    assert "; also W-L2-ABSENT: " in data["detail"]  # the ccsession warning stays first
    assert len(orca_calls(fake_orca, "terminal", "read")) == reads


def test_la5_launch_without_a_terminal_handle_warns_and_reads_nothing(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    fake_orca.respond("agent-launch", {"stdout": {"ok": True, "result": {"id": 1}}})
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "launched" and data["terminal"] is None
    assert data["warning"] == "W-LAUNCH-NOT-CCSESSION"
    assert orca_calls(fake_orca, "terminal", "read") == []
    assert "launch" in json.loads((issue_dir / "worktree.json").read_text())


def test_la5_launch_handle_is_found_anywhere_in_the_result(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    nested = {
        "ok": True,
        "result": {"agent": {"sessions": [{"x": 1, "handle": "term_deep"}]}},
    }
    fake_orca.respond("agent-launch", {"stdout": nested})
    assert run_launch(fake_orca, git_repo, issue_dir)["terminal"] == "term_deep"
    assert orca_calls(fake_orca, "terminal", "read")[0][3] == "term_deep"


def assert_refused(fake: FakeOrca, data: dict, *names: str) -> None:
    """An IR-4 refusal: no agent, no launch record, and the condition is named."""
    assert data["status"] == "failed" and data["warning"] == "W-ENFORCEMENT-ABSENT"
    assert data["enforcement_hook"] == "missing" and data["hand_command"] is None
    assert data["terminal"] is None and data["launched_at"] is None
    assert "verified the claim process only" in data["detail"]
    assert "superclaude install" in data["detail"]  # the REMEDY text
    for name in names:
        assert name in data["detail"], (name, data["detail"])
    assert launch_calls(fake) == [] and orca_calls(fake, "terminal", "read") == []
    assert not (fake.home / ".claude/state").exists()  # so no pending/<nonce>


@pytest.mark.parametrize("hook", [None, "plain"], ids=["absent", "not-executable"])
def test_la6_launch_without_an_executable_hook_is_refused(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, hook: str | None
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir, hook=hook)
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert_refused(
        fake_orca, data, "not installed" if hook is None else "not executable"
    )
    assert "launch" not in json.loads((issue_dir / "worktree.json").read_text())


@pytest.mark.parametrize(
    "env",
    [{}, {"CLAUDE_CONFIG_DIR": "same"}],
    ids=["default", "config-dir-same"],
)
def test_la6_launch_with_the_hook_installed_has_only_the_l2_warning(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, env: dict
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    if env:
        env = {"CLAUDE_CONFIG_DIR": str(fake_orca.home / ".claude") + "/"}
    before = user_settings(fake_orca).read_bytes()
    data = run_launch(fake_orca, git_repo, issue_dir, **env)
    assert data["status"] == "launched"
    assert data["enforcement_hook"] == "installed"
    assert data["warning"] == "W-L2-ABSENT"  # the scene has no pre-push hook
    assert len(launch_calls(fake_orca)) == 1
    assert user_settings(fake_orca).read_bytes() == before


def test_la6_launch_refusal_comes_before_any_shim_check(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir, hook=None)
    fake_orca.respond("terminal-read", {"stdout": SCREEN_PLAIN})
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert_refused(fake_orca, data)
    assert "W-LAUNCH-NOT-CCSESSION" not in data["detail"]


# --- IR-6: release instructions and layer status ------------------------------


def test_ir6_launched_result_states_the_release_and_both_layers(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "launched"
    store = fake_orca.home / ".claude/state/launch-level"
    release = data["release"]
    assert f'rm "{store}/sessions/<session id>" "{store}/sessions/<session id>.ok"' in (
        release
    )
    # The id is not printed by an ordinary block message (only LL-TAMPER names it),
    # so the instruction says where to find it instead.
    assert "own terminal" in release and "'Launch-level guard' block" not in release
    # The claim hands out the inode number of its own record: the guard binds the
    # session file as a hard link of it, so `ls -i` picks this launch's file out.
    (record,) = (store / "pending").iterdir()
    inode = record.stat().st_ino
    assert "named by a session id" in release and "ls -i" in release
    assert f"inode number {inode}" in release and f"whose number is {inode}" in release
    assert "newest" not in release and "exact rm command" in release
    l1, l2 = data["layers"]
    assert l1.startswith("L1 guard: effective")
    assert l2.startswith("L2 pre-push: absent")  # git init makes only *.sample hooks
    # Not launched: neither field is set.
    again = run_launch(fake_orca, git_repo, issue_dir)
    assert again["status"] == "already_launched"
    assert again["release"] is None and again["layers"] is None
    wave8, final = (
        (SCRIPT.parents[1] / "refs/claim.md").read_text().split("## Final output")
    )
    assert "sessions/<session id>.ok" in wave8 and "L2 pre-push: owned" in wave8
    for text in ("`release`", "`layers`", "L1 guard", "L2 pre-push"):
        assert text in final, text


def test_ir6_refused_launch_has_no_release_or_layers(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir, hook=None)
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert_refused(fake_orca, data)
    assert data["release"] is None and data["layers"] is None


def test_launch_result_file_equals_the_printed_launched_json(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "launched"
    saved = json.loads((issue_dir / "launch-result.json").read_text())
    assert saved == data
    assert saved["terminal"] == "term_abc" and saved["layers"] and saved["release"]


def test_launch_result_file_holds_a_refused_launch(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir, hook=None)
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert_refused(fake_orca, data)
    saved = json.loads((issue_dir / "launch-result.json").read_text())
    assert saved == data
    assert saved["status"] == "failed" and saved["enforcement_hook"] == "missing"


def test_launch_result_file_is_not_rewritten_by_an_already_launched_call(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    assert run_launch(fake_orca, git_repo, issue_dir)["status"] == "launched"
    path = issue_dir / "launch-result.json"
    before = path.read_bytes()
    again = run_launch(fake_orca, git_repo, issue_dir)
    assert again["status"] == "already_launched"
    assert path.read_bytes() == before


def test_launch_result_file_write_failure_leaves_the_printed_json_unchanged(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    # A directory at the final name makes the rename in atomic_write_text raise
    # OSError (record_launch also uses atomic_write_text, so it is not patched).
    (issue_dir / "launch-result.json").mkdir()
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "launched"
    assert data["warning"] == "W-L2-ABSENT"  # the scene has no pre-push hook
    assert data["enforcement_hook"] == "installed"
    assert data["terminal"] == "term_abc"
    assert data["layers"][0].startswith("L1 guard: effective")
    assert data["release"].startswith("to release this session")
    assert "launch-result" not in (data["detail"] or "")


@pytest.mark.parametrize(
    ("case", "expected"),
    [
        ("no-file", "absent"),
        ("not-executable", "absent"),
        # The test home has no packaged hook, so a foreign hook is never owned.
        ("foreign-executable", "absent"),
        # FR-033: with core.hooksPath set nothing is installed or checked.
        ("hooks-path", "unsupported"),
        ("hooks-path-elsewhere", "unsupported"),
    ],
)
def test_ir6_l2_status_follows_the_git_hook_path(
    fake_orca: FakeOrca,
    git_repo: Path,
    issue_dir: Path,
    tmp_path: Path,
    case: str,
    expected: str,
) -> None:
    # The scene's worktree is a linked worktree: git keeps its hooks in the
    # main checkout's common directory, or in core.hooksPath when set.
    launch_scene(fake_orca, git_repo, issue_dir)
    default = git_repo / ".git/hooks/pre-push"
    elsewhere = tmp_path / "hooks-elsewhere"
    elsewhere.mkdir()
    hook = {
        "no-file": None,
        "not-executable": default,
        "foreign-executable": default,
        "hooks-path": elsewhere / "pre-push",
        "hooks-path-elsewhere": default,
    }[case]
    if case.startswith("hooks-path"):
        git(git_repo, "config", "core.hooksPath", str(elsewhere))
    if hook:
        hook.write_text("#!/bin/sh\n# someone else's hook\nexit 0\n")
        hook.chmod(0o644 if case == "not-executable" else 0o755)
        before = (hook.read_bytes(), hook.stat().st_mode)
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "launched"
    assert data["layers"][1].startswith(f"L2 pre-push: {expected} ")
    # IR-7 / FR-043: W-L2-ABSENT whenever the L2 line is not owned.
    assert data["warning"] == "W-L2-ABSENT"
    assert "the L2 pre-push hook is not in effect for this worktree" in data["detail"]
    if hook:  # never modified, never adopted
        assert (hook.read_bytes(), hook.stat().st_mode) == before


# --- IR-7: a missing L2 layer is a warning, not a refusal ---------------------


def test_ir7_l2_absent_warns_and_the_launch_proceeds(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    hooks = git_repo / ".git/hooks"
    before = {p.name: p.read_bytes() for p in hooks.iterdir()}
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "launched" and data["warning"] == "W-L2-ABSENT"
    assert data["enforcement_hook"] == "installed"
    assert "is not in effect for this worktree: no pre-push hook (" in data["detail"]
    assert "the L2 pre-push hook is not in effect for this worktree" in data["detail"]
    assert "enforced by the L1 guard only" in data["detail"]
    assert data["layers"][1].startswith("L2 pre-push: absent ")
    (argv,) = launch_calls(fake_orca)
    nonce = PROMPT_RE.match(argv[9]).group(1)
    assert [p.name for p in pending_dir(fake_orca).iterdir()] == [nonce]
    assert "launch" in json.loads((issue_dir / "worktree.json").read_text())
    # No hook file is created, adopted or changed.
    assert {p.name: p.read_bytes() for p in hooks.iterdir()} == before


# --- enforce: the shared enforcement block without a launch ------------------


def run_enforce(
    fake: FakeOrca, git_repo: Path, source: Path, level: str = "full", **env: str
) -> dict:
    args = ["enforce", "--number", str(NUMBER), "--source", str(source)]
    args += ["--level", level]
    return run_json(*args, env=fake.env(SC_ORCA_SHIM_INTERVAL="0", **env), cwd=git_repo)


def folder_bytes(root: Path) -> dict[str, bytes]:
    return {
        str(p.relative_to(root)): p.read_bytes() for p in root.rglob("*") if p.is_file()
    }


@pytest.mark.parametrize("level", ["worktree", "full", "full-submit"])
def test_enforce_ok_changes_nothing_and_starts_no_agent(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, level: str
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    before = folder_bytes(issue_dir)
    data = run_enforce(fake_orca, git_repo, issue_dir, level)
    assert data["status"] == "ok"
    assert set(data) == {"status", "warning", "detail", "layers"}
    assert data["layers"][0].startswith("L1 guard: effective")
    assert folder_bytes(issue_dir) == before
    assert not (issue_dir / "launch-result.json").exists()
    pend = pending_dir(fake_orca)
    assert not pend.exists() or not list(pend.iterdir())
    assert launch_calls(fake_orca) == []


def test_enforce_names_w_l2_absent_exactly_when_l2_is_not_owned(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    data = run_enforce(fake_orca, git_repo, issue_dir)
    owned = data["layers"][1].startswith("L2 pre-push: owned ")
    assert owned == (data["warning"] is None)
    assert data["status"] == "ok"  # IR7_REFUSE is off: never a refusal for it
    if not owned:
        assert data["warning"] == "W-L2-ABSENT"


def test_enforce_fails_with_w_enforcement_absent_and_names_the_condition(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir, hook=None)
    before = folder_bytes(issue_dir)
    data = run_enforce(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed"
    assert data["warning"] == "W-ENFORCEMENT-ABSENT"
    assert "launch-level-guard.sh is not installed" in data["detail"]
    assert data["layers"] is None
    assert folder_bytes(issue_dir) == before
    assert launch_calls(fake_orca) == []


def test_enforce_refuses_a_worktree_prompt_that_differs_from_the_source(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    (wt / ".dev/issues/302/launch-prompt.md").write_text("an older prompt\n")
    before = folder_bytes(issue_dir)
    data = run_enforce(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
    assert set(data) == {"status", "warning", "detail", "layers"}
    assert "not the launch prompt rendered for this claim" in data["detail"]
    assert data["layers"] is None
    assert folder_bytes(issue_dir) == before
    assert launch_calls(fake_orca) == []


def test_enforce_refuses_a_chain_that_breaks_the_route_floor(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    floor_files(wt, FLOOR_BAD_STEPS)
    before = folder_bytes(issue_dir)
    data = run_enforce(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
    assert set(data) == {"status", "warning", "detail", "layers"}
    assert "route floor: missing-brainstorm" in data["detail"]
    assert data["layers"] is None
    assert folder_bytes(issue_dir) == before
    assert launch_calls(fake_orca) == []
    assert len(fake_orca.superclaude_calls()) == 1


def test_enforce_without_the_superclaude_command_is_not_checked(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    floor_files(wt, ROWS["Feature, complex"])
    path = fake_orca.path_without("superclaude")
    data = run_enforce(fake_orca, git_repo, issue_dir, PATH=path, **REAL_FLOOR)
    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
    assert "route floor: not checked" in data["detail"]
    assert data["layers"] is None
    assert fake_orca.superclaude_calls() == []


def test_enforce_passes_a_held_chain_through_the_real_check(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    floor_files(wt, ROWS["Feature, complex"])
    before = folder_bytes(issue_dir)
    data = run_enforce(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
    assert data["status"] == "ok"
    assert len(fake_orca.superclaude_calls()) == 1
    assert folder_bytes(issue_dir) == before
    assert launch_calls(fake_orca) == []


def test_enforce_exempts_a_rendered_stage_block_from_the_route_floor(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    prompt = "Launch prompt\nStage: spec. Write the design only.\nLevel: worktree\n"
    (issue_dir / "launch-prompt.md").write_text(prompt)
    (wt / ".dev/issues/302/launch-prompt.md").write_text(prompt)
    floor_files(wt, FLOOR_BAD_STEPS)
    data = run_enforce(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
    assert data["status"] == "ok"
    # the check ran (one call) and exempted the claim
    assert len(fake_orca.superclaude_calls()) == 1
    assert launch_calls(fake_orca) == []


def test_enforce_without_a_worktree_record_fails(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    data = run_enforce(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"


# --- IR-4 preflight: one refusal per failing condition ------------------------


def edit_settings(path: Path, change) -> None:
    data = json.loads(path.read_text()) if path.exists() else {}
    change(data)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2))


def drop(event: str, command: str):
    def change(data: dict) -> None:
        data["hooks"][event] = [
            g
            for g in data["hooks"][event]
            if not any(h["command"] == command for h in g["hooks"])
        ]

    return change


def set_matcher(event: str, command: str, matcher: str):
    def change(data: dict) -> None:
        for group in data["hooks"][event]:
            if any(h["command"] == command for h in group["hooks"]):
                group["matcher"] = matcher

    return change


def disable_hooks(data: dict) -> None:
    data["disableAllHooks"] = True


def guard_script(fake: FakeOrca) -> Path:
    return fake.home / ".claude/hooks/launch-level-guard.sh"


# Each case: what to break (given the fake and the worktree; returns extra env)
# and the text the refusal must contain to name that condition.
IR4_CASES = {
    "no-jq": (
        lambda f, wt: {"PATH": f.path_without("jq")},
        ["jq is not on PATH"],
    ),
    "no-uv": (
        lambda f, wt: {"PATH": f.path_without("uv")},
        ["uv is not on PATH"],
    ),
    "script-not-executable": (
        lambda f, wt: guard_script(f).chmod(0o644),
        ["not executable", "superclaude install --force"],
    ),
    "wrong-version-line": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 0\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "wrong-version-line-one": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 1\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "wrong-version-line-three": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 3\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "wrong-version-line-four": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 4\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "wrong-version-line-five": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 5\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "wrong-version-line-six": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 6\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "wrong-version-line-seven": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 7\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "wrong-version-line-eight": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 8\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "wrong-version-line-nine": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 9\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "wrong-version-line-ten": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 10\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "wrong-version-line-eleven": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 11\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "wrong-version-line-twelve": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 12\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "wrong-version-line-thirteen": (
        lambda f, wt: guard_script(f).write_text(
            "#!/bin/sh\n# launch-level-guard-version: 13\n"
        ),
        ["launch-level-guard-version: 14", "stale", "superclaude install --force"],
    ),
    "no-user-prompt-registration": (
        lambda f, wt: edit_settings(user_settings(f), drop("UserPromptSubmit", GUARD)),
        [f"no UserPromptSubmit registration of {GUARD}"],
    ),
    "no-pretooluse-registration": (
        lambda f, wt: edit_settings(user_settings(f), drop("PreToolUse", GUARD)),
        [f"no PreToolUse registration of {GUARD}"],
    ),
    "matcher-excludes-governed-tools": (
        lambda f, wt: edit_settings(
            user_settings(f), set_matcher("PreToolUse", GUARD, "^(Bash|Edit|Write)$")
        ),
        ["does not fire for Skill, Agent, Task", "ScheduleWakeup"],
    ),
    # The design matcher minus its mcp__ branch: the plain tools fire, the
    # GitHub write tools of an MCP server do not.
    "matcher-without-mcp-branch": (
        lambda f, wt: edit_settings(
            user_settings(f),
            set_matcher(
                "PreToolUse",
                GUARD,
                "^(Bash|Skill|Agent|Task|Edit|Write|NotebookEdit|Monitor|Workflow"
                "|RemoteTrigger|SendMessage|Cron[A-Za-z]*|Schedule[A-Za-z]*)$",
            ),
        ),
        ["does not fire for mcp__x__merge_it", "mcp__x__delete_file"],
    ),
    # A partly stale matcher that keeps only three of the nine MCP keywords.
    "matcher-with-partial-mcp-keywords": (
        lambda f, wt: edit_settings(
            user_settings(f),
            set_matcher(
                "PreToolUse",
                GUARD,
                "^(Bash|Skill|Agent|Task|Edit|Write|NotebookEdit|Monitor|Workflow"
                "|RemoteTrigger|SendMessage|Cron[A-Za-z]*|Schedule[A-Za-z]*)$"
                "|^mcp__.*(merge|push|create_or_update_file)",
            ),
        ),
        [
            "does not fire for mcp__x__commit_it",
            "mcp__x__pull_request_it",
            "mcp__x__delete_file",
            "mcp__x__update_ref",
            "mcp__x__create_ref",
            "mcp__x__create_branch",
        ],
    ),
    "user-prompt-matcher-cannot-fire": (
        lambda f, wt: edit_settings(
            user_settings(f), set_matcher("UserPromptSubmit", GUARD, "never")
        ),
        ["UserPromptSubmit registration", "may stop it firing"],
    ),
    "disable-all-hooks-user": (
        lambda f, wt: edit_settings(user_settings(f), disable_hooks),
        ["settings.json sets disableAllHooks"],
    ),
    "disable-all-hooks-project": (
        lambda f, wt: edit_settings(wt / ".claude/settings.json", disable_hooks),
        [".claude/settings.json sets disableAllHooks"],
    ),
    "disable-all-hooks-project-local": (
        lambda f, wt: edit_settings(wt / ".claude/settings.local.json", disable_hooks),
        ["settings.local.json sets disableAllHooks"],
    ),
    "config-dir-elsewhere": (
        lambda f, wt: {"CLAUDE_CONFIG_DIR": str(f.home / "other-claude")},
        ["CLAUDE_CONFIG_DIR is", "unset it"],
    ),
    "no-identity-registration": (
        lambda f, wt: edit_settings(user_settings(f), drop("PreToolUse", IDENTITY)),
        [f"no PreToolUse registration of {IDENTITY} that fires for Bash"],
    ),
}


@pytest.mark.parametrize("case", sorted(IR4_CASES))
def test_ir4_each_failing_condition_refuses_the_launch(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, case: str
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    breaker, names = IR4_CASES[case]
    env = breaker(fake_orca, wt)
    env = env if isinstance(env, dict) else {}
    files = [user_settings(fake_orca)] + [
        wt / ".claude" / n for n in ("settings.json", "settings.local.json")
    ]
    before = {p: p.read_bytes() for p in files if p.exists()}
    data = run_launch(fake_orca, git_repo, issue_dir, **env)
    assert_refused(fake_orca, data, *names)
    if "disable-all-hooks-project" in case:
        assert str(wt) in data["detail"]
    # The check never edits configuration.
    assert {p: p.read_bytes() for p in files if p.exists()} == before
    assert "launch" not in json.loads((issue_dir / "worktree.json").read_text())


@pytest.mark.parametrize("missing", ["cat", "sed", "tr", "mkdir", "mv", "ln", "rm"])
def test_ir4_a_missing_guard_command_refuses_the_launch(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, missing: str
) -> None:
    # Without `cat` the guard reads an empty payload and allows, so a session
    # would run ungoverned; the other commands are what it needs to bind one.
    launch_scene(fake_orca, git_repo, issue_dir)
    bare = fake_orca.bin.parent / f"guard-commands-no-{missing}"
    bare.mkdir()
    for name in ("git", "cat", "sed", "tr", "mkdir", "mv", "ln", "rm"):
        if name != missing:
            (bare / name).symlink_to(shutil.which(name))
    for stub in fake_orca.tools.iterdir():
        (bare / stub.name).symlink_to(stub)
    path = f"{fake_orca.bin}{os.pathsep}{bare}"
    data = run_launch(fake_orca, git_repo, issue_dir, PATH=path)
    assert_refused(fake_orca, data, f"{missing} is not on PATH")


def test_ir4_stale_registrations_name_the_force_flag(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    edit_settings(user_settings(fake_orca), set_matcher("PreToolUse", GUARD, "Bash"))
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert_refused(
        fake_orca, data, "run superclaude install --force to replace the registration"
    )


def test_ir4_rejects_pre_integration_guard_version(
    monkeypatch: pytest.MonkeyPatch, fake_orca: FakeOrca, tmp_path: Path
) -> None:
    """Version 2 predates integration protection; no launch or Git worktree needed."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("orca_worktree_old_guard", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, module)
    spec.loader.exec_module(module)
    for key, value in fake_orca.env().items():
        monkeypatch.setenv(key, value)
    monkeypatch.delenv("CLAUDE_CONFIG_DIR", raising=False)
    project = tmp_path / "project"
    project.mkdir()
    script = guard_script(fake_orca)
    script.parent.mkdir(parents=True)
    script.write_bytes(
        (REPO_ROOT / "src/superclaude/hooks/scripts/launch-level-guard.sh").read_bytes()
    )
    script.chmod(0o755)
    user_settings(fake_orca).write_text(HOOKS_JSON.read_text())
    assert module.enforcement_preflight(str(project)) == []

    script.write_text("#!/bin/sh\n# launch-level-guard-version: 2\n")
    (reason,) = module.enforcement_preflight(str(project))
    assert "stale" in reason
    assert "launch-level-guard-version: 14" in reason
    assert "superclaude install --force" in reason


def test_ir4_non_linux_host_is_refused(
    monkeypatch: pytest.MonkeyPatch,
    fake_orca: FakeOrca,
    git_repo: Path,
    issue_dir: Path,
) -> None:
    import importlib.util

    wt = launch_scene(fake_orca, git_repo, issue_dir)
    spec = importlib.util.spec_from_file_location("orca_worktree_ir4", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, module)  # dataclasses need it
    spec.loader.exec_module(module)
    for key, value in fake_orca.env().items():
        monkeypatch.setenv(key, value)
    assert module.enforcement_preflight(str(wt)) == []
    monkeypatch.setattr(module.sys, "platform", "darwin")
    (reason,) = module.enforcement_preflight(str(wt))
    assert "not Linux" in reason and "job identity hook needs" in reason

    # The process interfaces the identity hook uses are probed on the claim
    # process itself, read-only: pidfd_open and the child-subreaper query.
    monkeypatch.undo()
    for key, value in fake_orca.env().items():
        monkeypatch.setenv(key, value)

    import ctypes

    class FakeLibc:
        def __init__(self, pidfd: int, prctl: int) -> None:
            self.pidfd, self.prctl_result = pidfd, prctl

        def pidfd_open(self, pid: int, flags: int) -> int:
            return self.pidfd

        def prctl(self, *_args) -> int:
            return self.prctl_result

    real_cdll = ctypes.CDLL
    monkeypatch.setattr(ctypes, "CDLL", lambda *a, **k: FakeLibc(-1, 0))
    (reason,) = module.enforcement_preflight(str(wt))
    assert "lacks pidfd_open" in reason and "prctl" not in reason
    monkeypatch.setattr(ctypes, "CDLL", lambda *a, **k: FakeLibc(-1, -1))
    (reason,) = module.enforcement_preflight(str(wt))
    assert "pidfd_open, prctl(PR_GET_CHILD_SUBREAPER)" in reason
    monkeypatch.setattr(ctypes, "CDLL", lambda *a, **k: object())  # no symbols
    (reason,) = module.enforcement_preflight(str(wt))
    assert "pidfd_open, prctl(PR_GET_CHILD_SUBREAPER)" in reason
    monkeypatch.setattr(ctypes, "CDLL", real_cdll)
    assert module.enforcement_preflight(str(wt)) == []


def test_ir4_pipeline_none_never_reaches_the_preflight(
    fake_orca: FakeOrca, issue_dir: Path
) -> None:
    # Nothing is installed in HOME; --level none is still a bad argument (exit 2),
    # and the claim runs Wave 8 only when --pipeline is not none.
    args = ["--number", "302", "--source", str(issue_dir), "--level", "none"]
    proc = run_script("launch", *args, env=fake_orca.env())
    assert proc.returncode == 2 and "W-ENFORCEMENT-ABSENT" not in proc.stdout
    assert fake_orca.calls() == [] and not (fake_orca.home / ".claude").exists()
    claim = (SCRIPT.parents[1] / "refs/claim.md").read_text()
    assert "Runs only when the claim is not at level none" in claim


def test_claim_wave7_points_to_the_naming_rule() -> None:
    # Issue 1418: the launcher's `issue-<N>` name is the one the guide keeps.
    claim = (SCRIPT.parents[1] / "refs/claim.md").read_text()
    wave7 = claim.split("\n## Wave 7: worktree", 1)[1].split("\n## ", 1)[0]
    assert "~/.claude/HOW-WE-WORK.md" in wave7 and "Worktrees and branches" in wave7
    assert "is named `issue-<N>`" in wave7


def test_la7_launch_without_a_usable_worktree_record_calls_nothing(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    record = issue_dir / "worktree.json"
    other = tmp_path / "other"
    other.mkdir()
    subprocess.run(["git", "init", "-q", str(other)], check=True)
    for content in (
        None,
        "not json",
        json.dumps({"path": str(tmp_path / "gone")}),
        json.dumps({"path": str(other)}),
    ):
        record.unlink(missing_ok=True)
        if content is not None:
            record.write_text(content)
        data = run_launch(fake_orca, git_repo, issue_dir)
        assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
        assert "no usable worktree record" in data["detail"]
    assert fake_orca.calls() == []
    assert not (fake_orca.home / ".claude/state").exists()


def test_launch_adds_only_the_launch_result_file_to_the_source_directory(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    before = (
        tree_listing(wt),
        tree_listing(issue_dir),
        git(wt, "status", "--porcelain"),
    )
    run_launch(fake_orca, git_repo, issue_dir)
    assert tree_listing(wt) == before[0]
    assert tree_listing(issue_dir) == sorted([*before[1], "launch-result.json"])
    assert git(wt, "status", "--porcelain") == before[2]


def test_arg1_launch_bad_arguments_exit_2(fake_orca: FakeOrca, issue_dir: Path) -> None:
    good = ["--number", "302", "--source", str(issue_dir), "--level", "full"]
    env = fake_orca.env()
    assert run_script("launch", env=env).returncode == 2
    for flag in ("--number", "--source", "--level"):
        i = good.index(flag)
        assert run_script("launch", *good[:i], *good[i + 2 :], env=env).returncode == 2
    for flag, value in {"--level": "none", "--number": "0"}.items():
        args = list(good)
        args[args.index(flag) + 1] = value
        assert run_script("launch", *args, env=env).returncode == 2
    worktree = ["--number", "302", "--source", str(issue_dir), "--level", "worktree"]
    assert run_script("launch", *worktree, "--submit", env=env).returncode == 2
    assert fake_orca.calls() == []


# --- regression tests for the review findings of PR 425 ----------------------


@pytest.mark.parametrize("result", ["x", [1, 2], 5, True], ids=str)
def test_pr425_preflight_non_mapping_result_is_a_failed_check_not_a_traceback(
    fake_orca: FakeOrca, result: object
) -> None:
    fake_orca.respond("status", {"stdout": {"ok": True, "result": result}})
    data = run_json("preflight", env=fake_orca.env())
    assert data["ok"] is False and data["detail"]


def test_pr425_copy_refuses_a_symlinked_destination_directory(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "issue-summary.md").write_text("precious\n")
    (wt / ".dev/issues").mkdir(parents=True)
    (wt / ".dev/issues/302").symlink_to(outside, target_is_directory=True)
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-COPY-FAILED"
    assert "symlink" in data["detail"]
    assert (outside / "issue-summary.md").read_text() == "precious\n"
    assert sorted(p.name for p in outside.iterdir()) == ["issue-summary.md"]
    assert not (issue_dir / "worktree.json").exists()


def test_pr425_copy_refuses_a_symlinked_subdirectory(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    outside = tmp_path / "outside"
    outside.mkdir()
    dest = wt / ".dev/issues/302"
    dest.mkdir(parents=True)
    (dest / "analysis").symlink_to(outside, target_is_directory=True)
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-COPY-FAILED"
    assert list(outside.iterdir()) == []
    assert not (issue_dir / "worktree.json").exists()


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads every directory")
def test_pr425_copy_reports_an_unreadable_source_subdirectory(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    locked = issue_dir / "analysis"
    locked.chmod(0o000)
    try:
        data = run_wt(fake_orca, git_repo, issue_dir)
    finally:
        locked.chmod(0o755)
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-COPY-FAILED"
    assert "analysis" in data["detail"]
    assert not (issue_dir / "worktree.json").exists()


def test_pr425_record_writes_never_follow_a_planted_temp_symlink(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    victim = tmp_path / "victim.txt"
    victim.write_text("keep me\n")
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    (issue_dir / "worktree.json.tmp").symlink_to(victim)
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "reused"
    assert victim.read_text() == "keep me\n"
    assert read_record(issue_dir)["path"] == str(wt)


def test_pr425_prompt_write_never_follows_a_planted_temp_symlink(
    tmp_path: Path,
) -> None:
    victim = tmp_path / "victim.txt"
    victim.write_text("keep me\n")
    out = tmp_path / "launch-prompt.md"
    (tmp_path / "launch-prompt.md.tmp").symlink_to(victim)
    args = ["prompt", "--template", str(TEMPLATE), "--level", "full"]
    args += ["--number", "302", "--repo", REPO, "--out", str(out)]
    proc = run_script(*args, env=dict(os.environ))
    assert json.loads(proc.stdout)["status"] == "written"
    assert victim.read_text() == "keep me\n" and out.read_text().strip()


def test_pr425_launch_record_never_follows_a_planted_temp_symlink(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    victim = tmp_path / "victim.txt"
    victim.write_text("keep me\n")
    launch_scene(fake_orca, git_repo, issue_dir)
    (issue_dir / "worktree.json.tmp").symlink_to(victim)
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "launched"
    assert victim.read_text() == "keep me\n"
    assert "launch" in json.loads((issue_dir / "worktree.json").read_text())


def test_pr425_launch_is_remembered_when_the_issue_is_reclaimed_inside_the_worktree(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    run_launch(fake_orca, git_repo, issue_dir)  # first claim, from the main checkout
    assert len(launch_calls(fake_orca)) == 1
    inside = wt / ".dev/issues/302"  # the copy of the issue folder in the worktree
    inside.mkdir(parents=True, exist_ok=True)
    (inside / "next-steps.md").write_text("steps\n")
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    again = run_json(
        "worktree", "--repo", REPO, "--number", "302", "--base", "origin/master",
        "--source", str(inside), env=fake_orca.env(), cwd=wt,
    )  # fmt: skip
    assert again["status"] == "reused"
    data = run_json(
        "launch", "--number", "302", "--source", str(inside), "--level", "full",
        env=fake_orca.env(SC_ORCA_SHIM_INTERVAL="0"), cwd=wt,
    )  # fmt: skip
    assert data["status"] == "already_launched"
    assert len(launch_calls(fake_orca)) == 1


def test_pr425_launch_is_remembered_in_the_worktree_for_a_later_main_checkout_claim(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    run_launch(fake_orca, git_repo, issue_dir)
    other = tmp_path / "second-claim" / "302"  # a fresh issue folder, no record
    other.mkdir(parents=True)
    (other / "next-steps.md").write_text("steps\n")
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    assert run_wt(fake_orca, git_repo, other)["status"] == "reused"
    assert run_launch(fake_orca, git_repo, other)["status"] == "already_launched"
    assert len(launch_calls(fake_orca)) == 1


def test_pr425_a_replacement_worktree_does_not_inherit_the_old_launch_entry(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    old = launch_scene(fake_orca, git_repo, issue_dir)
    run_launch(fake_orca, git_repo, issue_dir)
    git(git_repo, "worktree", "remove", "--force", str(old))
    new = created_scene(fake_orca, git_repo, name="issue-302-2")
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "created" and data["path"] == str(new)
    assert "launch" not in read_record(issue_dir)
    again = run_launch(fake_orca, git_repo, issue_dir)
    # the handoff was written for the removed worktree, and the issue has had its start
    assert again["status"] == "failed"
    assert again["detail"].startswith("path-mismatch:")
    assert len(launch_calls(fake_orca)) == 1


def test_pr425_round2_a_tracked_prev_name_is_never_overwritten(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    dest = wt / ".dev/issues/302"
    dest.mkdir(parents=True)
    (dest / "issue-summary.md").write_text("differs from the source\n")
    (dest / "issue-summary.md.prev").write_text("tracked backup\n")
    git(wt, "add", ".dev/issues/302/issue-summary.md.prev")
    git(wt, "commit", "-m", "track the backup name")
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["warning"] == "W-WORKTREE-COPY-FAILED"
    assert "issue-summary.md" in data["detail"] and "tracked" in data["detail"]
    assert (dest / "issue-summary.md.prev").read_text() == "tracked backup\n"
    assert (dest / "issue-summary.md").read_text() == "differs from the source\n"
    assert (
        git(wt, "status", "--short", "--", ".dev/issues/302/issue-summary.md.prev")
        == ""
    )


def run_prompt(issue_dir: Path, out: Path, git_repo: Path, env: dict[str, str]) -> dict:
    args = ["prompt", "--template", str(TEMPLATE), "--level", "worktree"]
    args += ["--number", "302", "--repo", REPO, "--source", str(issue_dir)]
    args += ["--out", str(out)]
    return run_json(*args, env=env, cwd=git_repo)


def test_pr425_round2_prompt_of_a_live_launch_is_kept(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    assert run_launch(fake_orca, git_repo, issue_dir)["status"] == "launched"
    out = issue_dir / "launch-prompt.md"
    out.write_text("the prompt the running agent read\n")
    data = run_prompt(issue_dir, out, git_repo, fake_orca.env())
    assert data["status"] == "kept"
    assert out.read_text() == "the prompt the running agent read\n"


def test_c9_handback_round_two_renders_past_a_kept_prompt(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    assert run_launch(fake_orca, git_repo, issue_dir)["status"] == "launched"
    first = issue_dir / "launch-prompt.md"
    first.write_text("the prompt the running agent read\n")
    assert run_prompt(issue_dir, first, git_repo, fake_orca.env())["status"] == "kept"
    # a hand-back round goes to its own file, so the keep rule does not apply
    second = issue_dir / "launch-prompt-round-2.md"
    args = ["prompt", "--template", str(TEMPLATE), "--level", "worktree"]
    args += ["--number", "302", "--repo", REPO, "--source", str(issue_dir)]
    args += ["--round", "2", "--prior-pr", "15", "--out", str(second)]
    data = run_json(*args, env=fake_orca.env(), cwd=git_repo)
    assert data["status"] == "written"
    assert "Round 2 for issue 302" in second.read_text()
    assert first.read_text() == "the prompt the running agent read\n"
    # the same round file asked for again is kept
    assert run_json(*args, env=fake_orca.env(), cwd=git_repo)["status"] == "kept"


def test_pr425_round2_prompt_is_rendered_again_for_a_replacement_worktree(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    old = launch_scene(fake_orca, git_repo, issue_dir)
    run_launch(fake_orca, git_repo, issue_dir, "full")
    out = issue_dir / "launch-prompt.md"
    out.write_text("old full and submit prompt\n")
    git(git_repo, "worktree", "remove", "--force", str(old))
    # the claim renders the prompt (Wave 5) before it creates the worktree (Wave 7)
    data = run_prompt(issue_dir, out, git_repo, fake_orca.env())
    assert data["status"] == "written"
    assert "old full and submit prompt" not in out.read_text()
    created_scene(fake_orca, git_repo, name="issue-302-2")
    assert run_wt(fake_orca, git_repo, issue_dir)["status"] == "created"


def test_pr425_round2_prompt_without_a_launch_entry_is_written(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    out = issue_dir / "launch-prompt.md"
    out.write_text("stale\n")
    assert run_prompt(issue_dir, out, git_repo, fake_orca.env())["status"] == "written"
    assert out.read_text() != "stale\n"


def no_launch_happened(fake: FakeOrca, source: Path) -> bool:
    pending = pending_dir(fake)
    return (
        not launch_calls(fake)
        and not (pending.exists() and list(pending.iterdir()))
        and "launch" not in read_record(source)
    )


def test_pr425_round3_a_tracked_older_prompt_blocks_the_launch(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    old = wt / ".dev/issues/302/launch-prompt.md"
    old.write_text("old prompt: implement, commit and push\n")
    git(wt, "add", ".dev/issues/302/launch-prompt.md")
    git(wt, "commit", "-m", "track an older prompt")
    (issue_dir / "launch-prompt.md").write_text("new prompt: stop at the plan\n")
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    copied = run_wt(fake_orca, git_repo, issue_dir)
    assert copied["status"] == "reused" and "launch-prompt.md" in copied["detail"]
    data = run_launch(fake_orca, git_repo, issue_dir, "worktree")
    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
    assert "launch-prompt.md" in data["detail"] and "re-run the claim" in data["detail"]
    assert data["hand_command"] is None
    assert old.read_text() == "old prompt: implement, commit and push\n"
    assert no_launch_happened(fake_orca, issue_dir)


def test_pr425_round3_an_untracked_older_prompt_blocks_the_launch_too(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    (wt / ".dev/issues/302/launch-prompt.md").write_text("an older prompt\n")
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and "differs" in data["detail"]
    assert no_launch_happened(fake_orca, issue_dir)


def test_pr425_round3_a_missing_prompt_blocks_the_launch(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    (wt / ".dev/issues/302/launch-prompt.md").unlink()
    assert run_launch(fake_orca, git_repo, issue_dir)["status"] == "failed"
    assert no_launch_happened(fake_orca, issue_dir)


def test_pr425_round3_a_source_without_a_rendered_prompt_blocks_the_launch(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    (issue_dir / "launch-prompt.md").unlink()
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and "no prompt was rendered" in data["detail"]
    assert no_launch_happened(fake_orca, issue_dir)


def test_pr425_round3_a_symlinked_prompt_blocks_the_launch(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    elsewhere = tmp_path / "elsewhere.md"
    elsewhere.write_text("the rendered prompt\n")  # same bytes, still refused
    target = wt / ".dev/issues/302/launch-prompt.md"
    target.unlink()
    target.symlink_to(elsewhere)
    data = run_launch(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and "symlink" in data["detail"]
    assert no_launch_happened(fake_orca, issue_dir)


# --- pending: the launch record of a coordinator-started worker (Plan B Task 15) ---


def _pending_dir(home: Path) -> Path:
    return home / ".claude" / "state" / "launch-level" / "pending"


def test_pending_writes_one_private_record_and_prints_its_nonce(home: Path) -> None:
    env = dict(os.environ, HOME=str(home))
    env.pop("CLAUDE_CONFIG_DIR", None)
    data = run_json("pending", "--level", "worktree", env=env)
    nonce = data["nonce"]
    assert data == {"ok": True, "nonce": nonce, "level": "worktree"}
    assert re.fullmatch(r"[0-9a-f]{32}", nonce)
    record = _pending_dir(home) / nonce
    assert record.read_text() == "worktree"
    assert stat.S_IMODE(record.stat().st_mode) == 0o600
    assert stat.S_IMODE(_pending_dir(home).stat().st_mode) == 0o700
    assert [p.name for p in _pending_dir(home).iterdir()] == [nonce]


def test_a_second_pending_call_prints_a_different_nonce(home: Path) -> None:
    env = dict(os.environ, HOME=str(home))
    first = run_json("pending", "--level", "worktree", env=env)["nonce"]
    second = run_json("pending", "--level", "full", env=env)["nonce"]
    assert first != second
    assert sorted(p.name for p in _pending_dir(home).iterdir()) == sorted(
        [first, second]
    )


def test_pending_refuses_a_level_outside_the_guard_words(home: Path) -> None:
    proc = run_script(
        "pending", "--level", "approved", env=dict(os.environ, HOME=str(home))
    )
    assert proc.returncode == 2
    assert not _pending_dir(home).exists()


# --- full-submit record: the branch is read from the worktree (issue 1143) ---------


def _module():
    import importlib.util

    spec = importlib.util.spec_from_file_location("orca_worktree_under_test", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod  # a dataclass in the script looks its module up
    spec.loader.exec_module(mod)
    return mod


def test_publish_pending_writes_the_word_alone_and_full_submit_with_its_branch(
    home: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.delenv("CLAUDE_CONFIG_DIR", raising=False)
    mod = _module()
    for word in ("worktree", "full"):
        _nonce, path = mod.publish_pending(word)
        assert path.read_text() == word
    _nonce, path = mod.publish_pending("full-submit", "x/issue-1")
    assert path.read_text() == "full-submit\nx/issue-1\n"
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    _nonce, path = mod.publish_pending("full-submit", "a" * 255)  # the guards' limit
    assert path.read_text() == "full-submit\n" + "a" * 255 + "\n"
    before = sorted(p.name for p in _pending_dir(home).iterdir())
    for bad in (None, "has space", "a:b", "-lead", "a..b", "a//b", "", "a" * 256):
        with pytest.raises(mod.BranchError):
            mod.publish_pending("full-submit", bad)
    with pytest.raises(mod.BranchError):
        mod.publish_pending("full", "x/issue-1")
    assert sorted(p.name for p in _pending_dir(home).iterdir()) == before


def test_issue_branch_accepts_only_the_branch_of_that_issue(
    git_repo: Path,
) -> None:
    mod = _module()
    ok = add_worktree(git_repo, "issue-1143", "ironbelly/issue-1143")
    assert mod.issue_branch(ok, 1143) == "ironbelly/issue-1143"
    with pytest.raises(mod.BranchError):
        mod.issue_branch(ok, 114)  # another issue's number
    longer = add_worktree(git_repo, "issue-11430", "ironbelly/issue-11430")
    with pytest.raises(mod.BranchError):
        mod.issue_branch(longer, 1143)  # issue-11430 is not issue-1143
    named = add_worktree(git_repo, "issue-1143-words", "ironbelly/issue-1143-words")
    assert mod.issue_branch(named, 1143) == "ironbelly/issue-1143-words"
    other = add_worktree(git_repo, "attacker", "attacker")
    with pytest.raises(mod.BranchError):
        mod.issue_branch(other, 1143)
    git(ok, "checkout", "--detach")
    with pytest.raises(mod.BranchError):
        mod.issue_branch(ok, 1143)


def _pending_full_submit(
    home: Path, wt: Path, number: int, branch: str, cwd: Path | None = None
) -> dict:
    env = dict(os.environ, HOME=str(home))
    env.pop("CLAUDE_CONFIG_DIR", None)
    return run_json(
        "pending", "--level", "full-submit", "--number", str(number),
        "--worktree", str(wt), "--handoff-branch", branch, env=env, cwd=cwd or wt,
    )  # fmt: skip


def test_pending_full_submit_reads_the_branch_from_the_worktree(
    home: Path, git_repo: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    data = _pending_full_submit(home, wt, 302, "ironbelly/issue-302")
    assert data["ok"] is True and data["branch"] == "ironbelly/issue-302"
    record = _pending_dir(home) / data["nonce"]
    assert record.read_text() == "full-submit\nironbelly/issue-302\n"


def test_pending_full_submit_refuses_a_branch_the_worktree_does_not_hold(
    home: Path, git_repo: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    data = _pending_full_submit(home, wt, 302, "attacker")  # typed by an agent
    assert data["ok"] is False and "differs" in data["detail"]
    wrong_issue = _pending_full_submit(home, wt, 303, "ironbelly/issue-302")
    assert (
        wrong_issue["ok"] is False
        and "not a branch of issue 303" in wrong_issue["detail"]
    )
    assert not _pending_dir(home).exists() or not list(_pending_dir(home).iterdir())


@pytest.mark.parametrize("where", ["another repository", "no repository"])
def test_pending_full_submit_refuses_outside_the_worktree_repository(
    home: Path, git_repo: Path, tmp_path: Path, where: str
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    cwd = tmp_path / "elsewhere"
    cwd.mkdir()
    if where == "another repository":
        git(cwd, "init", "-q")
    data = _pending_full_submit(home, wt, 302, "ironbelly/issue-302", cwd=cwd)
    assert data["ok"] is False
    assert "pending has to run inside the repository" in data["detail"]
    assert not _pending_dir(home).exists() or not list(_pending_dir(home).iterdir())


def test_a_symlinked_source_file_is_named_and_not_copied(tmp_path: Path) -> None:
    source, dest = tmp_path / "source", tmp_path / "wt" / "dest"
    source.mkdir()
    dest.mkdir(parents=True)
    (tmp_path / "private").write_text("do not copy")
    (source / "plain.md").write_text("copy me")
    (source / "linked.md").symlink_to(tmp_path / "private")
    named, errors = _module().copy_issue_dir(
        source, dest, 1, set(), True, tmp_path / "wt"
    )
    assert errors == []
    assert named == ["linked.md (a symlinked source file, not copied)"]
    assert sorted(p.name for p in dest.iterdir()) == ["plain.md"]


@pytest.mark.parametrize(
    "args",
    [
        ["--level", "full-submit"],
        ["--level", "full-submit", "--number", "1", "--worktree", "w"],
        ["--level", "full", "--handoff-branch", "x/issue-1"],
        ["--level", "worktree", "--number", "1"],
        ["--level", "full", "--worktree", "w"],
    ],
)
def test_pending_flags_go_with_full_submit_only(home: Path, args: list[str]) -> None:
    proc = run_script("pending", *args, env=dict(os.environ, HOME=str(home)))
    assert proc.returncode == 2
    assert not _pending_dir(home).exists()


def test_launch_from_a_detached_head_works_and_submit_is_refused(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    git(wt, "checkout", "--detach")
    refused = run_launch(fake_orca, git_repo, issue_dir, "full", submit=True)
    assert refused["status"] == "failed"
    assert refused["detail"].startswith("submit-not-allowed:")
    assert launch_calls(fake_orca) == []
    assert not pending_dir(fake_orca).exists()
    data = run_launch(fake_orca, git_repo, issue_dir, "full")
    assert data["status"] == "launched"
    (argv,) = launch_calls(fake_orca)
    nonce = PROMPT_RE.match(argv[9]).group(1)
    assert (pending_dir(fake_orca) / nonce).read_text() == "full"


# --- worker settings (issue 942) -----------------------------------------------

WS_FILE = ".claude/settings.local.json"
WS_EXPECTED = (
    "{\n"
    '  "promptSuggestionEnabled": false,\n'
    '  "env": {\n'
    '    "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION": "false"\n'
    "  }\n"
    "}\n"
)


def ws_reused(fake: FakeOrca, git_repo: Path) -> Path:
    """A real linked worktree that Orca lists, so the step reuses it."""
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    fake.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    return wt


def ws_write(wt: Path, content: str | bytes, mode: int | None = None) -> Path:
    target = wt / WS_FILE
    target.parent.mkdir(exist_ok=True)
    if isinstance(content, bytes):
        target.write_bytes(content)
    else:
        target.write_text(content, encoding="utf-8")
    if mode is not None:
        target.chmod(mode)
    return target


def test_ws_new_file_for_a_created_worktree_without_a_claude_directory(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = created_scene(fake_orca, git_repo)
    data = run_wt(fake_orca, git_repo, issue_dir)
    # The fake Orca answers no terminal call, so only the cosmetic tab warning shows.
    assert data["status"] == "created"
    assert "W-WORKER-SETTINGS-FAILED" not in (data["warning"] or "") + data["detail"]
    assert not (wt / WS_FILE).parent.is_symlink()
    assert (wt / WS_FILE).read_text(encoding="utf-8") == WS_EXPECTED
    assert git(wt, "ls-files", "--", WS_FILE) == ""  # never tracked by the step


def test_ws_merge_keeps_other_keys_nested_env_and_order(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    ws_write(
        wt,
        json.dumps(
            {
                "permissions": {"allow": ["Bash(ls)"], "deny": []},
                "env": {"FOO": "1", "NESTED": "x"},
                "model": "m",
            }
        ),
    )
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "reused" and data["warning"] is None
    merged = json.loads((wt / WS_FILE).read_text(encoding="utf-8"))
    assert merged["permissions"] == {"allow": ["Bash(ls)"], "deny": []}
    assert merged["model"] == "m"
    assert list(merged) == ["permissions", "env", "model", "promptSuggestionEnabled"]
    assert list(merged["env"]) == [
        "FOO",
        "NESTED",
        "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION",
    ]
    assert merged["promptSuggestionEnabled"] is False
    assert merged["env"]["CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"] == "false"


@pytest.mark.parametrize("stored", [True, 0, "true"], ids=["true", "zero", "string"])
def test_ws_owned_keys_are_overwritten(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, stored: object
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    ws_write(
        wt,
        json.dumps(
            {
                "promptSuggestionEnabled": stored,
                "env": {"CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION": "true"},
            }
        ),
    )
    assert run_wt(fake_orca, git_repo, issue_dir)["warning"] is None
    assert (wt / WS_FILE).read_text(encoding="utf-8") == WS_EXPECTED


def test_ws_second_run_changes_nothing(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    assert run_wt(fake_orca, git_repo, issue_dir)["warning"] is None
    target = wt / WS_FILE
    before = (target.read_bytes(), target.stat().st_ino, target.stat().st_mtime_ns)
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["warning"] is None
    after = (target.read_bytes(), target.stat().st_ino, target.stat().st_mtime_ns)
    assert after == before


def test_ws_existing_mode_is_kept(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    target = ws_write(wt, '{"env": {"TOKEN": "secret"}}', mode=0o600)
    assert run_wt(fake_orca, git_repo, issue_dir)["warning"] is None
    assert stat.S_IMODE(target.stat().st_mode) == 0o600
    written = json.loads(target.read_text(encoding="utf-8"))
    assert written["env"]["TOKEN"] == "secret"
    assert written["promptSuggestionEnabled"] is False  # the write happened
    assert written["env"]["CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"] == "false"


def test_ws_a_new_file_is_world_readable_like_the_other_script_files(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    assert run_wt(fake_orca, git_repo, issue_dir)["warning"] is None
    assert stat.S_IMODE((wt / WS_FILE).stat().st_mode) == 0o644


@pytest.mark.parametrize(
    "content",
    [
        b"{not json",
        b"\xff\xfe",
        b"[1, 2]",
        b'{"env": [1]}',
        b"[" * 100000 + b"]" * 100000,
        b'{"x": NaN}',
        b'{"x": Infinity}',
        b'{"x": -Infinity}',
    ],
    ids=[
        "invalid-json",
        "not-utf8",
        "array",
        "env-not-object",
        "too-deep",
        "nan",
        "infinity",
        "minus-infinity",
    ],
)
def test_ws_unusable_existing_file_is_left_as_it_is_and_reported(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, content: bytes
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    target = ws_write(wt, content)
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "reused"
    assert data["warning"] == "W-WORKER-SETTINGS-FAILED"
    assert "settings.local.json" in data["detail"]
    assert target.read_bytes() == content
    assert not list((wt / ".claude").glob("*.tmp"))


def test_ws_claude_that_is_a_regular_file_is_reported(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    (wt / ".claude").write_text("not a directory\n")
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "reused"
    assert data["warning"] == "W-WORKER-SETTINGS-FAILED"
    assert ".claude" in data["detail"]
    assert (wt / ".claude").read_text() == "not a directory\n"


def test_ws_symlinked_claude_directory_is_not_written_through(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (wt / ".claude").symlink_to(elsewhere)
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["warning"] == "W-WORKER-SETTINGS-FAILED"
    assert list(elsewhere.iterdir()) == []


def test_ws_symlinked_settings_file_is_not_written_through(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    victim = tmp_path / "victim.json"
    victim.write_text('{"keep": true}\n')
    (wt / ".claude").mkdir()
    (wt / WS_FILE).symlink_to(victim)
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["warning"] == "W-WORKER-SETTINGS-FAILED"
    assert victim.read_text() == '{"keep": true}\n'
    assert (wt / WS_FILE).is_symlink()


def test_ws_tracked_settings_file_is_not_modified(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    target = ws_write(wt, '{"theme": "dark"}\n')
    git(wt, "add", WS_FILE)
    git(wt, "commit", "-m", "track local settings")
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["warning"] == "W-WORKER-SETTINGS-FAILED"
    assert "tracked" in data["detail"]
    assert target.read_text() == '{"theme": "dark"}\n'


def test_ws_a_record_that_points_at_the_main_checkout_gets_no_file(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    (issue_dir / "worktree.json").write_text(
        json.dumps({"path": str(git_repo), "status": "created"})
    )
    fake_orca.respond("worktree-list", {"stdout": "", "stderr": "down\n", "rc": 1})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["warning"] == "W-ORCA-LIST-FAILED"
    assert "also W-WORKER-SETTINGS-FAILED" in data["detail"]
    assert "main checkout" in data["detail"]
    assert not (git_repo / WS_FILE).exists()


def test_ws_a_main_checkout_with_spaces_in_its_path_gets_no_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import importlib.util

    main = tmp_path / "repo with spaces"
    main.mkdir()
    git(main, "init", "-q")
    spec = importlib.util.spec_from_file_location("orca_worktree_ws_space", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, module)  # dataclasses need it
    spec.loader.exec_module(module)
    outcome, reason = module.prepare_worker_settings(str(main))
    assert outcome == "refused" and "main checkout" in reason
    assert not (main / WS_FILE).exists()


def test_ws_write_leaves_no_temp_file_and_replaces_the_file_by_rename(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    target = ws_write(wt, '{"other": 1}\n')
    inode = target.stat().st_ino
    assert run_wt(fake_orca, git_repo, issue_dir)["warning"] is None
    assert target.stat().st_ino != inode  # a copy over the old file keeps the inode
    assert not list((wt / ".claude").glob("settings.local.json.*.tmp"))


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores directory modes")
def test_ws_unwritable_claude_directory_is_refused_with_the_file_intact(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    target = ws_write(wt, '{"other": 1}\n')
    (wt / ".claude").chmod(0o555)
    try:
        data = run_wt(fake_orca, git_repo, issue_dir)
        assert data["warning"] == "W-WORKER-SETTINGS-FAILED"
        assert target.read_text() == '{"other": 1}\n'
        assert not list((wt / ".claude").glob("*.tmp"))
    finally:
        (wt / ".claude").chmod(0o755)


def test_ws_a_narrow_file_is_never_published_at_a_wider_mode(
    monkeypatch: pytest.MonkeyPatch, fake_orca: FakeOrca, git_repo: Path
) -> None:
    import importlib.util

    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    target = ws_write(wt, '{"env": {"TOKEN": "secret"}}\n', mode=0o600)
    spec = importlib.util.spec_from_file_location("orca_worktree_ws", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, module)  # dataclasses need it
    spec.loader.exec_module(module)
    seen: list[int] = []

    def fail_replace(src: str, dst: object) -> None:
        seen.append(stat.S_IMODE(os.stat(src).st_mode))
        raise OSError("injected failure before the rename")

    monkeypatch.setattr(module.os, "replace", fail_replace)
    state, why = module.prepare_worker_settings(str(wt))
    assert state == "refused" and "injected failure" in why
    assert seen == [0o600]  # the temp file never had a wider mode
    assert target.read_text() == '{"env": {"TOKEN": "secret"}}\n'
    assert stat.S_IMODE(target.stat().st_mode) == 0o600
    assert not list((wt / ".claude").glob("*.tmp"))


def test_ws_the_file_is_also_written_when_source_is_inside_the_worktree(
    fake_orca: FakeOrca, git_repo: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    source = wt / ".dev/issues/302"
    source.mkdir(parents=True)
    (source / "next-steps.md").write_text("steps\n")
    data = run_wt(fake_orca, git_repo, source)
    assert data["status"] == "reused" and data["warning"] is None
    assert (wt / WS_FILE).read_text(encoding="utf-8") == WS_EXPECTED


def test_ws_the_file_is_written_when_the_record_is_reused_after_a_list_failure(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    (issue_dir / "worktree.json").write_text(
        json.dumps({"path": str(wt), "status": "created"})
    )
    fake_orca.respond("worktree-list", {"stdout": "", "stderr": "down\n", "rc": 1})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["match_key"] == "record" and data["warning"] == "W-ORCA-LIST-FAILED"
    assert (wt / WS_FILE).read_text(encoding="utf-8") == WS_EXPECTED


def test_ws_the_file_exists_before_the_agent_starts_and_the_launch_accepts_it(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "reused" and data["warning"] is None
    assert launch_calls(fake_orca) == []  # the worktree step starts no agent
    # The fake agent launch runs `test -f` first, so it succeeds only when the
    # file was already there; the IR-4 preflight reads the same file.
    fake_orca.respond(
        "agent-launch",
        {"stdout": LAUNCH_OK, "effect": ["test", "-f", str(wt / WS_FILE)]},
    )
    launched = run_launch(fake_orca, git_repo, issue_dir)
    assert launched["status"] == "launched", launched
    assert "settings.local.json" not in (launched["detail"] or "")
    assert len(launch_calls(fake_orca)) == 1


def test_ws_the_launch_fails_when_the_file_was_not_written_before_it(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    fake_orca.respond(
        "agent-launch",
        {"stdout": LAUNCH_OK, "effect": ["test", "-f", str(wt / WS_FILE)]},
    )
    assert run_launch(fake_orca, git_repo, issue_dir)["status"] != "launched"


def test_ws_warning_code_is_ordered_after_copy_failed_and_before_base_stale() -> None:
    text = SCRIPT.read_text(encoding="utf-8")
    block = text.split("WARNING_ORDER = [", 1)[1].split("]", 1)[0]
    codes = re.findall(r'"(W-[A-Z0-9-]+)"', block)
    assert codes.index("W-WORKER-SETTINGS-FAILED") == (
        codes.index("W-WORKTREE-COPY-FAILED") + 1
    )
    assert codes.index("W-WORKER-SETTINGS-FAILED") + 1 == codes.index(
        "W-ORIGIN-BASE-STALE"
    )


def test_ws_a_copy_note_and_a_settings_refusal_are_reported_together(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    dest = wt / ".dev/issues/302"
    dest.mkdir(parents=True)
    (dest / "next-steps.md").write_text("tracked on the branch\n")
    git(wt, "add", ".dev/issues/302/next-steps.md")
    git(wt, "commit", "-m", "track next-steps")
    ws_write(wt, "{not json")
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "reused"
    assert data["warning"] == "W-WORKTREE-COPY-FAILED"
    assert "also W-WORKER-SETTINGS-FAILED:" in data["detail"]
    assert "next-steps.md" in data["detail"]


def test_ws_a_failed_copy_writes_no_settings_file(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = ws_reused(fake_orca, git_repo)
    (wt / ".dev/issues/302").mkdir(parents=True)
    (wt / ".dev/issues/302/analysis").write_text("a file where a directory belongs\n")
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-COPY-FAILED"
    assert not (wt / ".claude").exists()


def test_ws_this_repository_ignores_the_settings_file() -> None:
    inside = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "rev-parse", "--is-inside-work-tree"],
        capture_output=True,
        text=True,
        check=False,
    )
    if inside.returncode != 0:
        pytest.skip("not a git checkout")
    ignored = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "check-ignore", "-q", "--", WS_FILE],
        check=False,
    )
    assert ignored.returncode == 0, f"{WS_FILE} is no longer gitignored"


# --- the route floor check of launch (issue 1083) ------------------------------------

REAL_FLOOR = {"FAKE_SUPERCLAUDE_REAL": "1"}
FLOOR_SUMMARY = "- Type: feature\n- Complexity: complex (rubric: `refs/claim.md`)\n"
# the issue 963 shape: a plan and a build step with no brainstorm and no design step
FLOOR_BAD_STEPS = (
    "1. `/sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none`\n"
    "2. `/sc:implement <plan path>`\n"
)


def floor_files(wt: Path, steps: str, summary: str = FLOOR_SUMMARY) -> None:
    folder = wt / ".dev/issues/302"
    (folder / "issue-summary.md").write_text(summary)
    (folder / "next-steps.md").write_text(steps)


def test_route_floor_refusal_stops_the_launch_before_anything_is_written(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    floor_files(wt, FLOOR_BAD_STEPS)
    data = run_launch(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
    assert "route floor: missing-brainstorm" in data["detail"]
    assert data["hand_command"] is None
    assert no_launch_happened(fake_orca, issue_dir)
    (call,) = fake_orca.superclaude_calls()
    assert call[:4] == ["issue-pipeline", "route-floor", "check", "--json"]


def test_route_floor_pass_leaves_the_launch_as_before(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    held = ROWS["Feature, complex"]
    floor_files(wt, held)
    data = run_launch(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
    assert data["status"] == "launched" and data["terminal"] == "term_abc"
    (argv,) = launch_calls(fake_orca)
    assert len(argv) == 11 and PROMPT_RE.match(argv[9])
    assert "launch" in read_record(issue_dir)
    assert len(fake_orca.superclaude_calls()) == 1


def refused_by_the_floor(fake: FakeOrca, source: Path, data: dict, word: str) -> None:
    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
    assert f"route floor: {word}" in data["detail"]
    assert data["hand_command"] is None
    assert no_launch_happened(fake, source)


def test_route_floor_a_stale_worktree_copy_is_judged_not_the_source(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    held = ROWS["Feature, complex"]
    # the source holds a held chain, the worktree copy adds /sc:workflow before the brainstorm
    (issue_dir / "next-steps.md").write_text(held)
    (issue_dir / "issue-summary.md").write_text(FLOOR_SUMMARY)
    shifted = re.sub(r"^(\d+)\.", lambda m: f"{int(m[1]) + 1}.", held, flags=re.M)
    floor_files(wt, "1. `/sc:workflow x --depth standard`\n" + shifted)
    data = run_launch(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
    refused_by_the_floor(fake_orca, issue_dir, data, "order")


def test_route_floor_a_missing_superclaude_command_is_not_checked(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    floor_files(wt, ROWS["Feature, complex"])
    path = fake_orca.path_without("superclaude")
    data = run_launch(fake_orca, git_repo, issue_dir, PATH=path, **REAL_FLOOR)
    # without the command not even the handoff can be read, so nothing is sent
    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
    assert data["detail"].startswith("superclaude-failed:")
    assert no_launch_happened(fake_orca, issue_dir)
    assert fake_orca.superclaude_calls() == []


def test_route_floor_a_rendered_stage_block_passes_whatever_the_chain_is(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    prompt = "Launch prompt\nStage: spec. Write the design only.\nLevel: worktree\n"
    (issue_dir / "launch-prompt.md").write_text(prompt)
    (wt / ".dev/issues/302/launch-prompt.md").write_text(prompt)
    floor_files(wt, FLOOR_BAD_STEPS)
    data = run_launch(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
    assert data["status"] == "launched"
    assert len(launch_calls(fake_orca)) == 1


def test_route_floor_the_stub_is_called_with_the_three_worktree_copies(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    run_launch(fake_orca, git_repo, issue_dir)  # the default stub: exit 0
    folder = wt / ".dev/issues/302"
    assert fake_orca.superclaude_calls() == [
        [
            "issue-pipeline", "route-floor", "check", "--json",
            "--summary", str(folder / "issue-summary.md"),
            "--next-steps", str(folder / "next-steps.md"),
            "--launch-prompt", str(folder / "launch-prompt.md"),
        ]
    ]  # fmt: skip


@pytest.mark.parametrize("level", ["worktree", "full"])
def test_route_floor_the_level_does_not_change_the_decision(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, level: str
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    floor_files(wt, FLOOR_BAD_STEPS)
    data = run_launch(fake_orca, git_repo, issue_dir, level, **REAL_FLOOR)
    refused_by_the_floor(fake_orca, issue_dir, data, "missing-brainstorm")


@pytest.mark.parametrize(
    ("change", "word"),
    [
        (lambda t: t.replace(" --output <brainstorm dir>/design-spec.md", ""),
         "design-output-missing"),
        (lambda t: "\n".join(x for x in t.split("\n") if not x.startswith("3. ")),
         "design-append-missing"),
    ],
)  # fmt: skip
def test_route_floor_a_design_step_without_output_or_append_is_refused(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, change, word: str
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    medium = ROWS["Feature, medium"]
    assert change(medium) != medium
    summary = "- Type: feature\n- Complexity: medium (rubric: `refs/claim.md`)\n"
    floor_files(wt, change(medium), summary)
    data = run_launch(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
    refused_by_the_floor(fake_orca, issue_dir, data, word)


def test_route_floor_the_verb_handoff_create_and_launch_agree_on_a_held_chain(
    fake_orca: FakeOrca,
    git_repo: Path,
    issue_dir: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from click.testing import CliRunner

    from superclaude.cli.issue_pipeline import approval_record, start_mark
    from superclaude.cli.main import main
    from tests.issue_pipeline.fake_watcher import put_watcher

    home = tmp_path / "watcher-home"
    monkeypatch.setenv("HOME", str(home))
    put_watcher(home, REPO)  # the watcher launched nothing: a typed claim
    approval_record.init_dir(tmp_path / "approvals")
    approval_record.register_start_marks(tmp_path / "approvals", REPO)

    wt = launch_scene(fake_orca, git_repo, issue_dir)
    floor_files(wt, ROWS["Feature, complex"])
    folder = wt / ".dev/issues/302"
    files = [
        folder / n for n in ("issue-summary.md", "next-steps.md", "launch-prompt.md")
    ]
    verb = CliRunner().invoke(
        main,
        ["issue-pipeline", "route-floor", "check", "--summary", str(files[0]),
         "--next-steps", str(files[1]), "--launch-prompt", str(files[2])],
    )  # fmt: skip
    assert verb.exit_code == 0 and verb.output.splitlines()[0] == "route floor: held"
    created = CliRunner().invoke(
        main,
        ["issue-pipeline", "handoff-create", str(issue_dir), "--issue", "302",
         "--repo", "IronbellyOrg/IronClaude", "--level", "worktree", "--outcome", "ready",
         "--path", str(wt), "--branch", "ironbelly/issue-302",
         "--claim-started-at", "2026-12-01T00:00:00Z",
         "--launch-prompt", str(files[2]), "--next-steps", str(files[1]),
         "--issue-summary", str(files[0])],
    )  # fmt: skip
    assert created.exit_code == 0, created.output
    assert json.loads(created.output)["record_reason"] == "manual-claim"
    real = {
        "FAKE_PIPELINE_REAL": "1",
        "FAKE_ACCOUNT_HOME": str(start_mark._account_home()),
    }
    data = run_launch(fake_orca, git_repo, issue_dir, "worktree", **REAL_FLOOR, **real)
    assert data["status"] == "launched", data
    assert start_mark.read(REPO, 302)["state"] == "launched"


def test_enforce_full_submit_refuses_a_branch_that_is_not_the_issues(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = launch_scene(fake_orca, git_repo, issue_dir)
    subprocess.run(
        ["git", "-C", str(wt), "checkout", "-q", "-b", "someone/other"], check=True
    )
    data = run_enforce(fake_orca, git_repo, issue_dir, "full-submit")
    assert (data["status"], data["warning"]) == ("failed", "W-LAUNCH-FAILED")
    assert "is not a branch of issue" in data["detail"]
    assert run_enforce(fake_orca, git_repo, issue_dir, "full")["status"] == "ok"


def test_the_owned_l2_line_names_the_version_and_every_refused_branch() -> None:
    code = (
        "import sys; sys.path.insert(0, sys.argv[1]); import orca_worktree as o; "
        "print(o.session_report('.', ('owned', ''))[1][1])"
    )
    scripts = REPO_ROOT / "src/superclaude/skills/sc-issue-protocol/scripts"
    done = subprocess.run(
        [sys.executable, "-B", "-c", code, str(scripts)],
        capture_output=True,
        text=True,
        check=True,
    )
    line = done.stdout.strip()
    assert line.startswith("L2 pre-push: owned ")
    assert "version 6," in line
    assert line.endswith("to main, master, integration and staging)")


def test_a_byte_that_is_not_utf8_gives_a_result_not_a_traceback() -> None:
    scripts = REPO_ROOT / "src/superclaude/skills/sc-issue-protocol/scripts"
    for name in (
        "find_related_comment",
        "issue_criteria",
        "jev_trial",
        "orca_worktree",
        "origin_repo",
    ):
        source = (scripts / f"{name}.py").read_text(encoding="utf-8")
        assert source.count("text=True") == source.count('errors="replace",') >= 1, name
    code = (
        "import sys; sys.path.insert(0, sys.argv[1]); import orca_worktree as o; "
        "r = o.run(['printf', r'\\377']); print(r.ok, r.out == chr(0xFFFD))"
    )
    done = subprocess.run(
        [sys.executable, "-B", "-c", code, str(scripts)],
        capture_output=True,
        text=True,
        check=True,
    )
    assert done.stdout.split() == ["True", "True"]
