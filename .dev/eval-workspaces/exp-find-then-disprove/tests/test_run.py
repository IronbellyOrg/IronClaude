"""The scored run (`ftd/run.py`): its inputs, order, checks and command, with a made-up repository, process and proxy."""

import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import pytest
from ftd import calls, formats, freeze, passrule, pilot, run, score
from sample import DIFF, TASK, sha
from test_calls import MODEL, USAGE, stream
from test_counts import HEADER, clean, planted
from test_freeze import STUDY, Tree, commit, git
from test_run_call import Fake

import superclaude
from superclaude.cli.review.decide.eval.runner_supervisor import Deps, Supervisor

REAL = Path(__file__).resolve().parent.parent


def cases_folder(experiment, records, files=("task.md", "change.diff")):
    experiment.mkdir(parents=True, exist_ok=True)
    (experiment / "cases/scored").mkdir(parents=True)
    formats.write_records(experiment / "cases/case-list.jsonl", formats.CASE_LIST, [HEADER, *records])
    for record in records:
        folder = experiment / "cases/scored" / record["id"]
        folder.mkdir()
        for name in files:
            (folder / name).write_text(f"{record['id']} {name}\n")
    return experiment


def test_only_scored_cases_are_loaded_with_their_texts(tmp_path):
    experiment = cases_folder(tmp_path, [planted("s1"), {**clean("p1"), "use": "pilot"}, clean("c1")])
    loaded = run.load_cases(experiment)
    assert [(case.record["id"], case.task, case.diff) for case in loaded] == [
        ("s1", "s1 task.md\n", "s1 change.diff\n"), ("c1", "c1 task.md\n", "c1 change.diff\n"),
    ]


@pytest.mark.parametrize("files", [("task.md",), ("change.diff",)])
def test_a_case_without_one_of_its_files_is_refused_by_name(tmp_path, files):
    experiment = cases_folder(tmp_path, [planted("s1")], files)
    missing = ({"task.md", "change.diff"} - set(files)).pop()
    with pytest.raises(run.Refused, match=f"s1.*{missing}"):
        run.load_cases(experiment)


def test_a_case_without_its_folder_is_refused_by_name(tmp_path):
    experiment = cases_folder(tmp_path, [planted("s1")], files=())
    (experiment / "cases/scored/s1").rmdir()
    with pytest.raises(run.Refused, match="s1.*task.md"):
        run.load_cases(experiment)


def names(cases, root_hash):
    return [(case.record["id"], arm, repeat) for case, arm, repeat in run.order(cases, root_hash)]


def test_the_order_is_fixed_by_the_root_hash_and_keeps_a_case_together(tmp_path):
    cases = run.load_cases(cases_folder(tmp_path, [planted(f"s{n}") for n in range(1, 7)]))
    one = names(cases, "a")
    assert one == names(list(reversed(cases)), "a") and one != names(cases, "b")
    assert len(one) == len(set(one)) == 36
    blocks = [one[at : at + 6] for at in range(0, 36, 6)]
    assert all(len({case for case, _, _ in block}) == 1 for block in blocks)
    assert {(arm, repeat) for _, arm, repeat in blocks[0]} == {(arm, repeat) for arm in "AB" for repeat in (1, 2, 3)}


def frozen(tmp_path):
    tree = Tree(tmp_path / "repo")
    return tree, tree.freeze()


def checks_of(tree, root_hash):
    return run.Checks(tree.repo, tree.experiment, STUDY, root_hash)


def saved(tree):
    return formats.read_records(tree.experiment / "results" / STUDY / "checks.jsonl", "ftd-check/1")


def test_each_check_is_appended_to_the_records_already_saved(tmp_path):
    tree, root_hash = frozen(tmp_path)
    assert checks_of(tree, root_hash).record("start")
    assert checks_of(tree, root_hash).record("after-last-call")
    records = saved(tree)
    assert [(r["moment"], r["passed"], r["first_differing_file"]) for r in records] == [
        ("start", True, None), ("after-last-call", True, None),
    ]
    assert [formats.validate("ftd-check/1", record) for record in records] == records


