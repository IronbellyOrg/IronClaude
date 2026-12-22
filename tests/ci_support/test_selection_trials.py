"""``scripts/ci_selection.py trials``: manifests are complete, disjoint and still collect (issue 1420)."""

from __future__ import annotations

import json
import shutil

import pytest

TWO = "S-01,S-02"


def manifest(folder, name: str, *lines: str) -> None:
    (folder / f"{name}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def trials(cli, capsys, folder, *extra: str) -> tuple[int, str]:
    code = cli.main(["trials", "--dir", str(folder), "--strategies", TWO, *extra])
    return code, capsys.readouterr().out


def test_two_disjoint_manifests_pass(cli, capsys, tmp_path):
    manifest(tmp_path, "S-01", "tests/a.py::test_one", "tests/a.py::test_two")
    manifest(tmp_path, "S-02", "tests/b.py", "tests/c_dir")
    code, out = trials(cli, capsys, tmp_path)
    assert code == 0
    assert "trials: 2 manifest(s)" in out
    assert "trials: ok" in out


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ("tests/a.py::test_one", "tests/a.py::test_one"),
        ("tests/a.py::test_one", "tests/a.py"),
        ("tests/a.py::TestK::test_one", "tests/a.py::TestK"),
        ("tests/a.py::test_one[1]", "tests/a.py::test_one"),
        ("tests/pkg/a.py::test_one", "tests/pkg/"),
        ("tests/pkg/sub/a.py", "tests/pkg"),
    ],
)
def test_an_overlap_in_either_direction_fails_and_names_both_manifests(
    cli, capsys, tmp_path, first, second
):
    manifest(tmp_path, "S-01", first)
    manifest(tmp_path, "S-02", second)
    code, out = trials(cli, capsys, tmp_path)
    assert code == 1
    assert "S-01 and S-02 overlap" in out
    swapped = tmp_path / "swapped"
    swapped.mkdir()
    manifest(swapped, "S-01", second)
    manifest(swapped, "S-02", first)
    assert trials(cli, capsys, swapped)[0] == 1


def test_a_sibling_name_that_only_shares_a_prefix_is_not_an_overlap(
    cli, capsys, tmp_path
):
    manifest(tmp_path, "S-01", "tests/a.py::test_one")
    manifest(
        tmp_path,
        "S-02",
        "tests/a.py::test_one_more",
        "tests/a.pyc_dir/x.py",
        "tests/pk",
    )
    manifest(tmp_path, "S-03", "tests/pkg/x.py")
    assert trials(cli, capsys, tmp_path)[0] == 0


def test_an_id_with_spaces_is_read_as_one_id(cli, tmp_path):
    entry = "tests/a.py::test_x[a b - c d]"
    manifest(
        tmp_path, "S-01", "# header", "", entry, "   ", "tests/other.py::test_y[1 2]"
    )
    entries, incomplete = cli.read_manifest(tmp_path / "S-01.txt")
    assert entries == [entry, "tests/other.py::test_y[1 2]"]
    assert incomplete is False


def test_a_pending_header_marks_the_manifest_incomplete_without_failing(
    cli, capsys, tmp_path
):
    manifest(tmp_path, "S-01", "# the remainder set is pending", "tests/a.py")
    manifest(tmp_path, "S-02", "# chosen from the first profile", "tests/b.py")
    code, out = trials(cli, capsys, tmp_path)
    assert code == 0
    assert "S-01: 1 entries, incomplete" in out
    assert "S-02: 1 entries\n" in out
    assert "note: S-01: incomplete" in out


def test_a_missing_manifest_fails(cli, capsys, tmp_path):
    manifest(tmp_path, "S-01", "tests/a.py")
    code, out = trials(cli, capsys, tmp_path)
    assert code == 1
    assert "manifest S-02.txt is missing" in out


def test_the_default_needs_all_ten(cli, capsys, tmp_path):
    manifest(tmp_path, "S-01", "tests/a.py")
    assert cli.main(["trials", "--dir", str(tmp_path)]) == 1
    out = capsys.readouterr().out
    assert "S-10.txt is missing" in out
    assert "S-02.txt is missing" in out


def test_an_empty_manifest_fails(cli, capsys, tmp_path):
    manifest(tmp_path, "S-01", "# nothing here")
    manifest(tmp_path, "S-02", "tests/a.py")
    code, out = trials(cli, capsys, tmp_path)
    assert code == 1
    assert "S-01: lists no test" in out


