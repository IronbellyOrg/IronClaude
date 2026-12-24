"""T2: the files GitHub reads agree with the branch roles file (issue 1268).

Each role value needs a ruleset file and a place in the workflow branch lists. A name in
a list that is not a role may stay; a role value that is missing fails and is named.
"""

import importlib.util
import json
import re
import sys
from pathlib import Path

import pytest
import yaml

from superclaude.cli.branch_roles import roles
from superclaude.cli.issue_watch.defaults import APPROVERS_BRANCH

_REPO = Path(__file__).resolve().parents[2]
_VALUES = sorted(set(roles(_REPO).values()))
# The safety lists. The hooks never read the roles file; this test is the only reader.
_FLOORS = (
    "src/superclaude/hooks/scripts/launch-level-pre-push.sh",
    "src/superclaude/hooks/scripts/launch-level-guard.sh",
    "src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py",
    "src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py",
    "src/superclaude/skills/sc-git-protocol/refs/safety.md",
)
_TAG = "identity-floor"
_WORKFLOWS = (
    "test.yml",
    "boundary-guard.yml",
    "contract3-generator-constraint-lint.yml",
)


def _applier():
    """scripts/apply_org_rulesets.py under a unique module name (it defines dataclasses)."""
    path = _REPO / "scripts" / "apply_org_rulesets.py"
    spec = importlib.util.spec_from_file_location("apply_org_rulesets_t2", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("value", _VALUES)
def test_every_role_value_has_its_ruleset_file(value):
    path = _REPO / ".github" / "rulesets" / f"protect-{value}.json"
    assert path.is_file(), f"missing ruleset file {path.relative_to(_REPO)} for {value}"
    body = json.loads(path.read_text(encoding="utf-8"))
    assert body["name"] == f"protect-{value}", f"{path.name}: wrong name for {value}"
    if value == roles(_REPO)["development"]:
        # The required check (issue 1736) is this branch's own rule, not a rendered one.
        body["rules"] = [
            r for r in body["rules"] if r["type"] != "required_status_checks"
        ]
    assert body == _applier().render_branch(value), (
        f"{path.name} differs from render_branch({value!r})"
    )


@pytest.mark.parametrize("name", _WORKFLOWS)
@pytest.mark.parametrize("value", _VALUES)
def test_every_role_value_is_in_the_workflow_branch_lists(name, value):
    text = (_REPO / ".github" / "workflows" / name).read_text(encoding="utf-8")
    on = yaml.safe_load(text)[True]  # the key `on` parses as True
    events = ("push", "pull_request") if name == "test.yml" else ("pull_request",)
    for event in events:
        branches = on[event]["branches"]
        assert value in branches, f"{name} {event}.branches lacks {value}: {branches}"


def _has_word(line, value):
    """`value` as a whole name: delimited by anything but letters, digits, `_` and `-`."""
    return re.search(rf"(?<![A-Za-z0-9_-]){re.escape(value)}(?![A-Za-z0-9_-])", line)


@pytest.mark.parametrize("path", _FLOORS)
def test_every_floor_file_has_tagged_lines_that_hold_every_role_value(path):
    lines = (_REPO / path).read_text(encoding="utf-8").splitlines()
    tagged = [line for line in lines if _TAG in line]
    assert tagged, f"{path} has no line tagged {_TAG}"
    for line in tagged:
        for value in _VALUES:
            assert _has_word(line, value), (
                f"{path}: a tagged line lacks {value}: {line}"
            )


def test_issue_watcher_approvers_branch_is_the_development_branch():
    assert APPROVERS_BRANCH == roles(_REPO, "development")["development"], (
        "src/superclaude/cli/issue_watch/defaults.py APPROVERS_BRANCH is not the "
        "development value"
    )
