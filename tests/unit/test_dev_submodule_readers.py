"""Product code that reads or writes ``.dev`` when it is a submodule (issue 1442). Local only."""

from __future__ import annotations

import importlib.util
import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import click
import pytest
from click.testing import CliRunner

from superclaude.cli.dev_submodule import (
    dev_unfetched,
    guard,
    main_checkout,
    require_fetched,
)
from superclaude.cli.evidence import spool
from superclaude.cli.main import main as cli
from superclaude.cli.reflect.config import tree_unchanged_since_head
from superclaude.cli.review.decide.invoke import shadow
from superclaude.cli.sweep import commands
from superclaude.pr_submit.contract_setup import writer
from superclaude.pr_submit.run_log import RunLog
from tests.conftest import DEV_FETCH, _name_the_fetch
from tests.release_prep.conftest import rp
from tests.release_prep.conftest import writer as release_writer
from tests.review.test_review_telemetry import reviewer_record

ROOT = Path(__file__).resolve().parents[2]
ENV = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
ENV.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)
IDENT = ("-c", "user.name=t", "-c", "user.email=t@example.invalid")


def git(where: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(where), *IDENT, "-c", "protocol.file.allow=always", *args],
        env=ENV,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def commit(where: Path) -> None:
    git(where, "add", "-A")
    git(where, "commit", "-q", "-m", "c")


def policy_in(where: Path, monkeypatch) -> None:
    """The evidence rules as the project copy: a hosted runner has no installed one."""
    scripts = where / ".claude/skills/sc-git-protocol/scripts"
    scripts.mkdir(parents=True, exist_ok=True)
    with (where / ".git/info/exclude").open("a") as out:
        out.write(".claude/\n")  # not a change to the checkout
    source = ROOT / "src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py"
    (scripts / source.name).write_bytes(source.read_bytes())
    monkeypatch.setenv("HOME", str(where.parent / "no-home"))


@pytest.fixture(scope="module")
def repos(tmp_path_factory):
    """(a checkout with a fetched ``.dev`` submodule, one without)."""
    root = tmp_path_factory.mktemp("readers")
    seed = root / "seed"
    git(root, "init", "-q", str(seed))
    for rel, text in (
        ("issues/7/notes.md", "n\n"),
        ("decide/shadow/dev/a.jsonl", '{"v": 1, "ask_hash": "h", "runs": []}\n'),
        (".gitignore", "/evidence/\n"),
    ):
        (seed / rel).parent.mkdir(parents=True, exist_ok=True)
        (seed / rel).write_text(text)
    commit(seed)
    git(root, "clone", "-q", "--bare", str(seed), str(root / "dev.git"))
    main = root / "main"
    git(root, "init", "-q", str(main))
    git(main, "submodule", "add", "-q", str(root / "dev.git"), ".dev")
    commit(main)
    bare = root / "unfetched"
    git(root, "clone", "-q", str(main), str(bare))
    return main, bare


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def launcher():
    path = ROOT / "src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py"
    return load("orca_worktree_dev", path)


def test_the_launcher_sees_files_tracked_inside_dev(repos, launcher):
    main, _ = repos
    assert launcher.tracked_under(str(main), 7) == ({".dev/issues/7/notes.md"}, True)


def test_the_launcher_writes_nothing_into_an_unfetched_dev(repos, launcher, tmp_path):
    _, bare = repos
    source = tmp_path / "source"
    source.mkdir()
    (source / "issue-summary.md").write_text("s\n")
    failures: list[tuple[str, str]] = []

    class Out:
        def fail(self, code, detail):
            failures.append((code, detail))

    common = launcher.git_common_dir(str(bare))
    launcher.finish(Out(), None, str(bare), source, 7, common, "created", None)

    assert failures and "git -C" in failures[0][1]
    assert list((bare / ".dev").iterdir()) == []


def test_the_spool_asks_the_dev_repository_whether_it_is_ignored(repos):
    main, _ = repos
    (main / ".dev/evidence/o").mkdir(parents=True, exist_ok=True)
    capture = spool.Capture.__new__(spool.Capture)
    capture.root = main

    capture._require_ignored(".dev/evidence/o/x.log")
    with pytest.raises(spool.SpoolError):
        capture._require_ignored(".dev/issues/7/notes.md")


def test_an_unfetched_dev_is_recognised_before_any_write(repos):
    main, bare = repos
    assert dev_unfetched(bare) and dev_unfetched(bare / ".dev")
    assert not dev_unfetched(main) and not dev_unfetched(main / ".dev")


def test_the_shadow_tally_reads_the_commit_the_ref_records(repos, monkeypatch):
    main, bare = repos
    monkeypatch.chdir(main)
    lines, skipped = shadow.read("HEAD")
    assert ([x["login"] for x in lines], skipped) == (["dev"], 0)
    monkeypatch.chdir(bare)
    with pytest.raises(shadow.TallyError, match="submodule update"):
        shadow.read("HEAD")