def call(tree, root_hash, fake, repeat=1):
    private = tree.experiment / "private" / STUDY
    guard = run.Guard(checks_of(tree, root_hash), private / "runs")
    with Supervisor(
        private, study_id=STUDY, freeze_root=root_hash, deps=fake.deps(tree.repo), upstream="https://up.invalid",
        slots=1, echo=False, guard=guard,
    ) as supervisor:
        return calls.run_call(
            supervisor, private=private, case="c1", arm="A", repeat=repeat, step="review", ask=1,
            prompt="the prompt", model=MODEL, effort="high",
        )


def test_the_guard_writes_one_record_for_each_launch_only(tmp_path):
    tree, root_hash = frozen(tmp_path)
    call(tree, root_hash, Fake())
    again = Fake()
    call(tree, root_hash, again)
    assert again.launches == 0 and [record["moment"] for record in saved(tree)] == ["before-call"]


def test_the_guard_launches_nothing_when_a_frozen_file_changed(tmp_path):
    tree, root_hash = frozen(tmp_path)
    tree.write(tree.path("wordlist.txt"), "changed\n")
    fake = Fake()
    with pytest.raises(run.CheckFailed):
        call(tree, root_hash, fake)
    record = saved(tree)[-1]
    assert (fake.launches, record["passed"], record["first_differing_file"]) == (0, False, tree.relative("wordlist.txt"))


def test_the_runs_folder_exists_before_a_record_is_written(tmp_path):
    tree, root_hash = frozen(tmp_path)
    runs, checks, seen = tree.experiment / "private" / STUDY / "runs", checks_of(tree, root_hash), []
    record = checks.record

    def spy(moment):
        seen.append((moment, runs.is_dir()))
        return record(moment)

    checks.record = spy
    run.Guard(checks, runs).check()
    assert seen == [("before-call", True)]


def made_results(tree, root_hash, moment=None, rows=None):
    if moment:
        checks_of(tree, root_hash).record(moment)
    if rows is not None:
        (tree.experiment / "results" / STUDY).mkdir(parents=True, exist_ok=True)
        (tree.experiment / "results" / STUDY / "rows.jsonl").write_text(rows)


@pytest.mark.parametrize("given", [{"moment": "start"}, {"rows": ""}, {}])
def test_results_without_a_call_do_not_need_the_saved_calls(tmp_path, given):
    tree, root_hash = frozen(tmp_path)
    made_results(tree, root_hash, **given)
    run.refuse_lost_calls(tree.experiment, STUDY)


@pytest.mark.parametrize("given", [{"moment": "before-call"}, {"rows": "{}\n"}])
def test_results_of_calls_whose_saved_replies_are_gone_are_refused(tmp_path, given):
    tree, root_hash = frozen(tmp_path)
    made_results(tree, root_hash, **given)
    with pytest.raises(run.Refused, match="private"):
        run.refuse_lost_calls(tree.experiment, STUDY)
    (tree.experiment / "private" / STUDY / "runs").mkdir(parents=True)
    run.refuse_lost_calls(tree.experiment, STUDY)


def test_another_model_or_effort_than_the_first_run_is_refused(tmp_path):
    run.keep_settings(tmp_path, MODEL, "high")
    run.keep_settings(tmp_path, MODEL, "high")
    before = (tmp_path / "settings.json").read_bytes()
    assert json.loads(before) == {"model": MODEL, "effort": "high"}
    for given in ((MODEL, "low"), ("other", "high")):
        with pytest.raises(run.Refused):
            run.keep_settings(tmp_path, *given)
    assert (tmp_path / "settings.json").read_bytes() == before


PLANTED = ["s1", "s2", "s3", "s4"]
CASES = [*PLANTED, "c1"]
FOUND = 'F1.1 ac=T1.AC1 at=src/a.py:2 anchor="The second line is upper case." chk=y,n,n,n safety=n family=f fix=m: boom'
KEPT = 'F1.1 kept trigger="any run" path=src/a.py:2 wrong="lower case"'


