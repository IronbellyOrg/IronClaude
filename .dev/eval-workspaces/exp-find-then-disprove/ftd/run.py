"""The scored run: every repeat of every scored case through both review methods (SPEC.md FR-24 to FR-27).

A run keeps no progress file: it goes through every repeat in the same order each time, and a
finished call is read from its completion record.
"""

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

from superclaude.cli.review.decide.eval import calls as eval_calls
from superclaude.cli.review.decide.eval.runner_env import (
    InputGuard,
    resolve_upstream,
    settings_file,
)
from superclaude.cli.review.decide.eval.runner_supervisor import Deps, Supervisor

from . import calls, casecheck, formats, freeze, rows

PROMPTS = ("arm_a", "find", "disprove")
_CHECK = "ftd-check/1"


class Refused(ValueError):
    """A run that must not go on (exit code 1)."""


class CheckFailed(Refused):
    """A frozen file differs: the study ends here."""


def load_cases(experiment, use="scored", subfolder="scored"):
    """The cases of one `use` as `rows.Case`, in the order of the case list."""
    cases = []
    for record in formats.read_records(experiment / "cases/case-list.jsonl", formats.CASE_LIST):
        if record.get("use") != use:
            continue
        folder = experiment / "cases" / subfolder / record["id"]
        data = casecheck.load_case(folder)[1] if folder.is_dir() else {}
        for name in ("task.md", "change.diff"):
            if name not in data:
                raise Refused(f"case {record['id']}: {name} is missing")
        cases.append(rows.Case(record, data["task.md"].decode("utf-8"), data["change.diff"].decode("utf-8")))
    return cases


def load_texts(experiment):
    """(the three prompt templates by name, the text of the word list)."""
    prompts = {name: (experiment / f"prompts/{name}.txt").read_text(encoding="utf-8") for name in PROMPTS}
    return prompts, (experiment / "wordlist.txt").read_text(encoding="utf-8")


def refuse_model(model):
    """Refuse the one model SPEC.md decision 7 rules out, in any spelling."""
    if "glm54" in "".join(filter(str.isalnum, model.lower())):
        raise Refused("this model must not be the tested model")


def input_hash(repo, experiment):
    """One sha256 over what a pilot's calls and figures depend on; a file that is missing is left out."""
    listed = experiment / "cases/case-list.jsonl"
    records = formats.read_records(listed, formats.CASE_LIST) if listed.is_file() else []
    pilots = [record for record in records if record.get("use") in ("pilot", "spare-pilot")]
    paths = [experiment / "wordlist.txt", experiment / "run_pilot.py"]
    paths += [experiment / f"prompts/{name}.txt" for name in PROMPTS]
    paths += [experiment / "cases/pilot" / str(r["id"]) / name for r in pilots for name in ("task.md", "change.diff")]
    code = sorted((experiment / "ftd").rglob("*.py"))
    names = {freeze._relative(repo, path) for path in [*paths, *code] if path.is_file()}
    for path in [*code, experiment / "run_pilot.py"]:
        if path.is_file():
            names |= freeze._imported(repo, freeze._relative(repo, path))
    names |= {name for name in freeze.FIXED if (repo / name).is_file()}
    parts = [json.dumps(pilots, sort_keys=True)]
    parts += [f"{name} {hashlib.sha256((repo / name).read_bytes()).hexdigest()}" for name in sorted(names)]
    return _place(*parts)


def _place(*parts):
    return hashlib.sha256("\n".join(map(str, parts)).encode("utf-8")).hexdigest()


def order(cases, root_hash):
    """(case, method, repeat) in the fixed order of the freeze; the six repeats of a case stay together."""
    for case in sorted(cases, key=lambda case: _place(root_hash, case.record["id"])):
        six = [(arm, repeat) for arm in ("A", "B") for repeat in (1, 2, 3)]
        for arm, repeat in sorted(six, key=lambda pair: _place(root_hash, case.record["id"], *pair)):
            yield case, arm, repeat


def results_folder(experiment, study):
    return experiment / "results" / study


def private_folder(experiment, study):
    return experiment / "private" / study


