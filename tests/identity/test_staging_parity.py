"""T5: the staging parity script cannot lie (issue 1268). No network: the reads are faked."""

import subprocess
from pathlib import Path

import pytest

CUT = "a" * 40  # the sha the fake world reports as the staging tip
_FULL = ("--cut-from", CUT, "--pr", "9")
_API = "repos/IronbellyOrg/IronClaude"
_WORKFLOW_FILES = sorted(
    p.name
    for p in (Path(__file__).resolve().parents[2] / ".github/workflows").iterdir()
)


def _listing(*extra):
    names = [*_WORKFLOW_FILES, *extra]
    return 200, [{"name": n, "type": "file", "sha": "sha-" + n} for n in names]


def _classic(staging_reviews, own_context=False):
    """Answers for the classic protection of the three branches; the url fields name the branch.

    With `own_context` each branch also requires a status check named after itself.
    """
    return {
        f"={_API}/branches/{b}/protection": (
            200,
            {
                "url": f"https://x/branches/{b}/protection",
                "required_status_checks": {
                    "contexts_url": f"https://x/{b}/contexts",
                    "contexts": [f"deploy-{b}" if own_context else "deploy"],
                },
                "reviews": n,
            },
        )
        for b, n in (("integration", 1), ("master", 1), ("staging", staging_reviews))
    }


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


def test_classic_protection_that_differs_between_branches_fails(run_parity):
    _, statuses, _ = run_parity(*_FULL, overrides=_classic(staging_reviews=2))
    assert statuses["classic-protection"] == "FAIL"


def test_classic_protection_that_is_equal_apart_from_the_branch_name_passes(run_parity):
    _, statuses, _ = run_parity(*_FULL, overrides=_classic(staging_reviews=1))
    assert statuses["classic-protection"] == "PASS"


def test_a_workflow_added_to_development_after_the_cut_does_not_fail_a_cut_from_run(
    run_parity,
):
    later = {"workflows?ref=integration": _listing("later.yml")}
    _, statuses, _ = run_parity(*_FULL, overrides=later)
    assert statuses["workflows"] == "PASS"
    _, statuses, _ = run_parity("--cut-from", CUT, overrides=later)
    assert statuses["workflows"] == "PASS"
    _, statuses, _ = run_parity(overrides=later)
    assert statuses["workflows"] == "FAIL"


def test_a_workflow_file_only_on_staging_fails_a_cut_from_run(run_parity):
    extra = {"workflows?ref=staging": _listing("notes.txt")}
    _, statuses, _ = run_parity(*_FULL, overrides=extra)
    assert statuses["workflows"] == "FAIL"


def test_the_latest_merge_is_chosen_by_merge_time_not_by_list_order(run_parity):
    old, new = "d" * 40, "c" * 40
    closed = [
        {"merged_at": "2026-12-01", "head": {"sha": old}},
        {"merged_at": "2026-12-10", "head": {"sha": new}},
    ]
    only_old = (200, {"check_runs": [{"name": "Only the old one"}]})
    overrides = {
        "/pulls?state=closed": (200, closed),
        f"/commits/{old}/check-runs": only_old,
    }
    _, statuses, _ = run_parity(*_FULL, overrides=overrides)
    assert statuses["ci-checks"] == "PASS"


def test_a_status_check_named_after_its_branch_is_a_difference_not_a_url(run_parity):
    _, statuses, _ = run_parity(*_FULL, overrides=_classic(1, own_context=True))
    assert statuses["classic-protection"] == "FAIL"


def test_a_status_check_required_by_classic_protection_is_found(run_parity):
    _, statuses, _ = run_parity(*_FULL, overrides=_classic(1))
    assert statuses["classic-protection"] == "PASS"
    assert statuses["required-checks"] == "FAIL"


def test_a_check_added_to_development_after_the_cut_does_not_fail_a_cut_from_run(
    run_parity,
):
    later = {
        "merged_at": "2026-12-11T09:00:00Z",
        "merge_commit_sha": "f" * 40,
        "head": {"sha": "e" * 40},
    }
    cut = {"merged_at": "2026-12-10", "head": {"sha": "c" * 40}}
    overrides = {
        "/pulls?state=closed": (200, [later, cut]),
        f"/commits/{'e' * 40}/check-runs": (
            200,
            {"check_runs": [{"name": "A job added after the cut"}]},
        ),
    }
    _, statuses, _ = run_parity(*_FULL, overrides=overrides)
    assert statuses["ci-checks"] == "PASS"
    _, statuses, _ = run_parity("--pr", "9", overrides=overrides)
    assert statuses["ci-checks"] == "FAIL"
