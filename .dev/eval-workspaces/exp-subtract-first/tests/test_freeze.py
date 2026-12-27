"""Tests of the freeze, its check and the cost estimate (part 07). No test starts a model."""

# ruff: noqa: F811  (imported pytest fixtures are named again as parameters)

import json
import os

import cases
import freeze
import pytest
import run
import score
import sides
from test_sides import bench, judge_of, made, parent, put, sides_run  # noqa: F401

from superclaude.cli.review.decide.eval import runner_env
from superclaude.cli.review.decide.eval.runner_env import run_order

REVIEW = ".dev/tasks/done/PKG/artifacts/retries/T1/review-1.md"


@pytest.fixture
def whole(made, monkeypatch, tmp_path):
    """A made-up experiment folder that holds everything a freeze needs, and the repository of its one case."""
    case, folder, _ = made
    monkeypatch.setattr(cases, "ROOT", tmp_path / "repo")
    trees = {role: entry["tree"] for role, entry in case["snapshots"].items()}
    put(folder / "PLAN.md", (run.HERE / "PLAN.md").read_text())
    put(folder / "run.py", "X = 1\n")
    put(folder / "conftest.py", "")
    put(folder / "checks.Dockerfile", "FROM none\n")
    put(folder / "prompts/judge.md", "judge\n")
    put(folder / "frozen/cases.json", json.dumps({"scored": [], "pilot": ["PKG/T1"], "reserve": [], "replaced": [],
                                                  "cases": {"PKG/T1": {"package": "PKG", "task": "1", **trees}}}))
    put(folder / "frozen/snapshots.json", json.dumps({"PKG/T1": case["snapshots"]}))
    put(folder / "frozen/checks/PKG--T1/map.json", "{}")
    put(folder / "frozen/judge-delivered.json", json.dumps({"PKG/T1": []}))
    return folder


def locked(folder):
    """Write the manifest of what the folder holds now, without the checks of `freeze`."""
    items, wrong = freeze.listed(folder)
    assert not wrong
    put(folder / "frozen/manifest.json", json.dumps({"overall": freeze.overall(items), "items": items}))
    return items


def redraw(monkeypatch, code=0, **change):
    """A stand-in for `run.prepare`: it rewrites the case file of the folder it is given, `change` applied."""
    seen = []

    def prepare(root, frozen):
        seen.append((root, frozen))
        if code == 0:
            drawn = json.loads((frozen / "cases.json").read_text())
            (frozen / "cases.json").write_text(json.dumps({**drawn, **change}))
        return code
    monkeypatch.setattr(run, "prepare", prepare)
    return seen


def refused(folder, capsys, word):
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
    assert word in capsys.readouterr().err


@pytest.mark.parametrize("snapshots", [
    lambda whole: {}, lambda whole: {"PKG/T1": {"start": whole["start"], "failed": whole["failed"]}},
    lambda whole: {"PKG/T1": {**whole, "start": whole["failed"]}},
], ids=["no entry", "a role left out", "another tree than the case file"])
def test_a_planned_case_without_its_three_archives_leaves_no_manifest(whole, monkeypatch, capsys, snapshots):
    redraw(monkeypatch)
    saved = json.loads((whole / "frozen/snapshots.json").read_text())["PKG/T1"]
    put(whole / "frozen/snapshots.json", json.dumps(snapshots(saved)))
    refused(whole, capsys, "no saved archive")


@pytest.mark.parametrize("delivered", [{"PKG/T1": None}, ["PKG/T1"], {"PKG/T1": "x"}])
def test_a_delivered_entry_that_is_no_list_leaves_no_manifest(whole, monkeypatch, capsys, delivered):
    redraw(monkeypatch)
    put(whole / "frozen/judge-delivered.json", json.dumps(delivered))
    refused(whole, capsys, "judge-delivered")


