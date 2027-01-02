"""The weekly tally of the side-by-side results (issue 917). Invented material only."""

from __future__ import annotations

import ast
import csv
import io
import json
import subprocess
from datetime import date, timedelta
from pathlib import Path
from typing import Any

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review.decide.invoke import shadow

FIRST = date(2026, 12, 1)
HEADER = (
    "login,ask_id,complexity,answer_quick,answer_default,answer_deep,answer_human,"
    "tokens_quick,time_quick_s,tokens_default,time_default_s,tokens_deep,time_deep_s,"
    "time_human_s"
)


def run(pipeline: str, pick: str | None = "o1", **over: Any) -> dict[str, Any]:
    return {
        "pipeline": pipeline,
        "config": pipeline,
        "pick_option_id": pick,
        "state": "READY" if pick else "failed",
        "tokens": 100,
        "seconds": 10,
        **over,
    }


def line(n: int, day: int = 0, **over: Any) -> dict[str, Any]:
    at = f"{FIRST + timedelta(days=day)}T10:00:00Z"
    return {
        "v": 1,
        "ask_hash": f"{n:016x}",
        "complexity": "open",
        "pair": ["standard", "quick"],
        "asked_at": at,
        "answered_at": at,
        "human_s": 60,
        "human": "o1",
        "runs": [run("standard"), run("quick")],
        **over,
    }


def git(repo: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True
    )


def repository(tmp_path: Path, monkeypatch, **logins: list) -> Path:
    """A git repository whose branch `results` holds one results file for each login."""
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "results")
    git(repo, "config", "user.email", "invented@example.invalid")
    git(repo, "config", "user.name", "Invented")
    for login, rows in logins.items():
        folder = repo / shadow.FOLDER / login
        folder.mkdir(parents=True)
        text = "".join(
            (r if isinstance(r, str) else json.dumps(r)) + "\n" for r in rows
        )
        (folder / "917-issue-917.jsonl").write_text(text)
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "results")
    monkeypatch.chdir(repo)
    return repo


def tally(*args: str) -> tuple[int, str]:
    result = CliRunner().invoke(
        main, ["review", "decide", "shadow-tally", "--ref", "results", *args]
    )
    return result.exit_code, result.output


def rows(path: Path) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(path.read_text())))


def test_the_table_has_the_fourteen_columns_and_an_empty_depth_outside_the_pair(
    tmp_path, monkeypatch
):
    deep = line(2, pair=["deep", "quick"], runs=[run("deep", "o2"), run("quick")])
    repository(tmp_path, monkeypatch, ann=[line(1)], bea=[deep])
    out = tmp_path / "table.csv"
    assert tally("--out", str(out))[0] == 0
    assert out.read_text().splitlines()[0] == HEADER
    one, two = rows(out)
    assert (one["login"], two["login"]) == ("ann", "bea")
    for cell in ("answer_deep", "tokens_deep", "time_deep_s"):
        assert one[cell] == "" and two[cell] != ""
    for cell in ("answer_default", "tokens_default", "time_default_s"):
        assert two[cell] == "" and one[cell] != ""
    assert (two["answer_deep"], two["answer_human"], two["time_human_s"]) == (
        "o2",
        "o1",
        "60",
    )


def test_a_failed_run_is_written_failed_and_left_out_of_the_medians(
    tmp_path, monkeypatch
):
    failed = run("standard", None, tokens=999999, seconds=999999)
    bad = line(2, runs=[failed, run("quick")])
    repository(tmp_path, monkeypatch, ann=[line(1), bad])
    out = tmp_path / "table.csv"
    code, text = tally("--out", str(out))
    assert code == 0
    assert [r["answer_default"] for r in rows(out)] == ["o1", "failed"]
    default = next(x for x in text.splitlines() if x.startswith("default:"))
    assert "median tokens 100, median seconds 10; failed 1" in default
    assert "agrees with the human 1 of 1" in default
    assert "states: READY 1, failed 1" in default


