"""Runs the code for each sentence of the section "The pilot run" of LEFT-OUT-RULES.md.

Every sentence is paired with its own run; a sentence with no pair, or a pair with no sentence, fails.
Run from the repository root with PYTHONPATH=<experiment>:<experiment>/tests.
"""

import contextlib
import dataclasses
import io
import json
import re
import tempfile
from pathlib import Path

import pytest
from ftd import freeze, pilot, rows, run
from test_calls import USAGE
from test_counts import clean, planted
from test_pilot import (
    MODEL,
    STUDY,
    AnyCase,
    Pilot,
    broken,
    call,
    command,
    made,
    numbers,
    pilot_rows,
    piloted,
    row,
    scored_command,
    stream,
)

PATCH = pytest.MonkeyPatch()


def tree(**given):
    return made(Path(tempfile.mkdtemp()), **given)


def frozen():
    return piloted._get_wrapped_function()(Path(tempfile.mkdtemp()), PATCH)


def ran(given=None, brain=None, **named):
    """(exit code, tree, brain, stdout and stderr) of one pilot command."""
    given, brain, said = given or tree(), brain or Pilot(), io.StringIO()
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
        code = command(given, brain, **named)
    return code, given, brain, said.getvalue()


def report(given, study=STUDY):
    return json.loads((given.experiment / "results" / study / "report.json").read_text())


def cases_sent(brain):
    return [case for case, _ in brain.sent]


def p1():
    for study in ("study-1", "trial"):
        code, _, brain, _ = ran(study=study)
        assert (code, brain.sent) == (1, [])
    given = tree()
    (given.experiment / freeze.MARKERS).mkdir(parents=True)
    (given.experiment / freeze.MARKERS / f"{STUDY}.json").write_text("{}")
    assert ran(given)[0] == 1


def p2_reads():
    _, _, brain, _ = ran(brain=Pilot(()))
    assert set(cases_sent(brain)) == {"p1", "p2", "p3", "fixed"}
    kinds = {case.record["id"]: case.record["kind"] for case in run.load_cases(tree().experiment, "pilot", "pilot")}
    assert kinds == {"p1": "clean", "p2": "planted"}
    assert [case.record["kind"] for case in run.load_cases(tree().experiment, "spare-pilot", "pilot")] == ["planted"]
    given = tree()
    listed = given.experiment / "cases/case-list.jsonl"
    spare = json.dumps({**clean("p3"), "use": "spare-pilot"})
    listed.write_text("\n".join(spare if '"p3"' in line else line for line in listed.read_text().splitlines()) + "\n")
    code, _, brain, _ = ran(given)
    assert (code, brain.sent) == (1, [])


def p2_refuses():
    for more in ({**planted("p4"), "use": "pilot"}, {**planted("p4"), "use": "spare-pilot"}):
        code, _, brain, _ = ran(tree(extra=[more]))
        assert (code, brain.sent) == (1, [])
    given = tree()
    listed = given.experiment / "cases/case-list.jsonl"
    lines = listed.read_text().splitlines()
    spare = next(line for line in lines if '"p3"' in line)
    listed.write_text("\n".join(line for line in lines if line != spare) + "\n")
    code, _, brain, _ = ran(given)
    assert (code, brain.sent) == (1, [])


def p3_unscored():
    code, given, _, _ = ran()
    saved = [json.loads(line) for line in (given.experiment / "results" / STUDY / "rows.jsonl").read_text().splitlines()]
    assert code == 0 and not (given.experiment / freeze.MARKERS).exists()
    assert {line["scored"] for line in saved if "scored" in line} == {False}


