"""branches.py: roles resolve from the identity file, the config map or a ruling, never the live default branch."""

import json
import sys
from pathlib import Path

import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
from lib import branches  # noqa: E402

IDENT = branches.parse_identity_file(
    json.dumps(
        {"branch_roles": {"daily": "dev-line", "release": "ship-line", "other": "x"}}
    ),
    "abc123",
)


def test_identity_file_resolves_first_and_keeps_its_source():
    got = branches.resolve("WEB", "daily", IDENT, None, [])
    assert got == branches.Resolved("WEB", "daily", "dev-line", "identity-file@abc123")
    assert "other" not in IDENT["roles"]  # only the three role words are kept


def test_config_map_resolves_when_there_is_no_identity_file():
    got = branches.resolve("WEB", "daily", None, {"daily": "cfg-line"}, [])
    assert got == branches.Resolved("WEB", "daily", "cfg-line", "config")


def test_a_config_map_is_refused_once_an_identity_file_exists():
    with pytest.raises(branches.BranchError) as ei:
        branches.resolve("WEB", "daily", IDENT, {"daily": "cfg-line"}, [])
    assert ei.value.code == "E-ITER-CONFIG-INVALID"
    # the identity file alone, and an empty map beside it, are fine
    assert branches.resolve("WEB", "release", IDENT, {}, []).name == "ship-line"


def test_ruling_resolves_last_and_the_last_row_wins():
    rulings = [
        {"id": "r1", "kind": "branch-role", "key": "WEB:staging", "value": "first"},
        {"id": "r2", "kind": "branch-role", "key": "WEB:staging", "value": "second"},
        {
            "id": "r3",
            "kind": "branch-role",
            "key": "DOCS:staging",
            "value": "elsewhere",
        },
        {"id": "r4", "kind": "note", "key": "WEB:staging", "value": "ignored"},
    ]
    got = branches.resolve("WEB", "staging", None, None, rulings)
    assert got == branches.Resolved("WEB", "staging", "second", "ruling:r2")
    # the identity file outranks a ruling for a role it holds
    assert branches.resolve(
        "WEB",
        "daily",
        IDENT,
        None,
        [{"id": "r9", "kind": "branch-role", "key": "WEB:daily", "value": "x"}],
    ).source.startswith("identity-file")


def test_a_role_never_comes_from_the_live_default_branch():
    got = branches.resolve("WEB", "daily", None, None, [], default_branch="trunk")
    assert isinstance(got, branches.Unresolved)
    assert got.default_branch == "trunk"
    assert not hasattr(got, "name")
    # a role the identity file does not hold is not filled from the default branch either
    got = branches.resolve("WEB", "staging", IDENT, None, [], default_branch="trunk")
    assert isinstance(got, branches.Unresolved)


def test_unresolved_role_is_the_wait_with_the_default_branch_as_a_fact_only():
    got = branches.resolve("WEB", "daily", None, None, [], default_branch="trunk")
    assert got.code == "E-ITER-ROLE-UNRESOLVED" and got.exit_code == 5
    text = got.wait_text()
    assert "live default branch is <<trunk>>" in text and "a fact, not a role" in text
    assert text.splitlines()[-1].startswith("DECISION NEEDED:")
    assert (
        "default branch"
        not in branches.resolve("WEB", "daily", None, None, []).wait_text()
    )


def test_resolve_all_groups_the_waits():
    repos = [{"key": "WEB", "branches": {"daily": "a"}}, {"key": "DOCS"}]
    done, waits = branches.resolve_all(repos, ("daily",), {}, [], {"DOCS": "main-ish"})
    assert [d.repo_key for d in done] == ["WEB"] and [w.repo_key for w in waits] == [
        "DOCS"
    ]
    assert waits[0].default_branch == "main-ish"


def test_identity_file_text_and_roles_are_checked():
    for bad in (
        "not json",
        "[]",
        json.dumps({"x": 1}),
        json.dumps({"branch_roles": []}),
    ):
        with pytest.raises(branches.BranchError):
            branches.parse_identity_file(bad, "c")
    with pytest.raises(branches.BranchError):
        branches.resolve("WEB", "main", None, None, [])
