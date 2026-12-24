"""Rendering, branch set, digest and comparison (pure functions, no process)."""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

RULES = Path(__file__).resolve().parents[2] / ".github" / "rulesets"


def parsed(name):
    return json.loads((RULES / name).read_text(encoding="utf-8"))


def test_branch_bodies_equal_the_files(orr):
    assert orr.render_branch("master") == parsed("protect-master.json")
    # Only this repository's file requires a check (issue 1736); the renderer serves other repos.
    integration = parsed("protect-integration.json")
    integration["rules"] = [
        r for r in integration["rules"] if r["type"] != "required_status_checks"
    ]
    assert orr.render_branch("integration") == integration


def test_tag_body_equals_the_file_and_has_the_update_rule(orr):
    body = orr.render_tags()
    assert body == parsed("protect-release-tags.json")
    types = {rule["type"] for rule in body["rules"]}
    assert types == {"deletion", "non_fast_forward", "update"}


def test_other_branch_changes_only_name_and_ref(orr):
    body = orr.render_branch("main")
    expected = parsed("protect-master.json")
    expected["name"] = "protect-main"
    expected["conditions"]["ref_name"]["include"] = ["refs/heads/main"]
    assert body == expected


@pytest.mark.parametrize(
    "bad", ["", "feat/*", "a~b", "refs/heads/x", "~DEFAULT_BRANCH"]
)
def test_bad_branch_names_raise(orr, bad):
    with pytest.raises(ValueError):
        orr.render_branch(bad)


def test_no_body_holds_the_default_branch_placeholder(orr):
    bodies = orr.plan_bodies(["main", "master", "integration"])
    assert "~DEFAULT_BRANCH" not in json.dumps(bodies)


def test_render_returns_a_fresh_copy(orr):
    first = orr.render_branch("master")
    first["rules"].clear()
    assert orr.render_branch("master")["rules"]


@pytest.mark.parametrize(
    ("default", "existing", "expected"),
    [
        ("master", {"master"}, ["master"]),
        ("main", {"master"}, ["master", "main"]),
        ("integration", {"integration", "master"}, ["integration", "master"]),
        ("main", {"integration", "master"}, ["integration", "master", "main"]),
        (
            "integration",
            {"integration", "staging", "master"},
            ["integration", "staging", "master"],
        ),
        ("main", {"staging", "master"}, ["staging", "master", "main"]),
    ],
)
def test_branch_set(orr, default, existing, expected):
    got = orr.branch_set(default, existing)
    assert got == expected
    assert len(got) == len(set(got))


def test_branch_set_refuses_an_empty_default(orr):
    with pytest.raises(ValueError):
        orr.branch_set("", {"master"})


def test_plan_bodies_order(orr):
    names = [b["name"] for b in orr.plan_bodies(["main", "master", "integration"])]
    assert names == [
        "protect-release-tags",
        "protect-integration",
        "protect-master",
        "protect-main",
    ]


def test_plan_bodies_puts_the_staging_branch_between_development_and_release(orr):
    names = [
        b["name"] for b in orr.plan_bodies(["master", "staging", "integration", "main"])
    ]
    assert names == [
        "protect-release-tags",
        "protect-integration",
        "protect-staging",
        "protect-master",
        "protect-main",
    ]


def test_plan_bodies_does_not_repeat_a_branch(orr):
    names = [b["name"] for b in orr.plan_bodies(["master", "master"])]
    assert names == ["protect-release-tags", "protect-master"]


def test_digest_is_stable_and_sensitive(orr):
    bodies = orr.plan_bodies(["master", "integration"])
    assert orr.payload_digest(bodies) == orr.payload_digest(copy.deepcopy(bodies))
    changed = copy.deepcopy(bodies)
    changed[1]["enforcement"] = "evaluate"
    assert orr.payload_digest(changed) != orr.payload_digest(bodies)
    assert orr.payload_digest(list(reversed(bodies))) != orr.payload_digest(bodies)


SERVER = {
    "id": 7,
    "source": "acme-one",
    "source_type": "Repository",
    "node_id": "RRS_x",
    "created_at": "2026-01-01T00:00:00Z",
    "updated_at": "2026-01-02T00:00:00Z",
    "current_user_can_bypass": "never",
    "_links": {"self": {"href": "https://example.invalid"}},
}


def test_compare_equal_and_server_keys_ignored(orr):
    body = orr.render_branch("master")
    assert orr.compare_bodies(body, copy.deepcopy(body)) == []
    assert orr.compare_bodies(body, {**copy.deepcopy(body), **SERVER}) == []


def test_compare_ignores_rule_and_actor_order(orr):
    body = orr.render_branch("master")
    remote = copy.deepcopy(body)
    remote["rules"].reverse()
    remote["bypass_actors"].reverse()
    assert orr.compare_bodies(body, remote) == []


