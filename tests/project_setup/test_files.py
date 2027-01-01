"""``apply --files``: only absent files, never through a symlink, only in the checkout."""

import subprocess
import sys
import zipfile
from pathlib import Path

import pytest
import yaml

from superclaude.cli.branch_roles import roles
from superclaude.cli.project_setup import files

from .conftest import World

BRANCHES = (
    "--development",
    "integration",
    "--staging",
    "staging",
    "--release",
    "master",
)
ALL = [
    ".github/branch-roles.conf",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/workflows/pull-request-check.yml",
]


def bare():
    world = World(complete=False)
    world.files = {}
    return world


def run(cli_world, world, *extra):
    return cli_world(world, "apply", "--files", *BRANCHES, *extra)


def test_an_empty_checkout_gets_every_file_and_no_github_write(cli_world, tmp_path):
    world = bare()
    result = run(cli_world, world)
    assert result.exit_code == 0, result.output
    checkout = tmp_path / "demo"
    for rel in ALL:
        assert (checkout / rel).is_file(), rel
        if rel.endswith(".yml"):
            yaml.safe_load((checkout / rel).read_text("utf-8"))
    assert roles(str(checkout), "development")["development"] == "integration"
    assert world.writes == []
    workflow = yaml.safe_load((checkout / ALL[-1]).read_text("utf-8"))
    assert workflow["permissions"] == {"contents": "read"}
    assert "${{" not in "".join(
        s.get("run", "") for j in workflow["jobs"].values() for s in j["steps"]
    )


def test_an_existing_file_is_left_untouched(cli_world, tmp_path):
    target = tmp_path / "demo" / ALL[4]
    target.parent.mkdir(parents=True)
    target.write_text("mine", "utf-8")
    result = run(cli_world, bare())
    assert target.read_text("utf-8") == "mine" and result.exit_code == 0


@pytest.mark.parametrize(
    "reason", ["folder has files", "owner has default forms", "unreadable"]
)
def test_issue_forms_are_not_written_when_forms_may_already_apply(
    cli_world, tmp_path, reason
):
    world = bare()
    folder = tmp_path / "demo/.github/ISSUE_TEMPLATE"
    if reason == "folder has files":
        folder.mkdir(parents=True)
        (folder / "own.yml").write_text("x", "utf-8")
    elif reason == "owner has default forms":
        world.files["owner-default-forms"] = [{"name": "bug.yml"}]
    else:
        world.fail = {"/.github/contents": "HTTP 500"}
    run(cli_world, world)
    assert not (folder / "bug_report.yml").exists()
    assert not (folder / "config.yml").exists()


@pytest.mark.parametrize("link", [".github", ".github/PULL_REQUEST_TEMPLATE.md"])
def test_nothing_is_written_through_a_symlink(cli_world, tmp_path, link):
    outside = tmp_path / "outside"
    outside.mkdir()
    path = tmp_path / "demo" / link
    path.parent.mkdir(parents=True)
    path.symlink_to(outside / "nothing-here")
    run(cli_world, bare())
    assert not (outside / "nothing-here").exists()
    assert list(outside.iterdir()) == []


def test_an_invalid_branch_name_writes_nothing(cli_world, tmp_path):
    result = cli_world(
        bare(),
        "apply",
        "--files",
        "--development",
        "a b",
        "--staging",
        "s",
        "--release",
        "r",
    )
    assert result.exit_code == 2, result.output
    assert not (tmp_path / "demo/.github").exists()


def test_every_template_is_packaged_data():
    for name in ("bug_report.yml", "feature_request.yml", "config.yml",
                 "PULL_REQUEST_TEMPLATE.md", "pull-request-check.yml"):  # fmt: skip
        assert files.template(name).strip(), name


def test_no_shipped_template_names_this_project_or_an_unpinned_action():
    for path in Path(files.__file__).with_name("templates").iterdir():
        text = path.read_text("utf-8")
        assert "ironclaude" not in text.lower() and "ironbelly" not in text.lower(), (
            path
        )
        for line in text.splitlines():
            if "uses:" in line:
                assert len(line.split("@")[1].split()[0]) == 40, line


_FROM_WHEEL = """
import sys
from click.testing import CliRunner
import superclaude
from superclaude.cli.issue_watch.runner import CommandResult
from superclaude.cli.project_setup import cli

assert superclaude.__file__.startswith(sys.argv[1]), superclaude.__file__

class Fake:
    def run(self, argv, timeout, *, cwd=None):
        if argv[0] == "git":
            return CommandResult(tuple(argv), 0, "git@github.com:IronbellyOrg/demo.git", "", False, None, 0.0)
        return CommandResult(tuple(argv), 1, "", "HTTP 404: Not Found", False, None, 0.0)

cli._runner = Fake
result = CliRunner().invoke(cli.project_setup_group, ["apply", "--files", "--development", "main"])
print(result.output)
sys.exit(result.exit_code)
"""


def test_apply_files_works_from_a_built_wheel(tmp_path):
    root = Path(__file__).resolve().parents[2]
    dist, unpacked, checkout = (
        tmp_path / "dist",
        tmp_path / "unpacked",
        tmp_path / "empty",
    )
    built = subprocess.run(
        ["uv", "build", "--wheel", "--out-dir", str(dist), str(root)],
        capture_output=True, text=True, timeout=600,
    )  # fmt: skip
    assert built.returncode == 0, built.stderr
    with zipfile.ZipFile(next(dist.glob("*.whl"))) as wheel:
        names = wheel.namelist()
        for name in ("bug_report.yml", "feature_request.yml", "config.yml",
                     "PULL_REQUEST_TEMPLATE.md", "pull-request-check.yml"):  # fmt: skip
            assert f"superclaude/cli/project_setup/templates/{name}" in names, name
        wheel.extractall(unpacked)
    (checkout / ".git").mkdir(parents=True)
    ran = subprocess.run(
        [sys.executable, "-c", _FROM_WHEEL, str(unpacked)],
        cwd=checkout, env={"PYTHONPATH": str(unpacked), "PATH": "/usr/bin:/bin"},
        capture_output=True, text=True, timeout=300,
    )  # fmt: skip
    assert ran.returncode == 0, ran.stdout + ran.stderr
    assert (checkout / ".github/ISSUE_TEMPLATE/bug_report.yml").is_file()
    assert (checkout / ".github/workflows/pull-request-check.yml").is_file()
