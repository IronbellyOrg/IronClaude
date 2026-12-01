import json
import shutil
from decimal import Decimal
from pathlib import Path

import pytest

from superclaude.cli.estimate import acquire, adapters, records, visibility
from superclaude.cli.estimate import build_dataset as bd
from tests.estimate.test_records import REPO, claim, issue, make_raw, pr

REPO_ROOT = Path(__file__).resolve().parents[2]
POLICY_SRC = REPO_ROOT / ".dev" / "estimation" / "policy.json"
PLAIN = {
    "id": 12,
    "created_at": "2026-01-01T01:00:00Z",
    "updated_at": "2026-01-01T01:00:00Z",
    "body": "hello",
    "user": {"type": "User"},
}  # a comment without the claim marker: issue 2 is excluded as unclaimed


def prepare(
    tmp_path, visibility="public", issues=None, comments=None, pulls=None, listed=(1,)
):
    """A root with policy files, a synthetic raw folder and a survey that lists it."""
    issues = issues if issues is not None else [issue(1), issue(2)]
    comments = comments if comments is not None else {1: [claim(11)], 2: [PLAIN]}
    pulls = pulls if pulls is not None else [pr(10, ref="issue-1")]
    make_raw(tmp_path, issues, comments, pulls)
    root = tmp_path / "estimation"
    shutil.copy(POLICY_SRC, root / "policy.json")
    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
    (root / "policy-hash.txt").write_text(f"{digest} initial freeze\n")
    survey = {
        "in_scope": [REPO],
        "read_time": "2026-11-30T12:00:00Z",
        "repositories": [
            {
                "repository": REPO,
                "visibility": visibility,
                "claim_issue_numbers": list(listed),
            }
        ],
    }
    if visibility == "public":
        (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
    else:
        raw_src = root / "dataset" / "pending" / "raw"
        (root / "local" / "pending").mkdir(parents=True)
        shutil.move(str(raw_src), str(root / "local" / "pending" / "raw"))
        (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
        (root / "local" / "pending" / "survey-local.json").write_text(
            json.dumps(survey)
        )
    return root


def outputs(root):
    files = {}
    for side in ("dataset", "local"):
        for name in (
            "dataset.jsonl",
            "rejects.jsonl",
            "manifest.json",
            "manifest-local.json",
        ):
            p = root / side / "pending" / name
            if p.is_file():
                files[f"{side}/{name}"] = p.read_bytes()
    return files


def build(root, **kw):
    return bd.run(root, summary_dir=None, **kw)


def test_two_builds_of_the_same_inputs_are_byte_identical(tmp_path):
    root = prepare(tmp_path)
    build(root)
    first = outputs(root)
    build(root)
    assert outputs(root) == first
    other = prepare(tmp_path / "again")
    build(other)
    assert outputs(other) == first  # independent of where and when the build runs
    assert {
        "dataset/dataset.jsonl",
        "dataset/rejects.jsonl",
        "dataset/manifest.json",
    } <= set(first)


def test_stored_raw_pages_match_their_hashes(tmp_path):
    root = prepare(tmp_path)
    build(root)
    folder = root / "dataset" / "pending" / "raw" / REPO.replace("/", "__")
    assert acquire.load_pages(
        folder, "comments", "comments-1-"
    )  # raises on a hash mismatch
    assert bd.tree_hash(folder) == build(root)["source_hashes"][f"raw/{REPO}"]


def test_outputs_have_one_final_newline_no_trailing_spaces_and_ordered_keys(tmp_path):
    root = prepare(tmp_path, issues=[issue(2), issue(1)])
    build(root)
    for name, data in outputs(root).items():
        if not data:  # an empty ledger is an empty file
            continue
        assert data.endswith(b"\n") and not data.endswith(b"\n\n"), name
        assert all(not line.endswith((b" ", b"\t")) for line in data.split(b"\n")), name
    lines = (root / "dataset/pending/dataset.jsonl").read_text().splitlines()
    rows = [json.loads(ln) for ln in lines]
    assert [r["record_key"] for r in rows] == sorted(r["record_key"] for r in rows)
    assert list(rows[0]) == list(records.FIELDS)
    assert '"elapsed_hours":14.000000' in lines[0]


def test_decimals_print_as_plain_numbers_and_a_float_is_refused():
    assert (
        bd.dumps({"a": Decimal("14.000000"), "b": Decimal("0.5")})
        == '{"a":14.000000,"b":0.5}'
    )
    with pytest.raises(bd.BuildError):
        bd.dumps({"a": 1.5})


def test_the_manifest_holds_policy_rule_thresholds_hashes_counts_and_a_null_snapshot_id(
    tmp_path,
):
    root = prepare(tmp_path)
    manifest = build(root)
    on_disk = json.loads((root / "dataset/pending/manifest.json").read_text())
    assert on_disk == manifest
    policy = json.loads(POLICY_SRC.read_text())
    assert manifest["policy_sha256"] == bd.sha256_bytes(POLICY_SRC.read_bytes())
    assert manifest["gap_rule"] == "min(gap, T)" and manifest[
        "idle_thresholds_seconds"
    ] == [300, 900, 1800]
    assert (
        manifest["idle_thresholds_seconds"]
        == policy["idle_thresholds_seconds"]["illustration"]
    )
    assert (
        manifest["snapshot_id"] is None
        and manifest["extractor_version"] == bd.EXTRACTOR_VERSION
    )
    assert (
        manifest["included"] == 1
        and manifest["excluded"] == 1
        and manifest["raw_data_captured"] == "2026-11-30"
    )
    assert set(manifest["source_hashes"]) == {"survey.json", f"raw/{REPO}"}
    assert (
        manifest["transcript_interval_sha256"] is None
        and manifest["registry_sha256"] is None
    )
    assert not any(
        k in manifest for k in ("built_at", "created_at", "run_time", "timestamp")
    )


def test_the_summary_files_a_record_cross_checks_are_in_the_source_hashes(tmp_path):
    root = prepare(tmp_path)
    summaries = tmp_path / "issues"
    (summaries / "1").mkdir(parents=True)
    summary = summaries / "1" / "issue-summary.md"
    summary.write_text("- Effort estimate: 8 hours\n")
    first = bd.run(root, summary_dir=summaries)
    key = f"issue-summaries/{REPO}"
    assert key in first["source_hashes"]
    summary.write_text(
        "- Effort estimate: 6 hours\n"
    )  # an edited summary changes the records, so it must change the hashes
    second = bd.run(root, summary_dir=summaries)
    assert second["source_hashes"][key] != first["source_hashes"][key]
    ids = [
        bd.snapshot_id(m["policy_line"], m["source_hashes"]) for m in (first, second)
    ]
    assert ids[0] != ids[1]
    assert key not in build(root)["source_hashes"]  # no summary read, no entry


def test_the_builder_refuses_without_policy_json(tmp_path):
    root = prepare(tmp_path)
    (root / "policy.json").unlink()
    with pytest.raises(bd.PolicyMismatch, match="missing"):
        build(root)
    assert "dataset/dataset.jsonl" not in outputs(root)


def test_the_builder_refuses_after_an_edit_and_runs_after_a_line_with_a_reason_is_appended(
    tmp_path,
):
    root = prepare(tmp_path)
    build(root)
    policy = json.loads((root / "policy.json").read_text())
    policy["acquisition_retry_bound"]["illustration"] = 4
    (root / "policy.json").write_text(json.dumps(policy, indent=2) + "\n")
    with pytest.raises(bd.PolicyMismatch, match="differs from the last line"):
        build(root)
    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
    with (root / "policy-hash.txt").open("a") as fh:
        fh.write(f"{digest} retry bound changed to 4\n")
    assert build(root)["policy_sha256"] == digest


def test_the_snapshot_identifier_depends_on_every_input():
    base = dict(
        policy_line="aaa initial freeze",
        source_hashes={"survey.json": "s1", "raw/x": "r1"},
    )
    one = bd.snapshot_id(**base)
    assert len(one) == 12 and all(c in "0123456789abcdef" for c in one)
    assert bd.snapshot_id(**base) == one
    assert (
        bd.snapshot_id(**base, registry_hash="reg1") != one
    )  # a changed registry hash
    assert bd.snapshot_id(**base, registry_hash="reg1") != bd.snapshot_id(
        **base, registry_hash="reg2"
    )
    assert (
        bd.snapshot_id(**base, interval_hash="iv1") != one
    )  # a transcript interval file
    assert bd.snapshot_id(**base, interval_hash="iv1") != bd.snapshot_id(
        **base, interval_hash="iv2"
    )
    assert (
        bd.snapshot_id(**{**base, "policy_line": "aaa changed the floor"}) != one
    )  # last policy-hash.txt line
    assert (
        bd.snapshot_id(
            **{**base, "source_hashes": {"survey.json": "s1", "raw/x": "r2"}}
        )
        != one
    )


def test_a_manifest_carries_the_inputs_the_snapshot_identifier_is_computed_from(
    tmp_path,
):
    root = prepare(tmp_path)
    interval = tmp_path / "intervals.jsonl"
    interval.write_text('{"issue_key": "x/y#1"}\n')
    registry = tmp_path / "subsystems.json"
    registry.write_text("{}\n")
    plain = build(root)
    full = build(root, interval_path=interval, registry_path=registry)
    assert full["transcript_interval_sha256"] == bd.file_hash(interval) and full[
        "registry_sha256"
    ] == bd.file_hash(registry)
    ids = {
        bd.snapshot_id(
            m["policy_line"],
            m["source_hashes"],
            m["transcript_interval_sha256"],
            m["registry_sha256"],
        )
        for m in (plain, full)
    }
    assert len(ids) == 2


def test_a_non_public_repository_writes_its_records_under_local_and_the_committed_manifest_holds_counts_only(
    tmp_path,
):
    root = prepare(tmp_path, visibility="non_public")
    manifest = build(root)
    local_rows = (root / "local/pending/dataset.jsonl").read_text().splitlines()
    assert len(local_rows) == 1 and json.loads(local_rows[0])["issue_number"] == 1
    assert (root / "dataset/pending/dataset.jsonl").read_text() == ""
    assert (root / "dataset/pending/rejects.jsonl").read_text() == ""
    assert "no-claim-comment" in (root / "local/pending/rejects.jsonl").read_text()
    committed = (root / "dataset/pending/manifest.json").read_text()
    # the committed manifest names no non-public repository: one aggregate row of counts
    assert manifest["repositories"] == [
        {
            "repository": visibility.NON_PUBLIC_AGGREGATE,
            "visibility": "non_public",
            "included": 1,
            "excluded": 1,
            "claimed_acquired_not_listed": 0,
        }
    ]
    assert REPO not in committed and f"raw/{REPO}" not in manifest["source_hashes"]
    assert "claim-comment" not in committed and manifest["queries"] == {}
    # the named row and the private source hash stay in the git-ignored local manifest
    local = json.loads((root / "local/pending/manifest-local.json").read_text())
    assert [r["repository"] for r in local["repositories"]] == [REPO]
    assert f"raw/{REPO}" in local["source_hashes"]


def interval_file(tmp_path, rows):
    path = tmp_path / "transcript-intervals.jsonl"
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))
    return path