class Brain(Fake):
    """A model that answers by the step of the prompt. In arm B it finds the defect of every planted case."""

    def __init__(self, finds=True):
        super().__init__()
        self.finds, self.hooks, self.sent, self.ids = finds, {}, [], {}

    def reply(self, prompt):
        """(step, case, text) for a prompt."""
        case = next(name for name in CASES if f"Task {name}" in prompt or f"of {name}." in prompt)
        if "Try to disprove" in prompt:
            return "disprove", case, KEPT
        if "List every possible problem" in prompt:
            return "find", case, FOUND if self.finds and case in PLANTED else "NO FINDINGS"
        return "review", case, "T1.AC1 met src/a.py:2"

    def process(self, **kwargs):
        step, case, text = self.reply(kwargs["prompt"])
        number = len(self.sent) + 1
        self.sent.append((case, step))
        how = self.hooks.get(number, lambda: {})()
        # today's review costs more here, so that the two-step review stays inside the token limit
        usage = dict.fromkeys(USAGE, 500 if step == "review" else 100)
        how = {"stream": stream(text, usage=usage, message_id=self.ids.get(number, f"m{number}")), **how}
        self.script, self.launches = [how], 0
        return super().process(**kwargs)

    def plain(self, tree):
        """The dependencies of a supervisor before `calls.call_deps` wraps them."""
        return Deps(
            process_cls=self.process, proxy_start=self.proxy_start, proxy_stop=lambda slot, child=None: None,
            sleep=self.sleeps.append, now=lambda: datetime(2026, 1, 1, tzinfo=timezone.utc), monotonic=lambda: 0.0, environ={},
            settings_path=tree.repo / "no-settings.json",
        )


@pytest.fixture
def study(tmp_path, monkeypatch):
    """A frozen and committed study of four planted cases and one clean case."""
    tree = Tree(tmp_path / "repo")
    records = [planted(name, safety=True) for name in PLANTED] + [clean("c1")]
    for record in records[:-1]:
        record["defect"]["places"] = [{"file": "src/a.py", "start": 2, "end": 2}]
    (tree.experiment / "cases/scored/c01/task.md").unlink()
    (tree.experiment / "cases/scored/c01").rmdir()
    for name, record in zip(CASES, records):
        task = TASK.replace("# Task", f"# Task {name}").replace("The second line is", f"The second line of {name}. is")
        tree.write(tree.experiment / f"cases/scored/{name}/task.md", task)
        tree.write(tree.experiment / f"cases/scored/{name}/change.diff", DIFF)
        record.update(task_sha256=sha(task.encode()), diff_sha256=sha(DIFF.encode()))
    formats.write_records(tree.experiment / "cases/case-list.jsonl", formats.CASE_LIST, [HEADER, *records])
    for name in ("prompts/arm_a.txt", "prompts/find.txt", "prompts/disprove.txt", "wordlist.txt"):
        tree.write(tree.experiment / name, (REAL / name).read_text())
    tree.write(tree.experiment / "plan/pass-rule.json", json.dumps(passrule.RULE))
    git(tree.repo, "init", "-b", "main")
    tree.write(tree.repo / ".gitignore", "private/\n")
    commit(tree)
    freeze.freeze(tree.repo, tree.experiment, STUDY)
    commit(tree)
    monkeypatch.setattr(superclaude, "__file__", str(tree.repo / "src/superclaude/__init__.py"))
    # the made-up pilot report has no call records behind it; test_pilot.py tests the rebuild
    report = tree.experiment / "results" / PILOT / "report.json"
    monkeypatch.setattr(pilot, "rebuild", lambda *given: json.loads(report.read_text()))
    return tree


PILOT = "pilot-1"


def pilot_report(tree):
    """The report of a pilot that allows the scored run, written only when it is missing."""
    path = tree.experiment / "results" / PILOT / "report.json"
    if path.exists():
        return
    found = {
        "usable": True, "model": MODEL, "effort": "high", "input_hash": run.input_hash(tree.repo, tree.experiment),
        "token_ratio": 1.0, "read_at_first_ask": 1.0, "forecast": {"total": {"tokens": 1, "seconds": 1.0}},
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(found))


def command(tree, brain, *given):
    pilot_report(tree)
    arguments = ["--study", STUDY, "--model", MODEL, "--effort", "high", "--upstream", "https://up.invalid"]
    arguments += ["--pilot", PILOT, *given]
    return run.main(arguments, repo=tree.repo, experiment=tree.experiment, deps=brain.plain(tree))


def results(tree, name):
    return tree.experiment / "results" / STUDY / name


def rows_of(tree):
    return formats.read_records(results(tree, "rows.jsonl"), "ftd-repeat-row/1")


