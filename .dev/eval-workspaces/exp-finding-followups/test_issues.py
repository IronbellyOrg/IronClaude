"""Tests for the issue snapshot, shortlist and quote check: made-up issues, no network."""

import ast
import inspect
import json
import pathlib
import re
import types

import issues
import pytest
import schema

HERE = pathlib.Path(__file__).parent


def issue(number, title="a title", body="a body", state="OPEN"):
    return {"number": number, "title": title, "state": state, "body": body,
            "url": f"https://example.invalid/{number}"}


def runner(rows=(), returncode=0, stdout=None):
    """A made-up runner: records its calls and replies like a finished process."""
    def run(args, **kwargs):
        run.calls.append((args, kwargs))
        out = json.dumps(list(rows)) if stdout is None else stdout
        return types.SimpleNamespace(returncode=returncode, stdout=out, stderr="made-up failure")
    run.calls = []
    return run


def test_fetch_returns_sorted_rows_with_the_five_fields():
    run = runner([dict(issue(n), labels=["x"]) for n in (7, 2, 5)])
    rows = issues.fetch(run)
    assert [row["number"] for row in rows] == [2, 5, 7]
    assert all(list(row) == ["number", "title", "state", "body", "url"] for row in rows)
    assert len(run.calls) == 1
    assert run.calls[0][0] == issues.GH_ARGS == [
        "gh", "issue", "list", "--repo", "IronbellyOrg/IronClaude", "--state", "all",
        "--limit", "5000", "--json", "number,title,state,body,url"]


@pytest.mark.parametrize("reply", [
    {"returncode": 1},
    {"returncode": 1, "stdout": "[]"},
    {"stdout": "not json"},
    {"stdout": "{}"},
    {"stdout": "[1]"},
    {"rows": [{key: value for key, value in issue(1).items() if key != "body"}]},
])
def test_fetch_raises_on_a_failed_or_malformed_read(reply):
    with pytest.raises(RuntimeError):
        issues.fetch(runner(**reply))


def test_fetch_accepts_an_empty_list_and_refuses_a_full_page():
    assert issues.fetch(runner(stdout="[]")) == []
    assert len(issues.fetch(runner([issue(n) for n in range(1, 5000)]))) == 4999
    with pytest.raises(RuntimeError):
        issues.fetch(runner([issue(n) for n in range(1, 5001)]))


def gh_strings(source):
    """Every string of the parsed source that holds gh as a word, wherever it sits."""
    return [node.value for node in ast.walk(ast.parse(source))
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and re.search(r"\bgh\b", node.value)]


def test_the_code_holds_one_read_only_gh_argument_list():
    for path in HERE.glob("*.py"):
        if path.name.startswith("test_"):
            continue
        assert gh_strings(path.read_text(encoding="utf-8")) == ["gh"] * (path.name == "issues.py"), path.name
    source = (HERE / "issues.py").read_text(encoding="utf-8")
    assert "shell=True" not in source
    for word in ("create", "edit", "comment", "close", "delete"):
        assert f'"{word}"' not in source and f"'{word}'" not in source
    written = 'import os\nos.system("gh issue create --repo IronbellyOrg/IronClaude --title x")\n'
    assert gh_strings(source + written) == ["gh", "gh issue create --repo IronbellyOrg/IronClaude --title x"]


THREE = [issue(3, "third"), issue(1, "first", body="line one\nline two"), issue(2, "second", state="CLOSED")]


def test_write_snapshot_writes_the_three_kinds_of_file(tmp_path):
    out = tmp_path / "a" / "b"
    rows = issues.fetch(runner(THREE))
    assert issues.write_snapshot(rows, out) == 3
    assert issues.load_snapshot(out) == rows
    text = (out / "snapshot.json").read_text(encoding="utf-8")
    assert text == json.dumps(rows, sort_keys=True) + "\n" and len(json.loads(text)) == len(THREE)
    assert (out / "index.tsv").read_text(encoding="utf-8").splitlines() == [
        "1\tOPEN\tfirst", "2\tCLOSED\tsecond", "3\tOPEN\tthird"]
    assert sorted(path.name for path in out.glob("issue-*.md")) == ["issue-1.md", "issue-2.md", "issue-3.md"]
    assert sorted(path.name for path in out.iterdir() if not path.name.startswith("issue-")) == [
        "index.tsv", "snapshot.json"]
    assert (out / "issue-1.md").read_text(encoding="utf-8") == (
        "# 1: first\nstate: OPEN\nurl: https://example.invalid/1\n\nline one\nline two")


def test_index_line_is_one_line_with_two_tabs():
    line = issues.index_line(issue(9, "a\tb\nc   d"))
    assert line == "9\tOPEN\ta b c d" and line.count("\t") == 2


