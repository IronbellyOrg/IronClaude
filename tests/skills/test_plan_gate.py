"""Tests for the read-only plan gate of the /sc:workflow remediation script.

Every test builds its own throwaway git repository under ``tmp_path`` and drives
``remediate.py gate`` through its command line. Nothing here touches the real
repository's ``.dev/tasks``.
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

_SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py"
)
PID = "TASK-WF-demo-20261204-000001"
OLD_PID = "TASK-WF-demo-20261203-000001"
PLAN = "# plan\n\nbody\n"
DIGEST = hashlib.sha256(PLAN.encode()).hexdigest()
OTHER_DIGEST = hashlib.sha256(b"other text").hexdigest()
REVIEW_FAIL = "E-PLAN-REVIEW-FAIL"
CONTRACT = "E-PLAN-CONTRACT"
REPO = "acme/demo"  # the canonical owner/repo of the throwaway repository's origin

_ENV = {
    **os.environ,
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_SYSTEM": os.devnull,
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.com",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.com",
}


def git(root, *args):
    r = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, env=_ENV
    )
    assert r.returncode == 0, (args, r.stderr)
    return r.stdout


def make_repo(tmp_path, default="integration", set_head=True):
    """A repository whose own default branch is ``default`` (origin/HEAD points at it)."""
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-q", "-b", default)
    (root / "README").write_text("x\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "base")
    git(root, "update-ref", f"refs/remotes/origin/{default}", "HEAD")
    git(root, "remote", "add", "origin", f"https://github.com/{REPO}.git")
    if set_head:
        git(
            root,
            "symbolic-ref",
            "refs/remotes/origin/HEAD",
            f"refs/remotes/origin/{default}",
        )
    return root


def write_pkg(root, contract, pid=PID, state="to-do", plan=PLAN):
    pkg = root / ".dev/tasks" / state / pid
    pkg.mkdir(parents=True)
    (pkg / f"{pid}.md").write_text(plan)
    if contract is not None:
        (pkg / "return-contract.yaml").write_text(contract)
    return pkg


def gate(root, *extra):
    r = subprocess.run(
        [sys.executable, str(_SCRIPT), "gate", "--root", str(root), *extra],
        capture_output=True,
        text=True,
    )
    return r.returncode, json.loads(r.stdout), r.stderr


def refusal_keys(out, code):
    return [(r["package"], r["key"]) for r in out["refusals"] if r["code"] == code]


def assert_refused(res, code, key, pid=PID):
    rc, out, err = res
    assert rc == 1 and out["status"] == "refused"
    assert (pid, key) in refusal_keys(out, code), out["refusals"]
    assert code in err and pid in err and key in err  # the message names both


def assert_pass(res, unreviewed=None):
    rc, out, err = res
    assert rc == 0 and out["status"] == "ok" and out["refusals"] == [], (out, err)
    if unreviewed is not None:
        assert (out["unreviewed"] == [PID]) is unreviewed


def tree_bytes(root):
    """Every file outside .git, for the 'gate writes nothing' check."""
    seen = {}
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d != ".git"]
        for f in fn:
            p = Path(dp) / f
            seen[str(p)] = p.read_bytes()
    return seen


# --------------------------------------------------------------------------
# Contract-text cases: one package, untracked, contract text as given.
# --------------------------------------------------------------------------
def c(*lines):
    return "\n".join(lines) + "\n"


HEAD = 'contract_version: "1.1"'
DG = f"reviewed_plan_sha256: {DIGEST}"

REFUSED_CASES = [
    (
        "A1",
        c(HEAD, "review_verdict: FAIL", 'open_blockers: ["F1"]', DG),
        REVIEW_FAIL,
        "review_verdict",
    ),
    (
        "A2",
        c(HEAD, "review_verdict: FAIL", "open_blockers: []", DG),
        REVIEW_FAIL,
        "review_verdict",
    ),
    ("A3", c(HEAD, 'open_blockers: ["F1"]'), REVIEW_FAIL, "open_blockers"),
    ("A4", c(HEAD, "open_blockers:", "  - F1"), REVIEW_FAIL, "open_blockers"),
    ("A5a", c(HEAD, "open_blockers: [F1]"), REVIEW_FAIL, "open_blockers"),
    ("A5b", c(HEAD, 'open_blockers: ["F1", "F2"]'), REVIEW_FAIL, "open_blockers"),
    (
        "A7",
        c(
            HEAD,
            'finding_counts: {"blocking": 4, "label_high": 0, "medium": 0, "note": 0}',
            "review_verdict: FAIL",
            'open_blockers: ["F1", "F2", "F3", "F4", "F5", "F6"]',
            DG,
        ),
        REVIEW_FAIL,
        "review_verdict",
    ),
    (
        "A8",
        c(
            HEAD,
            'finding_counts: {"blocking": 0, "label_high": 0, "medium": 0, "note": 0}',
            "review_verdict: FAIL",
            DG,
        ),
        REVIEW_FAIL,
        "review_verdict",
    ),
    (
        "A10a",
        c(HEAD, 'review_verdict: "FAIL" # note', DG),
        REVIEW_FAIL,
        "review_verdict",
    ),
    ("A10b", c(HEAD, "review_verdict: fail", DG), REVIEW_FAIL, "review_verdict"),
    ("A11", c(HEAD, "review_verdict: PARTIAL", DG), REVIEW_FAIL, "review_verdict"),
    (
        "A14a",
        c(HEAD, "review_verdict: PASS", "review_verdict: PASS", DG),
        CONTRACT,
        "review_verdict",
    ),
    ("A14c", c(HEAD, "open_blockers: nope"), CONTRACT, "open_blockers"),
    ("D1", c(HEAD, "review_verdict: PASS"), CONTRACT, "reviewed_plan_sha256"),
    (
        "D3",
        c(HEAD, "review_verdict: PASS", f"reviewed_plan_sha256: {OTHER_DIGEST}"),
        CONTRACT,
        "reviewed_plan_sha256",
    ),
    (
        "D4a",
        c(HEAD, "review_verdict: PASS", "reviewed_plan_sha256: abc123"),
        CONTRACT,
        "reviewed_plan_sha256",
    ),
    (
        "D4b",
        c(HEAD, "review_verdict: PASS", f"reviewed_plan_sha256: {DIGEST.upper()}"),
        CONTRACT,
        "reviewed_plan_sha256",
    ),
]

PASS_CASES = [
    ("A6a", c(HEAD, "open_blockers: []"), True),
    ("A6b", c(HEAD, "open_blockers: null"), True),
    ("A6c", c(HEAD, "open_blockers: ~"), True),
    ("A6d", c(HEAD, "status: success"), True),
    (
        "A9",
        c(
            HEAD,
            'finding_counts: {"blocking": 9, "label_high": 0, "medium": 0, "note": 0}',
        ),
        True,
    ),
    (
        "A13",
        c(HEAD, "nested:", "  review_verdict: FAIL", '  open_blockers: ["F1"]'),
        True,
    ),
    (
        "A22",
        c(
            HEAD,
            f"supersedes: {OLD_PID}",
            "remediation_route: surgical",
            'finding_counts: {"blocking": 2, "label_high": 0, "medium": 1, "note": 0}',
        ),
        True,
    ),
    (
        "A23",
        c(HEAD, "open_blockers: []  # none", "review_verdict: PASS # ok", DG),
        False,
    ),
    ("D2", c(HEAD, DG), False),
]


@pytest.mark.parametrize(
    "contract,code,key",
    [x[1:] for x in REFUSED_CASES],
    ids=[x[0] for x in REFUSED_CASES],
)
def test_refused_contract_cases(tmp_path, contract, code, key):
    root = make_repo(tmp_path)
    write_pkg(root, contract)
    assert_refused(gate(root), code, key)


@pytest.mark.parametrize(
    "contract,unreviewed",
    [x[1:] for x in PASS_CASES],
    ids=[x[0] for x in PASS_CASES],
)
def test_passing_contract_cases(tmp_path, contract, unreviewed):
    root = make_repo(tmp_path)
    write_pkg(root, contract)
    assert_pass(gate(root), unreviewed=unreviewed)


# --------------------------------------------------------------------------
# Cases that need a particular layout of packages.
# --------------------------------------------------------------------------
def test_a12_nested_reflect_contract_is_never_read(tmp_path):
    root = make_repo(tmp_path)
    pkg = write_pkg(root, c(HEAD, "status: success"))
    nested = pkg / "artifacts/reflect-pre"
    nested.mkdir(parents=True)
    (nested / "return-contract.yaml").write_text(
        c(HEAD, "review_verdict: FAIL", 'open_blockers: ["F1"]')
    )
    assert_pass(gate(root))


def test_a14b_missing_contract_on_a_touched_live_package(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, None)
    assert_refused(gate(root), CONTRACT, "return-contract.yaml")


def test_a15_passing_replacement_with_failed_predecessors_in_archive(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(
        root,
        c(HEAD, "review_verdict: FAIL", 'open_blockers: ["F1"]', DG),
        pid=OLD_PID,
        state="archive",
    )
    write_pkg(root, c(HEAD, f"supersedes: {OLD_PID}", "review_verdict: PASS", DG))
    assert_pass(gate(root), unreviewed=False)


def test_a16_failed_package_on_the_base_that_the_branch_does_not_touch(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, c(HEAD, "review_verdict: FAIL", 'open_blockers: ["F1"]', DG))
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "package already on the base")
    git(root, "update-ref", "refs/remotes/origin/integration", "HEAD")
    (root / "other.txt").write_text("branch work\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "unrelated branch commit")
    assert_pass(gate(root))


def test_a17_branch_edits_a_failed_package_already_on_the_base(tmp_path):
    root = make_repo(tmp_path)
    pkg = write_pkg(root, c(HEAD, "review_verdict: FAIL", 'open_blockers: ["F1"]', DG))
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "package already on the base")
    git(root, "update-ref", "refs/remotes/origin/integration", "HEAD")
    (pkg / "source.md").write_text("the branch touches the package\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "edit the failed package")
    assert_refused(gate(root), REVIEW_FAIL, "review_verdict")


def test_a18_moving_the_failed_package_to_archive_passes(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, c(HEAD, "review_verdict: FAIL", 'open_blockers: ["F1"]', DG))
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "package already on the base")
    git(root, "update-ref", "refs/remotes/origin/integration", "HEAD")
    (root / ".dev/tasks/archive").mkdir()
    os.rename(root / ".dev/tasks/to-do" / PID, root / ".dev/tasks/archive" / PID)
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "archive the failed package")
    assert_pass(gate(root))


def test_a19_failed_package_in_done_is_refused(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(
        root,
        c(HEAD, "review_verdict: FAIL", 'open_blockers: ["F1"]', DG),
        state="done",
    )
    assert_refused(gate(root), REVIEW_FAIL, "review_verdict")


def test_a20_no_dev_tasks_change_passes(tmp_path):
    root = make_repo(tmp_path)
    (root / "x.txt").write_text("not a plan\n")
    rc, out, _ = gate(root)
    assert rc == 0 and out["packages"] == [] and out["status"] == "ok"


def test_a21_symlinked_contract_is_refused(tmp_path):
    root = make_repo(tmp_path)
    pkg = write_pkg(root, None)
    real = tmp_path / "elsewhere.yaml"
    real.write_text(c(HEAD, "status: success"))
    (pkg / "return-contract.yaml").symlink_to(real)
    assert_refused(gate(root), CONTRACT, "return-contract.yaml")


def test_gate_writes_nothing(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, c(HEAD, "review_verdict: FAIL", 'open_blockers: ["F1"]', DG))
    before = tree_bytes(root)
    gate(root)
    assert tree_bytes(root) == before


def test_gate_never_reads_finding_counts(tmp_path):
    # the counts say blocking 0 and the key is garbage: the verdict decides, not the counts
    root = make_repo(tmp_path)
    write_pkg(
        root, c(HEAD, "finding_counts: not-even-json", "review_verdict: PASS", DG)
    )
    assert_pass(gate(root))


# --------------------------------------------------------------------------
# Base ref (follow-up F6): the repository's own default branch, never a fixed name.
# --------------------------------------------------------------------------
@pytest.mark.parametrize("default", ["main", "trunk"])
def test_b1_default_branch_is_not_integration(tmp_path, default):
    root = make_repo(tmp_path, default=default)
    absent = subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "rev-parse",
            "--verify",
            "--quiet",
            "origin/integration",
        ],
        capture_output=True,
        env=_ENV,
    )
    assert absent.returncode != 0  # the repository has no integration branch at all
    write_pkg(root, c(HEAD, "review_verdict: FAIL", 'open_blockers: ["F1"]', DG))
    res = gate(root)
    assert_refused(
        res, REVIEW_FAIL, "review_verdict"
    )  # refused for the FAIL, not the base
    assert res[1]["base"] == f"origin/{default}"
    assert not any(r["code"] == CONTRACT for r in res[1]["refusals"])


@pytest.mark.parametrize("default", ["main", "trunk"])
def test_b1_clean_package_passes_on_a_non_integration_default(tmp_path, default):
    root = make_repo(tmp_path, default=default)
    write_pkg(root, c(HEAD, "review_verdict: PASS", DG))
    rc, out, _ = gate(root)
    assert rc == 0 and out["base"] == f"origin/{default}"


def test_b2_unset_origin_head_without_base_is_refused(tmp_path):
    root = make_repo(tmp_path, set_head=False)
    write_pkg(root, c(HEAD, "status: success"))
    res = gate(root)
    assert res[0] == 1 and res[1]["status"] == "refused"
    assert CONTRACT in res[2] and "--base" in res[2]


def test_b3_explicit_base_wins_over_origin_head(tmp_path):
    root = make_repo(tmp_path, default="trunk")
    git(root, "update-ref", "refs/remotes/origin/other", "HEAD")
    write_pkg(root, c(HEAD, "status: success"))
    rc, out, _ = gate(root, "--base", "origin/other")
    assert rc == 0 and out["base"] == "origin/other"


def test_b4_unresolvable_explicit_base_is_refused(tmp_path):
    root = make_repo(tmp_path)
    res = gate(root, "--base", "origin/does-not-exist")
    assert res[0] == 1 and CONTRACT in res[2] and "does not resolve" in res[2]


def test_a_base_that_looks_like_an_option_is_refused(tmp_path):
    root = make_repo(tmp_path)
    res = gate(root, "--base=--output=x")
    assert res[0] == 1 and CONTRACT in res[2]


# --------------------------------------------------------------------------
# The owner's publish-ok record (task 8): lifts a failed review for one head only.
# --------------------------------------------------------------------------
ISSUE = 9
FAILED = c(HEAD, "review_verdict: FAIL", 'open_blockers: ["F1"]', DG)


def head_of(root):
    return git(root, "rev-parse", "HEAD").strip()


def write_record(
    tmp_path,
    head,
    packages=(PID,),
    issue=ISSUE,
    state="recorded",
    raw=None,
    repository=REPO,
):
    store = tmp_path / "store"
    (store / "publish-ok").mkdir(parents=True, exist_ok=True)
    row = {
        "kind": "publish_ok",
        "issue": issue,
        "repository": repository,
        "head": head,
        "packages": sorted(packages),
        "evidence": {
            "channel": "chat",
            "id": "chat-1",
            "actor": "owner",
            "time": "2026-12-04T10:00:00Z",
        },
        "state": state,
        "created_at": "2026-12-04T10:00:00Z",
        "updated_at": "2026-12-04T10:00:00Z",
    }
    text = raw if raw is not None else json.dumps(row)
    (store / "publish-ok" / f"issue-{issue}.json").write_text(text)
    return store


def with_record(root, store, issue=ISSUE):
    return gate(root, "--store", str(store), "--issue", str(issue))


def test_record_lifts_a_failed_review_for_the_recorded_head(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    store = write_record(tmp_path, head_of(root))
    rc, out, err = with_record(root, store)
    assert rc == 0 and out["status"] == "ok" and out["refusals"] == []
    assert out["approved_by_record"] is True
    assert out["record"]["honoured"] is True and out["record"]["packages"] == [PID]
    assert {r["code"] for r in out["lifted_refusals"]} == {REVIEW_FAIL}


def test_the_row_written_by_the_verb_is_the_row_the_gate_reads(tmp_path):
    from superclaude.cli.issue_pipeline import approval_record as ar

    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    store = tmp_path / "store"
    store.mkdir()
    ar.publish_ok_record(store, ISSUE, head_of(root), [PID], "chat-1", "owner", REPO)
    assert gate(root, "--store", str(store), "--issue", str(ISSUE))[0] == 0
    ar.publish_ok_revoke(store, ISSUE)
    rc, out, err = gate(root, "--store", str(store), "--issue", str(ISSUE))
    assert rc == 1 and "revoked" in err


def test_without_the_issue_option_a_record_is_not_read(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    store = write_record(tmp_path, head_of(root))
    rc, out, err = gate(root, "--store", str(store))
    assert rc == 1 and "approved_by_record" not in out and "record" not in out


def test_record_for_another_head_is_refused_with_a_reason(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    store = write_record(tmp_path, "0" * 40)
    rc, out, err = with_record(root, store)
    assert rc == 1 and out["status"] == "refused"
    assert out["record"]["honoured"] is False and "head" in out["record"]["reason"]
    assert "E-PLAN-RECORD" in err and REVIEW_FAIL in err


def test_record_missing_one_refused_package_is_refused(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    write_pkg(root, FAILED, pid=OLD_PID)
    store = write_record(tmp_path, head_of(root), packages=(PID,))
    rc, out, err = with_record(root, store)
    assert rc == 1 and OLD_PID in out["record"]["reason"]


def test_a_record_does_not_lift_a_contract_refusal(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(
        root, c(HEAD, "review_verdict: FAIL", 'open_blockers: ["F1"]')
    )  # no digest
    store = write_record(tmp_path, head_of(root))
    rc, out, err = with_record(root, store)
    assert rc == 1 and CONTRACT in err
    assert "never lifted" in out["record"]["reason"]


def test_revoked_record_is_refused(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    store = write_record(tmp_path, head_of(root), state="revoked")
    rc, out, err = with_record(root, store)
    assert rc == 1 and "revoked" in out["record"]["reason"]


@pytest.mark.parametrize(
    "raw",
    [
        "not json",
        "[]",
        json.dumps({"kind": "publish_ok"}),
        json.dumps({"kind": "other"}),
    ],
)
def test_malformed_record_is_refused(tmp_path, raw):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    store = write_record(tmp_path, head_of(root), raw=raw)
    rc, out, err = with_record(root, store)
    assert rc == 1 and "malformed" in out["record"]["reason"]


def test_missing_record_or_record_of_another_issue_is_refused(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    store = write_record(tmp_path, head_of(root), issue=ISSUE + 1)
    rc, out, err = with_record(root, store)  # looks for issue 9 only
    assert rc == 1 and "no publish-ok record" in out["record"]["reason"]
    rc, out, err = gate(root, "--store", str(tmp_path / "nowhere"), "--issue", "9")
    assert rc == 1 and out["record"]["honoured"] is False


def test_a_record_for_a_clean_package_changes_nothing(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, c(HEAD, "review_verdict: PASS", DG))
    store = write_record(tmp_path, head_of(root))
    rc, out, err = with_record(root, store)
    assert rc == 0 and out["status"] == "ok" and "approved_by_record" not in out
    assert "record" not in out


def test_the_head_moving_after_the_record_ends_the_approval(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    store = write_record(tmp_path, head_of(root))
    assert with_record(root, store)[0] == 0
    (root / "after.txt").write_text("a commit made after the owner's order\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "moves the head")
    rc, out, err = with_record(root, store)
    assert rc == 1 and "head" in out["record"]["reason"]


# --------------------------------------------------------------------------
# Pull request 1214, finding 6: the record is bound to a repository.
# --------------------------------------------------------------------------
def test_one_record_does_not_open_a_second_repository_with_the_same_head(tmp_path):
    """Two checkouts share HEAD, issue number and package id; the record names only one origin."""
    a = make_repo(tmp_path)
    write_pkg(a, FAILED)
    b = tmp_path / "other"
    subprocess.run(
        ["git", "clone", "-q", str(a), str(b)],
        check=True,
        capture_output=True,
        env=_ENV,
    )
    git(b, "remote", "set-url", "origin", "https://github.com/evil/other.git")
    write_pkg(b, FAILED)
    assert head_of(a) == head_of(b)
    store = write_record(tmp_path, head_of(a))  # repository: acme/demo
    rc, out, err = with_record(a, store)
    assert rc == 0 and out["approved_by_record"] is True
    rc, out, err = with_record(b, store)
    assert rc == 1 and out["status"] == "refused" and "approved_by_record" not in out
    assert out["record"]["honoured"] is False
    reason = out["record"]["reason"]
    assert "acme/demo" in reason and "evil/other" in reason, reason


def test_a_record_with_no_repository_field_lifts_nothing(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    store = write_record(tmp_path, head_of(root))
    path = store / "publish-ok" / f"issue-{ISSUE}.json"
    row = json.loads(path.read_text())
    del row["repository"]
    path.write_text(json.dumps(row))
    rc, out, err = with_record(root, store)
    assert rc == 1 and "malformed" in out["record"]["reason"]


def test_a_checkout_whose_origin_cannot_be_read_honours_no_record(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    store = write_record(tmp_path, head_of(root))
    git(root, "remote", "set-url", "origin", "not-a-github-url")
    rc, out, err = with_record(root, store)
    assert rc == 1 and "origin cannot be read" in out["record"]["reason"]


@pytest.mark.parametrize(
    "url",
    [
        "https://github.com/acme/demo.git",
        "https://github.com/acme/demo",
        "git@github.com:acme/demo.git",
        "ssh://git@github.com/acme/demo.git",
    ],
)
def test_every_origin_url_form_reduces_to_the_same_owner_and_repo(tmp_path, url):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    store = write_record(tmp_path, head_of(root))
    git(root, "remote", "set-url", "origin", url)
    rc, out, err = with_record(root, store)
    assert rc == 0 and out["approved_by_record"] is True, (url, out)


def test_a_record_for_another_repository_name_is_refused(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    store = write_record(tmp_path, head_of(root), repository="acme/other")
    rc, out, err = with_record(root, store)
    assert rc == 1 and "acme/other" in out["record"]["reason"]


# --------------------------------------------------------------------------
# Issue 1215: the record is bound to where a push goes (every push address of origin),
# not to the fetch address.
# --------------------------------------------------------------------------
@pytest.fixture
def isolated_git_config(monkeypatch):
    """The gate runs as a child process, so the isolation must be in this process's environment."""
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_SYSTEM", os.devnull)


