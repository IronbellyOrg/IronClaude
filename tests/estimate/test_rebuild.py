"""``rebuild`` with and without a new scan of the session transcripts (--rescan-transcripts)."""

import hashlib
import json
import shutil
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.estimate import (
    adapters,
    classify_paths,
    rebuild,
    table,
    visibility,
)
from superclaude.cli.estimate import build_dataset as bd
from superclaude.cli.estimate.cli import estimate_group
from tests.estimate.test_build_dataset import PLAIN, POLICY_SRC
from tests.estimate.test_classify_paths import SAMPLE
from tests.estimate.test_records import REPO, claim, issue, make_raw, pr
from tests.estimate.test_transcripts import MARKER, WT, line, write

# Issue 1 is claimed at 2026-01-01T10:00:00Z and its pull request merges at 2026-01-02T00:00:00Z.
NEW_TRANSCRIPT = [
    line("2026-01-01T10:00:00Z", "user", f"{WT}/IronClaude/issue-1"),
    line("2026-01-01T10:10:00Z", "assistant"),
    line("2026-01-01T23:50:00Z", "user"),
    line("2026-01-02T00:00:00Z", "assistant"),
]


def make_world(tmp_path):
    """A finished first snapshot whose old interval file holds no event of issue 1, and a projects folder
    with a transcript of issue 1 that was written after it."""
    make_raw(
        tmp_path,
        [issue(1), issue(2)],
        comments={1: [claim(11)], 2: [PLAIN]},
        pulls=[pr(10, ref="issue-1")],
    )
    root = tmp_path / "estimation"
    shutil.copy(POLICY_SRC, root / "policy.json")
    (root / "policy-hash.txt").write_text(
        f"{bd.sha256_bytes((root / 'policy.json').read_bytes())} initial freeze\n"
    )
    survey = {
        "in_scope": [REPO],
        "read_time": "2026-11-30T12:00:00Z",
        "repositories": [
            {"repository": REPO, "visibility": "public", "claim_issue_numbers": [1]}
        ],
    }
    (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
    (root / "subsystems.json").write_text(json.dumps(SAMPLE, indent=2) + "\n")
    old = adapters.make_interval(
        "transcript",
        REPO.lower() + "#2",
        "2026-01-01T10:00:00Z",
        "2026-01-01T10:10:00Z",
        "s0",
        "main",
        "user",
        "assistant",
    )
    interval = root / "local" / "pending" / "transcript-intervals.jsonl"
    interval.parent.mkdir(parents=True, exist_ok=True)
    interval.write_text(bd.jsonl([old], adapters.FIELDS))
    bd.run(root, summary_dir=None, interval_path=interval)
    first = bd.finalize(root)
    projects = tmp_path / "projects"
    write(projects, "-p", "a.jsonl", NEW_TRANSCRIPT)
    return root, first, projects


def tree(folder):
    return {
        p.relative_to(folder).as_posix(): p.read_bytes()
        for p in sorted(Path(folder).rglob("*"))
        if p.is_file()
    }


def coverage_of_issue_1(root, sid):
    rows = [
        json.loads(ln)
        for ln in (root / "dataset" / sid / "dataset.jsonl").read_text().splitlines()
    ]
    (row,) = [r for r in rows if r["issue_number"] == 1]
    return row["active_coverage"]


def test_a_transcript_added_after_the_first_snapshot_makes_the_record_complete(
    tmp_path,
):
    root, first, projects = make_world(tmp_path)
    before = tree(root / "dataset" / first), tree(root / "local" / first)
    assert coverage_of_issue_1(root, first) == "unavailable"
    new = rebuild.rebuild(first, root, summary_dir=None, projects=projects)
    assert coverage_of_issue_1(root, new) == "complete"
    manifest = json.loads((root / "dataset" / new / "manifest.json").read_text())
    first_manifest = json.loads(
        (root / "dataset" / first / "manifest.json").read_text()
    )
    assert manifest["input_snapshot"] == first
    assert (
        manifest["transcript_interval_sha256"]
        != first_manifest["transcript_interval_sha256"]
    )
    assert manifest["source_hashes"] == first_manifest["source_hashes"]
    coverage = json.loads(
        (root / "local" / new / "transcript-coverage.json").read_text()
    )
    assert coverage["intervals"] == 3 and coverage["transcript_files"] == 1
    interval_file = root / "local" / new / "transcript-intervals.jsonl"
    assert (
        manifest["transcript_interval_sha256"]
        == hashlib.sha256(interval_file.read_bytes()).hexdigest()
    )
    assert (tree(root / "dataset" / first), tree(root / "local" / first)) == before
    assert not (root / "dataset" / "pending").exists()
    assert not (root / "local" / "pending").exists()


def test_without_the_flag_the_result_is_what_the_rebuild_gave_before(tmp_path):
    root, first, projects = make_world(tmp_path)
    twin = tmp_path / "twin"
    shutil.copytree(root, twin)
    new = rebuild.rebuild(first, root, summary_dir=None)
    # the body of rebuild() before the flag existed, spelled out against the copy
    public_in, local_in = twin / "dataset" / first, twin / "local" / first
    registry_path = twin / "subsystems.json"
    bd.run(
        twin,
        public_in=public_in,
        local_in=local_in,
        postprocess=rebuild.make_postprocess(
            classify_paths.load_registry(registry_path), public_in, local_in
        ),
        summary_dir=None,
        interval_path=local_in / "transcript-intervals.jsonl",
        registry_path=registry_path,
        input_snapshot=first,
    )
    expected = bd.finalize(twin)
    table.run(twin / "dataset" / expected)
    assert new == expected
    assert tree(root / "dataset" / new) == tree(twin / "dataset" / expected)
    assert tree(root / "local" / new) == tree(twin / "local" / expected)
    assert coverage_of_issue_1(root, new) == "unavailable"
    assert not (root / "local" / new / "transcript-coverage.json").exists()


@pytest.mark.parametrize("with_flag", [False, True])
def test_a_changed_raw_page_still_raises_and_leaves_no_pending_folder(
    tmp_path, with_flag
):
    root, first, projects = make_world(tmp_path)
    page = (
        root
        / "dataset"
        / first
        / "raw"
        / REPO.replace("/", "__")
        / "pull_detail"
        / "pull-10.json"
    )
    changed = json.loads(page.read_text())
    changed["title"] = "edited after the first snapshot"
    text = json.dumps(changed)
    page.write_text(text)  # the page and its hash agree, so only the tree hash differs
    page.with_name(page.name + ".sha256").write_text(
        hashlib.sha256(text.encode("utf-8")).hexdigest() + "\n"
    )
    with pytest.raises(rebuild.RebuildError, match="differ from the hashes"):
        rebuild.rebuild(
            first, root, summary_dir=None, projects=projects if with_flag else None
        )
    assert not (root / "dataset" / "pending").exists()
    assert not (root / "local" / "pending").exists()


def test_a_missing_projects_folder_stops_the_rescan_and_leaves_no_pending_folder(
    tmp_path,
):
    root, first, _ = make_world(tmp_path)
    with pytest.raises(rebuild.RebuildError, match="not a folder"):
        rebuild.rebuild(first, root, summary_dir=None, projects=tmp_path / "nowhere")
    assert not (root / "dataset" / "pending").exists()
    assert not (root / "local" / "pending").exists()


def test_a_failed_scan_leaves_no_pending_folder(tmp_path, monkeypatch):
    root, first, projects = make_world(tmp_path)

    def broken(root, projects, repos):
        (root / "local" / "pending").mkdir(parents=True)
        raise OSError("disk full")

    monkeypatch.setattr(rebuild.transcripts, "scan_and_write", broken)
    with pytest.raises(OSError):
        rebuild.rebuild(first, root, summary_dir=None, projects=projects)
    assert not (root / "local" / "pending").exists()


def test_no_message_text_reaches_any_written_file(tmp_path):
    root, first, projects = make_world(tmp_path)
    rebuild.rebuild(first, root, summary_dir=None, projects=projects)
    outputs = [p for p in root.rglob("*") if p.is_file()]
    assert any(p.name == "transcript-intervals.jsonl" for p in outputs)
    assert all(MARKER not in p.read_text(errors="replace") for p in outputs)
    assert all("local" in p.parts for p in outputs if p.name.startswith("transcript"))


def test_the_command_passes_the_projects_folder_only_with_the_flag(
    tmp_path, monkeypatch
):
    calls = []
    monkeypatch.setattr(
        rebuild, "rebuild", lambda first, **kw: calls.append((first, kw)) or "abc"
    )
    runner = CliRunner()
    plain = runner.invoke(estimate_group, ["rebuild", "f1"])
    flagged = runner.invoke(
        estimate_group,
        ["rebuild", "f1", "--rescan-transcripts", "--projects", str(tmp_path)],
    )
    assert plain.exit_code == flagged.exit_code == 0
    assert "new snapshot abc" in plain.output
    assert calls == [("f1", {"projects": None}), ("f1", {"projects": str(tmp_path)})]
    help_text = runner.invoke(estimate_group, ["rebuild", "--help"]).output
    assert "--rescan-transcripts" in help_text and "--projects DIRECTORY" in help_text


def test_module_docstring_names_the_cli_and_the_rescan():
    doc = rebuild.__doc__
    assert "uv run superclaude estimate rebuild" in doc
    assert "--rescan-transcripts" in doc
    assert ".dev/estimation/tools/rebuild.py" not in doc


@pytest.mark.parametrize("failing", ["the manifest step", "the second move"])
def test_a_failed_finalize_leaves_nothing_that_blocks_a_rebuild(
    tmp_path, monkeypatch, failing
):
    """C-0507: before and between the two folder moves."""
    root, first, projects = make_world(tmp_path)
    before = tree(root / "dataset" / first)
    real = shutil.move
    moves = []

    def second_fails(src, dst):
        moves.append(src)
        if len(moves) == 2:
            raise OSError("injected")
        return real(src, dst)

    def boom(*args, **kwargs):
        raise OSError("injected")

    with monkeypatch.context() as patch:
        if failing == "the second move":
            patch.setattr(visibility.shutil, "move", second_fails)
        else:
            patch.setattr(bd, "snapshot_id", boom)
        with pytest.raises(OSError, match="injected"):
            rebuild.rebuild(first, root, summary_dir=None, projects=projects)
    assert not (root / "dataset" / "pending").exists()
    assert not (root / "local" / "pending").exists()
    assert tree(root / "dataset" / first) == before
    assert rebuild.rebuild(first, root, summary_dir=None, projects=projects)