def test_a_manifest_naming_the_serial_file_fails(cli, capsys, tmp_path):
    manifest(tmp_path, "S-01", "tests/cli/test_verify_sync_hooks.py::test_one")
    manifest(tmp_path, "S-02", "tests/b.py")
    code, out = trials(cli, capsys, tmp_path)
    assert code == 1
    assert "exclusion source" in out
    assert "tests/cli/test_verify_sync_hooks.py" in out


def test_other_file_names_in_the_folder_are_ignored(cli, capsys, tmp_path):
    manifest(tmp_path, "S-01", "tests/a.py")
    manifest(tmp_path, "S-02", "tests/b.py")
    (tmp_path / "README.md").write_text("x", encoding="utf-8")
    (tmp_path / "S-1.txt").write_text("tests/a.py", encoding="utf-8")
    assert trials(cli, capsys, tmp_path)[0] == 0


def test_a_missing_folder_exits_2(cli, capsys, tmp_path):
    assert cli.main(["trials", "--dir", str(tmp_path / "nope")]) == 2
    assert "no trial folder" in capsys.readouterr().err


def test_json_output_lists_entries_and_incomplete_flags(cli, capsys, tmp_path):
    manifest(tmp_path, "S-01", "# pending", "tests/a.py::test_x[a b]")
    manifest(tmp_path, "S-02", "tests/b.py")
    code, out = trials(cli, capsys, tmp_path, "--json")
    assert code == 0
    data = json.loads(out)
    assert data["manifests"] == {
        "S-01": {"entries": 1, "incomplete": True},
        "S-02": {"entries": 1, "incomplete": False},
    }


def fake_collect(ids: list[str], code: int = 0):
    calls: list[list[str]] = []

    def collect(paths):
        calls.append(paths)
        return code, ids, ["last line"]

    collect.calls = calls
    return collect


def test_verify_accepts_ids_that_still_collect_including_a_function_with_parameters(
    cli, capsys, tmp_path, monkeypatch
):
    manifest(tmp_path, "S-01", "tests/a.py::test_x[a b]", "tests/a.py::test_y")
    manifest(tmp_path, "S-02", "tests/b_dir")
    collect = fake_collect(
        ["tests/a.py::test_x[a b]", "tests/a.py::test_y[1]", "tests/b_dir/t.py::test_z"]
    )
    monkeypatch.setattr(cli, "_collect", collect)
    code, out = trials(cli, capsys, tmp_path, "--verify")
    assert code == 0
    assert "verified: every id of S-01 collects" in out
    assert collect.calls == [["tests/a.py"], ["tests/b_dir"]]


def test_verify_reports_an_id_that_does_not_collect(cli, capsys, tmp_path, monkeypatch):
    manifest(tmp_path, "S-01", "tests/a.py::test_x[a b]", "tests/a.py::test_renamed[0]")
    manifest(tmp_path, "S-02", "tests/b.py")
    monkeypatch.setattr(
        cli, "_collect", fake_collect(["tests/a.py::test_x[a b]", "tests/b.py::t"])
    )
    code, out = trials(cli, capsys, tmp_path, "--verify")
    assert code == 1
    assert "S-01: 1 id(s) no longer collect: tests/a.py::test_renamed[0]" in out
    assert "verified: every id of S-02 collects" in out


def test_verify_reports_a_collection_that_fails(cli, capsys, tmp_path, monkeypatch):
    manifest(tmp_path, "S-01", "tests/gone.py")
    manifest(tmp_path, "S-02", "tests/b.py")
    monkeypatch.setattr(cli, "_collect", fake_collect([], code=4))
    code, out = trials(cli, capsys, tmp_path, "--verify")
    assert code == 1
    assert "exited 4" in out


def test_verify_drops_a_file_inside_a_listed_folder_from_the_collection_paths(
    cli, monkeypatch
):
    collect = fake_collect(["tests/d/x.py::t", "tests/d/y.py::t"])
    monkeypatch.setattr(cli, "_collect", collect)
    assert (
        cli.verify_manifest("S-01", ["tests/d", "tests/d/x.py::t", "tests/d/y.py"])
        == []
    )
    assert collect.calls == [["tests/d"]]


@pytest.mark.skipif(shutil.which("uv") is None, reason="uv is not installed")
def test_the_real_collection_returns_one_id_per_line(cli):
    code, ids, _ = cli._collect(["tests/ci_support/test_serial_guard.py"])
    assert code == 0
    assert ids
    assert all(
        line.startswith("tests/ci_support/test_serial_guard.py::") for line in ids
    )
