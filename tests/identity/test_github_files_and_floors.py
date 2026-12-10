"""T2: the files GitHub reads agree with the branch roles file (issue 1268).

Each role value needs a ruleset file and a place in the workflow branch lists. A name in
a list that is not a role may stay; a role value that is missing fails and is named.
"""

import importlib.util
import json
import sys
from pathlib import Path

import pytest
import yaml

from superclaude.cli.branch_roles import roles

_REPO = Path(__file__).resolve().parents[2]
_VALUES = sorted(set(roles(_REPO).values()))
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
