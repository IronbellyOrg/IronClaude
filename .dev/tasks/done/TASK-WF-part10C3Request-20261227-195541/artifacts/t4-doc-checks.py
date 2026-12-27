"""Runs the code for each sentence of the section "The scored run" of LEFT-OUT-RULES.md.

Every sentence is paired with its own run; text of the section with no pair fails the script.
Run from the repository root with PYTHONPATH=<experiment>:<experiment>/tests.
"""

import contextlib
import io
import itertools
import json
import os
import re
import shutil
import tempfile
from pathlib import Path

import pytest
from ftd import calls, run
from test_calls import MODEL
from test_freeze import STUDY
from test_run import Brain as FirstBrain
from test_run import (
    KEPT,
    change,
    checks_saved,
    command,
    results,
    rows_of,
    score_of,
    study,
)

assert KEPT
PATCH = pytest.MonkeyPatch()
MADE = itertools.count()


class Brain(FirstBrain):
    """As in the tests, with reply identifiers no other instance gives."""

    def __init__(self, *args):
        super().__init__(*args)
        made = next(MADE)
        self.ids = {number: f"b{made}-{number}" for number in range(1, 100)}


def fresh():
    return study._get_wrapped_function()(Path(tempfile.mkdtemp()), PATCH)


def private(tree):
    return tree.experiment / "private" / STUDY


def files(tree):
    return {p: p.read_bytes() for p in tree.experiment.rglob("*") if p.is_file()}


def reasons(tree):
    return [row["status"].get("reason") for row in rows_of(tree)]


def hooked(number, **how):
    brain = Brain()
    brain.hooks[number] = lambda: dict(how)
    return brain


def stopped_by_hand(tree, number=4):
    with pytest.raises(KeyboardInterrupt):
        command(tree, hooked(number, stop=True))


def no_program(number=4):
    return hooked(number, no_program=True, stream="", log="")


def failed_start_is_repaired():
    tree, brain = fresh(), no_program()
    command(tree, brain)
    assert len(list(private(tree).rglob("not-started-1"))) == 1
    assert command(tree, brain) == 0 and brain.sent[4] == brain.sent[3]
    assert {c["attempt"] for r in rows_of(tree) for c in r["calls"]} == {1}


def interrupted_is_not_sent_again():
    tree, brain = fresh(), Brain()
    stopped_by_hand(tree)
    assert command(tree, brain) == 0
    assert sorted(map(str, reasons(tree))) == ["None"] * 29 + ["reply_not_recorded"] and len(brain.sent) < 42


def stops_at_the_failed_start():
    tree, brain = fresh(), no_program()
    assert command(tree, brain) == 1 and len(brain.sent) == 4
    assert set(reasons(tree)) <= {None}


def settings_are_required_and_kept():
    tree = fresh()
    given = ["--study", STUDY, "--model", MODEL, "--effort", "high"]
    for at in (0, 2, 4):
        assert run.main(given[:at] + given[at + 2 :], repo=tree.repo, experiment=tree.experiment) == 2
    assert command(tree, Brain()) == 0
    assert json.loads((private(tree) / "settings.json").read_text()) == {"model": MODEL, "effort": "high"}
    brain = Brain()
    assert (command(tree, brain, "--effort", "low"), brain.sent) == (1, [])


def ordered_together_one_at_a_time():
    tree, brain, slots = fresh(), Brain(), []
    real = run.Supervisor

    def spy(*args, **kwargs):
        slots.append(kwargs.get("slots"))
        return real(*args, **kwargs)

    run.Supervisor = spy
    try:
        command(tree, brain)
    finally:
        run.Supervisor = real
    root = rows_of(tree)[0]["root_hash"]
    cases = run.load_cases(tree.experiment)
    wanted = sorted((c.record["id"] for c in cases), key=lambda name: run._place(root, name))
    assert list(dict.fromkeys(r["case"] for r in rows_of(tree))) == wanted
    assert [r["case"] for r in rows_of(tree)] == [name for name in wanted for _ in range(6)]
    assert slots == [1]


def resumed_from_completion_records():
    tree, brain, counts = fresh(), Brain(), []
    for number in range(1, 46):
        brain.hooks[number] = lambda: counts.append(len(rows_of(tree)) if results(tree, "rows.jsonl").exists() else 0) or {}
    command(tree, brain)
    assert counts[0] == 0 and counts[-1] == 29 and counts == sorted(counts)
    again = Brain()
    assert (command(tree, again), again.sent) == (0, [])