def row_of(rows, case, arm, repeat):
    return next(r for r in rows if (r["case"], r["arm"], r["repeat"]) == (case, arm, repeat))


def score_of(tree):
    """(exit code, last line of the result) of the scorer on what the run saved, with a yes to every finding."""
    rows = rows_of(tree) if results(tree, "rows.jsonl").exists() else []
    labels = [
        {
            "format": "ftd-label/1", "study": STUDY, "root_hash": row["root_hash"], "case": row["case"],
            "arm": row["arm"], "repeat": row["repeat"], "finding": finding["id"], "question": "catch",
            "answer": "yes", "reader": "r", "date": "d",
        }
        for row in rows
        for finding in row["findings"]
    ]
    formats.write_records(results(tree, "labels.jsonl"), "ftd-label/1", labels)
    out = results(tree, "result.md")
    arguments = {
        "cases": tree.experiment / "cases/case-list.jsonl", "rows": results(tree, "rows.jsonl"),
        "checks": results(tree, "checks.jsonl"), "labels": results(tree, "labels.jsonl"),
        "freeze": tree.experiment / "plan/freeze.json", "rule": tree.experiment / "plan/pass-rule.json",
        "markers": tree.experiment / "markers", "results": tree.experiment / "results", "out": out,
    }
    code = score.main([part for name, path in arguments.items() for part in (f"--{name}", str(path))])
    return code, out.read_text().rstrip().splitlines()[-1]


@pytest.mark.parametrize(("finds", "word"), [(True, "PASS"), (False, "FAIL")])
def test_a_whole_study_runs_from_its_freeze_to_a_result(study, finds, word, capsys):
    brain = Brain(finds)
    assert command(study, brain) == 0
    printed = capsys.readouterr().out
    assert "planned calls: 45" in printed and "worst case: 270" in printed
    assert len(rows_of(study)) == 30
    code, last = score_of(study)
    assert code == 0 and last.startswith(word)
    order = [case for case, _ in brain.sent]
    assert [name for n, name in enumerate(order) if n == 0 or order[n - 1] != name] == list(dict.fromkeys(order))
    moments = [check["moment"] for check in formats.read_records(results(study, "checks.jsonl"), "ftd-check/1")]
    assert (moments[0], moments[-1]) == ("start", "after-last-call")
    assert moments.count("before-call") == len(brain.sent)


def test_the_numbers_are_printed_before_the_first_launch(study, capsys):
    brain, seen = Brain(), []
    brain.hooks[1] = lambda: seen.append(capsys.readouterr().out) or {}
    command(study, brain)
    assert "planned calls: 45" in seen[0]


def test_a_run_stopped_by_hand_goes_on_where_it_stopped(study, tmp_path_factory):
    whole = Brain()
    assert command(study, whole) == 0
    never_stopped = rows_of(study)
    folder = study.experiment
    for name in ("results", "private"):
        (folder / name).rename(folder / f"{name}-whole")
    brain = Brain()
    brain.hooks[12] = lambda: {"stop": True}
    with pytest.raises(KeyboardInterrupt):
        command(study, brain)
    assert command(study, brain) == 0
    assert brain.sent[:12] == whole.sent[:12] and not Counter(brain.sent) - Counter(whole.sent)
    assert len(brain.sent) >= len(whole.sent) - 1
    rows = rows_of(study)
    lost = [r for r in rows if r["status"].get("reason") == "reply_not_recorded"]
    assert len(lost) == 1
    keys = [(r["case"], r["arm"], r["repeat"]) for r in rows]
    assert keys == [(r["case"], r["arm"], r["repeat"]) for r in never_stopped]
    at = keys.index((lost[0]["case"], lost[0]["arm"], lost[0]["repeat"]))
    assert rows[:at] == never_stopped[:at]
    # everything but the reply identifiers, which the made-up model numbers by launch
    def without_ids(given):
        return [{**r, "calls": [{**c, "reply_id": None} for c in r["calls"]]} for r in given]

    assert without_ids(rows[at + 1 :]) == without_ids(never_stopped[at + 1 :])