def test_the_scored_runner_orders_its_runs_by_the_hash_freeze_wrote(bench, whole, monkeypatch):
    redraw(monkeypatch)
    drawn = json.loads((whole / "frozen/cases.json").read_text())
    put(whole / "frozen/cases.json", json.dumps({**drawn, "scored": ["PKG/T1"], "pilot": []}))
    assert freeze.freeze(whole) == 0 and freeze.verify(whole) == []
    used = json.loads((whole / "frozen/manifest.json").read_text())["overall"]
    monkeypatch.setattr(score, "reachable", lambda *_: True)  # one made-up case cannot reach the ten pairs
    code, models, _ = bench(pilot=False, judge=judge_of([]))
    assert code == 0 and sides_run(models) == [s for n in (1, 2) for _, s in run_order(used, n, ["PKG/T1"], ["A", "B"])]
    records = [json.loads(p.read_text()) for p in (whole / "private/held/scored").glob("*.json")]
    assert len(records) == 4 and {record["freeze"] for record in records} == {used}


@pytest.fixture
def ready(bench, whole, monkeypatch):
    """The made-up folder frozen, its one case scored, and the runner starter."""
    redraw(monkeypatch)
    drawn = json.loads((whole / "frozen/cases.json").read_text())
    put(whole / "frozen/cases.json", json.dumps({**drawn, "scored": ["PKG/T1"], "pilot": []}))
    assert freeze.freeze(whole) == 0
    monkeypatch.setattr(score, "reachable", lambda *_: True)
    return bench, whole


def change(folder):
    put(folder / "prompts/judge.md", "another judge\n")


def test_a_scored_run_starts_no_side_while_verify_fails(ready, monkeypatch):
    bench, folder = ready
    change(folder)
    monkeypatch.setattr(sides, "run_side", lambda *a: pytest.fail("a side was started"))
    code, models, out = bench(pilot=False, judge=judge_of([]))
    assert code == 2 and "changed: prompts/judge.md" in out.err and not (folder / "results.freeze").exists()


def test_a_file_changed_between_two_sides_stops_the_run_before_the_second(ready, monkeypatch):
    bench, folder = ready
    real, started = sides.run_side, []

    def once(*args):
        started.append(args)
        record = real(*args)
        change(folder)
        return record
    monkeypatch.setattr(sides, "run_side", once)
    seen = []
    code, _, out = bench(pilot=False, judge=judge_of(seen))
    assert code == 2 and len(started) == 1 and not seen and "changed: prompts/judge.md" in out.err
    assert not list((folder / "private/held/scored").glob("*.json"))  # the side ran on changed files: it runs again


def test_a_freeze_rewritten_while_the_run_goes_on_stops_it(ready, monkeypatch):
    bench, folder = ready
    real, started = sides.run_side, []

    def refreeze(*args):
        started.append(args)
        record = real(*args)
        change(folder)
        assert freeze.freeze(folder) == 0
        return record
    monkeypatch.setattr(sides, "run_side", refreeze)
    code, _, out = bench(pilot=False, judge=judge_of([]))
    assert code == 2 and len(started) == 1 and "rewritten" in out.err


def test_no_second_judge_call_starts_after_a_file_changed_during_the_first(ready, monkeypatch):
    bench, folder = ready
    tries = []

    def judge(code, tree, case, plan, before=None):
        for _ in range(2):
            before()
            tries.append(code)
            change(folder)
    monkeypatch.setattr(score, "judge", judge)
    monkeypatch.setattr(score, "hidden_checks", lambda *a: {"passed": True, "failed": []})
    code, _, out = bench(pilot=False, judge=run.judge_held(folder, scored=True))
    assert code == 2 and len(tries) == 1 and "changed: prompts/judge.md" in out.err


@pytest.mark.parametrize("flags, scored", [([], True), (["--pilot"], False)])
def test_the_run_command_checks_the_freeze_before_each_judge_call_of_a_scored_run(monkeypatch, flags, scored):
    seen = []
    monkeypatch.setattr(run, "UNCONFINED_SEATS_ALLOWED", True)
    monkeypatch.setattr(run, "judge_held", lambda *a, **given: seen.append(given) or None)
    monkeypatch.setattr(run, "run_cases", lambda **given: 0)
    assert run.main(["run", *flags]) == 0 and seen == [{"scored": scored}]


