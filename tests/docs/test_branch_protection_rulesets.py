"""Pin the branch-protection ruleset JSON files (issue 702) and the guide that documents them."""

import json
from pathlib import Path

import pytest

from superclaude.cli.branch_roles import roles

_REPO = Path(__file__).resolve().parents[2]
_RULESETS = _REPO / ".github" / "rulesets"
_GUIDE = _REPO / "docs" / "developer-guide" / "branch-protection.md"

# Repository admin role, bypass only through a pull request (owner decision 2026-11-25).
_ADMIN_PR_BYPASS = {
    "actor_id": 5,
    "actor_type": "RepositoryRole",
    "bypass_mode": "pull_request",
}

# One ruleset file per role value of .github/branch-roles.conf.
_BRANCH_FILES = {
    f"protect-{value}": f"refs/heads/{value}" for value in roles(_REPO).values()
}


def _load(name):
    return json.loads((_RULESETS / f"{name}.json").read_text(encoding="utf-8"))


# Only the development branch requires a check (issue 1736). 15368 is the GitHub Actions app.
_DEVELOPMENT_FILE = f"protect-{roles(_REPO)['development']}"
_REQUIRED_CHECK = {
    "type": "required_status_checks",
    "parameters": {
        "strict_required_status_checks_policy": False,
        "do_not_enforce_on_create": False,
        "required_status_checks": [
            {"context": "Evidence guard", "integration_id": 15368}
        ],
    },
}


# Other IronbellyOrg repos (issue 837): ruleset files derived from protect-master, one table of targets.
_OTHER = _RULESETS / "other-repos"

# applier: who applies; branch: candidate files (a fork lists both roles, the role is chosen on apply day);
# optional: files that may be absent (aidev02 needs a written yes); tag: conditional, skip or handoff.
_TARGETS = {
    "CPA-Manager-Plus": {
        "applier": "clay",
        "branch": ["protect-main", "protect-main-mirror"],
        "optional": [],
        "tag": "conditional",
    },
    "IronOrca": {
        "applier": "clay",
        "branch": ["protect-main", "protect-main-mirror"],
        "optional": ["protect-aidev02"],
        "tag": "conditional",
    },
    "coder_orca": {
        "applier": "clay",
        "branch": ["protect-main"],
        "optional": [],
        "tag": "skip",
    },
    "IronHands-CLI": {
        "applier": "ryan",
        "branch": ["protect-main", "protect-main-mirror"],
        "optional": [],
        "tag": "handoff",
    },
    "irondots": {
        "applier": "ryan",
        "branch": ["protect-main"],
        "optional": [],
        "tag": "handoff",
    },
    "ironops-marketplace": {
        "applier": "ryan",
        "branch": ["protect-main"],
        "optional": [],
        "tag": "handoff",
    },
}

_FULL_ROLE_FILES = {
    "protect-main": "refs/heads/main",
    "protect-aidev02": "refs/heads/aidev02",
}


