"""The pilot run (`ftd/pilot.py`): its cases, calls, stops and resume, with a made-up repository, process and proxy."""

import json
from pathlib import Path

import pytest
from ftd import formats, freeze, passrule, pilot, run
from ftd.calls import CallResult
from sample import DIFF, TASK
from test_calls import MODEL, stream
from test_counts import HEADER, clean, planted
from test_freeze import STUDY as SCORED_STUDY
from test_freeze import Tree, commit, git
from test_run import FOUND, KEPT, Brain

import superclaude

REAL = Path(__file__).resolve().parent.parent
STUDY = "pilot-1"
SCORED = [f"s{n:02d}" for n in range(1, 31)]


class Pilot(Brain):
    """A model that answers by the step of the prompt; `finds` names the cases whose find step has a finding."""

    def __init__(self, finds=("p1", "p2", "p3")):
        super().__init__()
        self.finds = finds

    def reply(self, prompt):
        if prompt == pilot.FIXED_PROMPT:
            return "fixed", "fixed", "ok"
        case = next(name for name in ("p1", "p2", "p3") if f"Task {name}" in prompt or f"of {name}." in prompt)
        if "Try to disprove" in prompt:
            return "disprove", case, KEPT
        if "List every possible problem" in prompt:
            return "find", case, FOUND if case in self.finds else "NO FINDINGS"
        return "review", case, "T1.AC1 met src/a.py:2"


def made(tmp_path, scored=SCORED, extra=()):
    """A made-up repository with three pilot cases and the scored cases, nothing frozen."""
    tree = Tree(tmp_path / "repo")
    records = [planted(name) for name in scored]
    records += [{**clean("p1"), "use": "pilot"}, {**planted("p2"), "use": "pilot"}]
    records += [{**planted("p3"), "use": "spare-pilot"}, *extra]
    formats.write_records(tree.experiment / "cases/case-list.jsonl", formats.CASE_LIST, [HEADER, *records])
    for record in records:
        name = record["id"]
        folder = "scored" if record["use"] == "scored" else "pilot"
        task = TASK.replace("# Task", f"# Task {name}").replace("The second line is", f"The second line of {name}. is")
        tree.write(tree.experiment / f"cases/{folder}/{name}/task.md", task)
        tree.write(tree.experiment / f"cases/{folder}/{name}/change.diff", DIFF)
    for name in ("prompts/arm_a.txt", "prompts/find.txt", "prompts/disprove.txt", "wordlist.txt"):
        tree.write(tree.experiment / name, (REAL / name).read_text())
    return tree


def command(tree, brain, *given, study=STUDY, model=MODEL):
    arguments = ["--study", study, "--model", model, "--effort", "high", "--upstream", "https://up.invalid", *given]
    return pilot.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))


def rows_of(tree):
    return formats.read_records(tree.experiment / "results" / STUDY / "rows.jsonl", "ftd-repeat-row/1")


def written(tree):
    return (tree.experiment / "results").exists() or (tree.experiment / "private").exists()


@pytest.mark.parametrize(
    ("finds", "sent"),
    [
        (("p1", "p2", "p3"), ["p1", "p1", "p1", "p2", "p2", "p2", "fixed", "p1"]),
        (("p2",), ["p1", "p1", "p2", "p2", "p2", "fixed", "p1"]),
        ((), ["p1", "p1", "p2", "p2", "fixed", "p1", "p3", "p3"]),
        (("p3",), ["p1", "p1", "p2", "p2", "fixed", "p1", "p3", "p3", "p3"]),
    ],
)
def test_the_pilot_makes_its_calls_in_order_and_runs_the_spare_only_without_a_disprove_step(tmp_path, finds, sent):
    tree, brain = made(tmp_path), Pilot(finds)
    command(tree, brain)
    assert [case for case, _ in brain.sent] == sent
    rows = rows_of(tree)
    assert rows and all(row["scored"] is False and row["status"]["state"] == "valid" for row in rows)


def test_the_planned_and_worst_case_calls_are_printed_before_the_first_launch(tmp_path, capsys):
    tree, brain, seen = made(tmp_path), Pilot(), []
    brain.hooks[1] = lambda: seen.append(capsys.readouterr().out) or {}
    command(tree, brain)
    assert "planned calls: 8, at most 11; worst case: 66" in seen[0]