def test_a_file_changed_while_the_last_sides_are_judged_refuses_the_run(ready):
    bench, folder = ready
    seen = []

    def judge(records):
        seen.append(1)
        if len(seen) == 2:
            change(folder)
        return judge_of([])(records)
    code, _, out = bench(pilot=False, judge=judge)
    assert code == 2 and len(seen) == 2 and "changed: prompts/judge.md" in out.err
    assert len((folder / "results.jsonl").read_text().splitlines()) == 2  # the lines judged during the change: none


@pytest.mark.parametrize("mark", ["0" * 64, None], ids=["another freeze", "the record deleted"])
def test_result_lines_of_another_freeze_are_neither_run_scored_nor_reported(ready, monkeypatch, capsys, mark):
    bench, folder = ready
    assert bench(pilot=False, judge=judge_of([]))[0] == 0
    used = json.loads((folder / "frozen/manifest.json").read_text())["overall"]
    assert (folder / "results.freeze").read_text() == used + "\n"
    if mark:
        put(folder / "results.freeze", mark + "\n")
    else:
        (folder / "results.freeze").unlink()
    monkeypatch.setattr(sides, "run_side", lambda *a: pytest.fail("a side was started"))
    code, _, out = bench(pilot=False, judge=judge_of([]))
    assert code == 2 and "another freeze" in out.err
    for command in (run.verdict, run.write_report):
        assert command(folder) == 2
        got = capsys.readouterr()
        assert got.out == "" and "another freeze" in got.err
    assert not (folder / "results.md").exists()


def test_the_report_holds_both_hashes_above_the_verdict_and_prints_as_before(ready, monkeypatch, capsys):
    bench, folder = ready
    assert bench(pilot=False, judge=judge_of([]))[0] == 0
    used = json.loads((folder / "frozen/manifest.json").read_text())["overall"]
    monkeypatch.setattr(score, "report", lambda *a: "# Result\n\nPASS\n")
    assert run.write_report(folder) == 0 and capsys.readouterr().out == f"{folder / 'results.md'}: PASS\n"
    assert (folder / "results.md").read_text() == (
        f"# Result\n\nFreeze hash recorded before the run: {used}\nFreeze hash computed now: {used}\n\nPASS\n")


def test_freeze_redraws_on_a_copy_and_writes_a_manifest_that_verifies(whole, monkeypatch, capsys):
    seen = redraw(monkeypatch)
    drawn = (whole / "frozen/cases.json").read_bytes()
    assert freeze.freeze(whole) == 0 and freeze.verify(whole) == []
    assert seen[0][0] == cases.ROOT and seen[0][1] != whole / "frozen"
    assert (whole / "frozen/cases.json").read_bytes() == drawn
    held = json.loads((whole / "frozen/manifest.json").read_text())
    assert held["overall"] == freeze.overall(held["items"]) and held["overall"] in capsys.readouterr().out


@pytest.mark.parametrize("code", [1, 2])
def test_a_redraw_that_fails_leaves_no_manifest(whole, monkeypatch, capsys, code):
    redraw(monkeypatch, code)
    refused(whole, capsys, "prepare")


def test_the_real_redraw_of_too_few_cases_is_refused(whole, capsys):
    refused(whole, capsys, "prepare")


@pytest.mark.parametrize("key", ["scored", "pilot", "reserve"])
def test_a_changed_case_draw_leaves_no_manifest(whole, monkeypatch, capsys, key):
    redraw(monkeypatch, **{key: ["OTHER/T1"]})
    refused(whole, capsys, key)


@pytest.mark.parametrize("name, word", [
    ("frozen/goals/PKG--T1.md", "goals"), ("frozen/checks/PKG--T1/map.json", "checks"),
    ("frozen/judge-delivered.json", "judge-delivered"), (None, "archives"),
])
def test_a_missing_input_leaves_no_manifest_and_is_named(whole, monkeypatch, capsys, name, word):
    redraw(monkeypatch)
    (whole / name if name else next((whole / "private/archives").glob("*.pack"))).unlink()
    refused(whole, capsys, word)


