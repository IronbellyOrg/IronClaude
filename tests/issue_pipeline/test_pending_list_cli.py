"""Issue 770: the read-only ``issue-pipeline pending-list`` verb.

The verb loads the real watcher configuration file, reads a real ``dispatch.json``, real
adoption rows and real worktree folders, and prints one closed JSON line. Nothing here is
faked except the home directory.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import approval_record
from superclaude.cli.issue_pipeline import cli as cli_mod
from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
from superclaude.cli.issue_watch import notice, record
from tests.issue_pipeline.test_discover import (
    ROW_TIME,
    World,
    _epoch,
    _settle,
    _stamp_claim_files,
    entry,
    prompt,
    put,
    store,
    tree_snapshot,
    writers_forbidden,
)
from tests.issue_watch.conftest import PROJECT_ID

REPO = "IronbellyOrg/IronClaude"
SECRET = "SECRET-FILE-TEXT-77c1"

TOP_KEYS = {"schema", "repo", "unadopted", "report", "files", "counts"}
ROW_KEYS = {
    "unadopted": {
        "issue",
        "stage",
        "approval_event_id",
        "claimed_at",
        "level_source",
        "ready",
    },
    "report": {"issue", "word"},
    "files": {"issue", "kind", "worktree", "size", "copies"},
    "adopted": {
        "issue",
        "stage",
        "state",
        "updated_at",
        "claimed_at",
        "level_source",
    },
    "governed": {"issue", "level", "claimed_at", "level_source"},
}
# the two extra keys belong to the word ``approval-cancelled`` only (issue 775)
CANCELLED_KEYS = ROW_KEYS["report"] | {"approval_event_id", "noted_at"}


def report_rows_have_the_closed_shape(out: dict) -> None:
    for row in out["report"]:
        cancelled = row["word"] == "approval-cancelled"
        assert set(row) == (CANCELLED_KEYS if cancelled else ROW_KEYS["report"])


@pytest.fixture
def world(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> World:
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    return World(tmp_path)


def write_config(world: World, **extra: object) -> Path:
    path = world.root.parent / "issue-watch.json"
    raw = {
        "schema_version": 1,
        "project_id": PROJECT_ID,
        "worktree": str(world.root.parent / "worktree"),
        "approvers_file": str(world.root.parent / "no-such-approvers-file"),
        "state_dir": str(world.state),
        **extra,
    }
    path.write_text(json.dumps(raw))
    return path


def run(world: World, *args: str, config: bool = True):
    argv = [
        "pending-list",
        "--approvals-dir",
        str(world.approvals),
        "--worktrees-root",
        str(world.root),
    ]
    if config:
        argv += ["--config", str(write_config(world))]
    return CliRunner().invoke(issue_pipeline_group, [*argv, *args])


def populate(world: World) -> None:
    """One claim of each kind: unadopted, adopted, governed and a report row."""
    approval_record.adopt_create(
        world.approvals, 2, "plan", ROW_TIME, repo="IronbellyOrg/IronClaude"
    )
    store(
        world,
        entry(1, launch_prompt=prompt(1, "none", "plan")),
        entry(2, launch_prompt=prompt(2, "none", "plan")),
        entry(3, launch_prompt=prompt(3, "full", "plan")),
        entry(4),
    )
    put(world, "issue-1", 1, "result.md", SECRET)
    put(world, "issue-1", 1, "stage.md", SECRET)


def test_the_verb_is_listed_in_the_group_help_as_read_only() -> None:
    top = CliRunner().invoke(issue_pipeline_group, ["--help"])
    assert top.exit_code == 0 and "pending-list" in top.output
    result = CliRunner().invoke(issue_pipeline_group, ["pending-list", "--help"])
    assert result.exit_code == 0
    for flag in ("--approvals-dir", "--worktrees-root", "--repo", "--config", "--all"):
        assert flag in result.output
    assert "read-only" in result.output.lower()


def test_a_listing_prints_one_closed_json_line_with_unadopted_report_and_files(world):
    populate(world)
    result = run(world)
    assert result.exit_code == 0, result.output
    assert result.output.count("\n") == 1 and result.output.endswith("\n")
    out = json.loads(result.output)
    assert set(out) == TOP_KEYS
    assert out["schema"] == "sc-pending-list/v1" and out["repo"] == REPO
    assert [r["issue"] for r in out["unadopted"]] == [1]
    assert out["report"] == [{"issue": 4, "word": "level-unknown"}]
    report_rows_have_the_closed_shape(out)
    assert [(r["issue"], r["kind"], r["copies"]) for r in out["files"]] == [
        (1, "result", 1),
        (1, "stage", 1),
    ]
    assert out["counts"] == {
        "claimed": 4,
        "unadopted": 1,
        "adopted": 1,
        "governed": 1,
        "report": 1,
        "files": 2,
    }
    assert result.output == json.dumps(out, sort_keys=True) + "\n"


def test_a_successful_read_exits_zero_even_when_report_is_not_empty(world):
    store(world, entry(4))
    result = run(world)
    assert result.exit_code == 0
    assert json.loads(result.output)["counts"]["report"] == 1


def test_the_all_flag_adds_the_adopted_and_governed_arrays(world):
    populate(world)
    out = json.loads(run(world, "--all").output)
    assert set(out) == TOP_KEYS | {"adopted", "governed"}
    assert [r["issue"] for r in out["adopted"]] == [2]
    assert [r["issue"] for r in out["governed"]] == [3]
    plain = json.loads(run(world).output)
    assert plain["counts"] == out["counts"]
    assert "adopted" not in plain and "governed" not in plain


def test_the_output_holds_only_closed_keys_and_no_issue_or_file_text(world):
    populate(world)
    result = run(world, "--all")
    out = json.loads(result.output)
    assert SECRET not in result.output
    for name, keys in ROW_KEYS.items():
        for row in out[name]:
            assert set(row) == keys, (name, row)
    assert "approved" not in result.output.lower().replace("approval_event_id", "")


@pytest.mark.parametrize(
    ("fault", "word"),
    [
        ("bad-repo", "bad-repo"),
        ("repo-mismatch", "repo-mismatch"),
        ("store-missing", "store_missing"),
        ("store-invalid", "store_invalid"),
        ("approvals-missing", "approvals-dir-missing"),
        ("root-missing", "worktrees-root-missing"),
    ],
)
def test_each_closed_refusal_prints_its_word_and_exits_one(
    world, tmp_path, fault, word
):
    if fault != "store-missing":
        store(world, entry(1, launch_prompt=prompt(1, "none", "plan")))
    args: list[str] = []
    argv = [
        "pending-list",
        "--approvals-dir",
        str(world.approvals),
        "--worktrees-root",
        str(world.root),
        "--config",
        str(write_config(world)),
    ]
    if fault == "bad-repo":
        args = ["--repo", "not a repo"]
    elif fault == "repo-mismatch":
        args = ["--repo", "Other/Repo"]
    elif fault == "store-invalid":
        (world.state / record.STORE_FILE).write_text("{bad")
    elif fault == "approvals-missing":
        argv[2] = str(tmp_path / "typo")
    elif fault == "root-missing":
        argv[4] = str(tmp_path / "typo")
    result = CliRunner().invoke(issue_pipeline_group, [*argv, *args])
    assert result.exit_code == 1
    assert result.output == f"refused:{word}\n"


def test_a_symlink_in_an_ancestor_of_the_worktrees_root_is_refused_by_the_verb(
    world, tmp_path
):
    store(world, entry(1, launch_prompt=prompt(1, "none", "plan")))
    (tmp_path / "real-parent" / "wts").mkdir(parents=True)
    (tmp_path / "link-parent").symlink_to(tmp_path / "real-parent")
    result = CliRunner().invoke(
        issue_pipeline_group,
        [
            "pending-list",
            "--approvals-dir",
            str(world.approvals),
            "--worktrees-root",
            str(tmp_path / "link-parent" / "wts"),
            "--config",
            str(write_config(world)),
        ],
    )
    assert result.exit_code == 1
    assert result.output == "refused:worktrees-root-missing\n"


def test_a_repo_that_equals_the_configs_in_any_case_is_accepted(world):
    store(world, entry(1, launch_prompt=prompt(1, "none", "plan")))
    result = run(world, "--repo", REPO.upper())
    assert result.exit_code == 0
    assert json.loads(result.output)["repo"] == REPO


def test_a_configuration_error_exits_two_with_its_word(world):
    result = run(world, config=False)  # no --config and an empty home: no default file
    assert result.exit_code == 2
    assert result.output == "refused:config_invalid\n"
    bad = world.root.parent / "bad.json"
    bad.write_text("[]")
    result = CliRunner().invoke(
        issue_pipeline_group,
        [
            "pending-list",
            "--approvals-dir",
            str(world.approvals),
            "--worktrees-root",
            str(world.root),
            "--config",
            str(bad),
        ],
    )
    assert result.exit_code == 2 and result.output == "refused:config_invalid\n"


def test_a_missing_required_option_is_a_usage_error(world):
    base = ["pending-list", "--approvals-dir", str(world.approvals)]
    result = CliRunner().invoke(issue_pipeline_group, base)
    assert result.exit_code == 2 and "--worktrees-root" in result.output
    result = CliRunner().invoke(
        issue_pipeline_group, ["pending-list", "--worktrees-root", str(world.root)]
    )
    assert result.exit_code == 2 and "--approvals-dir" in result.output


def test_the_per_repository_config_is_found_from_the_repo_option(world, tmp_path):
    store(world, entry(1, launch_prompt=prompt(1, "none", "plan")))
    folder = tmp_path / "home" / ".config" / "superclaude" / "issue-watch.d"
    folder.mkdir(parents=True)
    path = write_config(world, repo=REPO)
    (folder / "ironclaude.json").write_text(path.read_text())
    result = CliRunner().invoke(
        issue_pipeline_group,
        [
            "pending-list",
            "--approvals-dir",
            str(world.approvals),
            "--worktrees-root",
            str(world.root),
            "--repo",
            REPO,
        ],
    )
    assert result.exit_code == 0, result.output
    assert [r["issue"] for r in json.loads(result.output)["unadopted"]] == [1]


def test_the_loader_returns_the_state_dir_and_repo_and_never_reads_approvers(world):
    path = write_config(world, repo="IronbellyGroup/Repo")
    before = tree_snapshot(world.state, world.root.parent / "issue-watch.json")
    assert cli_mod._load_pending_inputs(path) == (world.state, "IronbellyGroup/Repo")
    assert tree_snapshot(world.state, path) == before
    assert not (world.root.parent / "no-such-approvers-file").exists()


def test_the_verb_is_read_only_through_the_real_cli(world, tmp_path, monkeypatch):
    launch_elsewhere = tmp_path / "launch-elsewhere"
    steps = launch_elsewhere / ".dev" / "issues" / "10"
    steps.mkdir(parents=True)
    (steps / "issue-summary.md").write_text("s")
    (steps / "next-steps.md").write_text("Stage: spec\nLevel: none\n")
    approval_record.adopt_create(
        world.approvals, 11, "plan", ROW_TIME, repo="IronbellyOrg/IronClaude"
    )
    (world.approvals / "adoption-12-plan.json").write_text("junk")
    cwd9 = world.cwd(9, steps="Stage: plan\nLevel: none\n")
    # issue 1626: a settled round whose claim files are newer is listed unadopted, read-only
    cwd14 = world.cwd(14, steps="Stage: plan\nLevel: none\n")
    _settle(world, 14, "plan", ROW_TIME)
    newer = (_epoch(ROW_TIME) + 2) * 10**9
    _stamp_claim_files(world, 14, newer, newer)
    store(
        world,
        entry(9, launch_cwd=cwd9),
        entry(10, launch_cwd=str(launch_elsewhere)),
        entry(11, launch_prompt=prompt(11, "none", "plan")),
        entry(12, launch_prompt=prompt(12, "none", "plan")),
        entry(13, launch_prompt=prompt(13, "worktree", "plan")),
        entry(14, launch_prompt=prompt(14, "none", "plan"), launch_cwd=cwd14),
    )
    put(world, "issue-9", 9, "result.md")
    put(world, "issue-10", 10, "stage.md")
    config = write_config(world)  # written before the snapshot, so it is part of it
    roots = (world.state, world.approvals, world.root, launch_elsewhere, config)
    before = tree_snapshot(*roots)
    with writers_forbidden(monkeypatch) as attempts:
        result = CliRunner().invoke(
            issue_pipeline_group,
            [
                "pending-list",
                "--approvals-dir",
                str(world.approvals),
                "--worktrees-root",
                str(world.root),
                "--config",
                str(config),
                "--all",
            ],
        )
    assert attempts == []
    assert result.exit_code == 0, result.output
    assert tree_snapshot(*roots) == before
    out = json.loads(result.output)
    assert out["counts"]["claimed"] == 6 and out["counts"]["files"] == 2
    assert 14 in [
        r["issue"] for r in out["unadopted"]
    ]  # the settled pair, read as a re-claim


def test_a_settled_pair_is_listed_unadopted_with_newer_claim_files_and_adopted_with_older(
    world,
):
    cwd1 = world.cwd(1, steps="Stage: plan\nLevel: none\n")
    cwd2 = world.cwd(2, steps="Stage: plan\nLevel: none\n")
    _settle(world, 1, "plan", ROW_TIME)
    _settle(world, 2, "plan", ROW_TIME)
    newer = (_epoch(ROW_TIME) + 2) * 10**9
    older = (_epoch(ROW_TIME) - 60) * 10**9
    _stamp_claim_files(world, 1, newer, newer)
    _stamp_claim_files(world, 2, older, older)
    store(
        world,
        entry(1, launch_prompt=prompt(1, "none", "plan"), launch_cwd=cwd1),
        entry(2, launch_prompt=prompt(2, "none", "plan"), launch_cwd=cwd2),
    )
    out = json.loads(run(world).output)
    assert [(r["issue"], r["stage"], r["ready"]) for r in out["unadopted"]] == [
        (1, "plan", True)
    ]
    assert set(out["unadopted"][0]) == ROW_KEYS["unadopted"]
    assert out["counts"]["unadopted"] == 1 and out["counts"]["adopted"] == 1
    # with --all the older pair is still listed under adopted, with state settled
    full = json.loads(run(world, "--all").output)
    assert [(r["issue"], r["state"]) for r in full["adopted"]] == [(2, "settled")]
    assert set(full["adopted"][0]) == ROW_KEYS["adopted"]
    assert full["counts"] == out["counts"]


def test_a_cancelled_approval_note_prints_a_report_row_and_exits_zero__i775(world):
    populate(world)
    # the verb reads the real clock, so the note is written at the real time
    noted = datetime.now(timezone.utc).replace(microsecond=0)
    assert notice.remember_cancelled(world.state, 7, 42, noted)
    result = run(world)
    assert result.exit_code == 0, result.output
    out = json.loads(result.output)
    report_rows_have_the_closed_shape(out)
    assert out["report"] == [
        {"issue": 4, "word": "level-unknown"},
        {
            "issue": 7,
            "word": "approval-cancelled",
            "approval_event_id": 42,
            "noted_at": noted.strftime("%Y-%m-%dT%H:%M:%SZ"),
        },
    ]
    assert out["counts"]["report"] == 2
    assert "last_seen" not in result.output
    help_text = CliRunner().invoke(issue_pipeline_group, ["pending-list", "--help"])
    assert "approval-cancelled" in help_text.output


def test_a_worktrees_root_that_cannot_be_listed_is_a_closed_refusal(world, monkeypatch):
    """C-0539: no traceback from the folder scan."""
    from superclaude.cli.issue_pipeline import discover

    store(world, entry(1, launch_prompt=prompt(1, "none", "plan")))
    real = discover.os.listdir

    def refused(path):
        if str(path) == str(world.root):
            raise PermissionError("injected")
        return real(path)

    monkeypatch.setattr(discover.os, "listdir", refused)
    result = CliRunner().invoke(
        issue_pipeline_group,
        [
            "pending-list",
            "--approvals-dir",
            str(world.approvals),
            "--worktrees-root",
            str(world.root),
            "--config",
            str(write_config(world)),
        ],
    )
    assert result.exit_code == 1
    assert result.output == "refused:worktrees-root-missing\n"
