"""Offline replay of recorded review runs (issue 1115, part 1a). Fixtures only: `.dev` is never read."""

from __future__ import annotations

import json

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review import findings as fnd
from superclaude.cli.review.caller_eval import replay as rp


def run(*args):
    return CliRunner().invoke(main, ["review", "replay", *map(str, args)])


def finding(fid, paths, **extra):
    return {
        "id": fid,
        "severity": "MAJOR",
        "blocking": True,
        "category": "contradiction",
        "lens": "reflect-pre",
        "claim": "x contradicts y",
        "refs": [],
        "citations": [
            {"role": "plan", "path": p, "line_start": 1, "line_end": 2} for p in paths
        ],
        **extra,
    }


def card(*findings):
    lines = "\n".join(json.dumps(f) for f in findings)
    return f"# card\n\n## Findings block\n\n```findings-v2\n{lines}\n```\n"


ONE_FILE = card(
    finding("F1", ["a.md"], anchor="a quoted plan line", coverage_rows=["R-1"])
)
TWO_FILES = card(finding("F1", ["a.md", "b.md"]))


def make_run(root, name, *, cited=(), snapshot=("docs/a.md",), cards=()):
    run_dir = root / name
    (run_dir / "panel" / "cards").mkdir(parents=True)
    rows = [
        {"path": p, "flag": "missing-file", "reason": "not-in-snapshot"} for p in cited
    ]
    (run_dir / "panel" / "precheck.json").write_text(json.dumps({"citations": rows}))
    if snapshot is not None:
        (run_dir / "artifacts").mkdir()
        listing = [{"path": p} for p in snapshot]
        (run_dir / "artifacts" / "input-snapshot.yaml").write_text(
            json.dumps({"file_list": listing})
        )
    for i, text in enumerate(cards, 1):
        (run_dir / "panel" / "cards" / f"reviewer-{i}.md").write_text(text)


@pytest.fixture
def recorded(tmp_path):
    root = tmp_path / "root"
    for name in ("r1", "r1-copy"):
        make_run(root, name, cited=["./a.md"], cards=[ONE_FILE, "# no block\n"])
    make_run(
        root,
        "r2",
        cited=["x.md", "gone.md"],
        snapshot=("one/x.md", "two/x.md"),
        cards=[ONE_FILE, TWO_FILES],
    )
    make_run(root, "r3", snapshot=None)
    return root


def replayed(root, tmp_path, name="out"):
    inputs = tmp_path / "new" / "inputs.json"
    out = tmp_path / name / "deeper"
    assert run("--root", root, "--inputs", inputs, "--write-inputs").exit_code == 0
    result = run("--root", root, "--inputs", inputs, "--out", out)
    assert result.exit_code == 0, result.output
    return inputs, (out / "replay.json").read_bytes()


def test_figures(recorded, tmp_path):
    inputs, data = replayed(recorded, tmp_path)
    got = json.loads(data)
    assert (got["runs"], got["duplicate_runs"], got["no_snapshot"]) == (3, 1, 1)
    assert got["citations"] == {
        "checked": 3,
        "flagged": 3,
        "other_spelling": 1,
        "ambiguous_spelling": 1,
        "by_flag": {"missing-file": 3},
        "by_reason": {"not-in-snapshot": 3},
    }
    # ONE_FILE sits in two counted runs: once in the totals, once in each run.
    assert got["cards"] == {"total": 3, "invalid": 1}
    assert got["findings"] == {
        "total": 2,
        "blocking": 2,
        "anchored": 1,
        "multi_file": 1,
        "blocking_single_file": 1,
    }
    assert got["bridge"] == {"accepted": 0, "accepted_with_findings": 0}
    assert sorted(got["per_run"]) == ["r1", "r2", "r3"]
    assert set(got["per_run"]["r1"]) == {"citations", "cards", "findings"}
    assert got["per_run"]["r1"]["findings"]["total"] == 1
    assert got["per_run"]["r2"]["findings"]["total"] == 2

    lines = inputs.read_text().splitlines()[1:-1]
    paths = [json.loads(line.rstrip(","))["path"] for line in lines]
    assert paths == sorted(paths)
    assert str(tmp_path) not in data.decode()
    assert replayed(recorded, tmp_path, "again")[1] == data


def test_bridge_counts_a_clean_card(tmp_path):
    make_run(
        tmp_path / "root",
        "r",
        cards=[card(finding("F1", ["a.md"], anchor="a quoted plan line"))],
    )
    bare = finding("F1", ["a.md"], anchor="a quoted plan line")
    del bare["lens"]
    make_run(tmp_path / "root", "s", cards=[card(bare)])
    got = json.loads(replayed(tmp_path / "root", tmp_path)[1])
    assert got["bridge"] == {"accepted": 1, "accepted_with_findings": 1}


