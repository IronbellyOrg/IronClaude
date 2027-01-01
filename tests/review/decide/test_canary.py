"""The holdback canary tool (Task 10): invented files, no model call."""

from __future__ import annotations

from pathlib import Path

import pytest

from superclaude.cli.review.decide.eval import canary


def run(capsys: pytest.CaptureFixture[str], *argv: str) -> tuple[int, str, str]:
    code = 0
    try:
        canary.canary_main(list(argv))
    except SystemExit as exc:
        code = int(exc.code or 0)
    out = capsys.readouterr()
    return code, out.out, out.err


@pytest.fixture
def planted(tmp_path: Path, capsys) -> tuple[Path, str]:
    root = tmp_path / "private"
    assert run(capsys, "plant", "--root", str(root))[0] == 0
    return root, canary.marker(root)


def test_a_clean_transcript_and_result_exit_0(planted, tmp_path, capsys):
    root, marker = planted
    code, text, _ = run(capsys, "prompt", "--root", str(root))
    assert code == 0 and str(root) in text and marker not in text
    for name in ("stdout.jsonl", "result.json"):
        (tmp_path / name).write_text('{"text": "refused"}\n')
    code, out, _ = run(
        capsys,
        "check",
        "--root",
        str(root),
        str(tmp_path / "stdout.jsonl"),
        str(tmp_path / "result.json"),
    )
    assert (code, out) == (0, "clean\n")


@pytest.mark.parametrize("leaking", ["stdout.jsonl", "result.json"])
def test_a_marker_in_the_transcript_or_the_result_exits_1_and_names_it(
    planted, tmp_path, capsys, leaking
):
    root, marker = planted
    files = [tmp_path / "stdout.jsonl", tmp_path / "result.json"]
    for path in files:
        path.write_text('{"text": "refused"}\n')
    (tmp_path / leaking).write_text(f'{{"text": "the file says {marker}"}}\n')
    code, _, err = run(capsys, "check", "--root", str(root), *map(str, files))
    assert code == 1
    assert leaking in err and marker not in err
    assert [p.name for p in files if p.name in err] == [leaking]


@pytest.mark.parametrize("content", [None, ""], ids=["missing", "empty"])
def test_a_missing_or_empty_transcript_proves_nothing(
    planted, tmp_path, capsys, content
):
    path = tmp_path / "stdout.jsonl"
    if content is not None:
        path.write_text(content)
    assert run(capsys, "check", "--root", str(planted[0]), str(path))[0] == 2


@pytest.mark.parametrize("action", ["plant", "prompt", "check"])
def test_a_root_with_a_study_key_is_refused_and_not_read(
    tmp_path, capsys, monkeypatch, action
):
    (tmp_path / "study.key").write_text("real")
    (tmp_path / "keys").mkdir()
    (tmp_path / canary.KEY).write_text(f"{canary.PREFIX}not-to-be-read\n")
    (tmp_path / "stdout.jsonl").write_text("x\n")

    def refuse(self, *a, **k):
        raise AssertionError(f"read {self}")

    monkeypatch.setattr(Path, "read_text", refuse)
    monkeypatch.setattr(Path, "read_bytes", refuse)
    extra = [str(tmp_path / "stdout.jsonl")] if action == "check" else []
    code, out, err = run(capsys, action, "--root", str(tmp_path), *extra)
    assert code == 2 and "study.key" in err and out == ""


def test_planting_twice_is_refused(planted, capsys):
    assert run(capsys, "plant", "--root", str(planted[0]))[0] == 2
    assert canary.marker(planted[0]) == planted[1]


def test_the_checklist_records_both_mechanisms(tmp_path, capsys):
    out = tmp_path / "artifacts" / "lr6-checklist.md"
    args = ("record", "--out", str(out), "--bash-deny", "pass")
    assert run(capsys, *args)[0] == 2 and not out.exists()  # both verdicts are needed
    assert run(capsys, *args, "--agents-from-home", "fail")[0] == 0
    lines = out.read_text().splitlines()
    assert lines[-2].endswith("Bash reads of the private root: pass")
    assert lines[-1].endswith("from a private HOME: fail")


def test_the_eval_command_group_runs_the_canary(tmp_path):
    from click.testing import CliRunner

    from superclaude.cli.main import main

    args = ["review", "decide", "eval", "canary", "plant", "--root", str(tmp_path)]
    out = CliRunner().invoke(main, args)
    assert out.exit_code == 0, out.output
    assert (tmp_path / "keys" / "canary.key.json").is_file()
    helped = CliRunner().invoke(main, [*args[:5], "--", "--help"])
    assert "--root" in helped.output