def checks_and_a_failed_one():
    tree, brain = fresh(), Brain()
    command(tree, brain)
    moments = [c["moment"] for c in checks_saved(tree)]
    assert moments == ["start", *["before-call"] * len(brain.sent), "after-last-call"]
    tree, brain = fresh(), Brain()
    brain.hooks[2] = lambda: change(tree) or {}
    assert command(tree, brain) == 1 and checks_saved(tree)[-1]["passed"] is False
    again = Brain()
    assert (command(tree, again), again.sent) == (1, [])


def refused_start():
    tree = fresh()
    change(tree)
    before = files(tree)
    assert command(tree, Brain()) == 1 and files(tree) == before
    tree = fresh()
    stopped_by_hand(tree)
    change(tree)
    assert command(tree, Brain()) == 1
    assert (checks_saved(tree)[-1]["moment"], checks_saved(tree)[-1]["passed"]) == ("start", False)


def numbers_printed_first():
    tree, brain, out, seen = fresh(), Brain(), io.StringIO(), []
    brain.hooks[1] = lambda: seen.append(out.getvalue()) or {}
    with contextlib.redirect_stdout(out):
        command(tree, brain)
    assert "planned calls: 45; worst case: 270" in seen[0]


def exit_codes():
    tree = fresh()
    for marker in (tree.experiment / "markers").glob("*.json"):
        marker.unlink()
    assert command(tree, Brain()) == 1
    tree = fresh()
    assert command(tree, no_program()) == 1
    assert "after-last-call" not in [c["moment"] for c in checks_saved(tree)]
    tree, brain = fresh(), Brain()
    brain.hooks[2] = lambda: change(tree) or {}
    assert command(tree, brain) == 1
    tree, brain = fresh(), Brain()
    assert command(tree, brain, "--unknown") == 2

    def broken(prompt):
        raise RuntimeError("broken")

    brain.reply = broken
    assert command(tree, brain) == 2
    assert "after-last-call" not in [c["moment"] for c in checks_saved(tree)]


def places_of_files():
    tree = fresh()
    command(tree, Brain())
    assert results(tree, "rows.jsonl").is_file() and results(tree, "checks.jsonl").is_file()
    assert (private(tree) / "settings.json").is_file() and (private(tree) / "runs").is_dir()
    assert list((private(tree) / "findings").glob("*.json"))


def line_endings():
    tree = fresh()
    folder = private(tree)
    fake = Brain()
    fake.reply = lambda prompt: ("review", "s1", "ok")
    with run.Supervisor(
        folder, study_id=STUDY, freeze_root="root", deps=calls.call_deps(fake.plain(tree)),
        upstream="https://up.invalid", slots=1, echo=False,
    ) as supervisor:
        calls.run_call(
            supervisor, private=folder, case="c1", arm="A", repeat=1, step="review", ask=1,
            prompt="a\r\nb\rc", model=MODEL, effort="high",
        )
    saved = list(folder.rglob("prompt.txt"))
    assert saved and saved[0].read_bytes() == b"a\nb\nc"


def one_checkout():
    for kept in ("rows.jsonl", "checks.jsonl"):
        tree = fresh()
        command(tree, Brain())
        shutil.rmtree(private(tree) / "runs")
        results(tree, {"rows.jsonl": "checks.jsonl", "checks.jsonl": "rows.jsonl"}[kept]).unlink()
        before = files(tree)
        brain = Brain()
        assert (command(tree, brain), brain.sent, files(tree)) == (1, [], before)


def spec_line():
    line = (Path(run.__file__).resolve().parents[1] / "SPEC.md").read_text().splitlines()[193]
    assert "a failure to start the local proxy or the command-line program" in line
    assert "makes the case left out of both arms" in line


def killed_before_the_first_byte():
    tree = fresh()
    child = os.fork()
    if not child:
        brain = hooked(4, stream="", log="")
        brain.ids = {number: f"child-{number}" for number in range(1, 100)}  # the fork copied the counter
        real = brain.process

        def process(**kwargs):
            made = real(**kwargs)
            if len(brain.sent) == 4:
                made.wait = lambda: os._exit(0)
            return made

        brain.process = process
        command(tree, brain)
        os._exit(1)
    assert os.waitpid(child, 0)[1] == 0
    parts = list(private(tree).rglob("stdout.jsonl.part"))
    assert [p.stat().st_size for p in parts] == [0]
    brain = Brain()
    code = command(tree, brain)
    assert code == 0 and len(brain.sent) == 42 - 3  # a whole run makes 42 calls; 3 had finished
    assert reasons(tree) == [None] * 30