def test_the_sweep_writes_no_report_into_an_unfetched_dev(repos):
    _, bare = repos
    with pytest.raises(click.UsageError, match="not fetched"):
        commands._check_output(None, bare, ())
    assert list((bare / ".dev").iterdir()) == []


def test_nothing_is_created_under_an_unfetched_dev(repos):
    main, bare = repos
    with pytest.raises(click.UsageError, match="not fetched"):
        require_fetched(bare / ".dev" / "run-contracts" / "x")
    require_fetched(main / ".dev" / "run-contracts" / "x")
    require_fetched(bare / "elsewhere")
    assert list((bare / ".dev").iterdir()) == []


def test_evidence_check_runs_in_an_unfetched_checkout(repos, monkeypatch):
    _, bare = repos
    policy_in(bare, monkeypatch)
    monkeypatch.chdir(bare)
    done = CliRunner().invoke(cli, ["evidence", "check", "--staged"])
    assert done.exit_code == 0, done.output


def test_a_deleted_tracked_file_inside_dev_is_allowed(repos, monkeypatch):
    main, _ = repos
    policy_in(main, monkeypatch)
    monkeypatch.chdir(main)
    (main / ".dev/issues/7/notes.md").unlink()
    try:
        done = CliRunner().invoke(
            cli, ["evidence", "check", "--files", ".dev/issues/7/notes.md"]
        )
        assert done.exit_code == 0, done.output
    finally:
        git(main / ".dev", "checkout", "--", "issues/7/notes.md")


@pytest.mark.parametrize(
    "write",
    (
        lambda d: (d / "a").mkdir(),
        lambda d: (d / "a.txt").write_text("x"),
        lambda d: os.close(os.open(d / "lock", os.O_CREAT | os.O_WRONLY)),
        lambda d: os.replace(d.parent / "moved", d / "moved"),
        lambda d: sqlite3.connect(d / "a.db").close(),
    ),
)
def test_the_guard_refuses_every_way_of_creating_a_file(repos, write):
    _, bare = repos
    (bare / "moved").write_text("m")
    with guard(), pytest.raises(PermissionError, match="not fetched"):
        write(bare / ".dev")
    assert list((bare / ".dev").iterdir()) == []


def test_the_guard_allows_reads_fetched_writes_and_ends_with_the_command(
    repos, tmp_path
):
    main, bare = repos
    with guard():
        assert (main / ".dev/issues/7/notes.md").read_text() == "n\n"
        (main / ".dev/guard-probe").write_text("x")
        assert list((bare / ".dev").iterdir()) == []
    (main / ".dev/guard-probe").unlink()
    (bare / ".dev/after").write_text("x")  # nothing is refused outside a command
    (bare / ".dev/after").unlink()