def _load_other(name):
    return json.loads((_OTHER / f"{name}.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("name,ref", _BRANCH_FILES.items())
def test_branch_rulesets(name, ref):
    data = _load(name)
    assert data["name"] == name
    assert data["target"] == "branch"
    assert data["enforcement"] == "active"
    # Named explicitly: the default branch moved to integration, so ~DEFAULT_BRANCH would miss master.
    assert data["conditions"]["ref_name"] == {"include": [ref], "exclude": []}
    assert data["bypass_actors"] == [_ADMIN_PR_BYPASS]
    types = ["deletion", "non_fast_forward", "pull_request"]
    if name == _DEVELOPMENT_FILE:
        types.append("required_status_checks")
        assert _REQUIRED_CHECK in data["rules"]
    assert sorted(r["type"] for r in data["rules"]) == types
    pr = next(r for r in data["rules"] if r["type"] == "pull_request")
    # Issue 900: one approving review, and it must come from the code owner of a
    # protected path (the issue-watch approvers lists and CODEOWNERS).
    assert pr["parameters"]["required_approving_review_count"] == 1
    assert pr["parameters"]["require_code_owner_review"] is True
    # A push after the approval must void it, or a list change could be edited after review.
    assert pr["parameters"]["dismiss_stale_reviews_on_push"] is True


# The plan package keeps the two body files the owner sends with `gh api --method PUT`
# (t11-owner-commands.md); they must be the shipped files, byte for byte.
_PACKAGE_ARTIFACTS = (
    _REPO
    / ".dev"
    / "tasks"
    / "done"
    / "TASK-WF-issueSummary-20261203-232113"
    / "artifacts"
)


@pytest.mark.parametrize("name", _BRANCH_FILES)
def test_owner_command_body_files_are_the_shipped_rulesets(name):
    copy = _PACKAGE_ARTIFACTS / f"{name}.json"
    if not copy.exists():
        pytest.skip("the plan package is not in this checkout")
    shipped = _load(name)
    # The copies predate the required check (issue 1736) and stay as they were sent.
    shipped["rules"] = [r for r in shipped["rules"] if r != _REQUIRED_CHECK]
    assert json.loads(copy.read_text(encoding="utf-8")) == shipped


def test_tag_ruleset():
    data = _load("protect-release-tags")
    assert data["name"] == "protect-release-tags"
    assert data["target"] == "tag"
    assert data["enforcement"] == "active"
    assert data["conditions"]["ref_name"] == {
        "include": ["refs/tags/v*"],
        "exclude": [],
    }
    assert data["bypass_actors"] == []
    # No creation rule: `git push origin vX.Y.Z` in the release flow must keep working.
    # `update` blocks moving an existing tag forward; `non_fast_forward` alone only blocks rewrites.
    assert sorted(r["type"] for r in data["rules"]) == [
        "deletion",
        "non_fast_forward",
        "update",
    ]


def test_no_default_branch_token_anywhere():
    for path in _RULESETS.rglob("*.json"):
        assert "~DEFAULT_BRANCH" not in path.read_text(encoding="utf-8"), path.name


def test_guide_has_apply_and_check_commands():
    text = _GUIDE.read_text(encoding="utf-8")
    assert "gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input" in text
    assert "rules/branches/master" in text
    assert "enforcement=disabled" in text
    assert "Evidence guard" in text
    assert (
        "gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/28081844 "
        "--input .github/rulesets/protect-integration.json"
    ) in text
    for name in (*_BRANCH_FILES, "protect-release-tags"):
        assert f".github/rulesets/{name}.json" in text


def test_other_repos_full_role_derived():
    for name, ref in _FULL_ROLE_FILES.items():
        if not (_OTHER / f"{name}.json").exists():
            # Only a file marked optional in the table may be absent.
            assert any(name in t["optional"] for t in _TARGETS.values()), name
            continue
        expected = _load("protect-master")
        expected["name"] = name
        expected["conditions"]["ref_name"]["include"] = [ref]
        data = _load_other(name)
        assert data == expected, name
        assert sorted(r["type"] for r in data["rules"]) == [
            "deletion",
            "non_fast_forward",
            "pull_request",
        ]
        assert data["bypass_actors"] == [_ADMIN_PR_BYPASS]
        pr = next(r for r in data["rules"] if r["type"] == "pull_request")
        assert pr["parameters"]["required_approving_review_count"] == 1
        assert pr["parameters"]["require_code_owner_review"] is True
        assert pr["parameters"]["dismiss_stale_reviews_on_push"] is True


def test_other_repos_mirror_derived():
    expected = _load_other("protect-main")
    expected["name"] = "protect-main-mirror"
    expected["rules"] = [r for r in expected["rules"] if r["type"] != "pull_request"]
    data = _load_other("protect-main-mirror")
    assert data == expected
    assert sorted(r["type"] for r in data["rules"]) == ["deletion", "non_fast_forward"]
    assert data["bypass_actors"] == [_ADMIN_PR_BYPASS]


def test_other_repos_files_match_targets():
    on_disk = {p.stem for p in _OTHER.rglob("*.json")}
    required = {n for t in _TARGETS.values() for n in t["branch"]} - {
        n for t in _TARGETS.values() for n in t["optional"]
    }
    optional = {n for t in _TARGETS.values() for n in t["optional"]}
    assert required <= on_disk, f"missing: {sorted(required - on_disk)}"
    assert on_disk <= required | optional, (
        f"unlisted: {sorted(on_disk - required - optional)}"
    )


def test_guide_has_other_repos_section():
    text = _GUIDE.read_text(encoding="utf-8")
    assert "\n## Other IronbellyOrg repos\n" in text
    for repo in _TARGETS:
        assert repo in text, repo
    for path in sorted(_OTHER.rglob("*.json")):
        assert f".github/rulesets/other-repos/{path.name}" in text, path.name
    assert ".github/rulesets/other-repos/protect-aidev02.json" in text
    for token in ("$REPO", "$BRANCH", "admin:org", "ahead_by", "zz-selftest-"):
        assert token in text, token
    # Break glass (disable, push, re-enable) and roll back (delete) are separate blocks: a delete in the
    # same code block as the re-enable would remove the protection at the end of an emergency fix.
    section = text.split("\n## Other IronbellyOrg repos\n", 1)[1].split(
        "\n## Tests\n", 1
    )[0]
    blocks = section.split("```")[1::2]
    assert any("enforcement=disabled" in b for b in blocks)
    for block in blocks:
        if "enforcement=active" in block:
            assert "--method DELETE" not in block


# Staging proof (issue 1388, CR-01, CR-12, CR-16): the proof run must not be able to push a fix to its own head.
_PROOF_HEADING = "### The proof: a throwaway pull request into the staging branch"


def _proof_section():
    text = _GUIDE.read_text(encoding="utf-8")
    return text.split(_PROOF_HEADING, 1)[1].split("\n## Other IronbellyOrg repos", 1)[0]


def _step_row(step):
    lines = _GUIDE.read_text(encoding="utf-8").splitlines()
    return next(ln for ln in lines if ln.startswith(f"| {step} |"))


def test_proof_command_is_a_frozen_run_with_the_long_timeout():
    section = _proof_section()
    assert "/sc:pr-submit --monitor 3 --frozen-head --timeout 1800" in section


def test_proof_no_longer_tells_the_runner_to_stop_a_proposed_fix():
    # At level 3 the skill commits and pushes a fix with no operator step, so the sentence cannot be a guard.
    assert "proposes a fix" not in _proof_section()


def test_proof_says_the_timeout_leaves_the_silence_window_alone():
    assert "does not lengthen the 300 second silence window" in _proof_section()


def test_proof_names_the_level_3_draft_path_it_does_not_exercise():
    assert "level 3 draft path" in _proof_section()


def test_proof_tells_the_runner_to_push_the_head_branch():
    assert "push the head branch" in _proof_section()


def test_step_r3_opens_a_new_proof_pull_request_from_a_fresh_head():
    row = _step_row("R3")
    assert "new proof pull request" in row
    assert "fresh head" in row
    assert "run R6 again" not in row


@pytest.mark.parametrize("step", ["R5", "R6"])
def test_parity_runs_name_the_machine_that_runs_the_agents(step):
    assert "on the machine that runs the agents" in _step_row(step)


def test_evidence_p2_says_the_script_compares_the_tests_job_names_for_equality():
    # CR-05: the script compares the job names of the `Tests` workflow on both heads for equality.
    assert (
        "the script compares the job names of the `Tests` workflow for equality"
        in _step_row("P2")
    )


def test_evidence_p2_and_p3_name_the_workflow_run_reads_the_script_makes():
    # PR 1393 review: a check-runs read cannot tell which checks belong to `Tests`; the script reads the runs
    # of the head and the jobs of the `Tests` run, and P3 reads the workflow names of the same runs.
    p2 = _step_row("P2")
    assert "actions/runs?head_sha=" in p2 and "/jobs" in p2
    assert "actions/runs?head_sha=" in _step_row("P3")


def test_evidence_p2_counts_only_the_run_the_pull_request_started():
    # PR 1393 review: a manual (workflow_dispatch) `Tests` run on the same commit is no proof for the pull request.
    p2 = _step_row("P2")
    assert '.event=="pull_request"' in p2
    assert "manual run" in p2
    # Round 3: another branch or pull request can sit on the same commit, so the run's head branch and the
    # pull requests it lists (empty for a merged pull request) are part of the read.
    assert '.head_branch=="<head branch>"' in p2
    assert ".pull_requests[].number" in p2
    # Round 4: an empty list is how GitHub shows a merged pull request, so only the reference side may have it.
    assert "empty only on the run of the merged" in p2


def _rename_section():
    text = _GUIDE.read_text(encoding="utf-8")
    return text.split("## Rename a branch role", 1)[1].split(
        "\n## Set up the staging branch", 1
    )[0]


def test_rename_section_says_where_typed_names_in_installed_text_are_described():
    # CR-07, as the owner settled it: slice 2 has its own issue, 1392 (open). The work is described in the identity
    # design (issue 1268 only links that design), so the section names the design's slice 2 section and links
    # issue 1392 as the issue for it, and no longer says the work has no issue.
    section = _rename_section()
    assert "typed branch names" in section
    assert "Slice 2: stop typing names in installed text" in section
    assert "issue 1268" in section
    assert "issue 1392" in section
    assert "no issue of its own" not in section
    assert "the owner files it" not in section