def intervals_for_issue_1():
    # the claim is at 2026-01-01T10:00:00Z and the pull request merges at 2026-01-02T00:00:00Z (14 h)
    def one(start, end):
        return adapters.make_interval(
            "transcript",
            REPO.lower() + "#1",
            start,
            end,
            "s1",
            "main",
            "user",
            "assistant",
        )

    return [
        one("2026-01-01T10:00:00Z", "2026-01-01T10:10:00Z"),
        one("2026-01-01T23:50:00Z", "2026-01-02T00:00:00Z"),
    ]


def test_records_carry_active_hours_for_every_policy_threshold_and_a_coverage_value(
    tmp_path,
):
    root = prepare(tmp_path)
    manifest = build(
        root, interval_path=interval_file(tmp_path, intervals_for_issue_1())
    )
    rows = [
        json.loads(ln)
        for ln in (root / "dataset/pending/dataset.jsonl").read_text().splitlines()
    ]
    assert rows
    for row in rows:
        assert [
            e["idle_seconds"] for e in row["active_hours_by_threshold"]
        ] == manifest["idle_thresholds_seconds"]
        assert row["active_coverage"] in ("complete", "partial", "unavailable")
    assert (
        rows[0]["active_coverage"] == "complete" and rows[0]["event_span_hours"] == 14.0
    )
    assert len(manifest["transcript_interval_sha256"]) == 64


