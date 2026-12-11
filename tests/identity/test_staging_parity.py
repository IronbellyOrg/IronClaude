"""T5: the staging parity script cannot lie (issue 1268). No network: the reads are faked."""

import subprocess

import pytest

CUT = "a" * 40  # the sha the fake world reports as the staging tip
_FULL = ("--cut-from", CUT, "--pr", "9")


def test_every_item_passes_in_a_healthy_world(run_parity):
    code, statuses, lines = run_parity(*_FULL)
    assert len(statuses) == 21 and set(statuses.values()) == {"PASS"}
    assert lines[-1] == "PARITY_OK items=21" and code == 0


def test_a_missing_rule_on_the_staging_branch_is_a_failure(run_parity, parity):
    short = (200, [{"type": "deletion", "ruleset_id": 1}])
    code, statuses, lines = run_parity(
        *_FULL, overrides={"/rules/branches/staging": short}
    )
    assert statuses["ruleset-rules"] == "FAIL" and code == 1
    assert lines[-1].startswith("PARITY_FAIL fail=")


def test_a_403_answer_is_needs_admin_and_never_a_pass(run_parity):
    code, statuses, lines = run_parity(
        *_FULL, overrides={"/actions/permissions": (403, None)}
    )
    assert statuses["actions-settings"] == "NEEDS-ADMIN" and code == 1
    assert "needs_admin=1" in lines[-1]


def test_the_real_gh_read_refuses_a_call_that_carries_a_method(parity, monkeypatch):
    def boom(*args, **kwargs):
        raise AssertionError("gh must not run")

    monkeypatch.setattr(subprocess, "run", boom)
    for bad in (
        "repos/x/y --method DELETE",
        "--method POST repos/x/y",
        "-X",
        "repos/x;rm",
    ):
        with pytest.raises(ValueError):
            parity.gh_read(bad)
    with pytest.raises(ValueError):
        parity.gh_graphql("mutation{x}")


def test_without_pr_the_two_proof_items_need_a_pull_request(run_parity):
    _, statuses, _ = run_parity("--cut-from", CUT)
    assert statuses["review-bots"] == "NEEDS-PR" and statuses["ci-checks"] == "NEEDS-PR"


@pytest.mark.parametrize(
    ("item", "override"),
    [
        ("hooks-and-keys", {"/hooks?": (404, None)}),
        ("installed-apps", {"/installations": (403, None)}),
        (
            "secrets-and-environments",
            {"orgs/IronbellyOrg/actions/secrets": (403, None)},
        ),
        ("actions-settings", {"/actions/permissions/workflow": (403, None)}),
        ("ruleset-bypass", {"/rulesets/": (200, {"bypass_actors": None})}),
        (
            "dependency-bots",
            {"=repos/IronbellyOrg/IronClaude": (200, {"security_and_analysis": None})},
        ),
    ],
)
def test_an_admin_only_answer_that_is_refused_or_null_is_never_a_pass(
    run_parity, item, override
):
    _, statuses, _ = run_parity(*_FULL, overrides=override)
    assert statuses[item] in {"NEEDS-ADMIN", "FAIL"}


def test_an_empty_list_from_an_admin_read_is_data_and_a_full_one_fails(run_parity):
    _, statuses, _ = run_parity(*_FULL)
    assert statuses["hooks-and-keys"] == "PASS"
    one = [{"id": 1}]
    _, statuses, _ = run_parity(*_FULL, overrides={"/hooks?": (200, one)})
    assert statuses["hooks-and-keys"] == "FAIL"


def test_a_run_without_admin_rights_and_without_pr_ends_with_both_counts(run_parity):
    code, statuses, lines = run_parity("--cut-from", CUT, admin=False)
    last = lines[-1]
    assert code == 1 and last.startswith("PARITY_FAIL fail=")
    assert "needs_admin=0" not in last and "needs_pr=0" not in last
    assert "PASS" not in {
        statuses[i] for i in ("ruleset-file", "ruleset-bypass", "hooks-and-keys")
    }


def test_a_missing_staging_branch_fails_workflows_and_codeowners(run_parity):
    gone = (404, {"message": "Not Found"})
    _, statuses, _ = run_parity(
        *_FULL, overrides={"ref=staging": gone, "/branches/staging": gone}
    )
    assert statuses["workflows"] in {"FAIL", "NEEDS-ADMIN"}
    assert statuses["codeowners"] in {"FAIL", "NEEDS-ADMIN"}


def test_an_app_with_contents_write_that_is_not_expected_fails(run_parity):
    _, statuses, _ = run_parity(*_FULL, apps=["claude", "someotherapp"])
    assert statuses["installed-apps"] == "FAIL"