def refused(root, inputs, tmp_path, name):
    result = run("--root", root, "--inputs", inputs, "--out", tmp_path / "refused")
    assert result.exit_code != 0
    assert name in result.output
    assert not (tmp_path / "refused").exists()


def test_refuses_a_changed_missing_or_outside_file(recorded, tmp_path):
    inputs, _ = replayed(recorded, tmp_path)
    original = inputs.read_text()
    target = recorded / "r2" / "panel" / "precheck.json"
    kept = target.read_text()
    target.write_text(kept + " ")
    refused(recorded, inputs, tmp_path, "r2/panel/precheck.json")
    target.unlink()
    refused(recorded, inputs, tmp_path, "precheck.json")
    target.write_text(kept)
    (tmp_path / "outside.md").write_text("x")
    inputs.write_text(original.replace("r1/panel/precheck.json", "../outside.md"))
    refused(recorded, inputs, tmp_path, "../outside.md")
    inputs.write_text(original.replace("review-replay-inputs/1", "other/1"))
    refused(recorded, inputs, tmp_path, inputs.name)


@pytest.mark.parametrize(
    ("file", "content"),
    [
        ("panel/precheck.json", "not json"),
        ("panel/precheck.json", "[]"),
        ("panel/precheck.json", "{}"),
        ("artifacts/input-snapshot.yaml", "a: [unclosed"),
        ("artifacts/input-snapshot.yaml", "other: 1"),
    ],
)
def test_refuses_unreadable_or_wrong_shape_input(tmp_path, file, content):
    root = tmp_path / "root"
    make_run(root, "r")
    (root / "r" / file).write_text(content)
    inputs = tmp_path / "inputs.json"
    assert run("--root", root, "--inputs", inputs, "--write-inputs").exit_code == 0
    refused(root, inputs, tmp_path, file.rsplit("/", 1)[1])


def test_an_empty_file_list_is_counted(tmp_path):
    make_run(tmp_path / "root", "r", cited=["x.md"], snapshot=())
    got = json.loads(replayed(tmp_path / "root", tmp_path)[1])
    assert got["citations"]["flagged"] == 1
    assert got["citations"]["other_spelling"] == 0


def test_the_snapshot_is_parsed_from_the_hashed_bytes(tmp_path, monkeypatch):
    make_run(tmp_path / "root", "r", cited=["x.md"], snapshot=("one/x.md",))
    loaded = rp._load

    def load_then_change(root, inputs):
        runs = loaded(root, inputs)
        (root / "r" / "artifacts" / "input-snapshot.yaml").write_text("file_list: []")
        return runs

    monkeypatch.setattr(rp, "_load", load_then_change)
    got = json.loads(replayed(tmp_path / "root", tmp_path)[1])
    assert got["citations"]["other_spelling"] == 1


def test_out_is_required_and_help_lists_replay(tmp_path):
    result = run("--root", tmp_path, "--inputs", tmp_path / "i.json")
    assert result.exit_code == 2 and "--out" in result.output
    listing = CliRunner().invoke(main, ["review", "--help"])
    assert "replay" in listing.output


def test_refuses_an_absolute_listed_path_and_a_card_link_out_of_root(tmp_path):
    root = tmp_path / "root"
    make_run(root, "r")
    inputs = tmp_path / "inputs.json"
    assert run("--root", root, "--inputs", inputs, "--write-inputs").exit_code == 0
    name = "r/panel/precheck.json"
    inputs.write_text(inputs.read_text().replace(name, str(root / name)))
    refused(root, inputs, tmp_path, "outside --root")

    (tmp_path / "outside.md").write_text("x")
    (root / "r" / "panel" / "cards" / "link.md").symlink_to(tmp_path / "outside.md")
    result = run("--root", root, "--inputs", inputs, "--write-inputs")
    assert result.exit_code != 0 and "link.md" in result.output


def test_card_rows_are_read_after_the_parser_names_become_public(monkeypatch):
    for new, old in (
        ("blocks_after", "_blocks_after"),
        ("FINDINGS_HEADING", "_HEAD_FINDINGS"),
    ):
        value = getattr(fnd, new, None) or getattr(fnd, old)
        monkeypatch.setattr(fnd, new, value, raising=False)
        monkeypatch.delattr(fnd, old, raising=False)
    assert rp._coverage_rows(ONE_FILE) == ["R-1"]