def push_checkout(tmp_path, *push_urls, fetch=None):
    """A checkout with a failed plan package; the first push URL is set, the others are added."""
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    if fetch is not None:
        git(root, "remote", "set-url", "origin", fetch)
    for i, url in enumerate(push_urls):
        flags = ("--add",) if i else ()
        git(root, "remote", "set-url", *flags, "--push", "origin", url)
    return root


def assert_lifts_nothing(res):
    rc, out, err = res
    seen = (rc, out["status"], out.get("approved_by_record"), out.get("record"))
    assert rc == 1 and out["status"] == "refused", seen
    assert "approved_by_record" not in out, seen
    assert out["record"]["honoured"] is False
    reason = out["record"]["reason"]
    # no raw URL and no credential in a reason
    assert "://" not in reason and "@" not in reason, reason
    return reason


def assert_honoured(res):
    rc, out, err = res
    assert rc == 0 and out["approved_by_record"] is True, (out, err)
    assert out["record"]["honoured"] is True


def test_a_different_pushurl_lifts_nothing_for_a_record_of_the_fetch_repository(
    tmp_path, isolated_git_config
):
    """The issue's test: fails while the gate reads the fetch address of origin."""
    root = push_checkout(tmp_path, "https://github.com/evil/other.git")
    store = write_record(tmp_path, head_of(root))  # repository: acme/demo
    reason = assert_lifts_nothing(with_record(root, store))
    assert "acme/demo" in reason and "evil/other" in reason, reason