def test_the_rebuild_with_an_interval_file_is_byte_identical(tmp_path):
    root = prepare(tmp_path)
    intervals = interval_file(tmp_path, intervals_for_issue_1())
    build(root, interval_path=intervals)
    first = outputs(root)
    build(root, interval_path=intervals)
    assert outputs(root) == first


def test_finalize_moves_both_pending_roots_into_folders_named_by_the_identifier(
    tmp_path,
):
    root = prepare(tmp_path)
    intervals = root / "local" / "pending" / "transcript-intervals.jsonl"
    intervals.parent.mkdir(parents=True, exist_ok=True)
    intervals.write_text("".join(json.dumps(r) + "\n" for r in intervals_for_issue_1()))
    manifest = build(root, interval_path=intervals)
    expected = bd.snapshot_id(
        manifest["policy_line"],
        manifest["source_hashes"],
        manifest["transcript_interval_sha256"],
        manifest["registry_sha256"],
    )
    sid = bd.finalize(root)
    assert sid == expected and len(sid) == 12
    assert (
        not (root / "dataset" / "pending").exists()
        and not (root / "local" / "pending").exists()
    )
    stored = json.loads((root / "dataset" / sid / "manifest.json").read_text())
    assert stored["snapshot_id"] == sid
    assert (
        root / "local" / sid / "transcript-intervals.jsonl"
    ).is_file()  # the interval file moves with the snapshot
    assert (
        json.loads((root / "local" / sid / "manifest-local.json").read_text())[
            "snapshot_id"
        ]
        == sid
    )