def test_a_case_with_no_delivered_entry_or_a_refused_seat_leaves_no_manifest(whole, monkeypatch, capsys):
    redraw(monkeypatch)
    put(whole / "frozen/judge-delivered.json", "{}")
    refused(whole, capsys, "PKG/T1")
    put(whole / "frozen/judge-delivered.json", json.dumps({"PKG/T1": []}))
    put(whole / "PLAN.md", (whole / "PLAN.md").read_text().replace('"qwen4-max"', '"glm-x"'))
    refused(whole, capsys, "seats.judge")


def pilot_line(case, side, tokens, seconds, judge=0, **more):
    line = {"case": case, "side": side, "repeat": 1, "state": "valid", "tokens": dict.fromkeys(score.KINDS, tokens),
            "seconds": seconds, **more}
    return {**line, "judge": {"tokens": dict.fromkeys(score.KINDS, judge)}} if judge else line


def pilot_file(folder, lines):
    put(folder / "pilot.jsonl", "".join(json.dumps(x) + "\n" for x in lines))


def test_the_estimate_is_the_median_pilot_pair_times_24_plus_a_quarter(tmp_path, capsys):
    pilot_file(tmp_path, [
        pilot_line("Q1/T1", "A", 100, 10, judge=10), pilot_line("Q1/T1", "B", 200, 20, judge=10),  # 320 tokens, 30 s
        pilot_line("Q2/T1", "A", 9999, 999, superseded=True), pilot_line("Q2/T1", "A", 100, 20),
        pilot_line("Q2/T1", "B", 100, 30),  # 200 tokens, 50 s
        pilot_line("Q3/T1", "A", 5000, 500), {"case": "Q3/T1", "side": "B", "repeat": 1, "state": "broken"},
    ])
    assert freeze.estimate(tmp_path) == 0
    out = capsys.readouterr().out
    for kind in score.KINDS:  # the median of 320 and 200 is 260; 260 * 24 * 1.25
        assert f"{kind} tokens: 7800" in out, kind
    assert "wall time: 1200 seconds" in out and "Q3/T1 repeat 1" in out and "judge's time" in out


@pytest.mark.parametrize("lines", [
    None, [], [pilot_line("Q1/T1", "A", 1, 1)], [{"case": "Q", "state": "valid"}],
    [{**pilot_line("Q1/T1", "A", 1, 1), "tokens": {"input": 1}}, pilot_line("Q1/T1", "B", 1, 1)],
], ids=["no file", "empty", "half a pair", "a line with no fields", "a token kind left out"])
def test_an_estimate_without_a_whole_pair_gives_one_message_and_fails(tmp_path, capsys, lines):
    if lines is not None:
        pilot_file(tmp_path, lines)
    assert freeze.estimate(tmp_path) != 0
    got = capsys.readouterr()
    assert got.out == "" and len(got.err.splitlines()) == 1 and got.err.startswith("error: ")


def test_estimate_is_a_command(monkeypatch):
    seen = []
    monkeypatch.setattr(freeze, "estimate", lambda *a: seen.append(a) or 0)
    assert run.main(["estimate"]) == 0 and len(seen) == 1


def test_freeze_is_a_command(monkeypatch):
    seen = []
    monkeypatch.setattr(freeze, "freeze", lambda *a: seen.append(a) or 0)
    assert run.main(["freeze"]) == 0 and len(seen) == 1


def test_an_unchanged_folder_passes_and_the_list_holds_every_kind_of_input(whole):
    items = locked(whole)
    assert freeze.verify(whole) == []
    for name in ("PLAN.md", "run.py", "conftest.py", "checks.Dockerfile", "prompts/judge.md", "frozen/cases.json",
                 "frozen/goals/PKG--T1.md", "source:runner_env.py", "source:process.py", "inputs:PKG/T1"):
        assert name in items, name
    assert sum(name.startswith("private/archives/") for name in items) == 3 and "frozen/manifest.json" not in items


@pytest.mark.parametrize("name", ["PLAN.md", "run.py", "prompts/judge.md", "frozen/goals/PKG--T1.md"])
def test_one_changed_byte_fails_and_names_the_file(whole, name):
    locked(whole)
    (whole / name).write_text((whole / name).read_text() + "x")
    assert freeze.verify(whole) == [f"changed: {name}"]