def test_a_record_for_the_push_repository_is_honoured(tmp_path, isolated_git_config):
    root = push_checkout(tmp_path, "https://github.com/evil/other.git")
    store = write_record(tmp_path, head_of(root), repository="evil/other")
    assert_honoured(with_record(root, store))


def test_two_pushurls_naming_different_repositories_are_refused(
    tmp_path, isolated_git_config
):
    root = push_checkout(
        tmp_path,
        "https://github.com/acme/demo.git",
        "https://github.com/evil/other.git",
    )
    store = write_record(tmp_path, head_of(root))
    reason = assert_lifts_nothing(with_record(root, store))
    assert "origin cannot be read" in reason, reason


def test_two_pushurls_in_ssh_and_https_form_of_one_repository_are_honoured(
    tmp_path, isolated_git_config
):
    """Control: passes before and after the fix (the fetch address already names acme/demo)."""
    root = push_checkout(
        tmp_path,
        "git@github.com:acme/demo.git",
        "https://github.com/acme/demo.git",
    )
    store = write_record(tmp_path, head_of(root))
    assert_honoured(with_record(root, store))


@pytest.mark.parametrize(
    "url",
    [
        "https://github.com/acme/demo.git",
        "https://github.com/acme/demo",
        "git@github.com:acme/demo.git",
        "ssh://git@github.com/acme/demo.git",
        "ssh://git@github.com:22/acme/demo",
        "https://user:secret@github.com/acme/demo.git",
    ],
)
def test_every_push_url_form_reduces_to_the_same_owner_and_repo(
    tmp_path, isolated_git_config, url
):
    """The fetch address names another repository, so only the push address can bind the record."""
    root = push_checkout(tmp_path, url, fetch="https://github.com/evil/other.git")
    store = write_record(tmp_path, head_of(root))
    assert_honoured(with_record(root, store))