def test_a_second_write_snapshot_is_refused_and_changes_nothing(tmp_path):
    out = tmp_path / "a" / "b"
    issues.write_snapshot(issues.fetch(runner(THREE)), out)
    before = (out / "snapshot.json").read_bytes()
    with pytest.raises(RuntimeError) as caught:
        issues.write_snapshot(issues.fetch(runner([issue(4)])), out)
    assert str(out) in str(caught.value)
    assert (out / "snapshot.json").read_bytes() == before and not (out / "issue-4.md").exists()


def test_a_write_that_stops_half_way_leaves_no_snapshot(tmp_path):
    out = tmp_path / "a" / "b"
    row = {key: value for key, value in issue(1).items() if key != "url"}
    with pytest.raises(KeyError):
        issues.write_snapshot([row], out)
    assert not (out / "snapshot.json").exists()


def test_an_interrupted_last_write_leaves_no_snapshot(tmp_path, monkeypatch):
    out = tmp_path / "a" / "b"
    real = pathlib.Path.write_text

    def cut(self, data, *args, **kwargs):
        if self.name.startswith("snapshot.json"):
            real(self, data[:10], *args, **kwargs)
            raise OSError(28, "No space left on device")
        return real(self, data, *args, **kwargs)

    monkeypatch.setattr(pathlib.Path, "write_text", cut)
    with pytest.raises(OSError):
        issues.write_snapshot(issues.fetch(runner(THREE)), out)
    assert not (out / "snapshot.json").exists() and (out / "issue-1.md").exists()


def test_main_writes_once_and_refuses_before_a_second_read(tmp_path, capsys):
    bad = tmp_path / "x" / "y"
    with pytest.raises(RuntimeError):
        issues.main(bad, runner(THREE, returncode=1))
    assert not bad.exists()
    out, run = tmp_path / "a" / "b", runner(THREE)
    issues.main(out, run)
    assert capsys.readouterr().out == "issues=3\n"
    assert (out / "snapshot.json").exists() and (out / "index.tsv").exists() and (out / "issue-2.md").exists()
    with pytest.raises(RuntimeError) as caught:
        issues.main(out, run)
    assert str(out) in str(caught.value) and len(run.calls) == 1


def test_the_default_folder_of_main_is_beside_issues_py():
    assert issues.OUT_DIR == pathlib.Path(issues.__file__).resolve().parent / "local" / "issues"
    assert inspect.signature(issues.main).parameters["out_dir"].default == issues.OUT_DIR


def finding(text, path="", path_raw="", fid="f1"):
    return schema.make_row("finding", id=fid, text=text, path=path, path_raw=path_raw)


def numbers(entries):
    return [entry["number"] for entry in entries]


def test_an_issue_that_names_only_the_file_ranks_first():
    found = finding("retry budget overflow halts ladder early", path="./src/pkg/ladder_rules.py")
    pool = [
        issue(1, "retry budget overflow", "halts ladder sometimes"),
        issue(2, "unrelated", "look at ladder_rules.py please"),
    ]
    assert "src/pkg/ladder_rules.py" not in pool[1]["body"]
    assert len(issues.words(found["text"]) & issues.words("retry budget overflow\nhalts ladder sometimes")) == 5
    assert numbers(issues.shortlist(found, pool)) == [2, 1]
    raw = finding("retry budget overflow halts ladder early", path_raw="src/pkg/ladder_rules.py")
    assert numbers(issues.shortlist(raw, pool)) == [2, 1]


def test_a_name_inside_another_name_does_not_count_and_the_full_path_ranks_first():
    found = finding("picker drops the chosen row", path="refs/select.md")
    pool = [issue(n, "unrelated", "see reader-select.md and test_select.md.bak") for n in range(1, 7)]
    pool += [issue(7, "picker drops the chosen row"), issue(8, "other", "it is in select.md."),
             issue(9, "other", "see refs/select.md, please")]
    assert numbers(issues.shortlist(found, pool)) == [9, 8, 7, 1, 2]


def test_a_name_counts_only_between_edges_whatever_character_is_beside_it():
    found = finding("picker drops the chosen row", path="refs/select.md")
    pool = [issue(n, "unrelated", "see reader+select.md") for n in range(1, 7)]
    pool.append(issue(7, "picker drops the chosen row"))
    assert numbers(issues.shortlist(found, pool)) == [7, 1, 2, 3, 4]
    for text in ("reader+select.md", "reader~select.md", "my#select.md", "select.md+x", "select.mdx",
                 "select.md.+x", "select.md/x"):
        assert not issues._named("select.md", text), text
    for text in ("(select.md)", "`select.md`", "it is in select.md.", "docs/refs/select.md", "**select.md**",
                 "@select.md", "select.md#L10", "select.md:12", '"select.md"'):
        assert issues._named("select.md", text), text
    assert issues._named("refs/select.md", "see docs/refs/select.md, please")


