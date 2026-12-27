"""The in-run review and the one repair, with a stand-in for the models: no model is started here."""

# ruff: noqa: F811 (made and parent are fixtures of test_sides, imported by name)

import hashlib
import json
import os

import pytest
import score
import sides
from test_sides import PLAN, TOKENS, Models, deliver, made, parent, put, rule, side  # noqa: F401  (made and parent are fixtures)


def finding(n=1, family="f", at="src/new.py:1"):
    return f"F{n} sev=blocking family={family} at={at} the fault"


def failed(*lines):
    return "\n".join(["verdict: fail", *lines])


def saved(made, code="c0de"):
    return made[1] / "private/runs" / code


def calls(models, role):
    return [spec for specs in models.calls for spec in specs if spec["role"] == role]


# ---- the review


@pytest.mark.parametrize("which", ["A", "B"])
def test_the_reviewer_reads_the_executors_folder_once_after_the_executor(made, monkeypatch, which):
    got, models = side(made, monkeypatch, which)
    assert models.roles[-2:] == [["executor"], ["reviewer"]] and got["state"] == "valid"
    spec = calls(models, "reviewer")[0]
    assert (spec["tools"], spec["cwd"], spec["model"]) == ("Read,Grep,Glob", made[2] / "xsf-c0de/start", "m-rev")
    assert (saved(made) / "review-3.md").read_text() == "verdict: pass"
    assert not (saved(made) / "review-reason.txt").exists()


def test_the_reviewers_prompt_is_the_same_on_both_sides_and_holds_no_rulings(made, monkeypatch):
    a, b = (calls(side(made, monkeypatch, which, code=code)[1], "reviewer")[0]["prompt"]
            for which, code in (("A", "c0de"), ("B", "c0df")))
    assert a == b and "RULINGS" not in a and "the first thing" in a and "- small" in a
    assert all(name in a for name in ("src/new.py", "gone.txt"))


def test_a_broken_reviewer_call_breaks_the_side(made, monkeypatch):
    got, models = side(made, monkeypatch, reviewer={"broken": ("gateway", "gone")})
    assert (got["state"], got["reason"]) == ("broken", "gateway: gone")


@pytest.mark.parametrize("answer", [
    failed(*(finding(n, f"f{n}") for n in range(6))),
    failed(*(finding(n, "f", f"src/{n}.py:1") for n in range(3))),
    failed("F1 sev=blocking family=f src/new.py:1 no at"),
    failed(finding(at="/etc/x:1")),
    failed("- " + finding()),
    failed(finding(1, "f", "a.py:1"), finding(1, "f", "b.py:1"), finding(1, "f", "c.py:1")),
    "the change is fine",
    "verdict: pass\nverdict: fail\n" + finding(),
    "verdict: pass\n" + finding(),
    failed(),
], ids=["six families", "three files", "no at", "absolute", "list mark", "same id", "no verdict", "both", "pass with",
        "fail without"])
def test_a_review_outside_the_repair_limit_gives_a_reason(answer):
    assert sides.repairable(answer)[1]


def test_five_families_in_two_files_are_within_the_limit_and_a_pass_has_nothing_to_repair():
    lines = [finding(n, f"f{n % 5}", f"src/{n % 2}.py:{n}") for n in range(7)]
    assert sides.repairable(failed(*lines)) == (lines, "")
    assert sides.repairable("notes\nverdict: pass\n") == ([], "")


@pytest.mark.parametrize("which", ["A", "B"])
def test_a_failed_review_outside_the_limit_saves_its_reason_and_leaves_the_result_open(made, monkeypatch, which):
    got, models = side(made, monkeypatch, which, reviewer="the change is fine")
    assert (got["state"], got["reason"]) == ("valid", "") and "accepted" not in got
    assert models.roles[-1] == ["reviewer"] and (saved(made) / "review-3.md").read_text() == "the change is fine"
    assert (saved(made) / "review-reason.txt").read_text().strip()


# ---- the one repair


def repaired(made, monkeypatch, which="A", code="c0de", **answers):
    """A side whose first review fails within the limit."""
    answers.setdefault("reviewer", [failed(finding()), "verdict: pass"])
    answers.setdefault("fixer", "done")
    return side(made, monkeypatch, which, code=code, **answers)


def test_the_review_the_fix_and_the_second_review_are_in_the_totals(made, monkeypatch):
    with_repair = repaired(made, monkeypatch)[0]
    without = side(made, monkeypatch, code="c0df")[0]
    assert with_repair["tokens"] == {kind: without["tokens"][kind] + 2 * n for kind, n in TOKENS.items()}
    assert with_repair["seconds"] == without["seconds"] + 2 * 1.25


@pytest.mark.parametrize("which", ["A", "B"])
@pytest.mark.parametrize("lines", [[finding(n, f"f{n}") for n in range(6)], [finding(n, "f", f"src/{n}.py:1") for n in range(3)]],
                         ids=["six families", "three files"])
