"""The fingerprint of the suite (issue 1667, part 06). Temporary checkouts only."""

import json
import subprocess

import baseline
import freeze
import judge
import pytest
import run
from test_baseline import World
from test_limits import command_line, job


def _git(folder, *args):
    subprocess.run(["git", "-C", str(folder), "-c", "user.name=t", "-c", "user.email=t@t", *args], check=True)


@pytest.fixture
def made(tmp_path, monkeypatch):
    """A temporary checkout with a small suite inside it."""
    root, suite = tmp_path / "co", tmp_path / "co" / "suite"
    for name in ("src/superclaude/a.py", "suite/run.py", "suite/PLAN.md", "suite/jobs/J1/ISSUE.md", "uv.lock"):
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text("one\n")
    _git(root.parent, "init", "-q", str(root))
    _git(root, "add", "src")
    _git(root, "commit", "-qm", "start")
    monkeypatch.setattr(freeze, "CHECKOUT", root)
    monkeypatch.setattr(freeze, "SUITE", suite)
    monkeypatch.setattr(freeze, "MANIFEST", suite / "manifest.json")
    monkeypatch.setattr(freeze, "_version", lambda name: f"{name} 1")
    return root, suite


def test_freeze_records_the_checkout_and_verifies(made):
    root, suite = made
    assert freeze.main(["freeze", "--workflow-commit", "HEAD"]) == 0
    manifest = json.loads(freeze.MANIFEST.read_text())
    head = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    assert manifest["schema"] == 1
    assert manifest["workflow_commit"] == manifest["checkout_commit"] == head
    assert set(manifest["files"]) == {"run.py", "PLAN.md", "jobs/J1/ISSUE.md"}
    assert freeze.main(["verify"]) == 0


def test_a_second_freeze_is_refused_and_changes_nothing(made, capsys):
    freeze.main(["freeze", "--workflow-commit", "HEAD"])
    before = freeze.MANIFEST.read_bytes()
    assert freeze.main(["freeze", "--workflow-commit", "HEAD"]) == 2
    assert "already-frozen" in capsys.readouterr().err
    assert freeze.MANIFEST.read_bytes() == before


@pytest.mark.parametrize("name", ["suite/run.py", "suite/jobs/J1/new.md", "src/superclaude/a.py"])
def test_verify_names_a_changed_or_added_file(made, capsys, name):
    root, _ = made
    freeze.main(["freeze", "--workflow-commit", "HEAD"])
    (root / name).write_text("two\n")
    assert freeze.main(["verify"]) == 2
    error = capsys.readouterr().err
    assert "frozen-changed" in error
    assert ("checkout_tree_sha256" if name.startswith("src") else name.removeprefix("suite/")) in error


def test_verify_names_a_removed_file_another_tree_and_another_version(made, capsys, monkeypatch):
    _, suite = made
    freeze.main(["freeze", "--workflow-commit", "HEAD"])
    (suite / "jobs/J1/ISSUE.md").unlink()
    manifest = json.loads(freeze.MANIFEST.read_text())
    manifest["workflow_tree_sha256"] = "0" * 64
    freeze.MANIFEST.write_text(json.dumps(manifest))
    monkeypatch.setattr(freeze, "_version", lambda name: f"{name} 2")
    assert freeze.main(["verify"]) == 2
    error = capsys.readouterr().err
    assert all(word in error for word in ("jobs/J1/ISSUE.md", "workflow_tree_sha256", "versions"))


def test_tests_runs_and_a_later_commit_do_not_refuse(made):
    root, suite = made
    freeze.main(["freeze", "--workflow-commit", "HEAD"])
    for name in ("tests/test_x.py", "runs/r/run.json"):
        (suite / name).parent.mkdir(parents=True, exist_ok=True)
        (suite / name).write_text("x\n")
    _git(root, "commit", "-qm", "empty", "--allow-empty")
    assert freeze.main(["verify"]) == 0


def test_verify_refuses_a_changed_lock_file(made, capsys):
    root, _ = made
    freeze.main(["freeze", "--workflow-commit", "HEAD"])
    (root / "uv.lock").write_text("two\n")
    assert freeze.main(["verify"]) == 2
    assert "uv_lock_sha256" in capsys.readouterr().err


@pytest.mark.parametrize("name", ["src/superclaude/a.py", "src/new.py"])
def test_uncommitted_source_refuses_the_freeze(made, capsys, name):
    root, _ = made
    (root / name).write_text("two\n")
    assert freeze.main(["freeze", "--workflow-commit", "HEAD"]) == 2
    assert "uncommitted-src" in capsys.readouterr().err
    assert not freeze.MANIFEST.exists()


def test_a_version_that_cannot_be_read_refuses_the_freeze(made, monkeypatch):
    def unreadable(name):
        raise freeze.Refused("version-unread", name)

    monkeypatch.setattr(freeze, "_version", unreadable)
    assert freeze.main(["freeze", "--workflow-commit", "HEAD"]) == 2
    assert not freeze.MANIFEST.exists()