def p3_covers():
    given = tree()
    given.write(given.experiment / "run_pilot.py", "import superclaude.cli.review.decide.eval.runner_env\n")
    given.write(given.experiment / "ftd/mine.py", "x = 1\n")
    seen = [run.input_hash(given.repo, given.experiment)]
    changed = [
        "prompts/arm_a.txt", "prompts/find.txt", "prompts/disprove.txt", "wordlist.txt", "cases/pilot/p1/task.md",
        "cases/pilot/p3/change.diff", "ftd/mine.py", "run_pilot.py",
    ]
    for name in changed:
        path = given.experiment / name
        path.write_text(path.read_text() + "\n# changed\n")
        seen.append(run.input_hash(given.repo, given.experiment))
    listed = given.experiment / "cases/case-list.jsonl"
    lines = listed.read_text().splitlines()
    at = next(i for i, line in enumerate(lines) if '"p1"' in line)
    lines[at] = json.dumps({**json.loads(lines[at]), "start_snapshot": "other"})
    listed.write_text("\n".join(lines) + "\n")
    seen.append(run.input_hash(given.repo, given.experiment))
    assert len(set(seen)) == len(seen)
    imported = freeze._imported(given.repo, freeze._relative(given.repo, given.experiment / "run_pilot.py"))
    for name in sorted(imported)[:1]:
        given.write(given.repo / name, (given.repo / name).read_text() + "\n# changed\n")
        assert run.input_hash(given.repo, given.experiment) != seen[-1]
    source = Path(run.__file__).read_text()
    assert "freeze._imported(repo" in source and "freeze.FIXED" in source


def p3_again():
    _, given, _, _ = ran()
    path = given.experiment / "wordlist.txt"
    path.write_text(path.read_text() + "\nextra\n")
    code, _, brain, _ = ran(given)
    assert (code, brain.sent) == (1, [])


def p4_order():
    _, _, brain, _ = ran()
    assert brain.sent == [
        ("p1", "review"), ("p1", "find"), ("p1", "disprove"), ("p2", "review"), ("p2", "find"), ("p2", "disprove"),
        ("fixed", "fixed"), ("p1", "review"),
    ]


def p4_spare():
    assert "p3" in cases_sent(ran(brain=Pilot(()))[2]) and "p3" not in cases_sent(ran()[2])


def first_call_sees(read):
    given, brain, seen, said = tree(), Pilot(), [], io.StringIO()
    brain.hooks[1] = lambda: seen.append(read(given, said.getvalue())) or {}
    with contextlib.redirect_stdout(said):
        command(given, brain)
    return seen[0]


def p4_prints():
    assert "planned calls: 8, at most 11; worst case: 66" in first_call_sees(lambda given, out: out)


def p4_sizes():
    sizes = first_call_sees(lambda given, out: json.loads((given.experiment / "results" / STUDY / "sizes.json").read_text()))
    assert len(sizes) == 30 and all(set(value) == {"arm_a", "find"} for value in sizes.values())


def p4_count():
    for count in (29, 31):
        code, _, brain, _ = ran(tree(scored=[f"s{n:02d}" for n in range(count)]))
        assert (code, brain.sent) == (1, [])


def p5_start():
    brain = Pilot()
    brain.hooks[1] = lambda: {"no_program": True, "stream": "", "log": ""}
    code, given, _, _ = ran(brain=brain)
    assert code == 1 and not (given.experiment / "results" / STUDY / "report.json").exists()


def p5_identifiers():
    for identifier in ("m1", None):
        brain = Pilot()
        brain.ids[8] = identifier
        code, given, _, _ = ran(brain=brain)
        assert code == 1 and not (given.experiment / "results" / STUDY / "report.json").exists()


def p6():
    brain = Pilot()
    brain.hooks.update(dict.fromkeys((1, 2, 3), broken))
    code, given, _, _ = ran(brain=brain)
    found = report(given)
    assert code == 1 and found["usable"] is False and "failed: connection" in found["why_not_usable"][0]


def p7_holds():
    found = report(ran()[1])
    assert {
        "token_ratio", "read_at_first_ask", "protected_share", "failed_attempt_tokens", "fixed_call_tokens",
        "reply_identifiers", "model", "effort", "input_hash", "forecast",
    } <= set(found)