@pytest.mark.parametrize("command", ("telemetry", "eval", "swarm"))
def test_a_real_command_writes_nothing_into_an_unfetched_dev(repos, tmp_path, command):
    _, bare = repos
    (tmp_path / "rec.json").write_text(json.dumps(reviewer_record()))
    (tmp_path / "doc.md").write_text("A plain document line.\n" * 20)
    args = {
        "telemetry": [
            "review",
            "telemetry",
            "append",
            "--record",
            str(tmp_path / "rec.json"),
        ],
        "eval": [
            "eval",
            "run",
            "--suite",
            "eval_smoke",
            "--output-dir",
            ".dev/eval-runs/x",
            "--no-pty",
        ],
        "swarm": [
            "swarm",
            "run",
            "--lens",
            "doc-completeness",
            "--target",
            str(tmp_path / "doc.md"),
            "--output",
            ".dev/swarm/x",
        ],
    }[command]
    done = subprocess.run(
        [sys.executable, "-m", "superclaude.cli.main", *args],
        cwd=bare,
        env=ENV | {"PYTHONPATH": str(ROOT / "src")},
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert done.returncode != 0, done.stdout
    assert "not fetched" in done.stdout + done.stderr
    assert list((bare / ".dev").iterdir()) == []


def test_reflect_asks_the_main_repository_for_a_task_inside_dev(repos):
    main, bare = repos
    assert main_checkout(main / ".dev/issues/7") == main
    assert main_checkout(main / "src") == main / "src"
    task = main / ".dev/issues/7/notes.md"
    config = SimpleNamespace(tasklist_path=task, output_dir=main / ".dev/out")
    (main / ".dev/issues/7/new.md").write_text("x")
    try:
        assert tree_unchanged_since_head(config)  # records are not code
        (main / "code.py").write_text("x")
        assert not tree_unchanged_since_head(config)
    finally:
        (main / ".dev/issues/7/new.md").unlink()
        (main / "code.py").unlink(missing_ok=True)


def test_release_preparation_does_not_count_the_dev_entry():
    assert rp._dirty(" M .dev") is None
    assert rp._dirty(" M src/x.py") == "src/x.py"


def test_release_preparation_never_commits_the_dev_entry(repos, monkeypatch):
    main, _ = repos
    listing = SimpleNamespace(stdout=b" M .dev\0 M a.py\0")
    monkeypatch.setattr(release_writer, "_git", lambda *a, **k: listing)
    assert release_writer._docs_paths() == (["a.py"], ["a.py"])


def test_the_installed_scripts_keep_out_of_an_unfetched_dev(
    repos, monkeypatch, tmp_path
):
    main, bare = repos
    skills = ROOT / "src/superclaude/skills"
    jev = load("jev_dev", skills / "sc-issue-protocol/scripts/jev_trial.py")
    monkeypatch.chdir(bare)
    assert jev.store_dir() is None
    monkeypatch.chdir(main)
    assert jev.store_dir() == main / ".dev/issues/1728/jev-trial"

    estimate = load(
        "estimate_dev", skills / "sc-issue-protocol/scripts/estimate_filter.py"
    )
    assert estimate._dev_unfetched(bare / ".dev/run")
    assert not estimate._dev_unfetched(main / ".dev/run")

    report = load(
        "report_dev", skills / "sc-implement-protocol/scripts/unattended_report.py"
    )
    with pytest.raises(report.Refuse, match="not fetched"):
        report.write_contract(SimpleNamespace(report_dir=str(bare / ".dev/r")))
    assert list((bare / ".dev").iterdir()) == []


@pytest.mark.parametrize("name", ("run_log", "report", "lock"))
def test_the_library_writers_refuse_an_unfetched_dev(repos, name, monkeypatch):
    monkeypatch.chdir(repos[1])
    _, bare = repos
    # The lock writer's own gate is not under test: let it pass to reach the .dev check.
    monkeypatch.setattr(
        writer.LockGate, "evaluate", lambda *a, **k: SimpleNamespace(passed=True)
    )
    monkeypatch.setattr(writer, "_active_root_lock_path", lambda dest: dest)
    target = bare / ".dev/pr-monitor/p"
    call = {
        "run_log": lambda: RunLog(1, target),
        "report": lambda: writer.write_report(
            None, None, bare / ".dev/pr-monitor/probes/p"
        ),
        "lock": lambda: writer.write_lock(
            None, SimpleNamespace(probe_dir=target), None, confirmed=True, dest=target
        ),
    }[name]
    with pytest.raises((click.UsageError, ValueError), match="not fetched"):
        call()
    assert list((bare / ".dev").iterdir()) == []


def test_the_estimate_filter_refuses_an_unfetched_dev(repos, tmp_path):
    _, bare = repos
    filter_ = load(
        "filter_dev",
        ROOT / "src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py",
    )
    (tmp_path / "issue.json").write_text('{"title": "t", "body": "b"}')
    (tmp_path / "scout.md").write_text("s\n")
    args = SimpleNamespace(
        issue=str(tmp_path / "issue.json"),
        scout=str(tmp_path / "scout.md"),
        root=str(bare),
        definitions=None,
        registry=None,
        claim_folder=str(tmp_path / "claim"),
        run="r1",
    )
    result = filter_.execute(args)
    assert "not fetched" in json.dumps(result)
    assert list((bare / ".dev").iterdir()) == [] and not (tmp_path / "claim").exists()


def test_the_release_scope_accepts_the_dev_entry():
    ctx = {
        "paths": [".dev"],
        "where": "staged",
        "pr_paths": set(),
        "version": "9.9.9",
        "docs": False,
        "pr": None,
    }
    assert rp._leg_scope(ctx)[0]
    assert not rp._leg_scope(ctx | {"paths": ["src/x.py"]})[0]


@pytest.mark.parametrize(
    ("reason", "named"),
    (
        ("the real registry .dev/estimation is absent", True),
        ("no recorded reflect runs in this checkout", True),
        ("this branch only fires when tmux is absent", False),
        ("not present: /elsewhere/.dev/releases", False),
    ),
)
def test_only_a_dev_skip_names_the_fetch_command(reason, named):
    report = SimpleNamespace(longrepr=("f.py", 1, reason))
    _name_the_fetch(report)
    assert (DEV_FETCH in report.longrepr[2]) is named


def test_a_link_into_an_unfetched_dev_is_refused(repos, tmp_path):
    _, bare = repos
    (tmp_path / "link").symlink_to(bare / ".dev")
    with pytest.raises(PermissionError, match="not fetched"):
        require_fetched(tmp_path / "link/x")
    with guard(), pytest.raises(PermissionError, match="not fetched"):
        (tmp_path / "link/y").write_text("y")
    for name, path in (
        ("estimate_link", "sc-issue-protocol/scripts/estimate_filter.py"),
        ("jev_link", "sc-issue-protocol/scripts/jev_trial.py"),
        ("report_link", "sc-implement-protocol/scripts/unattended_report.py"),
    ):
        module = load(name, ROOT / "src/superclaude/skills" / path)
        assert module._dev_unfetched(tmp_path / "link/x")
    assert list((bare / ".dev").iterdir()) == []