# what `run.py` records about the freeze, and what it refuses because of it


def _frozen(commit=None):
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=run.SUITE, capture_output=True, text=True, check=True)
    commit = commit or head.stdout.strip()
    freeze.MANIFEST.write_text(json.dumps({"workflow_commit": commit, "files": {}}))
    return commit


def _changed():
    raise freeze.Refused("frozen-changed", "run.py")


@pytest.mark.usefixtures("no_workflow_copy")
@pytest.mark.parametrize("seed", [False, True])
def test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it(tmp_path, seed):
    _frozen()
    run_dir, record = job(tmp_path, seed=seed, attempt=3, parallel=2)
    started = json.loads((run_dir / "started.json").read_text())
    wanted = {"manifest_sha256": freeze.manifest_hash(), "fault": None, "live": False, "attempt": 3, "parallel": 2}
    wanted["seeded"] = seed
    assert wanted.items() <= record.items() and wanted.items() <= started.items()
    assert {"live": False, "parallel": 2, "seeded": seed}.items() <= judge.judge(run_dir).items()
    (run_dir / "run.json").unlink()
    crashed = judge.judge(run_dir)
    assert crashed["outcome"] == "BROKEN" and crashed["freeze"] == freeze.manifest_hash()
    assert (crashed["job"], crashed["arm"], crashed["live"], crashed["attempt"]) == ("J1", "B", False, 3)
    assert (crashed["parallel"], crashed["seeded"]) == (2, seed)


def test_a_job_of_a_frozen_suite_uses_the_frozen_commit(tmp_path, monkeypatch):
    commit = _frozen("f" * 40)  # no name in any checkout gives this id
    monkeypatch.setattr(freeze, "verify", lambda: None)
    given = []
    monkeypatch.setattr(run, "run_job", lambda *args, **kwargs: given.append(kwargs["workflow_commit"]) or tmp_path)
    assert run.main(["job", "--job", "J1"]) == 0 and given == [commit]


@pytest.mark.parametrize("change, args, word", [(True, [], "frozen-changed"), (False, ["--workflow-commit", "HEAD"], "another")])
def test_a_job_is_refused_on_changed_files_or_another_commit(tmp_path, monkeypatch, capsys, change, args, word):
    _frozen("f" * 40)
    monkeypatch.setattr(freeze, "verify", _changed if change else lambda: None)
    code, given = command_line(tmp_path, monkeypatch, *args)
    assert code == 2 and not given and not (tmp_path / "runs").exists()
    assert word in capsys.readouterr().err


@pytest.mark.parametrize("frozen", [False, True])
def test_the_baseline_adds_one_record_per_fault(tmp_path, monkeypatch, frozen):
    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "untidy"], "F2": ["a", "b"]})
    if frozen:
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=world.repo, capture_output=True, text=True, check=True)
        _frozen(head.stdout.strip())
        monkeypatch.setattr(freeze, "verify", lambda: None)
    assert world.main() == 0
    rows = [json.loads(line) for line in (world.runs / "results.jsonl").read_text().splitlines()]
    assert [(r["fault"], r["arm"], r["noticed"]) for r in rows] == [("F1", "A", True), ("F2", "A", False)]
    assert rows[0]["run_id"].startswith("A-") and rows[0]["run_id"].endswith("-F1")
    assert (rows[0]["clean_test_exit"], rows[0]["clean_lint_exit"], rows[0]["clean_timed_out"]) == (0, 0, [])
    assert rows[0]["timed_out"] == [] and rows[0]["freeze"] == freeze.manifest_hash()


def test_the_baseline_of_a_changed_frozen_suite_is_refused(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
    _frozen("f" * 40)
    monkeypatch.setattr(freeze, "verify", _changed)
    assert run.main(["baseline"]) == 2
    assert "frozen-changed" in capsys.readouterr().err and not list(world.base.iterdir())


@pytest.mark.parametrize(
    "test_command, prepare, custom", [("make test", "make sync-dev", False), ("true", "make sync-dev", True), ("make test", "true", True)]
)
def test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones(tmp_path, monkeypatch, test_command, prepare, custom):
    monkeypatch.setattr(run, "RUNS", tmp_path)
    seen = {key: False for key in ("noticed", "tests_noticed", "lint_noticed", "timed_out")}
    record = {
        "test_command": test_command, "lint_command": "make lint", "replay_command": "uv run --extra dev pytest",
        "prepare_command": prepare, "deselected": list(baseline.DESELECTED),
        "clean": {"test_exit": 0, "lint_exit": 0, "timed_out": []}, "faults": {"F1": seen},
    }  # fmt: skip
    run._baseline_rows(record, "stamp")
    assert json.loads((tmp_path / "results.jsonl").read_text())["custom_commands"] is custom
