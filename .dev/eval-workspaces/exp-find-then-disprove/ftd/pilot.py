"""The pilot: a few unscored calls over the pilot cases, before any freeze (SPEC.md FR-28 and FR-38).

Like the scored run it keeps no progress file: it makes the same calls in the same order each time,
and a finished call is read from its completion record.
"""

import argparse
import json
import sys
from pathlib import Path

from superclaude.cli.review.decide.eval.runner_env import (
    RunnerError,
    resolve_upstream,
    settings_file,
)
from superclaude.cli.review.decide.eval.runner_supervisor import (
    Deps,
    InputGuard,
    Supervisor,
)

from . import (
    arm_a_prompt,
    calls,
    find_prompt,
    freeze,
    numbered_diff,
    robustness,
    rows,
    run,
)

FIXED_PROMPT = "Reply with the single word: ok."
PLANNED, AT_MOST = 8, 11
SCORED_CASES = 30
REPEATS = 3
RATIO_MISSED = "token ratio over 1.5"
READ_MISSED = "replies read at the first ask under 90 percent"


class Stopped(run.Refused):
    """A pilot that must end with no report."""


def _load(experiment):
    """(the clean then the planted pilot case, the spare case, the scored cases)."""
    pilots = sorted(run.load_cases(experiment, "pilot", "pilot"), key=lambda case: case.record["kind"])
    spare = run.load_cases(experiment, "spare-pilot", "pilot")
    if [case.record["kind"] for case in pilots] != ["clean", "planted"] or [case.record["kind"] for case in spare] != ["planted"]:
        raise run.Refused("the pilot needs one clean and one planted pilot case and one planted spare pilot case")
    scored = run.load_cases(experiment)
    if len(scored) != SCORED_CASES:
        raise run.Refused(f"the prompt sizes need {SCORED_CASES} scored cases; the case list holds {len(scored)}")
    return pilots, spare[0], scored


def sizes(cases, prompts):
    """The size in bytes of the review prompt and the find prompt of every case; no model is called."""
    found = {}
    for case in cases:
        brief, constraints = arm_a_prompt.split_task(case.task)
        shown = numbered_diff.render(case.diff)[0]
        review = arm_a_prompt.fill(prompts["arm_a"], brief, constraints, case.record["start_snapshot"], shown)
        find = find_prompt.fill(prompts["find"], brief, constraints, shown)
        found[case.record["id"]] = {"arm_a": len(review.encode("utf-8")), "find": len(find.encode("utf-8"))}
    return found


def _identifier(row):
    """The reply identifier of the first ask of a row."""
    return next((entry["reply_id"] for entry in row["calls"] if entry["ask"] == 1), None)


class _Pilot:
    """The rows of one pilot, saved after each repeat, and the reply identifiers seen so far."""

    def __init__(self, given, path):
        self.given, self.path, self.rows, self.seen = given, path, [], set()

    def repeat(self, function, case, number):
        row, ids = function(self.given, case, number, self.seen)
        _refuse_no_start(row["status"].get("reason"), case.record["id"])
        self.seen |= ids
        self.rows.append(row)
        if self.path:
            run.write(self.path, "ftd-repeat-row/1", self.rows)
        return row

    def both(self, case):
        return self.repeat(rows.review_row, case, 1), self.repeat(rows.disprove_row, case, 1)


def _refuse_no_start(reason, case):
    if reason == "program_not_started":
        raise Stopped(f"the model program did not start ({case}); repair it and run the same command again")


def disproved(private, cases):
    """True when a disprove call was made for one of the cases.

    The call folders say so: a row does not list a call that failed for an outside reason.
    """
    return any((private / "runs/B" / case.record["id"] / "r1/disprove-1").is_dir() for case in cases)


def asked_again(private, made):
    """(arm, case, repeat, step) of every second ask: a row does not list one lost to an outside fault."""
    return {
        (row["arm"], row["case"], row["repeat"], step)
        for row in made for step in ("review", "find", "disprove")
        if (private / "runs" / row["arm"] / row["case"] / f"r{row['repeat']}" / f"{step}-2").is_dir()
    }


def _sum(values):
    """The sum, or None when one value is unknown."""
    values = list(values)
    return None if None in values else sum(values)