@pytest.mark.parametrize("name", ["prompts/new.md", "frozen/checks/PKG--T1/conftest.py", "extra.py"])
def test_a_new_file_in_a_listed_place_fails(whole, name):
    locked(whole)
    put(whole / name, "new\n")
    assert freeze.verify(whole) == [f"not listed in the manifest: {name}"]


def test_a_changed_earlier_review_of_a_case_fails_and_names_the_case(whole, tmp_path):
    locked(whole)
    put(tmp_path / "repo" / REVIEW, "another review\n")
    assert freeze.verify(whole) == ["changed: inputs:PKG/T1"]


@pytest.mark.parametrize("name, named", [
    ("score/__init__.py", "score"), ("json/decoder.py", "json"), ("score.cpython-312.so", "score.cpython-312.so"),
    ("sides.pyc", "sides.pyc"),
])
def test_a_new_thing_python_would_import_instead_fails(whole, name, named):
    locked(whole)
    put(whole / name, "new\n")
    put(whole / ".ruff_cache/x", "a dot folder is no package\n")
    assert freeze.verify(whole) == [f"not listed in the manifest, and Python would import it: {named}"]


@pytest.mark.parametrize("name", ["frozen/cases.json", "frozen/snapshots.json"])
def test_a_linked_case_or_snapshot_file_is_refused_and_not_read(whole, tmp_path, name):
    locked(whole)
    (whole / name).unlink()
    os.symlink("/dev/null", whole / name)
    wrong = freeze.verify(whole)
    assert any("cannot be" in reason and "link" in reason for reason in wrong), wrong


def test_a_pipe_in_a_listed_place_is_a_reason_and_not_read(whole, monkeypatch):
    locked(whole)
    os.mkfifo(whole / "prompts/pipe")
    real = runner_env.sha256_file

    def read(path):  # a read of the pipe would block for ever
        assert path.is_file(), path
        return real(path)
    monkeypatch.setattr(runner_env, "sha256_file", read)
    assert freeze.verify(whole) == ["prompts/pipe: not a regular file"]


@pytest.mark.parametrize("name", ["frozen/manifest.json", "frozen/snapshots.json", "frozen/cases.json"])
def test_very_deeply_nested_json_is_a_reason_and_no_crash(whole, name):
    locked(whole)
    put(whole / name, "[" * 100_000)
    assert freeze.verify(whole)


def test_a_missing_file_a_link_and_an_edited_overall_hash_each_fail(whole):
    items = locked(whole)
    (whole / "prompts/judge.md").unlink()
    assert freeze.verify(whole) == ["missing: prompts/judge.md"]
    os.symlink("../PLAN.md", whole / "prompts/judge.md")
    assert any("link" in reason for reason in freeze.verify(whole))
    (whole / "prompts/judge.md").unlink()
    put(whole / "prompts/judge.md", "judge\n")
    put(whole / "frozen/manifest.json", json.dumps({"overall": "0" * 64, "items": items}))
    assert freeze.verify(whole) == ["the overall hash does not match the listed items"]


@pytest.mark.parametrize("held", [None, "not json", "[]", '{"overall": "x"}'])
def test_no_readable_manifest_fails(whole, held):
    if held is not None:
        put(whole / "frozen/manifest.json", held)
    assert len(freeze.verify(whole)) == 1 and "manifest" in freeze.verify(whole)[0]


def test_the_verify_command_prints_every_reason_writes_nothing_and_exits_non_zero(whole, capsys, monkeypatch):
    locked(whole)
    monkeypatch.setattr(run, "HERE", whole)
    assert freeze.check(whole) == 0
    put(whole / "prompts/new.md", "n")
    put(whole / "extra.py", "n")
    before = {p: p.read_bytes() for p in whole.rglob("*") if p.is_file()}
    capsys.readouterr()
    assert freeze.check(whole) == 1
    out = capsys.readouterr().out
    assert "extra.py" in out and "prompts/new.md" in out
    assert before == {p: p.read_bytes() for p in whole.rglob("*") if p.is_file()}


def test_verify_is_a_command(monkeypatch):
    seen = []
    monkeypatch.setattr(freeze, "check", lambda *a: seen.append(a) or 0)
    assert run.main(["verify"]) == 0 and len(seen) == 1