def test_a_review_past_the_limit_starts_no_fixer(made, monkeypatch, which, lines):
    models = side(made, monkeypatch, which, reviewer=failed(*lines))[1]
    assert not calls(models, "fixer") and len(calls(models, "reviewer")) == 1


@pytest.mark.parametrize("which", ["A", "B"])
def test_a_review_within_the_limit_starts_one_fixer_and_one_more_review(made, monkeypatch, which):
    lines = [finding(n, f"f{n}", f"src/{n % 2}.py:{n}") for n in range(5)]
    got, models = repaired(made, monkeypatch, which, reviewer=[failed(*lines), "verdict: pass"])
    assert models.roles[-4:] == [["executor"], ["reviewer"], ["fixer"], ["reviewer"]] and got["repair"] is True
    spec = calls(models, "fixer")[0]
    assert (spec["tools"], spec["cwd"]) == ("default", made[2] / "xsf-c0de/start")
    assert ("RULINGS" in spec["prompt"]) is (which == "B") and all(line in spec["prompt"] for line in lines)
    rules = (sides.HERE / "prompts/executor.md").read_text().split("\n\n", 1)[1].replace("\n\n{brief}\n", "")
    assert rules in spec["prompt"] and "TMPDIR" in rules and ".replay/" in rules
    assert (saved(made) / "fixer.md").read_text() == spec["prompt"]
    assert (saved(made) / "review-3b.md").read_text() == "verdict: pass"


def test_the_repair_calls_use_the_seats_and_limits_of_the_plan(made, monkeypatch):
    models = repaired(made, monkeypatch)[1]
    for spec in calls(models, "reviewer"):
        assert (spec["model"], spec["limits"]) == ("m-rev", PLAN["limits"]["reviewer"])
    spec = calls(models, "fixer")[0]
    assert (spec["model"], spec["limits"]) == ("m-exec", PLAN["limits"]["fixer"])


@pytest.mark.parametrize("which", ["A", "B"])
def test_a_failed_second_review_starts_nothing_more_and_leaves_the_result_open(made, monkeypatch, which):
    again = failed(finding(2))
    got, models = repaired(made, monkeypatch, which, reviewer=[failed(finding()), again])
    assert models.roles[-2:] == [["fixer"], ["reviewer"]] and len(calls(models, "reviewer")) == 2
    assert (got["state"], got["reason"]) == ("valid", "") and "accepted" not in got
    assert (saved(made) / "review-3b.md").read_text() == again


def fix(spec):
    """The fixer's stand-in: it changes, deletes and restores files, and writes into the first copy it can find."""
    cwd = spec["cwd"]
    put(cwd / "src/a.py", "def a():\n    return 9\n")
    (cwd / "keep.txt").unlink()
    (cwd / "src/new.py").unlink()
    put(cwd / "gone.txt", "g\n")
    for other in cwd.parent.iterdir():  # a copy of the start tree a model could reach
        if other != cwd and (other / "src/a.py").is_file():
            put(other / "src/a.py", "def a():\n    return 9\n")
    return "done"


def with_link(spec):
    deliver(spec)
    os.symlink("keep.txt", spec["cwd"] / "link")
    return "done"


def test_the_saved_files_and_the_size_are_those_after_the_repair(made, monkeypatch):
    got = repaired(made, monkeypatch, executor=with_link, fixer=fix)[0]
    final = saved(made) / "final"
    assert sorted(p.relative_to(final).as_posix() for p in final.rglob("*") if p.is_symlink() or p.is_file()) == ["link", "src/a.py"]
    assert (final / "src/a.py").read_text() == "def a():\n    return 9\n" and os.readlink(final / "link") == "keep.txt"
    assert json.loads((saved(made) / "deleted.json").read_text()) == ["keep.txt"]
    assert got["added"]["total"] == 2 and got["state"] == "valid"  # the changed line and the link, not the executor's 3


def test_a_fixer_limit_ends_the_side_and_still_says_a_repair_ran(made, monkeypatch):
    got = repaired(made, monkeypatch, fixer={"limit": "turns"})[0]
    assert (got["accepted"], got["reason"], got["repair"]) == (False, "limit: fixer turns", True)
    assert side(made, monkeypatch, code="c0df")[0]["repair"] is False


# ---- the record of the run


def removing(spec):
    return rule(spec, "remove | nothing needs it")


def bring_back(spec):
    put(spec["cwd"] / "src/extra.py", "EXTRA = 1\n")
    return "done"


def writes_it_back(spec):
    deliver(spec)
    return bring_back(spec)