def test_a_changed_non_public_page_changes_the_identifier_and_the_public_manifest_names_nothing(
    tmp_path,
):
    ids = []
    for i, claim_id in enumerate((11, 12)):
        root = prepare(
            tmp_path / f"r{i}",
            visibility="non_public",
            comments={1: [claim(claim_id)], 2: [PLAIN]},
        )
        build(root)
        committed = (root / "dataset" / "pending" / "manifest.json").read_text()
        assert REPO not in committed and "non-public-sources" not in committed
        ids.append(bd.finalize(root))
    assert ids[0] != ids[1]  # the same survey, a different non-public page


def test_the_digest_of_the_non_public_sources_is_optional_and_stable():
    assert bd.local_sources_hash({}) is None and bd.local_sources_hash(None) is None
    one = bd.local_sources_hash({"raw/a/b": "h1", "raw/c/d": "h2"})
    assert one == bd.local_sources_hash({"raw/c/d": "h2", "raw/a/b": "h1"})
    assert one != bd.local_sources_hash({"raw/a/b": "h1", "raw/c/d": "h3"})
    base = bd.snapshot_id("p", {"survey.json": "s"}, "i", "r")
    assert base == bd.snapshot_id("p", {"survey.json": "s"}, "i", "r", None)
    assert base != bd.snapshot_id("p", {"survey.json": "s"}, "i", "r", one)


def test_an_identifier_folder_that_exists_is_never_overwritten(tmp_path):
    root = prepare(tmp_path)
    build(root)
    sid = bd.finalize(root)
    again = prepare(tmp_path / "again")
    build(again)
    (again / "dataset" / sid).mkdir()
    with pytest.raises(Exception, match="already exists"):
        bd.finalize(again)