def p7_limit():
    class Costly(Pilot):
        def process(self, **kwargs):
            step = self.reply(kwargs["prompt"])[0]
            number = len(self.sent) + 1
            if step == "find":
                text = self.reply(kwargs["prompt"])[2]
                usage = dict.fromkeys(USAGE, 100000)
                self.hooks[number] = lambda: {"stream": stream(text, usage=usage, message_id=f"m{number}")}
            return super().process(**kwargs)

    code, given, _, _ = ran(brain=Costly())
    found = report(given)
    assert found["limits_missed"] == [pilot.RATIO_MISSED]
    assert code == 0
    twice = [call("review", (1, 0, 0, 0)), call("review", (1, 0, 0, 0), ask=2)]
    assert numbers([row("c1", "A", twice)])["limits_missed"] == [pilot.READ_MISSED]


def p8():
    second = row("p1", "A", [call("review", (999, 0, 0, 0), seconds=500.0)], repeat=2)
    found = numbers([*pilot_rows(), second])["forecast"]
    # two cases; arm A 100 tokens and 3 s and 5 s; find and disprove 50 and 20 tokens, 4 s and 2 s
    assert found["arm_a"] == {"tokens": 100 * 3 * 30, "seconds": 4.0 * 3 * 30}
    assert found["find_disprove"] == {"tokens": 35 * 3 * 30, "seconds": 3.0 * 3 * 30}


def p9_needs():
    given = frozen()
    assert scored_command(given, AnyCase(), pilot_given=()) == 2


def p9_refuses():
    changes = [
        None, {"usable": False}, {"model": "another"}, {"effort": "low"}, {"input_hash": "0"}, {"token_ratio": 1.51},
        {"read_at_first_ask": 0.89},
    ]
    for change in changes:
        given, brain = frozen(), AnyCase()
        path = given.experiment / "results" / STUDY / "report.json"
        if change is None:
            path.unlink()
        else:
            path.write_text(json.dumps({**json.loads(path.read_text()), **change}))
        assert (scored_command(given, brain), brain.sent) == (1, [])
        assert not any((given.experiment / name / "study-1").exists() for name in ("private", "results"))


def p9_prints():
    given, brain, seen, said = frozen(), AnyCase(), [], io.StringIO()
    brain.hooks[1] = lambda: seen.append(said.getvalue()) or {"no_program": True, "stream": "", "log": ""}
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(io.StringIO()):
        scored_command(given, brain)
    assert "forecast: " in seen[0]


def p10_keeps():
    _, given, _, _ = ran()
    assert json.loads((given.experiment / "private" / STUDY / "settings.json").read_text())
    code, _, brain, _ = ran(given, model=MODEL + "-other")
    assert (code, brain.sent) == (1, [])
    other = Pilot()
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        assert (command(given, other, "--effort", "low"), other.sent) == (1, [])
    moves = re.findall(r" (start|end) ", ran()[3])
    assert moves == ["start", "end"] * 8  # never two calls in flight
    stopped, brain = tree(), Pilot()
    brain.hooks[4] = lambda: {"stop": True}
    with pytest.raises(KeyboardInterrupt):
        command(stopped, brain)
    second = Pilot()
    second.ids = {number: f"again-{number}" for number in range(1, 20)}
    ran(stopped, second)
    # calls 1 to 3 finished and call 4 was in flight: none of the four is launched again
    assert second.sent == [("p2", "find"), ("p2", "disprove"), ("fixed", "fixed"), ("p1", "review")]


def p10_refuses():
    name = "x/glm54"
    code, given, brain, _ = ran(model=name)
    assert (code, brain.sent) == (1, []) and not (given.experiment / "private").exists()
    assert not (given.experiment / "results").exists()
    study = frozen()
    assert scored_command(study, AnyCase(), model=name) == 1
    assert not any((study.experiment / name / "study-1").exists() for name in ("private", "results"))