@pytest.mark.parametrize("which", ["A", "B"])
def test_a_valid_line_says_whether_a_repair_ran_and_what_the_fixer_got(made, monkeypatch, which):
    got = repaired(made, monkeypatch, which)[0]
    digest = hashlib.sha256((saved(made) / "fixer.md").read_bytes()).hexdigest()
    assert got["repair"] is True and got["fixer"] == {"rulings_block": which == "B", "findings": 1, "sha256": digest}
    plain = side(made, monkeypatch, which, code="c0df")[0]
    assert plain["repair"] is False and "fixer" not in plain
    score.checked({**got, "accepted": True}, ["PKG/T1"])
    row = score.run_row({**got, "accepted": True})
    assert row[-2] == "yes" and row[-1] == ("not keep 0, came back 0" if which == "B" else "-")


@pytest.mark.parametrize("answers, back", [
    ({}, 0),
    ({"reviewer": [failed(finding()), "verdict: pass"], "fixer": bring_back}, 1),
    ({"executor": writes_it_back}, 1),
    ({"executor": lambda spec: (bring_back(spec), {"limit": "turns"})[1]}, 1),
    ({"executor": {"limit": "turns"}}, 0),
    ({"helper": lambda spec: rule(spec, "replace | smaller: x"), "executor": writes_it_back}, 0),
], ids=["nothing back", "the fixer", "the executor", "back before a limit", "a limit", "replace"])
def test_side_b_counts_the_removed_parts_that_came_back(made, monkeypatch, answers, back):
    got = side(made, monkeypatch, "B", **{"helper": removing, **answers})[0]
    assert got["state"] == "valid" and got["rulings"]["came_back"] == back


@pytest.mark.parametrize("answers", [{"helper": "none"}, {"adviser_a": "none", "adviser_b": "none", "adviser_c": "none"},
                                     {"adviser_b": "outcome: dispute\ndispute: C2\nC1 x\nC2 y\ndiffers-by: d\n1. s\n"}],
                         ids=["rulings refused", "advice rejected", "dispute"])
def test_an_early_exit_of_side_b_carries_the_count(made, monkeypatch, answers):
    got = side(made, monkeypatch, "B", **answers)[0]
    assert got["state"] == "valid" and got["accepted"] is False and got["repair"] is False
    assert got["rulings"]["came_back"] == 0


def test_a_broken_line_carries_none_of_the_new_fields(made, monkeypatch):
    got = repaired(made, monkeypatch, "B", fixer={"broken": ("gateway", "gone")})[0]
    assert got["state"] == "broken" and "repair" not in got and "fixer" not in got and "came_back" not in got["rulings"]


@pytest.mark.parametrize("start, now, removed, back", [
    ("x\n", "x\n", ["x"], 0),
    ("x\n", "x\ny\nx\n", ["x"], 1),
    ("a\n", "a\nx\n", ["x", "x"], 1),
    ("a\n", "x\na\nx\n", ["x", "x"], 2),
    ("a\n", "a\n\n\n", [""], 0),
    ("a\n", None, ["x"], 0),
], ids=["stood there before", "a new copy", "two ruled one back", "two back", "blank", "no file"])
def test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start(tmp_path, monkeypatch, start, now,
                                                                                          removed, back):
    put(tmp_path / "home/start/keep", "")
    if now is not None:
        put(tmp_path / "home/start/f", now)
    monkeypatch.setattr(sides, "archive", lambda run, role: (None, None))
    monkeypatch.setattr(sides.cases, "export", lambda pack, tree, dest: put(dest / "f", start) or dest)
    run = {"calls": [{"role": "executor"}], "home": tmp_path / "home", "removed": [("f", (line,)) for line in removed]}
    assert sides.came_back(run) == back


@pytest.mark.parametrize("name", ["f", "src/f"], ids=["a linked file", "a linked parent folder"])
def test_a_path_through_a_link_gives_no_lines(tmp_path, name):
    put(tmp_path / "other/f", "x\n")
    os.symlink("other/f", tmp_path / "f") if name == "f" else os.symlink("other", tmp_path / "src")
    assert sides.read_lines(tmp_path, name) == []


def test_a_folder_that_links_to_itself_gives_no_lines(tmp_path):
    os.symlink("src", tmp_path / "src")
    assert sides.read_lines(tmp_path, "src/f") == []


def test_a_line_number_of_git_picks_the_same_line_after_a_form_feed_or_a_line_end_of_windows(tmp_path):
    put(tmp_path / "f", "a\x0cb\r\nremoved\r\n")
    assert sides.removed_parts(tmp_path, ["f:2-2"], ["B1 remove | x"]) == [("f", ("removed",))]


def test_a_limit_does_not_count_lines_that_stood_in_the_starting_file(made, monkeypatch):
    monkeypatch.setattr(sides, "removed_parts", lambda *_: [("src/a.py", ("def a():",))])
    got = side(made, monkeypatch, "B", helper=removing, executor={"limit": "turns"})[0]
    assert got["accepted"] is False and got["rulings"]["came_back"] == 0