def summary(made, fixed, identifiers, checked, model, effort, input_hash, again=frozenset()):
    """The numbers of the pilot report (P7) and its forecast (P8); `checked`: a disprove call was made."""
    last = fixed.calls[-1:]
    unknown = any(robustness._tokens(call) is None for call in [*(c for row in made for c in row["calls"]), *last])
    why = [
        f"{row['case']} {row['arm']} repeat {row['repeat']} failed: {row['status']['reason']}"
        for row in made if row["status"]["state"] == "failed"
    ]
    if not fixed.valid:
        why.append(f"the fixed-cost call failed: {fixed.reason}")
    if unknown:
        why.append("a token counter is unknown")
    if not checked:
        why.append("no disprove call was made")

    first = {(row["arm"], row["case"]): row["calls"] for row in made if row["repeat"] == 1}
    both = [case for arm, case in first if arm == "A" and ("B", case) in first]
    tokens, forecast = {}, {}
    for arm, name in (("A", "arm_a"), ("B", "find_disprove")):
        ran = [first[arm, case] for case in both]
        tokens[arm] = None if unknown else sum(robustness._tokens(c) for listed in ran for c in listed)
        seconds = _sum(_sum(c["seconds"] for c in listed) for listed in ran)
        scale = REPEATS * SCORED_CASES / len(ran) if ran else None
        forecast[name] = {
            "tokens": None if scale is None or tokens[arm] is None else round(tokens[arm] * scale),
            "seconds": None if scale is None or seconds is None else round(seconds * scale, 1),
        }
    forecast["total"] = {key: _sum(arm[key] for arm in list(forecast.values())) for key in ("tokens", "seconds")}

    ratio = tokens["B"] / tokens["A"] if tokens["A"] and tokens["B"] is not None else None
    over = None if ratio is None else tokens["B"] * 2 > tokens["A"] * 3  # in whole numbers: 1.5 is not over
    replies = [
        [c["ask"] for c in row["calls"] if c["step"] == step] == [1]
        and (row["arm"], row["case"], row["repeat"], step) not in again
        for row in made for step in {c["step"] for c in row["calls"]}
    ]
    read = sum(replies)
    found = [finding["protected"] for row in made if row["arm"] == "B" for finding in row["findings"]]
    discarded = [robustness._tokens(c) for c in (fixed.calls[:-1] if fixed.valid else fixed.calls)]
    return {
        "format": "ftd-pilot-report/1", "usable": not why, "why_not_usable": why,
        "limits_missed": [RATIO_MISSED] * bool(over) + [READ_MISSED] * bool(replies and read * 10 < len(replies) * 9),
        "token_ratio": ratio, "over_the_token_limit": over,
        "read_at_first_ask": read / len(replies) if replies else None,
        "protected_share": sum(found) / len(found) if found else None,
        "failed_attempt_tokens": _sum([*(row["invalid_attempt_tokens"] for row in made), *discarded]),
        "fixed_call_tokens": robustness._tokens(last[0]) if fixed.valid and last else None,
        "reply_identifiers": identifiers, "model": model, "effort": effort, "input_hash": input_hash,
        "forecast": forecast,
    }


