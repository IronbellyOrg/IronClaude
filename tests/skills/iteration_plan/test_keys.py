"""keys.py: display keys and canonical identities (design section 7 "Identity")."""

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
from lib import keys  # noqa: E402

REPOS = [
    {"key": "WEB", "repo": "sample-org/web", "node_id": "R_web"},
    {"key": "DOCS", "repo": "sample-org/docs", "node_id": "R_docs"},
]


def row(key, node, number, issue_node="I_x"):
    return {
        "key": key,
        "repo_node_id": node,
        "number": number,
        "issue_node_id": issue_node,
    }


def table(*rows):
    return keys.KeyTable(REPOS, list(rows))


def test_same_number_in_two_repositories_resolves_to_two_targets():
    t = table(row("WEB-12", "R_web", 12, "I_1"), row("DOCS-12", "R_docs", 12, "I_2"))
    a, b = t.resolve("WEB-12"), t.resolve("DOCS-12")
    assert a != b and a.canonical == "R_web#12" and b.canonical == "R_docs#12"
    assert t.api_target(a) == ("sample-org/web", 12)
    assert t.api_target(b) == ("sample-org/docs", 12)
    assert t.key_of(a) == "WEB-12"


def test_a_key_never_resolves_against_another_repository():
    # the node id of the row belongs to the docs repository but the key says WEB
    with pytest.raises(keys.KeysError, match="different repository"):
        table(row("WEB-12", "R_docs", 12))
    with pytest.raises(keys.KeysError, match="different repository"):
        table(row("DOCS-7", "R_web", 7))
    with pytest.raises(keys.KeysError, match="no configured repository"):
        table(row("WEB-12", "R_other", 12))
    # beside the passing case
    assert table(row("WEB-12", "R_web", 12)).resolve("WEB-12").repo_node_id == "R_web"


def test_a_bare_number_is_refused():
    for bad in ("12", "#12", "20013", "WEB-012", "WEB-0", "web-12", "WEB12", "", None):
        with pytest.raises(keys.KeysError):
            keys.parse_key(bad)
    t = table(row("WEB-12", "R_web", 12))
    for bad in ("12", "12 ", "WEB-13"):
        with pytest.raises(keys.KeysError):
            t.resolve(bad)
    assert keys.parse_key("WEB-12") == ("WEB", 12)
    assert keys.format_key("WEB", 12) == "WEB-12"
    for bad_args in (("web", 1), ("WEB", 0), ("WEB", True), ("WEB", "1")):
        with pytest.raises(keys.KeysError):
            keys.format_key(*bad_args)


def test_a_display_key_never_selects_an_api_target():
    t = table(row("WEB-12", "R_web", 12))
    # the only way to a target is through an identity, whose repository comes from the node id
    assert not any(n for n in dir(t) if "target" in n and n != "api_target")
    with pytest.raises((keys.KeysError, AttributeError)):
        t.api_target("WEB-12")  # a key text is not an identity
    forged = keys.Identity(
        "R_docs", 12
    )  # same number, other repository: the target follows the node id, not the number
    assert t.api_target(forged) == ("sample-org/docs", 12)
    with pytest.raises(keys.KeysError):
        t.api_target(keys.Identity("R_missing", 12))


def test_consistency_rules_of_the_table():
    with pytest.raises(keys.KeysError, match="share one node id"):
        keys.KeyTable(
            REPOS + [{"key": "WEB2", "repo": "sample-org/web2", "node_id": "R_web"}], []
        )
    with pytest.raises(keys.KeysError, match="maps to two issues"):
        table(row("WEB-12", "R_web", 12, "I_1"), row("WEB-12", "R_web", 12, "I_2"))
    with pytest.raises(keys.KeysError, match="unknown repository key"):
        table(row("NOPE-1", "R_web", 1))
    with pytest.raises(keys.KeysError, match="number in the key"):
        table(row("WEB-12", "R_web", 13))
    assert table(row("WEB-12", "R_web", 12), row("WEB-3", "R_web", 3)).keys() == [
        "WEB-3",
        "WEB-12",
    ]