def test_a_program_that_does_not_start_stops_the_run_and_a_later_run_finishes(study):
    brain = Brain()
    brain.hooks[4] = lambda: {"no_program": True, "stream": "", "log": ""}
    assert command(study, brain) == 1
    stopped_at = brain.sent[3]
    assert len(brain.sent) == 4 and {case for case, _ in brain.sent} == {stopped_at[0]}
    before = rows_of(study)
    assert all(row["status"]["state"] == "valid" for row in before)
    assert command(study, brain) == 0
    assert brain.sent[4] == stopped_at
    rows = rows_of(study)
    assert len(rows) == 30 and all(row["status"]["state"] == "valid" for row in rows)


def change(tree):
    tree.write(tree.experiment / "wordlist.txt", "changed\n")


def restore(tree):
    tree.write(tree.experiment / "wordlist.txt", (REAL / "wordlist.txt").read_text())


def marker_of(tree):
    return tree.experiment / "markers" / f"{STUDY}.json"


def restore_marker(tree):
    marker_of(tree).write_text(tree.original_marker)


def checks_saved(tree):
    return formats.read_records(results(tree, "checks.jsonl"), "ftd-check/1")


def refused_again(tree):
    brain, before = Brain(), results(tree, "checks.jsonl").read_bytes()
    assert (command(tree, brain), brain.sent, results(tree, "checks.jsonl").read_bytes()) == (1, [], before)


def test_a_frozen_file_changed_between_two_calls_ends_the_study(study):
    brain = Brain()
    brain.hooks[2] = lambda: change(study) or {}
    assert command(study, brain) == 1
    assert len(brain.sent) == 2 and checks_saved(study)[-1]["passed"] is False
    assert score_of(study)[1].startswith("FAIL") and "integrity" in results(study, "result.md").read_text()
    restore(study)
    refused_again(study)


def test_a_frozen_file_changed_after_a_stop_ends_the_study(study):
    brain = Brain()
    brain.hooks[4] = lambda: {"stop": True}
    with pytest.raises(KeyboardInterrupt):
        command(study, brain)
    change(study)
    again = Brain()
    assert (command(study, again), again.sent) == (1, [])
    last = checks_saved(study)[-1]
    assert (last["moment"], last["passed"]) == ("start", False)
    assert last["first_differing_file"] == study.relative("wordlist.txt")
    restore(study)
    assert score_of(study)[1].startswith("FAIL") and "integrity" in results(study, "result.md").read_text()
    refused_again(study)


def test_a_start_refused_for_another_reason_records_nothing(study, monkeypatch, tmp_path):
    brain = Brain()
    brain.hooks[4] = lambda: {"stop": True}
    with pytest.raises(KeyboardInterrupt):
        command(study, brain)
    def written():
        folders = (study.experiment / "results", study.experiment / "private")
        return {p: (p.read_bytes(), p.stat().st_mtime_ns) for d in folders for p in d.rglob("*") if p.is_file()}

    before = written()
    with monkeypatch.context() as patch:
        patch.setattr(superclaude, "__file__", str(tmp_path / "elsewhere/__init__.py"))
        assert (command(study, brain), written()) == (1, before)
    assert command(study, brain) == 0 and len(rows_of(study)) == 30


def test_a_marker_with_another_root_hash_after_calls_is_recorded(study):
    brain = Brain()
    brain.hooks[4] = lambda: {"stop": True}
    with pytest.raises(KeyboardInterrupt):
        command(study, brain)
    marker = marker_of(study)
    study.original_marker = marker.read_text()
    marker.write_text(json.dumps({**json.loads(study.original_marker), "root_hash": "0" * 64}))
    again = Brain()
    assert (command(study, again), again.sent) == (1, [])
    last = checks_saved(study)[-1]
    assert (last["moment"], last["passed"]) == ("start", False)



    assert last["first_differing_file"] == study.relative(f"markers/{STUDY}.json")
    restore_marker(study)
    assert score_of(study)[1].startswith("FAIL") and "integrity" in results(study, "result.md").read_text()


def test_a_study_without_a_marker_is_refused_with_nothing_written(study):
    for marker in (study.experiment / "markers").glob("*.json"):
        marker.unlink()
    brain = Brain()
    assert (command(study, brain), brain.sent) == (1, [])
    assert not (study.experiment / "private").exists() and not (study.experiment / "results" / STUDY).exists()