def test_the_prompt_sizes_of_the_scored_cases_are_saved_before_the_first_launch(tmp_path):
    tree, brain, seen = made(tmp_path), Pilot(), []
    path = tree.experiment / "results" / STUDY / "sizes.json"
    brain.hooks[1] = lambda: seen.append(json.loads(path.read_text())) or {}
    command(tree, brain)
    sizes = seen[0]
    assert sorted(sizes) == SCORED and all(set(size) == {"arm_a", "find"} for size in sizes.values())
    template = (REAL / "prompts/find.txt").read_bytes()
    assert min(size["find"] for size in sizes.values()) > len(template) - 100


@pytest.mark.parametrize("scored", [SCORED[:29], [*SCORED, "s31"]])
def test_other_than_thirty_scored_cases_are_refused_with_nothing_written(tmp_path, scored):
    tree, brain = made(tmp_path, scored=scored), Pilot()
    assert (command(tree, brain), brain.sent, written(tree)) == (1, [], False)


@pytest.mark.parametrize("name", ["glm54", "gl" + "m-5.4", "Some/GL" + "M_5.4-x"])
def test_a_refused_model_name_writes_nothing(tmp_path, name):
    tree, brain = made(tmp_path), Pilot()
    assert (command(tree, brain, model=name), brain.sent, written(tree)) == (1, [], False)


def test_a_study_name_without_the_pilot_prefix_or_with_a_marker_is_refused(tmp_path):
    tree, brain = made(tmp_path), Pilot()
    assert (command(tree, brain, study="study-1"), written(tree)) == (1, False)
    tree.write(tree.experiment / "markers" / f"{STUDY}.json", "{}")
    assert (command(tree, brain), brain.sent, written(tree)) == (1, [], False)


@pytest.mark.parametrize(
    "extra",
    [[{**clean("p4"), "use": "pilot"}], [{**planted("p4"), "use": "spare-pilot"}]],
)
def test_another_set_of_pilot_cases_is_refused(tmp_path, extra):
    tree, brain = made(tmp_path, extra=extra), Pilot()
    assert (command(tree, brain), brain.sent, written(tree)) == (1, [], False)


def test_a_clean_spare_pilot_case_is_refused(tmp_path):
    tree, brain = made(tmp_path), Pilot()
    listed = tree.experiment / "cases/case-list.jsonl"
    lines = listed.read_text().splitlines()
    spare = json.dumps({**clean("p3"), "use": "spare-pilot"})
    listed.write_text("\n".join(spare if '"p3"' in line else line for line in lines) + "\n")
    assert (command(tree, brain), brain.sent, written(tree)) == (1, [], False)


@pytest.mark.parametrize("name", ["p1/task.md", "p3/change.diff"])
def test_a_missing_case_file_is_refused(tmp_path, name):
    tree, brain = made(tmp_path), Pilot()
    (tree.experiment / "cases/pilot" / name).unlink()
    assert (command(tree, brain), brain.sent, written(tree)) == (1, [], False)


def test_a_program_that_does_not_start_stops_the_pilot_and_a_later_run_finishes(tmp_path):
    tree, brain = made(tmp_path), Pilot()
    brain.hooks[7] = lambda: {"no_program": True, "stream": "", "log": ""}
    assert command(tree, brain) == 1 and len(brain.sent) == 7
    assert command(tree, brain) == 0 and [case for case, _ in brain.sent[7:]] == ["fixed", "p1"]


@pytest.mark.parametrize("identifier", ["m1", None])
def test_the_identical_prompt_needs_two_different_reply_identifiers(tmp_path, identifier, capsys):
    tree, brain = made(tmp_path), Pilot()
    brain.ids[8] = identifier
    assert command(tree, brain) == 1
    assert "identifier" in capsys.readouterr().err
    assert not (tree.experiment / "results" / STUDY / "report.json").exists()


def test_a_run_stopped_by_hand_makes_only_the_missing_calls(tmp_path):
    tree, brain = made(tmp_path), Pilot()
    brain.hooks[4] = lambda: {"stop": True}
    with pytest.raises(KeyboardInterrupt):
        command(tree, brain)
    command(tree, brain)
    assert len(brain.sent) == 8 and [case for case, _ in brain.sent][4:] == ["p2", "p2", "fixed", "p1"]