class Timed(Pilot):
    """Each launch takes 5 seconds and each wait 1000 on a made-up clock."""

    clock = 0.0

    def process(self, **kwargs):
        process = super().process(**kwargs)
        wait = process.wait

        def timed():
            self.clock += 5.0
            return wait()

        process.wait = timed
        return process

    def plain(self, given):
        return dataclasses.replace(
            super().plain(given), monotonic=lambda: self.clock,
            sleep=lambda seconds: setattr(self, "clock", self.clock + 1000.0),
        )


def limit_time():
    clean_run = report(ran(brain=Timed())[1])["forecast"]["total"]["seconds"]
    brain = Timed()
    brain.hooks[1] = broken  # one failed attempt, then a wait, then the same call again
    code, given, brain, _ = ran(brain=brain)
    assert code == 0 and len(brain.sent) == 9 and brain.clock > 1000
    assert clean_run > 0 and report(given)["forecast"]["total"]["seconds"] == clean_run


def limit_lost():
    brain = Pilot()
    brain.hooks.update(dict.fromkeys((3, 4, 5), broken))
    code, given, _, _ = ran(brain=brain)
    saved = [json.loads(line) for line in (given.experiment / "results" / STUDY / "rows.jsonl").read_text().splitlines()]
    lost = next(line for line in saved if line.get("arm") == "B" and line.get("case") == "p1")
    assert [entry["step"] for entry in lost["calls"]] == ["find"]
    found = report(given)
    # reviews 2000 each for p1 and p2; p1 keeps its find tokens only (400), p2 has find and disprove (800)
    assert code == 1 and found["usable"] is False and found["token_ratio"] == (400 + 800) / (2000 + 2000)


def limit_folder():
    # the one disprove call (p2's) is lost to an outside fault, so no row lists a disprove call
    brain = Pilot(("p2",))
    brain.hooks.update(dict.fromkeys((5, 6, 7), lambda: {**broken(), "log": ""}))  # no request was served
    _, given, brain, _ = ran(brain=brain)
    served = list((given.experiment / "private" / STUDY / "runs/B/p2/r1/disprove-1").rglob("proxy.log"))
    assert served and not any(path.read_text() for path in served)
    saved = [json.loads(line) for line in (given.experiment / "results" / STUDY / "rows.jsonl").read_text().splitlines()]
    assert not any(entry["step"] == "disprove" for line in saved if "calls" in line for entry in line["calls"])
    assert "p3" not in cases_sent(brain)  # the call folder, not the rows, decided


def limit_time_limit():
    brain = Pilot()
    brain.hooks[1] = lambda: {"rc": 124, "stream": ""}
    brain.hooks[2] = lambda: {"stream": stream("I cannot say", message_id="unread")}  # one reply read second
    code, given, _, _ = ran(brain=brain)
    found = report(given)
    assert code == 1 and "failed: time_limit" in found["why_not_usable"][0]
    saved = [json.loads(line) for line in (given.experiment / "results" / STUDY / "rows.jsonl").read_text().splitlines()]
    first = next(line for line in saved if line.get("arm") == "A" and line.get("case") == "p1")
    assert [(entry["ask"], entry["timed_out"]) for entry in first["calls"]] == [(1, True)]  # listed, so counted
    assert found["read_at_first_ask"] == 6 / 7  # 5 / 6 if the timed-out ask were left out


def p9_rebuilds():
    given, brain = frozen(), AnyCase()
    path = given.experiment / "results" / STUDY / "report.json"
    path.write_text(json.dumps({**json.loads(path.read_text()), "token_ratio": 0.1}))
    assert (scored_command(given, brain), brain.sent) == (1, [])


def limit_records():
    # records written anew by a made-up model, with their report: the run cannot tell and starts
    given, brain = frozen(), AnyCase()
    for name in ("private", "results"):
        (given.experiment / name / STUDY).rename(given.experiment / name / "moved-away")
    assert ran(given)[0] == 0
    brain.hooks[1] = lambda: {"no_program": True, "stream": "", "log": ""}
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        scored_command(given, brain)
    assert len(brain.sent) == 1