def write(path, format, records):
    """Replace the file in one step, so a stopped write leaves the older file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.tmp")
    formats.write_records(temporary, format, records)
    os.replace(temporary, path)


def saved_checks(experiment, study):
    path = results_folder(experiment, study) / "checks.jsonl"
    return formats.read_records(path, _CHECK) if path.exists() else []


class Checks:
    """The check records of a study: those already saved and those of this run."""

    def __init__(self, repo, experiment, study, root_hash):
        self.repo, self.experiment, self.study, self.root_hash = repo, experiment, study, root_hash
        self.records = saved_checks(experiment, study)

    def record(self, moment, differing=None):
        """Verify every frozen file, save the outcome and return whether it passed.

        `differing` names a file that fails the check although every frozen file matches.
        """
        result = freeze.verify(self.repo, self.experiment, self.study, self.root_hash)
        if differing and result["passed"]:
            result = {**result, "passed": False, "first_differing_file": differing}
        self.records.append({"format": _CHECK, "moment": moment, **result})
        write(results_folder(self.experiment, self.study) / "checks.jsonl", _CHECK, self.records)
        return result["passed"]


class Guard(InputGuard):
    """The supervisor's check before each launch, which here verifies the freeze and records it."""

    def __init__(self, checks, runs):
        super().__init__()
        self.checks, self.runs = checks, Path(runs)

    def check(self):
        self.runs.mkdir(parents=True, exist_ok=True)  # first: a saved record must never be without it
        if not self.checks.record("before-call"):
            raise CheckFailed(f"differs from the freeze: {self.checks.records[-1]['first_differing_file']}")
        super().check()


def refuse_lost_calls(experiment, study):
    """Refuse a study that has results of calls but not the calls: it would be run again from scratch."""
    saved = results_folder(experiment, study) / "rows.jsonl"
    called = (saved.is_file() and saved.stat().st_size > 0) or any(
        check["moment"] == "before-call" for check in saved_checks(experiment, study)
    )
    runs = private_folder(experiment, study) / "runs"
    if called and not runs.is_dir():
        raise Refused(f"results exist and {runs} is missing: run a study from the checkout that holds its calls")
    state = private_folder(experiment, study) / eval_calls.RUN_STATE_FILE
    for call in eval_calls.read_run_state(state)["calls"] if state.is_file() else []:
        folder = runs / call["arm_id"] / call["case_id"] / f"r{call['repeat']}" / call["unit"] / "eval"
        if call["state"] != "pending" and not _kept(folder, call):
            raise Refused(f"the record of a call that was made is missing: {folder}")


def _kept(folder, call):
    """True when the attempt of a recorded call still has what a later run reads."""
    attempt = folder / f"attempt-{call['attempt']}"
    if call["state"].startswith("complete"):
        return (attempt / "complete.json").is_file()
    return attempt.is_dir()


