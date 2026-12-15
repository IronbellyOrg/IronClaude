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


def test_the_latest_merge_is_chosen_by_merge_time_not_by_list_order(
    run_parity, tests_jobs
):
    old, new = "d" * 40, "c" * 40
    closed = [
        {"merged_at": "2026-12-01", "head": {"sha": old, "ref": "other"}},
        {"merged_at": "2026-12-10", "head": {"sha": new, "ref": "feature/latest"}},
    ]
    overrides = {
        "/pulls?state=closed": (200, closed),
        **tests_jobs(old, ["Only the old one"]),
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
    run_parity, tests_jobs
):
    later = {
        "merged_at": "2026-12-11T09:00:00Z",
        "merge_commit_sha": "f" * 40,
        "head": {"sha": "e" * 40, "ref": "other"},
    }
    cut = {
        "merged_at": "2026-12-10",
        "head": {"sha": "c" * 40, "ref": "feature/latest"},
    }
    overrides = {
        "/pulls?state=closed": (200, [later, cut]),
        **tests_jobs("e" * 40, ["A job added after the cut"]),
    }
    _, statuses, _ = run_parity(*_FULL, overrides=overrides)
    assert statuses["ci-checks"] == "PASS"
    _, statuses, _ = run_parity("--pr", "9", overrides=overrides)
    assert statuses["ci-checks"] == "FAIL"


# The real reader (issue 1388, CR-06): a cut or failed 2xx answer is no answer; a 4xx or 5xx keeps its status.
_BRANCH_PATH = f"{_API}/branches/staging"


def _gh_says(monkeypatch, returncode, stdout):
    def fake(args, **kwargs):
        return subprocess.CompletedProcess(args, returncode, stdout, "")

    monkeypatch.setattr(subprocess, "run", fake)


def test_a_200_with_a_cut_body_and_a_failing_exit_code_is_no_answer(
    parity, monkeypatch
):
    _gh_says(monkeypatch, 1, 'HTTP/2.0 200 OK\r\nContent-Type: x\r\n\r\n{"a": [1, 2')
    assert parity.gh_read(_BRANCH_PATH) == (0, None)


def test_a_200_with_an_unparsable_body_is_no_answer(parity, monkeypatch):
    _gh_says(monkeypatch, 0, "HTTP/2.0 200 OK\r\nContent-Type: x\r\n\r\nnot json")
    assert parity.gh_read(_BRANCH_PATH) == (0, None)


@pytest.mark.parametrize(
    "stdout", ["HTTP/2.0 200 OK\r\nContent-Type: x\r\n\r\n", "HTTP/2.0 200 OK\r\n"]
)
def test_a_200_with_an_empty_body_and_a_good_exit_code_is_no_answer(
    parity, monkeypatch, stdout
):
    # PR 1393 review: every read of this script answers with a JSON body, so an empty one is not an answer.
    _gh_says(monkeypatch, 0, stdout)
    assert parity.gh_read(_BRANCH_PATH) == (0, None)


def test_branch_exists_does_not_pass_on_an_answer_with_no_commit(run_parity):
    # PR 1393 review: without --cut-from the item looked only at the status, so (200, None) passed.
    _, statuses, _ = run_parity(overrides={"/branches/": (200, None)})
    assert statuses["branch-exists"] != "PASS"


def test_a_cut_organization_secrets_answer_is_not_a_pass(run_parity):
    _, statuses, _ = run_parity(
        *_FULL, overrides={"orgs/IronbellyOrg/actions/secrets": (200, None)}
    )
    assert statuses["secrets-and-environments"] != "PASS"


def test_a_404_with_a_json_body_keeps_its_status_and_body(parity, monkeypatch):
    _gh_says(monkeypatch, 1, 'HTTP/2.0 404 Not Found\r\n\r\n{"message": "Not Found"}')
    assert parity.gh_read(_BRANCH_PATH) == (404, {"message": "Not Found"})


def test_a_500_with_an_unparsable_body_keeps_its_status(parity, monkeypatch):
    _gh_says(monkeypatch, 1, "HTTP/2.0 500 Server Error\r\n\r\n<html>oops</html>")
    assert parity.gh_read(_BRANCH_PATH) == (500, None)


def test_empty_output_and_a_failing_exit_code_is_no_answer(parity, monkeypatch):
    _gh_says(monkeypatch, 1, "")
    assert parity.gh_read(_BRANCH_PATH) == (0, None)


def test_a_healthy_200_with_a_json_body_is_returned(parity, monkeypatch):
    _gh_says(monkeypatch, 0, 'HTTP/2.0 200 OK\r\n\r\n{"name": "staging"}')
    assert parity.gh_read(_BRANCH_PATH) == (200, {"name": "staging"})


# ci-checks compares the job names of the `Tests` workflow on both heads for equality (issue 1388, CR-05).
# One rule drives every case: each test sets the old check-runs answer and the jobs answer of a head to the
# same names, unless the case is about a difference.
_PROOF, _LATEST = "b" * 40, "c" * 40
_TWO = ["Test Summary", "Test on Python 3.10"]


def _both(tests_jobs, sha, names):
    return {
        f"/commits/{sha}/check-runs": (
            200,
            {"check_runs": [{"name": n} for n in names]},
        ),
        **tests_jobs(sha, names),
    }


def _ci_line(lines):
    return next(ln for ln in lines if " ci-checks:" in ln)


def test_ci_checks_equal_sets_pass(run_parity):
    _, statuses, _ = run_parity(*_FULL)
    assert statuses["ci-checks"] == "PASS"


def test_ci_checks_pass_text_counts_the_equal_job_names(run_parity):
    _, _, lines = run_parity(*_FULL)
    line = _ci_line(lines)
    assert "2 job names of the Tests workflow" in line
    assert "every workflow ran" in line


