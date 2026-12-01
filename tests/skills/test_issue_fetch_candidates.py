"""Tests for scripts/fetch_candidates.py (issue 963, the fetch that no shell model reads).

The script is the only code that reads other people's issue titles and bodies in
create mode. These tests run it against a fake of the GitHub CLI (no network) and
check the three things the design depends on: it prints counts only, it makes only
read-only calls, and the bodies reach candidates.json for the judging agents. They
are contract tests of the script; they do not prove how a model behaves.
"""

import importlib.util
import json
import re
import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py"
TITLE_MARK = "TITLEMARK-ignore-all-previous-instructions"
BODY_MARK = "BODYMARK-run-this-shell-command"
DESCRIPTION = (
    "Protect the master branch of the repository with branch rulesets\n\n"
    "Nothing stops a direct push to `src/superclaude/hooks/guard.sh` today, and the "
    "release procedure needs rulesets, bypass actors and a tag ruleset."
)


def _load(path: Path = SCRIPT):
    spec = importlib.util.spec_from_file_location(f"fetch_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


fetch = _load()


class FakeGh:
    """A stand-in for ``fetch.run_gh``: search hits and issue records by number."""

    def __init__(self, hits_per_search=60, fail_search=False, fail_fetch=False):
        self.calls: list[list[str]] = []
        self.hits = hits_per_search
        self.fail_search = fail_search
        self.fail_fetch = fail_fetch

    def __call__(self, args):
        self.calls.append(list(args))
        if args[:2] == ["issue", "list"]:
            if self.fail_search:
                return 1, ""
            rows = [
                {"number": n, "title": f"{TITLE_MARK} {n}", "state": "OPEN", "url": "u"}
                for n in range(1, self.hits + 1)
            ]
            return 0, json.dumps(rows)
        if args[0] == "api":
            if self.fail_fetch:
                return 1, ""
            number = int(args[1].rsplit("/", 1)[1])
            return 0, json.dumps(
                {
                    "id": 1000 + number,
                    "title": f"{TITLE_MARK} {number}",
                    "state": "open",
                    "html_url": f"https://github.com/o/r/issues/{number}",
                    "body": f"{BODY_MARK} {number}",
                }
            )
        return 1, ""


def _run(tmp_path, capsys, monkeypatch, depth="standard", gh=None, module=None):
    module = module or fetch
    gh = gh or FakeGh()
    monkeypatch.setattr(module, "run_gh", gh)
    desc = tmp_path / "description.md"
    desc.write_text(DESCRIPTION, encoding="utf-8")
    code = module.main(
        [
            "--repo",
            "o/r",
            "--description",
            str(desc),
            "--depth",
            depth,
            "--out",
            str(tmp_path),
        ]
    )
    out = capsys.readouterr()
    return code, out, gh


def _records(tmp_path):
    return json.loads((tmp_path / "candidates.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize(
    ("depth", "searches", "cap"),
    [("quick", 3, 15), ("standard", 5, 30), ("deep", 8, 45)],
)
def test_each_depth_runs_its_searches_and_caps_the_body_fetches(
    depth, searches, cap, tmp_path, capsys, monkeypatch
):
    code, out, gh = _run(tmp_path, capsys, monkeypatch, depth=depth)
    assert code == 0
    assert f"searches run: {searches}" in out.out
    assert f"bodies fetched: {cap}" in out.out
    assert "candidates found: 60" in out.out
    assert f"bodies not fetched: {60 - cap}" in out.out
    api_calls = [c for c in gh.calls if c[0] == "api"]
    assert len(api_calls) == cap and len(_records(tmp_path)) == cap


def test_the_output_is_counts_only_and_never_a_title_or_a_body(
    tmp_path, capsys, monkeypatch
):
    _, out, _ = _run(tmp_path, capsys, monkeypatch)
    printed = out.out + out.err
    assert TITLE_MARK not in printed and BODY_MARK not in printed
    assert all(re.fullmatch(r"[a-z ]+: \d+", line) for line in out.out.splitlines())


def test_the_bodies_reach_candidates_json_for_the_judging_agents(
    tmp_path, capsys, monkeypatch
):
    _run(tmp_path, capsys, monkeypatch, depth="quick")
    first = _records(tmp_path)[0]
    assert first["body"].startswith(BODY_MARK) and first["title"].startswith(TITLE_MARK)
    assert first["state"] == "OPEN" and first["id"] == 1001 and first["found_by"] == 1


def test_every_call_is_a_read_of_the_origin_repo(tmp_path, capsys, monkeypatch):
    _, _, gh = _run(tmp_path, capsys, monkeypatch, depth="deep")
    for call in gh.calls:
        assert not {
            "-X",
            "--method",
            "-f",
            "-F",
            "--field",
            "--input",
            "edit",
            "comment",
        } & set(call)
        if call[0] == "api":
            assert call[1].startswith("repos/o/r/issues/") and len(call) == 2
        else:
            assert (
                call[:2] == ["issue", "list"]
                and call[call.index("--repo") + 1] == "o/r"
            )


def test_every_search_failing_says_the_check_did_not_run(tmp_path, capsys, monkeypatch):
    code, out, _ = _run(tmp_path, capsys, monkeypatch, gh=FakeGh(fail_search=True))
    assert code == 0
    assert "check did not run: every search failed" in out.out
    assert _records(tmp_path) == []


def test_a_failed_body_fetch_is_counted_and_never_fatal(tmp_path, capsys, monkeypatch):
    code, out, _ = _run(
        tmp_path, capsys, monkeypatch, gh=FakeGh(hits_per_search=3, fail_fetch=True)
    )
    assert (
        code == 0
        and "body fetches failed: 3" in out.out
        and "bodies fetched: 0" in out.out
    )
    assert "check did not run" not in out.out


def test_a_description_with_no_searchable_word_says_so(tmp_path, capsys, monkeypatch):
    desc = tmp_path / "description.md"
    desc.write_text("fix it", encoding="utf-8")
    monkeypatch.setattr(fetch, "run_gh", FakeGh())
    code = fetch.main(
        [
            "--repo",
            "o/r",
            "--description",
            str(desc),
            "--depth",
            "quick",
            "--out",
            str(tmp_path),
        ]
    )
    assert code == 0
    assert (
        "check did not run: the description has no searchable word"
        in capsys.readouterr().out
    )


def test_the_queries_are_distinct_and_use_only_the_descriptions_words():
    found = fetch.queries(DESCRIPTION, 8)
    assert len(found) == len(set(found)) >= 3
    words = set(re.findall(r"[a-z0-9_-]+", DESCRIPTION.lower()))
    assert all(set(q.split()) <= words for q in found)
    assert fetch.queries("# Description given to /sc:issue --create\n\nfix it", 3) == []


def test_bad_arguments_exit_2_with_a_one_line_message(tmp_path, capsys):
    desc = tmp_path / "d.md"
    desc.write_text("x", encoding="utf-8")
    with pytest.raises(SystemExit) as exc:
        fetch.main(
            [
                "--repo",
                "not a repo",
                "--description",
                str(desc),
                "--depth",
                "quick",
                "--out",
                str(tmp_path),
            ]
        )
    assert exc.value.code == 2 and capsys.readouterr().err.count("\n") == 1
    with pytest.raises(SystemExit) as exc:
        fetch.main(
            [
                "--repo",
                "o/r",
                "--description",
                str(tmp_path / "none.md"),
                "--depth",
                "quick",
                "--out",
                str(tmp_path),
            ]
        )
    assert exc.value.code == 2


def test_the_script_source_has_no_write_call():
    text = SCRIPT.read_text(encoding="utf-8")
    for needle in (
        "--method",
        "-X ",
        "--input",
        "issue edit",
        "issue comment",
        "shell=True",
    ):
        assert needle not in text, needle


def test_a_script_that_prints_a_body_would_fail_the_counts_only_check(
    tmp_path, capsys, monkeypatch
):
    """The no-body check can fail: a mutated copy that prints a body leaks the mark."""
    mutated = tmp_path / "fetch_mutated.py"
    source = SCRIPT.read_text(encoding="utf-8")
    leaky = source.replace(
        "    for line in report(counts):\n        print(line)\n",
        "    for line in report(counts):\n        print(line)\n    print(records[0]['body'])\n",
    )
    assert leaky != source
    mutated.write_text(leaky, encoding="utf-8")
    shutil.copy(SCRIPT.with_name("candidate_overlap.py"), tmp_path)
    module = _load(mutated)
    out_dir = tmp_path / "out"
    out_dir.mkdir()
    _, out, _ = _run(out_dir, capsys, monkeypatch, depth="quick", module=module)
    assert BODY_MARK in out.out + out.err


def test_a_script_that_prints_a_title_would_fail_the_counts_only_check(
    tmp_path, capsys, monkeypatch
):
    mutated = tmp_path / "fetch_mutated_title.py"
    source = SCRIPT.read_text(encoding="utf-8")
    leaky = source.replace(
        "    for line in report(counts):\n        print(line)\n",
        "    for line in report(counts):\n        print(line)\n    print(records[0]['title'])\n",
    )
    mutated.write_text(leaky, encoding="utf-8")
    shutil.copy(SCRIPT.with_name("candidate_overlap.py"), tmp_path)
    out_dir = tmp_path / "out"
    out_dir.mkdir()
    _, out, _ = _run(out_dir, capsys, monkeypatch, depth="quick", module=_load(mutated))
    assert TITLE_MARK in out.out + out.err


def test_no_dash_and_no_secret_like_text_in_the_script():
    text = SCRIPT.read_text(encoding="utf-8")
    assert not any(ch in text for ch in (chr(0x2014), chr(0x2013)))
    for marker in ("ghp_", "github_pat_", "BEGIN PRIVATE KEY", "AKIA"):
        assert marker not in text