def test_an_empty_population_stops_the_run(tmp_path):
    root = tmp_path / "estimation"
    store = acquire.Store(root, {REPO: "public"})
    for kind, name, data in (
        ("issues", "issues-p001", []),
        ("pulls", "pulls-list-p001", []),
        (
            "index",
            "index",
            {"closed_issues": [], "claimed_issues": {}, "pull_requests": {}},
        ),
    ):
        store.put(REPO, kind, name, data)
    shutil.copy(POLICY_SRC, root / "policy.json")
    (root / "policy-hash.txt").write_text(
        f"{bd.sha256_bytes(POLICY_SRC.read_bytes())} initial freeze\n"
    )
    survey = {
        "in_scope": [REPO],
        "repositories": [
            {"repository": REPO, "visibility": "public", "claim_issue_numbers": []}
        ],
    }
    (root / "dataset/pending/survey.json").write_text(json.dumps(survey))
    with pytest.raises(records.PopulationGuardError):
        build(root)


def test_postprocess_is_applied_before_the_records_are_written(tmp_path):
    root = prepare(tmp_path)

    def fill(rec, repo, vis):
        rec["subsystems"] = ["demo"]

    build(root, postprocess=fill)
    row = json.loads(
        (root / "dataset/pending/dataset.jsonl").read_text().splitlines()[0]
    )
    assert row["subsystems"] == ["demo"]


def test_inputs_can_come_from_another_folder_for_a_rebuild(tmp_path):
    root = prepare(tmp_path)
    snapshot = root / "dataset" / "first"
    shutil.copytree(root / "dataset" / "pending", snapshot)
    shutil.rmtree(root / "dataset" / "pending")
    out = bd.run(
        root, public_in=snapshot, local_in=root / "local" / "first", summary_dir=None
    )
    assert out["included"] == 1 and (root / "dataset/pending/dataset.jsonl").is_file()


# ---- Task 11: the rebuild with the draft registry ----


def tree_bytes(folder):
    return {
        p.relative_to(folder).as_posix(): p.read_bytes()
        for p in sorted(Path(folder).rglob("*"))
        if p.is_file()
    }


def test_a_manifest_names_its_input_snapshot_only_for_a_rebuild(tmp_path):
    root = prepare(tmp_path)
    assert "input_snapshot" not in build(root)
    assert build(root, input_snapshot="abc")["input_snapshot"] == "abc"


def test_the_rebuild_makes_a_new_snapshot_identifier_and_keeps_the_first_snapshot_untouched(
    tmp_path,
):
    from superclaude.cli.estimate import rebuild
    from superclaude.cli.estimate import table as tb
    from tests.estimate.test_classify_paths import first_snapshot

    root, first = first_snapshot(tmp_path)
    before = {side: tree_bytes(root / side / first) for side in ("dataset",)}
    first_manifest = json.loads(
        (root / "dataset" / first / "manifest.json").read_text()
    )
    new = rebuild.rebuild(first, root, summary_dir=None)
    assert new != first and len(new) == 12
    assert {
        side: tree_bytes(root / side / first) for side in ("dataset",)
    } == before  # the first snapshot is byte-identical
    manifest = json.loads((root / "dataset" / new / "manifest.json").read_text())
    assert manifest["snapshot_id"] == new and manifest["input_snapshot"] == first
    assert (
        manifest["registry_sha256"] == bd.file_hash(root / "subsystems.json")
        and first_manifest["registry_sha256"] is None
    )
    assert manifest["snapshot_id"] == bd.snapshot_id(
        manifest["policy_line"],
        manifest["source_hashes"],
        manifest["transcript_interval_sha256"],
        manifest["registry_sha256"],
    )
    assert (
        manifest["source_hashes"] == first_manifest["source_hashes"]
    )  # the same raw data, hashed where it already is
    assert (
        not (root / "dataset" / new / "raw").exists()
        and not (root / "dataset" / "pending").exists()
    )  # nothing copied
    assert not (root / "local" / "pending").exists()
    rows = tb.load(root / "dataset" / new / "dataset.jsonl")
    assert rows and all(
        r["subsystems"] and r["subsystems"]["entry_count"] is not None for r in rows
    )
    first_rows = tb.load(root / "dataset" / first / "dataset.jsonl")
    assert [{k: v for k, v in r.items() if k != "subsystems"} for r in rows] == [
        {k: v for k, v in r.items() if k != "subsystems"} for r in first_rows
    ]  # only subsystems changed