@pytest.mark.parametrize(
    "changed",
    ["wordlist.txt", "cases/pilot/p2/task.md", "ftd/__init__.py", "src/superclaude/cli/pipeline/process.py", "record"],
)
def test_changed_inputs_or_code_under_the_same_name_are_refused_with_no_call(tmp_path, changed):
    tree = made(tmp_path)
    assert command(tree, Pilot()) == 0
    if changed == "record":
        path = tree.experiment / "cases/case-list.jsonl"
        path.write_text(path.read_text().replace('"start_snapshot":"s","end_snapshot":"e","changed_lines":1,"criteria_removed":0,"constraints_removed":0,"task_sha256":"x","diff_sha256":"y","ruling":{"reader":"r","made_by":"m","date":"d","verdict":"v"}', '"start_snapshot":"other","end_snapshot":"e","changed_lines":1,"criteria_removed":0,"constraints_removed":0,"task_sha256":"x","diff_sha256":"y","ruling":{"reader":"r","made_by":"m","date":"d","verdict":"v"}'))
        assert '"other"' in path.read_text()
    else:
        path = tree.path(changed)
        path.write_text(path.read_text() + "# changed\n")
    brain = Pilot()
    assert (command(tree, brain), brain.sent) == (1, [])


def test_a_lost_call_record_is_refused(tmp_path):
    tree = made(tmp_path)
    assert command(tree, Pilot()) == 0
    (tree.experiment / "private" / STUDY / "runs").rename(tree.experiment / "runs-moved")
    brain = Pilot()
    assert (command(tree, brain), brain.sent) == (1, [])


def test_the_input_hash_accepts_missing_pilot_files(tmp_path):
    tree = made(tmp_path)
    whole = run.input_hash(tree.repo, tree.experiment)
    (tree.experiment / "cases/pilot/p1/task.md").unlink()
    assert run.input_hash(tree.repo, tree.experiment) != whole


def test_a_wrong_command_line_is_exit_2(tmp_path):
    tree = made(tmp_path)
    assert command(tree, Pilot(), "--unknown") == 2


def broken():
    return {"rc": 1, "stream": "", "stderr": "Connection error"}


def test_a_disprove_call_that_failed_still_counts_as_made(tmp_path):
    tree, brain = made(tmp_path), Pilot(("p2",))
    brain.hooks.update(dict.fromkeys((5, 6, 7), broken))
    command(tree, brain)
    assert [case for case, _ in brain.sent] == ["p1", "p1", "p2", "p2", "p2", "p2", "p2", "fixed", "p1"]


def test_a_failed_first_review_is_left_to_the_report(tmp_path, capsys):
    tree, brain = made(tmp_path), Pilot()
    brain.hooks.update(dict.fromkeys((1, 2, 3), broken))
    command(tree, brain)
    assert "identifier" not in capsys.readouterr().err
    assert [case for case, _ in brain.sent][-2:] == ["fixed", "p1"]


def test_an_unreadable_reply_without_an_identifier_stops_the_pilot(tmp_path, capsys):
    tree, brain = made(tmp_path), Pilot()
    brain.hooks.update(dict.fromkeys((8, 9), lambda: {"stream": stream("I cannot say", message_id=None)}))
    assert command(tree, brain) == 1
    assert "identifier" in capsys.readouterr().err


def call(step, tokens, ask=1, seconds=2.0):
    counters = dict(zip(("input", "cache_read", "cache_write", "output"), tokens))
    return {"step": step, "ask": ask, "tokens": counters, "seconds": seconds}


def row(case, arm, calls, repeat=1, state="valid", invalid=0, findings=()):
    return {
        "case": case, "arm": arm, "repeat": repeat, "calls": calls, "invalid_attempt_tokens": invalid,
        "status": {"state": state, "reason": None if state == "valid" else "connection"},
        "findings": [{"protected": value} for value in findings],
    }


def numbers(made, checked=True, valid=True):
    fixed = CallResult("ok", valid, [call("fixed", (1, 2, 3, 4))], None if valid else "connection")
    return pilot.summary(made, fixed, ["m1", "m2"], checked, MODEL, "high", "abc")


def pilot_rows(found=20, review=(10, 20, 30, 40)):
    return [
        row("p1", "A", [call("review", review, seconds=3.0)], invalid=7),
        row("p1", "B", [call("find", (found, 0, 0, 0)), call("disprove", (0, 30, 0, 0))], findings=(True, False)),
        row("p2", "A", [call("review", review, seconds=5.0)]),
        row("p2", "B", [call("find", (found, 0, 0, 0))], findings=(False, False)),
    ]