@pytest.mark.parametrize("kept", ["rows.jsonl", "checks.jsonl"])
def test_a_finished_study_without_its_saved_calls_is_not_run_again(study, kept):
    assert command(study, Brain()) == 0
    (study.experiment / "private" / STUDY / "runs").rename(study.experiment / "runs-moved")
    other = {"rows.jsonl": "checks.jsonl", "checks.jsonl": "rows.jsonl"}[kept]
    results(study, other).unlink()
    before = {path: path.read_bytes() for path in study.experiment.rglob("*") if path.is_file()}
    brain = Brain()
    assert (command(study, brain), brain.sent) == (1, [])
    assert {path: path.read_bytes() for path in study.experiment.rglob("*") if path.is_file()} == before


def test_a_reply_identifier_of_an_earlier_case_fails_the_later_repeat(study):
    brain = Brain()
    brain.hooks[3] = lambda: {"stop": True}
    with pytest.raises(KeyboardInterrupt):
        command(study, brain)
    brain.ids[12] = "m1"  # of the first call, which the second run reads from its completion record
    assert command(study, brain) == 0
    repeated = [r["case"] for r in rows_of(study) if r["status"].get("reason") == "repeated_id"]
    assert repeated == [brain.sent[11][0]] and repeated[0] != brain.sent[0][0]


def test_a_wrong_command_line_is_exit_2(study):
    assert command(study, Brain(), "--unknown") == 2
    assert run.main(["--study", STUDY], repo=study.repo, experiment=study.experiment) == 2


def test_another_error_is_exit_2(study):
    brain = Brain()
    brain.reply = lambda prompt: (_ for _ in ()).throw(RuntimeError("broken"))
    assert command(study, brain) == 2


@pytest.mark.parametrize("changed", [True, False])
def test_a_missing_marker_after_calls_records_only_a_changed_frozen_file(study, changed):
    stopped = Brain()
    stopped.hooks[4] = lambda: {"stop": True}
    with pytest.raises(KeyboardInterrupt):
        command(study, stopped)
    marker_of(study).unlink()
    if changed:
        change(study)
    before = results(study, "checks.jsonl").read_bytes()
    again = Brain()
    assert (command(study, again), again.sent) == (1, [])
    if changed:
        last = checks_saved(study)[-1]
        assert (last["moment"], last["passed"]) == ("start", False)
        assert last["first_differing_file"] == study.relative("wordlist.txt")
    else:
        assert results(study, "checks.jsonl").read_bytes() == before


@pytest.mark.parametrize("finished", [True, False])
def test_an_emptied_calls_folder_is_refused(study, finished):
    brain = Brain()
    if finished:
        assert command(study, brain) == 0
    else:
        brain.hooks[4] = lambda: {"stop": True}
        with pytest.raises(KeyboardInterrupt):
            command(study, brain)
    runs = study.experiment / "private" / STUDY / "runs"
    runs.rename(study.experiment / "runs-moved")
    runs.mkdir()
    again = Brain()
    assert (command(study, again), again.sent) == (1, [])


@pytest.mark.parametrize("stopped", [True, False])
def test_call_evidence_lost_inside_its_folder_is_refused(study, stopped):
    brain = Brain()
    if stopped:
        brain.hooks[4] = lambda: {"stop": True}
        with pytest.raises(KeyboardInterrupt):
            command(study, brain)
    else:
        assert command(study, brain) == 0
    units = (study.experiment / "private" / STUDY / "runs").glob("*/*/r*/*")
    for number, unit in enumerate(sorted(units)):
        (unit / "eval").rename(study.experiment / f"eval-moved-{number}")
    again = Brain()
    assert (command(study, again), again.sent) == (1, [])


def test_an_earlier_failed_start_does_not_excuse_a_lost_attempt(study):
    brain = Brain()
    brain.hooks[4] = lambda: {"no_program": True, "stream": "", "log": ""}
    assert command(study, brain) == 1
    brain.hooks[5] = lambda: {"stop": True}
    with pytest.raises(KeyboardInterrupt):
        command(study, brain)
    (moved,) = (study.experiment / "private" / STUDY / "runs").glob("*/*/r*/*/eval/not-started-1")
    (moved.parent / "attempt-1").rename(study.experiment / "attempt-moved")
    again = Brain()
    assert (command(study, again), again.sent) == (1, [])