PAIRS = {
    "These are the decisions P1 to P10 of the plan of part 10, third change, second piece.": p1,
    "They are not owner rulings.": lambda: None,
    "A pilot study name starts with `pilot` and has no marker, and any other name is refused.": p1,
    "The pilot reads one clean and one planted case with `use` `pilot` and one planted case with `use` `spare-pilot` from `cases/pilot/<id>/`.": p2_reads,
    "Any other set is refused before a call.": p2_refuses,
    "The pilot needs no freeze and its rows are unscored.": p3_unscored,
    "Its input hash covers the prompts, the word list, the pilot cases and their case-list records, the Python files of `ftd/`, `run_pilot.py` and the files of `src/` they import.": p3_covers,
    "A pilot run again after one of them changed is refused.": p3_again,
    "The pilot runs both methods on the clean case, then on the planted case, then one fixed-cost call, then today's review of the clean case again.": p4_order,
    "It runs the spare case when no disprove call was made.": p4_spare,
    "It prints the planned calls (8, at most 11) and the worst case (66) before its first call.": p4_prints,
    "Before its first call it also writes the prompt sizes of the thirty scored cases to `sizes.json`.": p4_sizes,
    "Any other number of scored cases is refused.": p4_count,
    "A model program that does not start stops the pilot with exit code 1 and no report.": p5_start,
    "So do two replies of the identical prompt without two different identifiers.": p5_identifiers,
    "Any other failed call leaves a report marked not usable with its reason, and exit code 1.": p6,
    "The report holds the token ratio, the share of replies read at the first ask, the share of protected findings, the tokens of failed attempts and of the fixed-cost call, the two reply identifiers, the model, the effort, the input hash and the forecast.": p7_holds,
    "A report that misses a limit says which one, and missing a limit alone does not change the exit code.": p7_limit,
    "The forecast takes the mean tokens and seconds of the first pilot repeat of each case, for each method, times 3 repeats times 30 cases.": p8,
    "The scored run needs `--pilot <study>`.": p9_needs,
    "It refuses, with nothing written, a report that is missing, not usable, made for another model, effort or input hash, over a token ratio of 1.5, or under 90 percent read at the first ask.": p9_refuses,
    "It prints the forecast before its first call.": p9_prints,
    "Before it starts, it also computes the report again from the pilot's saved call records and refuses any difference.": p9_rebuilds,
    "The pilot keeps its model and effort, makes only the missing calls when run again, and has one call in flight at a time.": p10_keeps,
    "Both commands refuse the model that decision 7 of `SPEC.md` rules out, before anything is written.": p10_refuses,
    "The time forecast leaves out failed attempts and the waits between them.": limit_time,
    "A find, then disprove row whose disprove call was lost to an outside fault enters the ratio with its find tokens only, and that report is marked not usable.": limit_lost,
    "The spare case is decided by the disprove call folder, so a disprove attempt that sent no request still counts as a call made.": limit_folder,
    "A first ask that hit the time limit counts as read at the first ask, and that report is marked not usable.": limit_time_limit,
    "The recomputed report does not stop someone who can edit those records or the code.": limit_records,
}


def sentences():
    text = Path(run.__file__).parents[1].joinpath("LEFT-OUT-RULES.md").read_text()
    section = text.partition("## The pilot run\n")[2]
    found = []
    for line in section.splitlines():
        line = re.sub(r"^- (P\d+: )?", "", line.strip())
        if line and line != "Known limits:":
            found += re.split(r"(?<=\.)\s+(?=[A-Z])", line)
    return found


def main():
    listed = sentences()
    assert set(listed) == set(PAIRS), (sorted(set(listed) - set(PAIRS)), sorted(set(PAIRS) - set(listed)))
    failed = []
    for sentence in listed:
        try:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                PAIRS[sentence]()
        except Exception as error:  # report every failing pair at once
            failed.append(f"FAIL {sentence[:60]} :: {type(error).__name__}: {str(error)[:200]}")
        finally:
            PATCH.undo()
    print("\n".join(failed))
    print(f"{len(listed)} sentences, {len(failed)} failed")
    raise SystemExit(bool(failed))


main()