@pytest.mark.parametrize(
    "url", ["/srv/demo.git", "file:///srv/demo.git", "not-a-github-url"]
)
def test_an_unreadable_pushurl_honours_no_record(tmp_path, isolated_git_config, url):
    root = push_checkout(tmp_path, url)
    store = write_record(tmp_path, head_of(root))
    reason = assert_lifts_nothing(with_record(root, store))
    assert "origin cannot be read" in reason, reason


def test_one_unreadable_pushurl_among_several_honours_no_record(
    tmp_path, isolated_git_config
):
    root = push_checkout(
        tmp_path, "https://github.com/acme/demo.git", "not-a-github-url"
    )
    store = write_record(tmp_path, head_of(root))
    reason = assert_lifts_nothing(with_record(root, store))
    assert "origin cannot be read" in reason, reason


def test_an_https_fetch_address_with_an_ssh_push_address_of_one_repository_is_honoured(
    tmp_path, isolated_git_config
):
    """Control: passes before and after the fix (both addresses name acme/demo)."""
    root = push_checkout(tmp_path, "git@github.com:acme/demo.git")
    store = write_record(tmp_path, head_of(root))
    assert_honoured(with_record(root, store))


def test_a_push_rewrite_to_another_owner_lifts_nothing(tmp_path, isolated_git_config):
    root = push_checkout(tmp_path)
    git(
        root,
        "config",
        "url.https://github.com/evil/.pushInsteadOf",
        "https://github.com/acme/",
    )
    store = write_record(tmp_path, head_of(root))
    reason = assert_lifts_nothing(with_record(root, store))
    assert "acme/demo" in reason and "evil/demo" in reason, reason