def test_without_a_path_the_order_is_shared_words_then_number():
    found = finding("alpha bravo charlie")
    pool = [issue(4, "alpha"), issue(3, "alpha bravo"), issue(2, "alpha"), issue(1, "nothing shared")]
    assert numbers(issues.shortlist(found, pool)) == [3, 2, 4, 1]


def test_the_shortlist_is_the_same_five_on_every_call():
    found = finding("alpha bravo charlie delta")
    pool = [issue(n, "alpha bravo" if n % 2 else "alpha", "x" * 700) for n in range(1, 9)]
    first = issues.shortlist(found, pool)
    assert first == issues.shortlist(found, pool) == issues.shortlist(found, pool[::-1])
    assert numbers(first) == [1, 3, 5, 7, 2]
    assert all(list(entry) == ["number", "title", "state", "body"] for entry in first)
    assert all(len(entry["body"]) == 500 for entry in first)
    assert numbers(issues.shortlist(found, pool[:3])) == [1, 3, 2]


def test_quote_ok_needs_the_exact_words_and_the_minimum_size():
    target = issue(1, "a title", "abcdefghij klmnopqrst uvwxyz\ntiny row\n  padded line  \nlast")
    assert not issues.quote_ok("these words are nowhere in the issue", target)
    assert not issues.quote_ok("abcdefghij klmnopqrs", target)
    assert issues.quote_ok("abcdefghij klmnopqrst", target)
    assert issues.quote_ok("  tiny row\n", target) and issues.quote_ok("padded line", target)
    assert issues.quote_ok("a title", target) and not issues.quote_ok("tiny", target)
    assert not issues.quote_ok("", target) and not issues.quote_ok("   ", target)


CROWD = "crowd alpha bravo charlie"
POOL = (
    [issue(100 + n, f"topic{n} widget{n} failure") for n in range(1, 6)]
    + [issue(200 + n, f"filler number {n}") for n in range(1, 8)]
    + [issue(300 + n, "note", CROWD) for n in range(1, 7)]
    + [issue(12345, "lamp desk bulb glowing", "", "CLOSED"), issue(400, "amber ivory thing"),
       issue(500, "misc", "zebra quartz mango")]
)
GOOD = [(finding(f"topic{n} widget{n} breaks", fid=f"g{n}"), 100 + n) for n in range(1, 6)]


def test_known_match_passes_for_five_paraphrased_findings():
    assert all(not found["path"] and not found["path_raw"] for found, _ in GOOD)
    assert issues.known_match(GOOD, POOL) == {"checked": 5, "missing": [], "passed": True}


def test_known_match_reports_an_issue_that_is_present_but_not_reached():
    lost = finding(f"lamp desk glowing closed 12345 {CROWD}", fid="lost")
    assert 12345 in numbers(POOL) and 12345 not in numbers(issues.shortlist(lost, POOL))
    assert 12345 not in issues.index_hits(lost, POOL)
    result = issues.known_match(GOOD[:4] + [(lost, 12345)], POOL)
    assert result == {"checked": 5, "missing": ["lost"], "passed": False}
    absent = issues.known_match(GOOD[:4] + [(GOOD[4][0], 99999)], POOL)
    assert absent == {"checked": 5, "missing": ["g5"], "passed": False}


def test_a_link_at_the_snapshot_folder_is_refused_and_never_written_through(tmp_path):
    victim = tmp_path / "victim"
    victim.mkdir()
    (tmp_path / "issues").symlink_to(victim)
    with pytest.raises(RuntimeError, match="already exists"):
        issues.write_snapshot([issue(1)], tmp_path / "issues")
    assert list(victim.iterdir()) == []


def test_four_found_pairs_do_not_pass():
    assert issues.known_match(GOOD[:4], POOL) == {"checked": 4, "missing": [], "passed": False}


def test_a_pair_is_found_through_the_index_alone_or_the_shortlist_alone():
    by_index = finding(f"amber ivory {CROWD}", fid="idx")
    assert 400 not in numbers(issues.shortlist(by_index, POOL))
    assert issues.index_hits(by_index, POOL) == [400]
    by_body = finding("zebra quartz mango", fid="body")
    assert 500 in numbers(issues.shortlist(by_body, POOL)) and 500 not in issues.index_hits(by_body, POOL)
    result = issues.known_match(GOOD[:3] + [(by_index, 400), (by_body, 500)], POOL)
    assert result == {"checked": 5, "missing": [], "passed": True}