def write_report(results, found):
    """`report.json` and `report.md`; the same numbers give the same bytes."""
    (results / "report.json").write_text(json.dumps(found, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    lines = [f"- {key}: {json.dumps(value, sort_keys=True)}" for key, value in sorted(found.items())]
    (results / "report.md").write_text("# Pilot report\n\n" + "\n".join(lines) + "\n", encoding="utf-8")


def _calls(given, pilots, spare, path):
    """The pilot's calls in their order: (its rows, the fixed-cost call, the two reply identifiers)."""
    private = given.private
    made = _Pilot(given, path)
    first = made.both(pilots[0])[0]
    made.both(pilots[1])
    fixed = calls.run_call(
        given.supervisor, private=private, case="fixed", arm="fixed", repeat=1, step="fixed", ask=1,
        prompt=FIXED_PROMPT, model=given.model, effort=given.effort,
    )
    _refuse_no_start(fixed.reason, "the fixed-cost call")
    again = made.repeat(rows.review_row, pilots[0], 2)
    identifiers = [_identifier(first), _identifier(again)]
    # two replies must carry two identifiers; a call that failed otherwise is left to the report
    answered = all(row["status"].get("reason") in (None, "unparseable") for row in (first, again))
    replayed = again["status"].get("reason") == "repeated_id"  # such a call is not listed in its row
    if replayed or (answered and None in identifiers):
        raise Stopped(f"the identical prompt did not get two reply identifiers: {identifiers}")
    if not disproved(private, pilots):
        made.both(spare)
    return made.rows, fixed, identifiers


class _Replay(InputGuard):
    """Refuses every launch: only saved call records are read."""

    def check(self):
        raise Stopped("a call of this pilot has no saved record")


def rebuild(experiment, deps, study, model, effort, upstream, root_hash):
    """The report numbers computed again from the pilot's saved call records; no call is made.

    It catches an edited report, not someone who can also edit those records or the code.
    """
    run.refuse_lost_calls(experiment, study)
    private = run.private_folder(experiment, study)
    if not (private / "runs").is_dir() or not (private / "settings.json").is_file():
        raise run.Refused(f"pilot {study}: its saved call records are missing")
    pilots, spare, _ = _load(experiment)
    prompts, words = run.load_texts(experiment)
    try:
        with Supervisor(
            private, study_id=study, freeze_root=root_hash, deps=deps, upstream=upstream, slots=1
        ) as supervisor:
            supervisor.guard = _Replay()
            run.keep_settings(private, model, effort)
            given = rows.Study(supervisor, private, prompts, words, model, effort, study, root_hash, False)
            made, fixed, identifiers = _calls(given, pilots, spare, None)
    except RunnerError:
        raise run.Refused(f"pilot {study}: its saved call records cannot be read back") from None
    checked = disproved(private, [*pilots, spare])
    return summary(made, fixed, identifiers, checked, model, effort, root_hash, asked_again(private, made))


def pilot(repo, experiment, deps, study, model, effort, upstream):
    """Make the pilot's calls, write its report and return the report's numbers."""
    run.refuse_model(model)  # everything up to the lock refuses with nothing written
    if not study.startswith("pilot") or (experiment / freeze.MARKERS / f"{study}.json").exists():
        raise run.Refused("a pilot study name starts with `pilot` and has no marker")
    run.refuse_lost_calls(experiment, study)
    upstream = resolve_upstream(upstream, deps.environ, deps.settings_path or settings_file(deps.environ))
    if upstream is None:
        raise run.Refused("no gateway upstream: pass --upstream or set GW_PROXY_UPSTREAM")
    deps = calls.call_deps(deps)
    pilots, spare, scored = _load(experiment)
    prompts, words = run.load_texts(experiment)
    root_hash = run.input_hash(repo, experiment)
    private, results = run.private_folder(experiment, study), run.results_folder(experiment, study)
    measured = sizes(scored, prompts)
    try:
        with Supervisor(
            private, study_id=study, freeze_root=root_hash, deps=deps, upstream=upstream, slots=1
        ) as supervisor:
            run.keep_settings(private, model, effort)
            results.mkdir(parents=True, exist_ok=True)
            (results / "sizes.json").write_text(json.dumps(measured, indent=1) + "\n", encoding="utf-8")
            print(f"planned calls: {PLANNED}, at most {AT_MOST}; worst case: {AT_MOST * 6}", flush=True)
            given = rows.Study(supervisor, private, prompts, words, model, effort, study, root_hash, False)
            made, fixed, identifiers = _calls(given, pilots, spare, results / "rows.jsonl")
    except RunnerError as error:
        if error.code == "E-FREEZE-ROOT":
            raise run.Refused("the inputs or code changed: run the pilot again under a new study name") from None
        raise
    checked = disproved(private, [*pilots, spare])
    found = summary(
        made, fixed, identifiers, checked, model, effort, root_hash, asked_again(private, made)
    )
    write_report(results, found)
    return found


def main(arguments, repo=None, experiment=None, deps=None):
    """Exit code 0: done. 1: refused or stopped, or no usable report. 2: wrong usage or another error."""
    experiment = experiment or Path(__file__).resolve().parent.parent
    repo = repo or experiment.parents[2]  # <repo>/.dev/eval-workspaces/<experiment>
    parser = argparse.ArgumentParser(prog="run_pilot.py", description=__doc__.splitlines()[0])
    for name in ("study", "model", "effort"):
        parser.add_argument(f"--{name}", required=True)
    parser.add_argument("--upstream")
    try:
        given = parser.parse_args(arguments)
    except SystemExit as stop:
        return stop.code
    try:
        found = pilot(
            repo, experiment, deps or Deps(), freeze.study_name(given.study), given.model, given.effort, given.upstream
        )
    except (run.Refused, freeze.Refused) as error:
        print(f"refused: {error}", file=sys.stderr)
        return 1
    except Exception as error:  # a crash must not exit 1, the code of a refusal
        print(f"error: {type(error).__name__}: {error}", file=sys.stderr)
        return 2
    if not found["usable"]:
        print(f"no usable report: {'; '.join(found['why_not_usable'])}", file=sys.stderr)
        return 1
    return 0
