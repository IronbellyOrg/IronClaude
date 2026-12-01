import json

import pytest

from superclaude.cli.estimate import visibility as v


def runner_for(rc, payload):
    calls = []

    def run(args):
        calls.append(args)
        return rc, payload if isinstance(payload, str) else json.dumps(payload)

    run.calls = calls
    return run


def test_public_repo_is_public_and_call_is_read_only():
    run = runner_for(0, {"visibility": "public", "archived": False})
    assert v.classify("IronbellyOrg/IronClaude", run) == v.PUBLIC
    assert run.calls == [
        ["gh", "api", "repos/IronbellyOrg/IronClaude", "--method", "GET"]
    ]


@pytest.mark.parametrize(
    "rc,payload",
    [
        (0, {"visibility": "private", "archived": False}),
        (0, {"visibility": "internal", "archived": False}),
        (0, {"visibility": "public", "archived": True}),
        (1, {"message": "Not Found", "status": "404"}),
        (1, ""),
        (0, "not json"),
        (0, {"archived": False}),
        (0, ["visibility"]),
    ],
)
def test_everything_else_is_non_public(rc, payload):
    assert v.classify("IronbellyOrg/x", runner_for(rc, payload)) == v.NON_PUBLIC


def test_network_error_is_non_public():
    def boom(args):
        raise OSError("network down")

    assert v.classify("IronbellyOrg/x", boom) == v.NON_PUBLIC


@pytest.mark.parametrize("name", ["", "noslash", "a/b/c", "/b", "a/"])
def test_malformed_name_is_non_public_without_a_call(name):
    run = runner_for(0, {"visibility": "public", "archived": False})
    assert v.classify(name, run) == v.NON_PUBLIC
    assert run.calls == []


def test_pending_roots(tmp_path):
    assert v.pending_root(v.PUBLIC, tmp_path) == tmp_path / "dataset" / "pending"
    assert v.pending_root(v.NON_PUBLIC, tmp_path) == tmp_path / "local" / "pending"


def test_public_record_goes_to_committed_pending(tmp_path):
    p = tmp_path / "dataset" / "pending" / "raw" / "a.json"
    assert v.write_record(v.PUBLIC, p, "{}\n", tmp_path) == p
    assert p.read_text() == "{}\n"


def test_non_public_record_goes_to_local_pending(tmp_path):
    p = tmp_path / "local" / "pending" / "raw" / "a.json"
    v.write_record(v.NON_PUBLIC, p, "{}\n", tmp_path)
    assert p.exists()


def test_non_public_record_to_committed_path_raises(tmp_path):
    for bad in (
        tmp_path / "dataset" / "pending" / "a.json",
        tmp_path / "dataset" / "x" / "a.json",
        tmp_path / "evidence" / "a.md",
        tmp_path / "local_not" / "a.json",
    ):
        with pytest.raises(v.RouteError):
            v.write_record(v.NON_PUBLIC, bad, "x", tmp_path)
        assert not bad.exists()


def test_public_record_outside_pending_raises(tmp_path):
    with pytest.raises(v.RouteError):
        v.write_record(v.PUBLIC, tmp_path / "evidence" / "a.json", "x", tmp_path)
    with pytest.raises(v.RouteError):
        v.write_record(v.PUBLIC, tmp_path / "dataset" / "abc" / "a.json", "x", tmp_path)


def test_path_traversal_out_of_local_raises(tmp_path):
    with pytest.raises(v.RouteError):
        v.write_record(
            v.NON_PUBLIC,
            tmp_path / "local" / ".." / "dataset" / "pending" / "a",
            "x",
            tmp_path,
        )


def test_per_record_write_under_local_is_allowed_beyond_pending(tmp_path):
    # P-1: Task 11 writes local/evidence/registry-per-claim-local.md
    p = tmp_path / "local" / "evidence" / "registry-per-claim-local.md"
    v.write_record(v.NON_PUBLIC, p, "rows\n", tmp_path)
    v.write_record(
        v.PUBLIC, tmp_path / "local" / "evidence" / "x.md", "rows\n", tmp_path
    )
    assert p.exists()


def test_aggregate_counts_only(tmp_path):
    p = v.write_aggregate_counts(
        "IronbellyOrg/priv", {"claims": 3, "closed": 10}, tmp_path
    )
    assert (
        p == tmp_path / "dataset" / "pending" / "aggregate" / "IronbellyOrg__priv.json"
    )
    assert json.loads(p.read_text())["counts"] == {"claims": 3, "closed": 10}
    assert p.read_text().endswith("}\n")
    for bad in (
        {},
        {"claims": "3"},
        {"claims": 1.5},
        {"claims": True},
        {"claims": [1]},
    ):
        with pytest.raises(v.RouteError):
            v.write_aggregate_counts("IronbellyOrg/priv", bad, tmp_path)


def _seed(tmp_path):
    (tmp_path / "dataset" / "pending").mkdir(parents=True)
    (tmp_path / "dataset" / "pending" / "d.json").write_text("d")
    (tmp_path / "local" / "pending").mkdir(parents=True)
    (tmp_path / "local" / "pending" / "transcript-intervals.jsonl").write_text("t")


def test_finalize_moves_both_pending_roots(tmp_path):
    _seed(tmp_path)
    v.finalize("abc123def456", tmp_path)
    assert (tmp_path / "dataset" / "abc123def456" / "d.json").read_text() == "d"
    assert (tmp_path / "local" / "abc123def456" / "transcript-intervals.jsonl").exists()
    assert not (tmp_path / "dataset" / "pending").exists()
    assert not (tmp_path / "local" / "pending").exists()


def test_finalize_refuses_existing_identifier_and_moves_nothing(tmp_path):
    _seed(tmp_path)
    (tmp_path / "local" / "abc123def456").mkdir()
    with pytest.raises(v.RouteError):
        v.finalize("abc123def456", tmp_path)
    assert (tmp_path / "dataset" / "pending" / "d.json").exists()
    assert (tmp_path / "local" / "pending" / "transcript-intervals.jsonl").exists()


def test_finalize_refuses_bad_id_and_empty_state(tmp_path):
    _seed(tmp_path)
    for bad in ("", "../x", "a/b", "x.y"):
        with pytest.raises(v.RouteError):
            v.finalize(bad, tmp_path)
    empty = tmp_path / "empty"
    empty.mkdir()
    with pytest.raises(v.RouteError):
        v.finalize("abc", empty)