def test_the_rebuild_table_has_the_registry_rows_with_n_and_two_builds_are_byte_identical(
    tmp_path,
):
    from superclaude.cli.estimate import rebuild
    from superclaude.cli.estimate import table as tb
    from tests.estimate.test_classify_paths import first_snapshot

    root, first = first_snapshot(tmp_path)
    new = rebuild.rebuild(first, root, summary_dir=None)
    folder = root / "dataset" / new
    table = json.loads((folder / "table.json").read_text())
    assert [f["name"] for f in table["families"]] == ["evidence_only", "draft_registry"]
    registry = table["families"][1]
    assert [
        (c["issue_type"], c["complexity"], c["n_records"]) for c in registry["classes"]
    ] == [("Feature", "complex", 1), (None, "complex", 1)]  # typed row, then pooled row
    assert (
        "### issue type plus complex or not complex"
        in (folder / "table-report.md").read_text()
    )
    first_run = {
        n: (folder / n).read_bytes() for n in ("table.json", "table-report.md")
    }
    for n in first_run:
        (folder / n).unlink()
    tb.run(folder)
    assert {n: (folder / n).read_bytes() for n in first_run} == first_run


def test_the_population_guard_of_the_rebuild_reads_the_list_from_the_first_snapshot(
    tmp_path,
):
    from superclaude.cli.estimate import rebuild
    from tests.estimate.test_classify_paths import first_snapshot

    root, first = first_snapshot(tmp_path)
    rebuild.rebuild(
        first, root, summary_dir=None
    )  # the list sits in dataset/<first>/survey.json: no missing-list error
    other_root, other_first = first_snapshot(tmp_path / "again")
    survey_path = other_root / "dataset" / other_first / "survey.json"
    survey = json.loads(survey_path.read_text())
    del survey["repositories"][0]["claim_issue_numbers"]
    survey_path.write_text(json.dumps(survey))
    with pytest.raises(records.PopulationGuardError, match="no claimed-issue list"):
        rebuild.rebuild(other_first, other_root, summary_dir=None)
    assert not (
        other_root / "dataset" / "pending"
    ).exists()  # nothing half-written is left behind
    assert sorted(p.name for p in (other_root / "dataset").iterdir()) == [other_first]


def test_the_rebuild_refuses_a_stale_pending_folder_an_unfinished_snapshot_and_a_bad_registry(
    tmp_path,
):
    from superclaude.cli.estimate import classify_paths, rebuild
    from tests.estimate.test_classify_paths import first_snapshot

    root, first = first_snapshot(tmp_path)
    (root / "dataset" / "pending").mkdir()
    with pytest.raises(rebuild.RebuildError, match="pending"):
        rebuild.rebuild(first, root, summary_dir=None)
    (root / "dataset" / "pending").rmdir()
    with pytest.raises(rebuild.RebuildError, match="not a finished snapshot"):
        rebuild.rebuild("nope", root, summary_dir=None)
    registry = json.loads((root / "subsystems.json").read_text())
    registry["entries"][0]["boundary"] = ""
    (root / "subsystems.json").write_text(json.dumps(registry))
    with pytest.raises(classify_paths.RegistryError, match="boundary"):
        rebuild.rebuild(first, root, summary_dir=None)


def test_a_changed_registry_gives_another_identifier_than_the_first_snapshot_and_than_another_registry(
    tmp_path,
):
    from superclaude.cli.estimate import rebuild
    from tests.estimate.test_classify_paths import first_snapshot

    root, first = first_snapshot(tmp_path)
    one = rebuild.rebuild(first, root, summary_dir=None)
    registry = json.loads((root / "subsystems.json").read_text())
    registry["entries"][0]["capability"] = "skill packages, reworded"
    (root / "subsystems.json").write_text(json.dumps(registry, indent=2) + "\n")
    two = rebuild.rebuild(first, root, summary_dir=None)
    assert len({first, one, two}) == 3
    assert (
        json.loads((root / "dataset" / two / "manifest.json").read_text())[
            "registry_sha256"
        ]
        != json.loads((root / "dataset" / one / "manifest.json").read_text())[
            "registry_sha256"
        ]
    )