def _diff(orr, mutate):
    body = orr.render_branch("master")
    remote = copy.deepcopy(body)
    mutate(remote)
    return "\n".join(orr.compare_bodies(body, remote))


def test_compare_names_each_kind_of_difference(orr):
    extra_rule = _diff(
        orr, lambda r: r["rules"].append({"type": "required_signatures"})
    )
    assert "required_signatures" in extra_rule

    extra_actor = _diff(
        orr,
        lambda r: r["bypass_actors"].append(
            {"actor_id": 1, "actor_type": "OrganizationAdmin", "bypass_mode": "always"}
        ),
    )
    assert "OrganizationAdmin" in extra_actor

    def reviews(r):
        r["rules"][2]["parameters"]["required_approving_review_count"] = 2

    assert "required_approving_review_count" in _diff(orr, reviews)

    assert "enforcement" in _diff(orr, lambda r: r.update(enforcement="disabled"))

    def other_ref(r):
        r["conditions"]["ref_name"]["include"] = ["refs/heads/other"]

    assert "conditions" in _diff(orr, other_ref)
    assert "surprise" in _diff(orr, lambda r: r.update(surprise=True))


def test_compare_reports_a_missing_rule(orr):
    assert "deletion" in _diff(orr, lambda r: r["rules"].pop(0))


# What GitHub returned for the pull_request rule of a repo ruleset (seen on a real
# repo of an organization): the rendered parameters plus defaults it fills in.
GITHUB_DEFAULTS = {
    "allowed_merge_methods": ["merge", "squash", "rebase"],
    "dismissal_restriction": {"allowed_actors": [], "enabled": False},
    "require_extra_approval_for_unattributed_changes": True,
    "required_reviewers": [],
}


def _with_defaults(remote):
    for rule in remote["rules"]:
        if rule["type"] == "pull_request":
            rule["parameters"].update(copy.deepcopy(GITHUB_DEFAULTS))


@pytest.mark.parametrize("name", ["master", "integration"])
def test_compare_accepts_parameters_github_adds_by_default(orr, name):
    body = orr.render_branch(name)
    remote = copy.deepcopy(body)
    _with_defaults(remote)
    assert orr.compare_bodies(body, remote) == []


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("allowed_merge_methods", ["squash"]),
        ("required_reviewers", [{"reviewer": {"id": 1, "type": "Team"}}]),
        ("dismissal_restriction", {"allowed_actors": [1], "enabled": True}),
        ("require_extra_approval_for_unattributed_changes", False),
        ("some_new_parameter", True),
    ],
)
def test_compare_reports_an_omitted_parameter_that_is_not_its_github_default(
    orr, key, value
):
    """A ruleset someone tuned is not the listed one: an extra parameter must be a
    known default with its default value, not just any value."""

    def mutate(remote):
        _with_defaults(remote)
        remote["rules"][2]["parameters"][key] = value

    text = _diff(orr, mutate)
    assert "rules: missing" in text and "rules: extra" in text and key in text


def test_compare_ignores_the_order_of_the_default_merge_methods(orr):
    def mutate(remote):
        _with_defaults(remote)
        remote["rules"][2]["parameters"]["allowed_merge_methods"].reverse()

    assert _diff(orr, mutate) == ""


def test_compare_still_reports_a_changed_value_next_to_added_defaults(orr):
    def mutate(remote):
        _with_defaults(remote)
        remote["rules"][2]["parameters"]["required_approving_review_count"] = 2

    text = _diff(orr, mutate)
    assert "required_approving_review_count" in text
    assert "rules: missing" in text and "rules: extra" in text


def test_compare_reports_a_missing_parameter_and_an_extra_rule_with_defaults(orr):
    def mutate(remote):
        _with_defaults(remote)
        del remote["rules"][2]["parameters"]["require_last_push_approval"]
        remote["rules"].append({"type": "required_signatures"})

    text = _diff(orr, mutate)
    assert "require_last_push_approval" in text and "required_signatures" in text


def test_compare_does_not_match_one_remote_rule_to_two_rendered_rules(orr):
    body = orr.render_branch("master")
    body["rules"].append(copy.deepcopy(body["rules"][2]))
    remote = copy.deepcopy(body)
    remote["rules"].pop()
    _with_defaults(remote)
    assert "rules: missing" in "\n".join(orr.compare_bodies(body, remote))


def test_rendering_does_not_depend_on_the_working_folder(orr, tmp_path, monkeypatch):
    before = (orr.render_branch("integration"), orr.render_tags())
    monkeypatch.chdir(tmp_path)
    assert (orr.render_branch("integration"), orr.render_tags()) == before