def proxy_never_starts():
    tree, brain = fresh(), Brain()

    def refuse(slot, **kwargs):
        raise OSError("no proxy")

    brain.proxy_start = refuse
    assert command(tree, brain) == 0 and reasons(tree) == ["proxy_not_started"] * 30
    score_of(tree)
    text = results(tree, "result.md").read_text()
    assert sum(line.endswith("outside fault, left out |") for line in text.splitlines()) == 30


def emptied_call_folder():
    tree = fresh()
    command(tree, Brain())
    unit = next((private(tree) / "runs").glob("*/*/r*/*"))
    shutil.rmtree(unit)
    unit.mkdir()
    brain = Brain()
    assert command(tree, brain) == 0 and brain.sent


def arms_file_is_not_read():
    tree, brain = fresh(), Brain()
    assert (tree.experiment / "plan/arms.json").is_file()
    assert "arms.json" not in Path(run.__file__).read_text()
    assert command(tree, brain) == 0 and brain.sent


PAIRS = [
    ("When the model program does not start and leaves an empty reply file and no request or served line in `proxy.log`, the attempt folder is renamed to `not-started-<k>`, and a later run launches the step again as the same attempt.", failed_start_is_repaired),
    ("A step the supervisor reports as interrupted is `reply_not_recorded` and is not launched again.", interrupted_is_not_sent_again),
    ("The run stops at the first repeat whose reason is `program_not_started`, writes no row for it and exits 1.", stops_at_the_failed_start),
    ("`--study`, `--model` and `--effort` are required. The model and effort of the first run are saved in `settings.json` under the private study folder, and a later run with another value is refused.", settings_are_required_and_kept),
    ("Cases are ordered by a hash of the root hash and the case id, the six repeats of a case stay together, and one call is in flight at a time.", ordered_together_one_at_a_time),
    ("A run keeps no progress file: a finished call is read from its completion record, and the rows file is written again after each repeat.", resumed_from_completion_records),
    ("A check record is saved at the start of a run, before every launch and after the last case. A failed check ends the run with exit code 1, and a study whose check file holds a failed record is refused.", checks_and_a_failed_one),
    ("A start that the freeze check refuses writes nothing, except when the study's `runs/` folder exists and either a frozen file differs or the marker holds another root hash than the calls ran with: then a failed `start` record is added.", refused_start),
    ("Before the first call the run prints the planned calls (cases times 9) and the worst case (planned calls times 6).", numbers_printed_first),
    ("A refusal, a program that did not start and a failed check exit 1, and a wrong command line or any other error exits 2. A run that ends early writes no `after-last-call` record.", exit_codes),
    ("The rows and check records are under `results/<study>/`, and the settings, calls and claim texts under `private/<study>/`.", places_of_files),
    ("Line endings in a prompt are turned into line feeds before the call.", line_endings),
    ("A study with a non-empty rows file or a `before-call` record and no `private/<study>/runs/` folder, or with the folder of a recorded call missing, is refused with nothing written. Run a study from one checkout only.", one_checkout),
    ("The analysis plan written before the real run (part 11) must say that a program that does not start keeps its case in the study, which departs from `SPEC.md:194`.", spec_line),
    ("A program killed before the first byte leaves an empty `stdout.jsonl.part`, and the step is launched again although it may have sent a request.", killed_before_the_first_byte),
    ("A proxy that never starts marks every repeat failed and leaves every case out, as SPEC.md says.", proxy_never_starts),
    ("A call folder under `runs/` that is emptied but still there is not detected.", emptied_call_folder),
    ("The run does not read `plan/arms.json`, so it does not compare `--model` with it.", arms_file_is_not_read),
]

text = (Path(run.__file__).resolve().parents[1] / "LEFT-OUT-RULES.md").read_text()
left = text.partition("## The scored run")[2]
for sentence, check in PAIRS:
    assert left.count(sentence) == 1, sentence
    left = left.replace(sentence, "")
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        check()
    print("holds:", check.__name__, flush=True)
left = left.replace("These are the decisions P2 to P13 of the plan of part 10, third change, first piece. They are not owner rulings.", "")
left = re.sub(r"(?m)^-(?: P\d+:)?|Known limits:", "", left)
assert not left.strip(), f"text with no run: {left.strip()}"
print("every statement holds")
