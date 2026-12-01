"""One test over every tool: each gh call is read only, names its repository, and writes nothing.

Every module of the package ``superclaude.cli.estimate`` that runs ``gh`` needs a
driver below. The driver runs the module through a recorded-response harness whose
``check_gh_args`` validates the argument list of each call at run time. A new tool
that calls gh and has no driver fails ``test_every_gh_tool_has_a_driver`` by name.
An empty scan fails ``test_the_scan_covers_at_least_one_source_file``.
"""

import re
from pathlib import Path

import pytest

from superclaude.cli.estimate import visibility
from tests.estimate.conftest import GhHarness, check_gh_args

REPO_ROOT = Path(__file__).resolve().parents[2]
TOOLS = REPO_ROOT / "src" / "superclaude" / "cli" / "estimate"
SKIP = {"__init__.py", "conftest.py"}


def tool_files():
    return sorted(
        p
        for p in TOOLS.glob("*.py")
        if p.name not in SKIP and not p.name.startswith("test_")
    )


def drive_visibility(_):
    gh = GhHarness().add(
        "repos/IronbellyOrg/x", payload={"visibility": "public", "archived": False}
    )
    visibility.classify("IronbellyOrg/x", gh)
    return gh


def drive_survey(_):
    from tests.estimate.test_survey import drive_survey as drive

    return drive()


def drive_acquire(_):
    from tests.estimate.test_acquire import drive_acquire as drive

    return drive()


def drive_collect(_):
    from tests.estimate.test_collect import drive_collect as drive

    return drive()


# Later tasks add their module here.
DRIVERS = {
    "visibility": drive_visibility,
    "survey": drive_survey,
    "acquire": drive_acquire,
    "collect": drive_collect,
}


def uses_gh(path):
    return bool(re.search(r'"gh"', path.read_text(encoding="utf-8")))


GOOD = [
    ["gh", "repo", "list", "IronbellyOrg", "--limit", "200", "--json", "nameWithOwner"],
    ["gh", "api", "repos/IronbellyOrg/IronClaude", "--method", "GET"],
    [
        "gh",
        "api",
        "repos/IronbellyOrg/IronClaude/pulls/1/files",
        "--method",
        "GET",
        "-f",
        "page=2",
    ],
    [
        "gh",
        "api",
        "graphql",
        "-f",
        'query=query { repository(owner: "IronbellyOrg", name: "IronClaude") { id } }',
    ],
    [
        "gh",
        "search",
        "issues",
        "sc:issue:claim",
        "--match",
        "comments",
        "--repo",
        "IronbellyOrg/IronClaude",
    ],
    ["gh", "pr", "view", "5", "--repo", "IronbellyOrg/IronClaude", "--json", "files"],
]

BAD = [
    ["gh", "issue", "comment", "1", "--repo", "IronbellyOrg/IronClaude", "--body", "x"],
    ["gh", "issue", "edit", "1", "--repo", "IronbellyOrg/IronClaude"],
    ["gh", "pr", "create", "--repo", "IronbellyOrg/IronClaude"],
    ["gh", "pr", "view", "5", "--json", "files"],
    ["gh", "api", "repos/IronbellyOrg/IronClaude"],
    ["gh", "api", "repos/IronbellyOrg/IronClaude", "-X", "POST"],
    [
        "gh",
        "api",
        "repos/IronbellyOrg/IronClaude/issues/1/comments",
        "--method",
        "POST",
    ],
    ["gh", "api", "repos/SuperClaude-Org/SuperClaude_Framework", "--method", "GET"],
    ["gh", "api", "graphql", "-f", "query=mutation { addComment { id } }"],
    ["gh", "api", "graphql", "-f", "query=query { viewer { login } }"],
    [
        "gh",
        "api",
        "search/issues",
        "--method",
        "GET",
        "-f",
        "q=claim repo:IronbellyOrg/IronClaude",
    ],
    ["gh", "search", "issues", "sc:issue:claim", "--match", "comments"],
    ["gh", "repo", "list", "SuperClaude-Org"],
    ["gh", "label", "create", "x"],
    ["git", "push"],
]


@pytest.mark.parametrize("args", GOOD)
def test_validator_accepts_read_only_calls(args):
    check_gh_args(args)


@pytest.mark.parametrize("args", BAD)
def test_validator_rejects_writes_and_unnamed_repositories(args):
    with pytest.raises(AssertionError):
        check_gh_args(args)


def test_the_scan_covers_at_least_one_source_file():
    assert tool_files(), f"no source file found to scan under {TOOLS}"
    assert {"survey", "acquire", "visibility"} <= {p.stem for p in tool_files()}


def test_every_gh_tool_has_a_driver():
    assert tool_files(), f"no source file found to scan under {TOOLS}"
    missing = [p.stem for p in tool_files() if uses_gh(p) and p.stem not in DRIVERS]
    assert not missing, (
        f"tools that call gh without a driver in test_gh_calls.py: {missing}"
    )


def test_no_tool_names_a_write_subcommand_or_a_mutation():
    assert tool_files(), f"no source file found to scan under {TOOLS}"
    pattern = re.compile(
        r'"(issue|pr)"\s*,\s*"(comment|edit|create|close|reopen|merge|review)"|mutation',
        re.I,
    )
    bad = [
        p.name for p in tool_files() if pattern.search(p.read_text(encoding="utf-8"))
    ]
    assert not bad, f"write subcommand or mutation in: {bad}"


@pytest.mark.parametrize("name", sorted(DRIVERS))
def test_every_gh_call_of_each_tool_is_validated_at_run_time(name):
    # The harness raises AssertionError on the first call that breaks a rule.
    gh = DRIVERS[name](None)
    assert gh.calls, f"{name} made no gh call through the harness"
    assert any(c[0] == "gh" for c in gh.calls)