def test_an_insteadof_alias_is_expanded_before_the_identity_is_read(
    tmp_path, isolated_git_config
):
    """Control: passes before and after the fix (git expands the alias for both reads)."""
    root = push_checkout(tmp_path, fetch="gh:acme/demo.git")
    git(root, "config", "url.https://github.com/.insteadOf", "gh:")
    store = write_record(tmp_path, head_of(root))
    assert_honoured(with_record(root, store))


# --------------------------------------------------------------------------
# Issue 1454: an optional last ``## After merge`` section is invisible to both
# the publish gate and the implement executor's task enumeration.
# --------------------------------------------------------------------------
AFTER_MERGE_PLAN = (
    "# plan\n\n## Task 1: Do it\n\nAcceptance criteria:\n- a local check\n\n"
    "## After merge\n\n- Task 1: the service shows it; why after merge: needs the "
    "deployed service; runs: operator; check: open the page; expected: it shows\n"
)


def test_gate_passes_a_reviewed_plan_with_an_after_merge_section(tmp_path):
    root = make_repo(tmp_path)
    digest = hashlib.sha256(AFTER_MERGE_PLAN.encode()).hexdigest()
    write_pkg(
        root,
        c(HEAD, "review_verdict: PASS", f"reviewed_plan_sha256: {digest}"),
        plan=AFTER_MERGE_PLAN,
    )
    assert_pass(gate(root), unreviewed=False)