def test_the_report_numbers_equal_the_hand_computed_ones():
    found = numbers(pilot_rows())
    assert found["usable"] and found["limits_missed"] == []
    assert found["token_ratio"] == 70 / 200
    assert found["failed_attempt_tokens"] == 7 and found["fixed_call_tokens"] == 10
    assert (found["read_at_first_ask"], found["protected_share"]) == (1.0, 0.25)
    assert found["forecast"] == {
        "arm_a": {"tokens": 9000, "seconds": 360.0},
        "find_disprove": {"tokens": 3150, "seconds": 270.0},
        "total": {"tokens": 12150, "seconds": 630.0},
    }
    again = numbers([*pilot_rows(), row("p1", "A", [call("review", (999, 0, 0, 0))], repeat=2)])
    assert (again["token_ratio"], again["forecast"]) == (found["token_ratio"], found["forecast"])


@pytest.mark.parametrize(("tokens", "over"), [(150, False), (151, True)])
def test_a_ratio_of_one_and_a_half_is_within_the_limit(tokens, over, tmp_path):
    made_rows = [
        row("p1", "A", [call("review", (100, 0, 0, 0))]),
        row("p1", "B", [call("find", (tokens, 0, 0, 0))]),
    ]
    found = numbers(made_rows)
    assert found["usable"] and found["over_the_token_limit"] is over
    assert found["limits_missed"] == (["token ratio over 1.5"] if over else [])
    pilot.write_report(tmp_path, found)
    assert ("token ratio over 1.5" in (tmp_path / "report.md").read_text()) is over


@pytest.mark.parametrize(("second", "missed"), [(1, False), (2, True)])
def test_ninety_percent_read_at_the_first_ask_passes_and_less_does_not(second, missed):
    made_rows = [
        row(f"c{n}", "A", [call("review", (1, 0, 0, 0))] + ([call("review", (1, 0, 0, 0), ask=2)] if n < second else []))
        for n in range(10)
    ]
    found = numbers(made_rows)
    assert found["read_at_first_ask"] == (10 - second) / 10
    assert bool(found["limits_missed"]) is missed


def test_an_unknown_counter_gives_no_ratio_and_no_token_forecast():
    found = numbers(pilot_rows(review=(10, None, 30, 40)))
    assert not found["usable"] and found["token_ratio"] is None
    assert found["forecast"]["total"]["tokens"] is None and "unknown" in found["why_not_usable"][0]


def test_a_failed_row_or_fixed_call_or_no_disprove_call_is_not_usable_and_named():
    made_rows = [*pilot_rows(), row("p1", "A", [], repeat=2, state="failed")]
    why = numbers(made_rows, checked=False, valid=False)["why_not_usable"]
    assert why == [
        "p1 A repeat 2 failed: connection",
        "the fixed-cost call failed: connection",
        "no disprove call was made",
    ]


def test_no_finding_gives_no_protected_share():
    made_rows = [row("p1", "B", [call("find", (1, 0, 0, 0))])]
    assert numbers(made_rows)["protected_share"] is None


def test_the_report_is_written_the_same_twice_and_an_unusable_one_is_exit_1(tmp_path, capsys):
    tree = made(tmp_path)
    results = tree.experiment / "results" / STUDY
    assert command(tree, Pilot()) == 0
    first = [(results / name).read_bytes() for name in ("report.json", "report.md")]
    assert command(tree, Pilot()) == 0
    assert [(results / name).read_bytes() for name in ("report.json", "report.md")] == first
    assert json.loads(first[0])["token_ratio"] == 0.4

    assert command(tree, Pilot(()), study="pilot-2") == 1
    assert "no disprove call" in capsys.readouterr().err
    assert json.loads((results.parent / "pilot-2/report.json").read_text())["usable"] is False


def test_a_second_ask_lost_to_an_outside_fault_still_counts_as_not_read_first(tmp_path):
    tree, brain = made(tmp_path), Pilot()
    brain.hooks[1] = lambda: {"stream": stream("I cannot say", message_id="unread")}
    brain.hooks.update(dict.fromkeys((2, 3, 4), broken))
    command(tree, brain)
    found = json.loads((tree.experiment / "results" / STUDY / "report.json").read_text())
    assert found["read_at_first_ask"] == 6 / 7


def test_the_tokens_of_a_failed_fixed_cost_call_are_shown_with_the_failed_attempts():
    assert numbers(pilot_rows(), valid=False)["failed_attempt_tokens"] == 7 + 10


class AnyCase(Pilot):
    def reply(self, prompt):
        return "review", "any", "T1.AC1 met src/a.py:2"