def test_ci_checks_an_extra_job_on_the_proof_head_fails(run_parity, tests_jobs):
    overrides = _both(tests_jobs, _PROOF, [*_TWO, "A job only the proof has"])
    _, statuses, lines = run_parity(*_FULL, overrides=overrides)
    assert statuses["ci-checks"] == "FAIL"
    assert "A job only the proof has" in _ci_line(lines)


def test_ci_checks_a_job_missing_from_the_proof_head_fails_and_is_named(
    run_parity, tests_jobs
):
    overrides = _both(tests_jobs, _PROOF, _TWO[:1])
    _, statuses, lines = run_parity(*_FULL, overrides=overrides)
    assert statuses["ci-checks"] == "FAIL"
    assert "Test on Python 3.10" in _ci_line(lines)


def test_ci_checks_an_empty_reference_fails(run_parity, tests_jobs):
    overrides = _both(tests_jobs, _LATEST, [])
    _, statuses, lines = run_parity(*_FULL, overrides=overrides)
    assert statuses["ci-checks"] == "FAIL"
    assert "no Tests jobs" in _ci_line(lines)


def test_ci_checks_an_empty_proof_set_fails(run_parity, tests_jobs):
    _, statuses, _ = run_parity(*_FULL, overrides=_both(tests_jobs, _PROOF, []))
    assert statuses["ci-checks"] == "FAIL"


@pytest.mark.parametrize("sha", [_PROOF, _LATEST])
@pytest.mark.parametrize(
    "fields",
    [
        {"event": "workflow_dispatch"},  # a manual run on the same commit
        {
            "head_branch": "someone-elses-branch"
        },  # a run of another branch with the same commit
        {
            "pull_requests": [{"number": 77}]
        },  # a run listed for another pull request only
    ],
    ids=["manual-run", "other-branch", "other-pull-request"],
)
def test_ci_checks_a_run_the_pull_request_did_not_start_is_not_a_pass(
    run_parity, tests_run, sha, fields
):
    # PR 1393 review: only the Tests run that this pull request started counts, on the proof head and on
    # the reference head alike (a merged pull request lists no pull requests on its run, so branch decides).
    if sha == _LATEST and "pull_requests" in fields:
        fields = {
            "pull_requests": [{"number": 77}]
        }  # the merged pull request is number 5
    _, statuses, lines = run_parity(*_FULL, overrides=tests_run(sha, **fields))
    assert statuses["ci-checks"] == "FAIL"
    assert "no Tests jobs" in _ci_line(lines)


def test_ci_checks_a_proof_run_that_lists_no_pull_request_is_not_a_pass(
    run_parity, tests_run
):
    # PR 1393 review, round 4: an empty list is how GitHub shows a merged pull request, so only the
    # reference side may accept it; an open proof pull request's own run lists its number.
    overrides = tests_run(_PROOF, pull_requests=[])
    _, statuses, lines = run_parity(*_FULL, overrides=overrides)
    assert statuses["ci-checks"] == "FAIL"
    assert "no Tests jobs" in _ci_line(lines)


def test_ci_checks_a_run_listed_for_two_pull_requests_still_counts(
    run_parity, tests_run
):
    # A second pull request on the same commit does not hide ours: the run lists both numbers.
    overrides = tests_run(_PROOF, pull_requests=[{"number": 77}, {"number": 9}])
    _, statuses, _ = run_parity(*_FULL, overrides=overrides)
    assert statuses["ci-checks"] == "PASS"


def test_ci_checks_unreadable_job_answers_are_never_a_pass(run_parity):
    _, statuses, _ = run_parity(*_FULL, overrides={"/jobs": (500, None)})
    assert statuses["ci-checks"] != "PASS"


# installed-hooks on a bad folder (issue 1388, CR-08): the hooks_dir fixture copies the current source hooks, so
# each case spoils the copy before the run. These cases test behaviour the script already has.
def _installed_hooks_line(lines):
    return next(ln for ln in lines if " installed-hooks:" in ln)


def test_installed_hooks_a_removed_hook_file_fails_and_is_named(run_parity, hooks_dir):
    (hooks_dir / "launch-level-guard.sh").unlink()
    _, statuses, lines = run_parity(*_FULL)
    assert statuses["installed-hooks"] == "FAIL"
    assert "launch-level-guard.sh" in _installed_hooks_line(lines)


def test_installed_hooks_a_lowered_version_stamp_fails_with_both_stamps(
    run_parity, hooks_dir
):
    path = hooks_dir / "launch-level-pre-push.sh"
    text = path.read_text(encoding="utf-8")
    stamp = next(
        ln for ln in text.splitlines() if "launch-level-pre-push-version:" in ln
    )
    version = int(stamp.rsplit(":", 1)[1])
    lowered = f"# launch-level-pre-push-version: {version - 1}"
    path.write_text(text.replace(stamp, lowered, 1), encoding="utf-8")
    _, statuses, lines = run_parity(*_FULL)
    assert statuses["installed-hooks"] == "FAIL"
    line = _installed_hooks_line(lines)
    assert lowered in line and stamp in line


def test_installed_hooks_a_floor_line_without_staging_fails(run_parity, hooks_dir):
    path = hooks_dir / "launch-level-guard.sh"
    spoiled = [
        ln.replace("staging", "stage") if "identity-floor" in ln else ln
        for ln in path.read_text(encoding="utf-8").splitlines()
    ]
    path.write_text("\n".join(spoiled) + "\n", encoding="utf-8")
    _, statuses, lines = run_parity(*_FULL)
    assert statuses["installed-hooks"] == "FAIL"
    assert "an identity-floor line lacks staging" in _installed_hooks_line(lines)