def keep_settings(private, model, effort):
    """Save the model and effort of the first run; refuse a later run with another one."""
    path, wanted = Path(private) / "settings.json", {"model": model, "effort": effort}
    if path.exists():
        if json.loads(path.read_text(encoding="utf-8")) != wanted:
            raise Refused(f"{path}: an earlier run of this study used another model or effort")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(".settings.tmp")
    temporary.write_text(json.dumps(wanted) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _check_start(repo, experiment, study, upstream, deps):
    """The root hash of a study that may start.

    When it may not and calls were already made, a frozen file that differs is recorded first.
    """
    try:
        return freeze.check_start(repo, experiment, study)["root_hash"]
    except freeze.Refused:
        private = private_folder(experiment, study)
        if (private / "runs").is_dir():
            _record_failed_start(repo, experiment, study, upstream, deps)
        raise


def _record_failed_start(repo, experiment, study, upstream, deps):
    """After a refused start of a study with calls, save a failed check if the freeze no longer holds.

    The check is made against the root hash the calls ran with: the marker may be edited or gone.
    """
    private = private_folder(experiment, study)
    try:
        marked = freeze._marker_root_hash(repo, experiment, study)
    except freeze.Refused:
        marked = None
    state = private / eval_calls.RUN_STATE_FILE
    ran = eval_calls.read_run_state(state)["freeze_root"] if state.is_file() else marked
    if ran is None:
        return
    differing = None
    if marked not in (None, ran):
        differing = freeze._relative(repo, experiment / freeze.MARKERS / f"{study}.json")
    # looked at first without the lock: taking it writes files
    if differing or not freeze.verify(repo, experiment, study, ran)["passed"]:
        with Supervisor(private, study_id=study, freeze_root=ran, deps=deps, upstream=upstream):
            Checks(repo, experiment, study, ran).record("start", differing)


def pilot_forecast(experiment, pilot, model, effort, expected, deps, upstream):
    """The forecast line of a pilot report that allows this scored run (SPEC.md FR-28), else Refused."""
    from . import pilot as pilots  # it imports this module

    try:
        found = json.loads((results_folder(experiment, pilot) / "report.json").read_text(encoding="utf-8"))
        made = found["model"], found["effort"], found["input_hash"]
        allowed = found["usable"] is True and found["token_ratio"] <= 1.5 and found["read_at_first_ask"] >= 0.9
        total = found["forecast"]["total"]
        line = f"forecast: {total['tokens']} tokens, {total['seconds']} seconds"
    except (OSError, ValueError, KeyError, TypeError):
        raise Refused(f"pilot {pilot}: its report is missing or cannot be read") from None
    if made != (model, effort, expected):
        raise Refused(f"pilot {pilot}: its report is for another model, effort or set of inputs")
    if not allowed:
        raise Refused(f"pilot {pilot}: its report is not usable or misses a limit")
    rebuilt = pilots.rebuild(experiment, deps, pilot, model, effort, upstream, expected)
    if json.loads(json.dumps(rebuilt)) != found:
        raise Refused(f"pilot {pilot}: its report does not match the saved call records")
    return line


def run(repo, experiment, deps, study, model, effort, upstream, pilot):
    """Run every repeat of every scored case; finished calls of an earlier run are not made again."""
    refuse_model(model)
    refuse_lost_calls(experiment, study)  # before anything is written
    if not all(check["passed"] for check in saved_checks(experiment, study)):
        raise Refused("a check of this study failed, so it has ended")
    upstream = resolve_upstream(upstream, deps.environ, deps.settings_path or settings_file(deps.environ))
    if upstream is None:
        raise Refused("no gateway upstream: pass --upstream or set GW_PROXY_UPSTREAM")
    deps = calls.call_deps(deps)
    root_hash = _check_start(repo, experiment, study, upstream, deps)
    expected = input_hash(repo, experiment)
    forecast = pilot_forecast(experiment, pilot, model, effort, expected, deps, upstream)
    cases = load_cases(experiment)
    prompts, words = load_texts(experiment)
    private = private_folder(experiment, study)
    with Supervisor(
        private, study_id=study, freeze_root=root_hash, deps=deps, upstream=upstream, slots=1
    ) as supervisor:  # the study lock: nothing of the run is written before it
        checks = Checks(repo, experiment, study, root_hash)
        supervisor.guard = Guard(checks, private / "runs")
        keep_settings(private, model, effort)
        if not checks.record("start"):
            raise CheckFailed("a frozen file differs")
        print(forecast)
        print(f"planned calls: {len(cases) * 9}; worst case: {len(cases) * 9 * 6}", flush=True)
        given = rows.Study(supervisor, private, prompts, words, model, effort, study, root_hash, True)
        done, seen = [], set()
        for case, arm, repeat in order(cases, root_hash):
            function = rows.review_row if arm == "A" else rows.disprove_row
            row, ids = function(given, case, repeat, seen)
            if row["status"].get("reason") == "program_not_started":
                raise Refused(
                    f"the model program did not start ({case.record['id']} {arm} {repeat}); "
                    "repair it and run the same command again"
                )
            seen |= ids
            done.append(row)
            write(results_folder(experiment, study) / "rows.jsonl", "ftd-repeat-row/1", done)
        if not checks.record("after-last-call"):
            raise CheckFailed("a frozen file differs")
        print(f"done: {len(done)} repeats of {len(cases)} cases")


def main(arguments, repo=None, experiment=None, deps=None):
    """Exit code 0: done. 1: refused or stopped, or a frozen file differs. 2: wrong usage or another error."""
    experiment = experiment or Path(__file__).resolve().parent.parent
    repo = repo or experiment.parents[2]  # <repo>/.dev/eval-workspaces/<experiment>
    parser = argparse.ArgumentParser(prog="run_study.py", description=__doc__.splitlines()[0])
    for name in ("study", "model", "effort"):
        parser.add_argument(f"--{name}", required=True)
    parser.add_argument("--upstream")
    parser.add_argument("--pilot", required=True)
    try:
        given = parser.parse_args(arguments)
    except SystemExit as stop:
        return stop.code
    try:
        study, pilot = freeze.study_name(given.study), freeze.study_name(given.pilot)
        run(repo, experiment, deps or Deps(), study, given.model, given.effort, given.upstream, pilot)
    except (Refused, freeze.Refused) as error:
        print(f"refused: {error}", file=sys.stderr)
        return 1
    except Exception as error:  # a crash must not exit 1, the code of a refusal
        print(f"error: {type(error).__name__}: {error}", file=sys.stderr)
        return 2
    return 0