@pytest.mark.parametrize(
    "asks,days,verdict", [(29, 8, "not met"), (30, 7, "met"), (30, 6, "not met")]
)
def test_the_exit_rule_needs_both_numbers(tmp_path, monkeypatch, asks, days, verdict):
    made = [line(n, day=n % days) for n in range(asks)]
    repository(tmp_path, monkeypatch, ann=made[:15], bea=made[15:])
    code, text = tally()
    assert (
        code == 0 and f"days spanned: {days}; asks with a human answer: {asks}" in text
    )
    assert text.splitlines()[-1].endswith(f": {verdict}")


def test_a_bad_or_newer_line_is_counted_and_since_filters(tmp_path, monkeypatch):
    made = [line(1), "not json", line(2, v=2), line(3, day=5)]
    repository(tmp_path, monkeypatch, ann=made)
    out = tmp_path / "table.csv"
    code, text = tally("--out", str(out), "--since", "2026-12-02")
    assert code == 0 and "lines read: 1; skipped (malformed or newer): 2" in text
    assert [r["ask_id"] for r in rows(out)] == [f"{3:016x}"]


def test_a_damaged_line_is_skipped_and_a_name_with_an_accent_is_read(
    tmp_path, monkeypatch
):
    bad_date = line(2, asked_at="garbage")
    bad_depth = line(3, runs=[{**run("standard"), "pipeline": ["x"]}])
    repo = repository(tmp_path, monkeypatch, ann=[line(1), bad_date, bad_depth])
    folder = repo / shadow.FOLDER / "bea"
    folder.mkdir()
    text = b"\xff not utf-8\n" + json.dumps(line(4)).encode() + b"\n"
    (folder / "noissue-h\u00e9l\u00e8ne.jsonl").write_bytes(text)
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "more")
    code, out = tally()
    assert code == 0, out
    assert "lines read: 2; skipped (malformed or newer): 3" in out


def test_it_reads_with_ls_tree_and_show_and_writes_only_the_out_file(
    tmp_path, monkeypatch
):
    repo = repository(tmp_path, monkeypatch, ann=[line(1)])
    ran, real = [], subprocess.run

    def watched(argv, **kwargs):
        ran.append(argv[1])
        return real(argv, **kwargs)

    monkeypatch.setattr(shadow.subprocess, "run", watched)
    before = {p for p in repo.rglob("*") if ".git" not in p.parts}
    assert tally("--out", str(repo / "table.csv"))[0] == 0
    after = {p for p in repo.rglob("*") if ".git" not in p.parts}
    assert set(ran) == {"ls-tree", "show"} and after - before == {repo / "table.csv"}


def test_an_unknown_ref_or_an_option_as_a_ref_is_bad_input(tmp_path, monkeypatch):
    repository(tmp_path, monkeypatch, ann=[line(1)])
    for ref in ("nowhere", "--output=x"):
        result = CliRunner().invoke(
            main, ["review", "decide", "shadow-tally", f"--ref={ref}"]
        )
        assert result.exit_code == 2, result.output


def test_the_module_imports_nothing_of_the_eval_or_pipeline_packages():
    tree = ast.parse(Path(shadow.__file__).read_text(encoding="utf-8"))
    names = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names += [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            names.append("." * node.level + (node.module or ""))
    assert names and not [n for n in names if n.startswith((".", "superclaude"))]
    assert "not built" not in Path(shadow.__file__).read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "args",
    [("push",), ("-C", "d", "commit"), ("show", "--output=x"), ("ls-tree", "-fx"), ()],
)
def test_a_command_that_could_write_is_refused_before_it_runs(monkeypatch, args):
    ran = []
    monkeypatch.setattr(shadow.subprocess, "run", lambda *a, **k: ran.append(a))
    with pytest.raises(shadow.TallyError):
        shadow._git(*args)
    assert ran == []