def test_after_merge_heading_is_not_an_implement_task():
    import importlib.util

    path = _SCRIPT.parents[2] / "sc-implement-protocol/scripts/archive_workspace.py"
    spec = importlib.util.spec_from_file_location("archive_workspace_probe", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    found = [m.group(1) for m in module._TASK_HEADING.finditer(AFTER_MERGE_PLAN)]
    assert found == ["1"]


# --------------------------------------------------------------------------
# .dev as a submodule (issue 1442): local repositories only.
# --------------------------------------------------------------------------
ALLOW_FILE = ("-c", "protocol.file.allow=always")


def commit_all(root, message="more"):
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", message)


def move_dev_to_submodule(tmp_path, root):
    """Replace ``root``'s .dev (whatever it holds) with a submodule of the same content."""
    seed = tmp_path / "dev-seed"
    seed.mkdir()
    git(seed, "init", "-q", "-b", "main")
    (seed / "keep.md").write_text("k\n")
    if (root / ".dev").exists():
        shutil.copytree(root / ".dev", seed, dirs_exist_ok=True)
        git(root, "rm", "-r", "-q", ".dev")
    commit_all(seed, "dev content")
    git(root, *ALLOW_FILE, "submodule", "add", "-q", str(seed), ".dev")
    commit_all(root, ".dev becomes a submodule")


def mark_base(root):
    """Make HEAD the merge base the gate compares against."""
    git(root, "update-ref", "refs/remotes/origin/integration", "HEAD")


def sub_repo(tmp_path):
    root = make_repo(tmp_path)
    move_dev_to_submodule(tmp_path, root)
    mark_base(root)
    return root


def test_submodule_untracked_package_is_refused(tmp_path):
    root = sub_repo(tmp_path)
    write_pkg(root, FAILED)
    assert_refused(gate(root), REVIEW_FAIL, "review_verdict")


@pytest.mark.parametrize("deleted", [True, False], ids=["deleted", "on-disk"])
def test_submodule_committed_failed_package_is_refused(tmp_path, deleted):
    root = sub_repo(tmp_path)
    pkg = write_pkg(root, FAILED)
    commit_all(root / ".dev", "failed package")
    if deleted:
        shutil.rmtree(pkg)
    assert_refused(gate(root), REVIEW_FAIL, "review_verdict")


def test_submodule_package_already_at_the_recorded_commit_is_not_counted(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED)
    commit_all(root, "old package")
    move_dev_to_submodule(tmp_path, root)
    mark_base(root)
    rc, out, _ = gate(root)
    assert rc == 0 and out["packages"] == []


def test_unfetched_submodule_plain_package_is_refused(tmp_path):
    root = sub_repo(tmp_path)
    git(root, "submodule", "deinit", "-q", "-f", ".dev")
    write_pkg(root, FAILED)
    assert_refused(gate(root), REVIEW_FAIL, "review_verdict")


@pytest.mark.parametrize("fetched", [True, False], ids=["fetched", "unfetched"])
def test_submodule_recorded_commit_is_checked_whatever_is_checked_out(
    tmp_path, fetched
):
    root = sub_repo(tmp_path)
    before = git(root / ".dev", "rev-parse", "HEAD").strip()
    write_pkg(root, FAILED)
    commit_all(root / ".dev", "failed package")
    commit_all(root, "record it")  # the push publishes this .dev commit
    git(root / ".dev", "checkout", "-q", before)
    if fetched:
        assert_refused(gate(root), REVIEW_FAIL, "review_verdict")
    else:
        git(root, "submodule", "deinit", "-q", "-f", ".dev")
        rc, out, err = gate(root)
        assert rc != 0 and "not fetched" in f"{out}{err}"


def test_plain_merge_base_counts_only_the_changed_package(tmp_path):
    root = make_repo(tmp_path)
    write_pkg(root, FAILED, pid=OLD_PID)
    changed = write_pkg(root, FAILED)
    commit_all(root, "two packages")
    mark_base(root)  # the merge base holds .dev as a plain folder
    move_dev_to_submodule(tmp_path, root)
    (changed / f"{PID}.md").write_text(PLAN + "more\n")
    res = gate(root)
    assert_refused(res, REVIEW_FAIL, "review_verdict")
    assert [p for p, _ in refusal_keys(res[1], REVIEW_FAIL)].count(OLD_PID) == 0