@pytest.fixture
def piloted(tmp_path, monkeypatch):
    """A frozen study of thirty cases whose pilot command has written its report."""
    tree = made(tmp_path)
    tree.write(tree.experiment / "plan/pass-rule.json", json.dumps(passrule.RULE))
    git(tree.repo, "init", "-b", "main")
    tree.write(tree.repo / ".gitignore", "private/\n")
    commit(tree)
    freeze.freeze(tree.repo, tree.experiment, SCORED_STUDY)
    commit(tree)
    monkeypatch.setattr(superclaude, "__file__", str(tree.repo / "src/superclaude/__init__.py"))
    assert command(tree, Pilot()) == 0
    return tree


def scored_command(tree, brain, model=MODEL, effort="high", pilot_given=("--pilot", STUDY)):
    arguments = ["--study", SCORED_STUDY, "--model", model, "--effort", effort, "--upstream", "https://up.invalid"]
    return run.main([*arguments, *pilot_given], repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))


def nothing_done(tree, brain):
    folders = [tree.experiment / name / SCORED_STUDY for name in ("private", "results")]
    return brain.sent == [] and not any(folder.exists() for folder in folders)


def test_the_scored_run_takes_a_real_pilot_report_and_prints_its_forecast_first(piloted, capsys):
    brain, printed = AnyCase(), []
    brain.hooks[1] = lambda: printed.append(capsys.readouterr().out) or {"no_program": True, "stream": "", "log": ""}
    assert scored_command(piloted, brain) == 1 and len(brain.sent) == 1
    assert "forecast: " in printed[0] and "planned calls: 270; worst case: 1620" in printed[0]


@pytest.mark.parametrize("change", [
    "missing", "unreadable", {"usable": False}, {"model": "another"}, {"effort": "low"}, {"input_hash": "0"},
    {"token_ratio": 1.51}, {"token_ratio": None}, {"read_at_first_ask": 0.89}, {"forecast": {}},
])
def test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written(piloted, change):
    path = piloted.experiment / "results" / STUDY / "report.json"
    if change == "missing":
        path.unlink()
    elif change == "unreadable":
        path.write_text("{")
    else:
        path.write_text(json.dumps({**json.loads(path.read_text()), **change}))
    brain = AnyCase()
    assert scored_command(piloted, brain) == 1
    assert nothing_done(piloted, brain)


def test_the_scored_run_needs_a_pilot_and_refuses_the_ruled_out_model(piloted):
    brain = AnyCase()
    assert scored_command(piloted, brain, pilot_given=()) == 2
    assert scored_command(piloted, brain, model="x/glm54") == 1
    assert nothing_done(piloted, brain)


@pytest.mark.parametrize("change", [{"token_ratio": 0.1}, {"forecast": {"total": {"tokens": 1, "seconds": 1.0}}}])
def test_the_scored_run_refuses_a_report_edited_within_the_limits(piloted, change):
    path = piloted.experiment / "results" / STUDY / "report.json"
    path.write_text(json.dumps({**json.loads(path.read_text()), **change}))
    brain = AnyCase()
    assert scored_command(piloted, brain) == 1
    assert nothing_done(piloted, brain)


@pytest.mark.parametrize("gone", ["runs", "runs/B/p1/r1/find-1", "settings.json"])
def test_the_scored_run_refuses_a_report_whose_call_records_are_gone(piloted, tmp_path, gone):
    (piloted.experiment / "private" / STUDY / gone).rename(tmp_path / "moved")
    brain = AnyCase()
    assert scored_command(piloted, brain) == 1
    assert nothing_done(piloted, brain)


def test_the_scored_run_takes_the_report_of_a_pilot_that_tried_a_call_again(piloted):
    brain = Pilot()
    brain.hooks[1] = broken
    assert command(piloted, brain, study="pilot-2") == 0
    scored = AnyCase()
    scored.hooks[1] = lambda: {"no_program": True, "stream": "", "log": ""}
    assert scored_command(piloted, scored, pilot_given=("--pilot", "pilot-2")) == 1 and len(scored.sent) == 1


def test_the_rebuild_launches_nothing_for_a_call_without_a_record(piloted, tmp_path):
    private = piloted.experiment / "private" / STUDY
    (private / run.eval_calls.RUN_STATE_FILE).rename(tmp_path / "state")
    (private / "runs/B/p1/r1/find-1").rename(tmp_path / "call")
    brain = AnyCase()
    assert scored_command(piloted, brain) == 1
    assert nothing_done(piloted, brain)
