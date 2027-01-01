"""Grade every valid review report with the frozen blind judge of `caller_eval`, join the seats
into arms and write the table.

One report is one (case, model, seat number, repeat). The first judge grades all of them, a second
judge of another family grades one in four, fixed from the planned reports before any grading.
"""

from __future__ import annotations

import json
import math
import random
import shutil
import statistics
import tempfile
import threading
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

import click

from superclaude.cli.review import findings
from superclaude.cli.review.caller_eval import cases
from superclaude.cli.review.caller_eval import run as runs
from superclaude.cli.review.caller_eval import score as scoring
from superclaude.cli.review.caller_eval.score import run_figures, summarise
from superclaude.cli.review.combo_eval import run as combo
from superclaude.cli.review.combo_eval import study as studies
from superclaude.cli.review.decide.eval import stats

FIRST, SECOND = "grades", "second-grades"
ATTEMPTS = "judge-attempts.jsonl"
FAILED_CALL = ("crash", "timeout", "outage")


def prompts() -> tuple[str, str]:
    """The matching and the blind template of `caller_eval/judge-prompt.md`."""
    text = (scoring.HERE / "judge-prompt.md").read_text("utf-8")
    return tuple(text.split("\n## Matching call\n", 1)[1].split("\n## Blind call\n", 1))


def report_name(case: str, model: str, seat: int, rep: int) -> str:
    return f"{case}--{model}--{seat}--{rep}"


def pilot_cases(study: studies.Study) -> list[str]:
    """The first defect case of each kind (`S1` and `T1`)."""
    first: dict[str, str] = {}
    for cid in study.defect_cases:
        first.setdefault(study.cases[cid].kind, cid)
    return list(first.values())


def planned(study: studies.Study, pilot: int | None = None) -> list[tuple]:
    """Every (case, model, seat, repeat) the study, or one pilot round, calls for."""
    wanted = pilot_cases(study) if pilot else list(study.cases)
    reps = [1] if pilot else range(1, study.repeats + 1)
    return [
        (cid, model, seat, rep)
        for cid in wanted
        for rep in reps
        for model, count in study.seats().items()
        for seat in range(1, count + 1)
    ]


def sample_of(names: list[str]) -> set[str]:
    """One report in four, rounded up, drawn with the fixed seed."""
    return set(
        random.Random(cases.SEED).sample(sorted(names), math.ceil(len(names) / 4))
    )


def settled_rows(rows: list[dict], frozen: str | None, pilot: int | None) -> dict:
    """(case, model, seat, repeat) -> every attempt row of that call."""
    found: dict[tuple, list[dict]] = {}
    for row in rows:
        if row["pilot_round"] != (pilot or 0):
            continue
        if not pilot and row["freeze"] != frozen:
            raise click.ClickException(
                "a run row was made under another freeze than freeze.json"
            )
        key = (row["case"], row["model"], row["seat"], row["rep"])
        found.setdefault(key, []).append(row)
    return found


def valid_row(attempts: list[dict]) -> dict | None:
    row = combo.finished_row(attempts)
    return row if row and row["valid"] else None


def judges_for(study: studies.Study) -> dict[str, str]:
    """Seat model -> its second judge; refused when a judge shares the seat's family."""
    families = study.families
    found = {}
    for model in study.seats():
        if families[study.judge] == families[model]:
            raise click.ClickException(
                f"judge {study.judge} is of the family of seat {model}; nothing is graded"
            )
        other = next(
            (m for m in study.second_judges if families[m] != families[model]), None
        )
        if other is None:
            raise click.ClickException(
                f"no second judge is of another family than seat {model}"
            )
        found[model] = other
    return found


# ---------------------------------------------------------------- one judge call


class NotStarted(click.ClickException):
    """Nothing was launched: no attempt is recorded."""


class CallFailed(Exception):
    def __init__(self, kind: str) -> None:
        super().__init__(kind)
        self.kind = kind


class Stopped(click.ClickException):
    pass


class _Recorded:
    """The judge call of one report and one judge: `call_judge`, with what it left looked at
    before its folder is removed, and successful replies kept so a retry asks only what failed."""

    def __init__(
        self, deps: runs.Deps, blind: str, kept: dict[str, tuple[str, list[str]]]
    ) -> None:
        self.deps, self.kept = deps, kept
        self.blind_head = blind.split("{{", 1)[0].strip()
        self.part, self.digest = "match", ""
        self.tokens: dict[str, dict] = {}

    def __call__(self, model: str, text: str, deps: runs.Deps) -> tuple[str, list[str]]:
        self.part = "blind" if text.lstrip().startswith(self.blind_head) else "match"
        self.digest = cases.sha(text.encode("utf-8"))
        if self.digest in self.kept:
            return self.kept[self.digest]
        seen = {"started": False, "outage": False}

        def open_proxy(slot, *, upstream, logfile):
            handle = deps.open_proxy(slot, upstream=upstream, logfile=logfile)
            seen["started"] = True
            record = self

            class Watched:
                url = handle.url

                def stop(self, child=None):
                    handle.stop(child=child)
                    try:
                        log = Path(logfile).read_text("utf-8", errors="replace")
                    except OSError:
                        log = ""
                    seen["outage"] = combo.OUTAGE_MARK in log
                    models, _, _ = runs.usage(Path(logfile).parent / "stream.jsonl")
                    record.tokens[record.part] = models

            return Watched()

        watched = runs.Deps(
            open_proxy=open_proxy,
            process_cls=deps.process_cls,
            environ=deps.environ,
            mkdtemp=deps.mkdtemp,
        )
        try:
            reply, served = scoring.call_judge(model, text, watched)
        except click.ClickException as exc:
            if not seen["started"]:
                raise NotStarted(exc.message) from exc
            if seen["outage"]:
                raise CallFailed("outage") from exc
            kind = "timeout" if "exit code 124" in exc.message else "crash"
            raise CallFailed(kind) from exc
        if seen["outage"]:
            raise CallFailed("outage")
        reply = combo.gateway(deps).scrub(reply)
        self.kept[self.digest] = (reply, served)
        return reply, served


# ---------------------------------------------------------------- one report


@dataclass
class Grading:
    """What one `score` run shares between its report jobs."""

    base: Path
    deps: runs.Deps
    template: str
    blind: str
    stop: threading.Event

    def attempts(self) -> list[dict]:
        return combo.read_lines(self.base, self.base / ATTEMPTS)

    def record(self, row: dict) -> None:
        combo.append_line(self.base, self.base / ATTEMPTS, row)


def dead(attempts: list[dict], report: str, judge: str) -> bool:
    """True when that judge is never asked about that report again: one of its calls failed
    on the retry too, or gave an unusable reply on the repeat too."""
    mine = [a for a in attempts if a["report"] == report and a["judge"] == judge]
    return any(
        sum(a["part"] == part and a["kind"] in kinds for a in mine) >= 2
        for part in ("match", "blind")
        for kinds in (FAILED_CALL, ("unusable",))
    )


def grade_one(
    work: Grading, report: str, judge_model: str, item: dict, second: bool
) -> dict:
    """The grade row of one report by one judge; `Stopped` when it cannot be had."""
    prior = [
        a
        for a in work.attempts()
        if a["report"] == report and a["judge"] == judge_model
    ]
    kept = {
        a["prompt_sha256"]: (a["text"], a["served"])
        for a in prior
        if a["kind"] == "kept"
    }
    failed = {
        part: sum(a["kind"] in FAILED_CALL and a["part"] == part for a in prior)
        for part in ("match", "blind")
    }
    unusable = {
        part: sum(a["kind"] == "unusable" and a["part"] == part for a in prior)
        for part in ("match", "blind")
    }
    call = _Recorded(work.deps, work.blind, kept)
    saved = Path(tempfile.mkdtemp(prefix="combo-eval-judge-"))
    written = set(kept)

    def keep() -> None:
        """Save the good replies, so a later run asks only what is still missing."""
        for digest, (text, served) in call.kept.items():
            if digest not in written and digest != call.digest:
                written.add(digest)
                work.record(
                    {
                        "report": report,
                        "judge": judge_model,
                        "part": "match",
                        "kind": "kept",
                        "prompt_sha256": digest,
                        "text": text,
                        "served": served,
                    }
                )

    def note(kind: str) -> None:
        keep()
        work.record(
            {
                "report": report,
                "judge": judge_model,
                "part": call.part,
                "kind": kind,
            }
        )

    try:
        while True:
            judge = scoring.Judge(judge_model, saved, None, call, work.deps)
            try:
                found = scoring.grade_run(
                    item, judge, work.template, None if second else work.blind
                )
                break
            except CallFailed as exc:
                note(exc.kind)
                failed[call.part] += 1
                if failed[call.part] >= 2:
                    raise Stopped(
                        f"{report}: the {judge_model} call failed and its retry too"
                    ) from exc
            except NotStarted:
                keep()
                raise
            except click.ClickException as exc:
                # the reply just given is substituted or unreadable: ask once more
                call.kept.pop(call.digest, None)
                note("unusable")
                unusable[call.part] += 1
                if unusable[call.part] >= 2:
                    raise Stopped(
                        f"{report}: two unusable replies of {judge_model}: {exc.message}"
                    ) from exc
        replies = {
            path.stem.rsplit("__", 1)[1]: json.loads(path.read_text("utf-8"))
            for path in saved.glob("*.json")
        }
    finally:
        shutil.rmtree(saved, ignore_errors=True)
    return {
        "report": report,
        "judge": judge_model,
        "findings": found,
        "prompt_sha256": {p: r["prompt_sha256"] for p, r in replies.items()},
        "served": {p: r["served"] for p, r in replies.items()},
        "replies": {p: r["text"] for p, r in replies.items()},
        "tokens": call.tokens,
    }


# ---------------------------------------------------------------- a results folder


def grade_path(base: Path, folder: str, case: str, model: str) -> Path:
    return base / folder / f"{case}--{model}.jsonl"


def read_grades(base: Path, folder: str) -> dict[str, dict]:
    """report name -> its grade row."""
    found = {}
    for path in sorted(cases.no_link(base, base / folder).glob("*.jsonl")):
        for row in combo.read_lines(base, path):
            found[row["report"]] = row
    return found


def differs(first: dict, second: dict) -> bool:
    return scoring.figure_sets(first["findings"]) != scoring.figure_sets(
        second["findings"]
    )


def too_many(differing: int, sampled: int, pilot: int | None) -> bool:
    return differing > 1 if pilot else differing * 10 > sampled


@dataclass
class Reports:
    """The valid reports of one results folder and what the judges may still be asked."""

    study: studies.Study
    pilot: int | None
    rows: dict[tuple, list[dict]]
    valid: dict[str, tuple]  # report -> (case, model, seat, repeat)
    second: dict[str, str]  # seat model -> second judge
    sample: set[str]

    def item(self, report: str) -> dict:
        cid, model, _, _ = key = self.valid[report]
        reply = valid_row(self.rows[key])["reply"]
        parsed = findings.parse_block(reply)["findings"]
        case = self.study.cases[cid]
        return {
            "name": report,
            "findings": [{**f, "row": cid} for f in parsed],
            "key": case.key,
            "files": combo.files_text(case),
            "removed": "nothing",
        }

    def ungraded(self, attempts: list[dict], report: str) -> bool:
        return dead(attempts, report, self.study.judge)

    def sampled(self, attempts: list[dict]) -> list[str]:
        """The sampled valid reports that still need both judges."""
        return sorted(
            r
            for r in self.sample & self.valid.keys()
            if not self.ungraded(attempts, r)
            and not dead(attempts, r, self.second[self.valid[r][1]])
        )


def read_reports(
    study: studies.Study, base: Path, frozen: str | None, pilot: int | None
) -> Reports:
    rows = settled_rows(combo.read_rows(base), frozen, pilot)
    plan = planned(study, pilot)
    valid = {report_name(*key): key for key in plan if valid_row(rows.get(key, []))}
    sample = sample_of([report_name(*key) for key in plan])
    return Reports(study, pilot, rows, valid, judges_for(study), sample)


def check_sample(reports: Reports, base: Path) -> list[str]:
    """Over every sampled valid report: stop when a second grade is missing or too many differ."""
    attempts = combo.read_lines(base, base / ATTEMPTS)
    first, second = read_grades(base, FIRST), read_grades(base, SECOND)
    wanted = reports.sampled(attempts)
    for grades, what in ((first, "first"), (second, "second")):
        missing = [r for r in wanted if r not in grades]
        if missing:
            raise click.ClickException(
                f"a sampled {what} grade is missing, so no score file is written:\n"
                + "\n".join(missing)
            )
    differing = [r for r in wanted if differs(first[r], second[r])]
    if too_many(len(differing), len(wanted), reports.pilot):
        raise click.ClickException(
            f"the judges differ on {len(differing)} of {len(wanted)} sampled reports:\n"
            + "\n".join(differing)
        )
    return differing


def _grade_all(
    jobs: list[Callable[[], None]], stop: threading.Event, at_once: int
) -> None:
    def one(job: Callable[[], None]) -> None:
        if stop.is_set():
            return
        try:
            job()
        except BaseException:
            stop.set()
            raise

    with ThreadPoolExecutor(max_workers=at_once) as pool:
        waiting = [pool.submit(one, job) for job in jobs]
    errors = [f.exception() for f in waiting if f.exception()]
    if errors:
        raise next((e for e in errors if isinstance(e, Stopped)), errors[0])


def grade(reports: Reports, base: Path, deps: runs.Deps) -> None:
    """Ask the judges for every grade that is still missing; the sampled reports go first."""
    study = reports.study
    template, blind = prompts()
    work = Grading(base, deps, template, blind, threading.Event())
    for folder in (FIRST, SECOND):
        cases.no_link(base, base / folder).mkdir(parents=True, exist_ok=True)
    have = {FIRST: read_grades(base, FIRST), SECOND: read_grades(base, SECOND)}
    attempts = work.attempts()

    def ask(report: str, folder: str, judge_model: str) -> None:
        if report in have[folder] or dead(work.attempts(), report, judge_model):
            return
        cid, model, _, _ = reports.valid[report]
        row = grade_one(
            work, report, judge_model, reports.item(report), folder == SECOND
        )
        combo.append_line(base, grade_path(base, folder, cid, model), row)

    def first(report: str) -> None:
        ask(report, FIRST, study.judge)

    def second(report: str) -> None:
        if not dead(work.attempts(), report, study.judge):
            ask(report, SECOND, reports.second[reports.valid[report][1]])

    sampled = reports.sampled(attempts)
    at_once = runs.proxy.MAX_SLOTS
    # every first grade of the sample, then every second one, then the rest
    _grade_all([lambda r=r: first(r) for r in sampled], work.stop, at_once)
    _grade_all([lambda r=r: second(r) for r in sampled], work.stop, at_once)
    check_sample(reports, base)
    rest = sorted(set(reports.valid) - set(sampled))
    _grade_all([lambda r=r: first(r) for r in rest], work.stop, at_once)


def score(
    root: Path,
    results: Path,
    pilot: int | None = None,
    replies_only: bool = False,
    deps: runs.Deps | None = None,
    echo: Callable[[str], None] = click.echo,
) -> Reports:
    """Grade what is missing (unless `replies_only`) and check the second-judge sample."""
    study = studies.load(root)
    studies.checked_folder(results)
    base = results / f"pilot-{pilot}" if pilot else results
    cases.no_link(results, base)
    frozen = None
    if not pilot:
        if replies_only:
            frozen = studies.read_freeze(root)["hash"]
            for line in studies.changed_files(root):
                echo(f"since the freeze, {line}")
        else:
            frozen = studies.require_frozen(root)
    reports = read_reports(study, base, frozen, pilot)
    if not replies_only:
        grade(reports, base, deps or combo.make_deps())
    # every run, `--replies-only` too, recomputes the sample from all sampled reports
    check_sample(reports, base)
    attempts = combo.read_lines(base, base / ATTEMPTS)
    graded = read_grades(base, FIRST)
    absent = [
        r
        for r in sorted(reports.valid)
        if r not in graded and not reports.ungraded(attempts, r)
    ]
    if absent:
        raise click.ClickException(
            "these valid reports have no grade yet; run `score` without --replies-only:\n"
            + "\n".join(absent)
        )
    return reports


# ---------------------------------------------------------------- seats into arms

LABELS = {
    "blocking_recall": "blocking recall",
    "all_defect_recall": "all-defect recall",
    "precision": "precision",
    "false_pass": "false pass",
    "false_block": "false block",
    "tokens": "tokens",
    "seconds": "seconds, seats in parallel (derived)",
    "seconds_summed": "seconds, seats summed",
    "usd": "cost (USD, client estimate)",
}
QUALITY = ("blocking_recall", "all_defect_recall", "precision", "false_pass")
COMPARED = (*LABELS,)
NOT_RECORDED = "not recorded"
TOO_FEW = "too few valid runs"
LIMITS = (
    "A join of seat findings is not the full `/sc:spec-panel` or `/sc:reflect` pipeline: those add "
    "ledgers and debate, and `review caller-eval` measures them.",
    "Arms that share a model are not independent of each other.",
    "A wrong finding that two seats both report counts twice against precision, unless it "
    "matches a key item.",
    "No repeated-Sonnet control was run, because the seating rule does not allow Sonnet twice, so "
    "no combination's gain is separated from the gain of extra calls.",
)


def members(seats: list[str]) -> list[tuple[str, int]]:
    """(model, seat number) of every seat: the n-th seat of a model takes seat number n."""
    seen: dict[str, int] = {}
    found = []
    for model in seats:
        seen[model] = seen.get(model, 0) + 1
        found.append((model, seen[model]))
    return found


def join(reports: Reports, graded: dict, arm: str, cid: str, rep: int) -> dict:
    """One cell: the findings and figures of the arm's seats for one case and repeat."""
    seats = []
    for model, seat in members(reports.study.arms[arm]):
        key = (cid, model, seat, rep)
        attempts = reports.rows.get(key, [])
        name = report_name(*key)
        row = valid_row(attempts)
        seats.append((attempts, row, graded.get(name) if row else None))
    cell = {
        "rep": rep,
        "attempted": any(attempts for attempts, _, _ in seats),
        "valid": all(row and grade for _, row, grade in seats),
        "all_tokens": sum(
            r["tokens"].get(k) or 0
            for attempts, _, _ in seats
            for r in attempts
            for k in combo.COUNTS
        ),
    }
    if not cell["valid"]:
        return cell
    found, models, blocking = [], {}, False
    for number, (_, row, grade) in enumerate(seats, 1):
        models[f"seat{number}"] = row["tokens"]
        parsed = findings.parse_block(row["reply"])["findings"]
        blocking = blocking or any(f["blocking"] for f in parsed)
        for f in grade["findings"]:
            joined = {**f, "id": f"s{number}:{f['id']}"}
            if f.get("same_as"):
                joined["same_as"] = f"s{number}:{f['same_as']}"
            found.append(joined)
    rows = [row for _, row, _ in seats]
    prices = [r["usd"] for r in rows]
    cell.update(
        found=found,
        record={
            "rep": rep,
            "valid": True,
            "models": models,
            "usd": None if None in prices else sum(prices),
            "seconds": max(r["seconds"] for r in rows),
            "verdict": "fail" if blocking else "pass",
        },
        seconds_summed=sum(r["seconds"] for r in rows),
        tokens_known=all(
            r["tokens"].get(k) is not None for r in rows for k in combo.COUNTS
        ),
    )
    return cell


def _mean(values: list) -> float | None:
    values = [v for v in values if v is not None]
    return statistics.fmean(values) if values else None


def arm_figures(reports: Reports, graded: dict, arm: str) -> dict:
    """Every figure of one arm, from the valid cells of its valid cases; reliability counts all."""
    study = reports.study
    reps = [1] if reports.pilot else list(range(1, study.repeats + 1))
    need = math.ceil(2 * len(reps) / 3)
    wanted = pilot_cases(study) if reports.pilot else list(study.cases)
    cells = {cid: [join(reports, graded, arm, cid, r) for r in reps] for cid in wanted}
    rows, per_case = {}, {}
    for cid, group in cells.items():
        good = [c for c in group if c["valid"]]
        entry = {
            "valid_runs": len(good),
            "attempted": sum(c["attempted"] for c in group),
        }
        per_case[cid] = entry
        if len(good) < need:
            entry["too_few"] = True
            continue
        clean = cid in study.clean_cases
        key = study.cases[cid].key
        figures = [run_figures(c["record"], key, c["found"]) for c in good]
        rows[arm, cid] = figures
        for name in (*QUALITY, "tokens", "usd", "seconds"):
            entry[name] = _mean([f[name] for f in figures])
        entry["seconds_summed"] = _mean([c["seconds_summed"] for c in good])
        entry["false_block"] = (
            _mean(
                [
                    int(
                        any(
                            f["blocking"] and f.get("grade") == "not real"
                            for f in c["found"]
                        )
                    )
                    for c in good
                ]
            )
            if clean
            else None
        )
        entry["tokens_known"] = all(c["tokens_known"] for c in good)
        entry["usd_known"] = all(c["record"]["usd"] is not None for c in good)
        if not entry["tokens_known"]:
            entry["tokens"] = None
        if not entry["usd_known"]:
            entry["usd"] = None
    summary = summarise(rows).get(arm, {})
    used = [e for e in per_case.values() if not e.get("too_few")]
    total = {
        "seats": study.arms[arm],
        "cases": per_case,
        "valid_runs": sum(e["valid_runs"] for e in per_case.values()),
        "attempted": sum(e["attempted"] for e in per_case.values()),
        "planned": len(wanted) * len(reps),
        "invalid_tokens": sum(
            c["all_tokens"] for g in cells.values() for c in g if not c["valid"]
        ),
    }
    for name in (*QUALITY, "tokens", "usd", "seconds"):
        total[name] = summary[name]["mean"] if summary else None
    total["seconds_summed"] = _mean([e["seconds_summed"] for e in used])
    total["false_block"] = _mean([e["false_block"] for e in used])
    total["no_valid_case"] = not used  # nothing to sum is not a missing record
    total["tokens_known"] = bool(used) and all(e["tokens_known"] for e in used)
    total["usd_known"] = bool(used) and all(e["usd_known"] for e in used)
    if not total["tokens_known"]:
        total["tokens"] = None
    if not total["usd_known"]:
        total["usd"] = None
    return total


# ---------------------------------------------------------------- against the baselines


def _settled(value: float) -> float:
    """`value` without rounding noise: equal averages of different repeats must tie."""
    return round(value, 9) + 0.0


def compare(study: studies.Study, arms: dict) -> None:
    """Paired per-case differences of every arm against each baseline, with the verdict."""
    for aid in arms:
        arms[aid]["comparisons"] = {}
    for base in study.baselines:
        tested = {}
        for aid, data in arms.items():
            if aid == base:
                continue
            if set(study.arms[aid]) & set(study.arms[base]):
                data["comparisons"][base] = {"verdict": "contains the baseline"}
                continue
            measures, main = {}, []
            for name in COMPARED:
                known = f"{name}_known"  # tokens and cost can be not recorded
                if name in ("tokens", "usd") and (
                    data.get("no_valid_case") or arms[base].get("no_valid_case")
                ):
                    measures[name] = {"difference": None, "too_few": True}
                    continue
                if not (data.get(known, True) and arms[base].get(known, True)):
                    measures[name] = {"difference": None, "not_recorded": True}
                    continue
                diffs = []
                for cid, entry in data["cases"].items():
                    other = arms[base]["cases"][cid]
                    if entry.get("too_few") or other.get("too_few"):
                        continue
                    if entry[name] is None or other[name] is None:
                        continue
                    diffs.append(_settled(entry[name] - other[name]))
                measures[name] = {
                    "n": len(diffs),
                    "difference": _mean(diffs),
                    "interval": stats.bootstrap(diffs, statistics.fmean, cases.SEED),
                }
                if name == "blocking_recall":
                    main = diffs
            result = {
                "measures": measures,
                "cases": len(main),
                "verdict": "not resolved",
            }
            data["comparisons"][base] = result
            if len(main) < 6:
                continue
            wins, losses = sum(d > 0 for d in main), sum(d < 0 for d in main)
            result["wins"], result["losses"] = wins, losses
            result["p"] = stats.sign_test(wins, losses)
            sd = statistics.stdev(main)
            result["detectable_change"] = (1.645 + 0.842) * sd / math.sqrt(len(main))
            result["smallest_p"] = stats.sign_test(len(main), 0)
            tested[aid] = result
        others = sorted(
            (a for a in tested if a != study.primary), key=lambda a: (tested[a]["p"], a)
        )
        running = 0.0
        for place, aid in enumerate(others):
            running = max(running, min(1.0, (len(others) - place) * tested[aid]["p"]))
            tested[aid]["p_corrected"] = running
        for aid, result in tested.items():
            result.setdefault("p_corrected", result["p"])
            result["first_holm_threshold"] = 0.05 / len(others) if others else None
            measure = result["measures"]["blocking_recall"]
            low, high = measure["interval"]
            if result["p_corrected"] < 0.05 and (low > 0 or high < 0):
                result["verdict"] = "better" if low > 0 else "worse"


def pareto(study: studies.Study, arms: dict) -> None:
    """No other arm at least as good on recall, precision, tokens and parallel seconds and
    better on one, over the cases valid for every arm."""
    shared = [
        cid
        for cid in next(iter(arms.values()))["cases"]
        if all(not a["cases"][cid].get("too_few") for a in arms.values())
    ]
    points = {}
    for aid, data in arms.items():
        data["pareto"] = "not computed"
        if len(shared) < 6:
            continue
        entries = [data["cases"][cid] for cid in shared]
        if not all(e["tokens_known"] for e in entries):
            continue
        point = [
            _mean([e["blocking_recall"] for e in entries]),
            _mean([e["precision"] for e in entries]),
            _mean([-e["tokens"] for e in entries]),
            _mean([-e["seconds"] for e in entries]),
        ]
        if None not in point:
            points[aid] = [_settled(v) for v in point]
    for aid, mine in points.items():
        beaten = any(
            all(o >= m for o, m in zip(other, mine)) and other != mine
            for name, other in points.items()
            if name != aid
        )
        arms[aid]["pareto"] = "no" if beaten else "yes"
    for data in arms.values():
        data["pareto_cases"] = len(shared)


# ---------------------------------------------------------------- what the first lines say


def removal_lines(records: dict) -> list[str]:
    lines = []
    for model, record in records.items():
        if not record.get("removed"):
            continue
        if not record.get("listed", True):
            answered = "not in the gateway's model list, no call made"
        elif record.get("served"):
            answered = f"served id `{record['served']}`"
        else:
            answered = "no served model recorded"
        arms = ", ".join(record.get("arms") or []) or "none"
        lines.append(
            f"Removed model `{model}`: {answered} ({record.get('reason')}). "
            f"Removed arms: {arms}."
        )
        if record.get("baseline"):
            lines.append(f"`{model}` was not served; comparison with `{model}`: UNMET")
    return lines


def gap_lines(reports: Reports, attempts: list[dict]) -> list[str]:
    """Reports a failed judge left ungraded, and planned calls with no finished row."""
    lines = []
    for report in sorted(reports.valid):
        second = reports.second[reports.valid[report][1]]
        if reports.ungraded(attempts, report):
            lines.append(
                f"Report `{report}` is ungraded: the judge call and its retry gave no "
                "usable grade."
            )
        elif report in reports.sample and dead(attempts, report, second):
            lines.append(
                f"Report `{report}` has no second grade: the second judge call and its "
                "retry gave no usable grade."
            )
    for key in planned(reports.study, reports.pilot):
        rows = reports.rows.get(key, [])
        if combo.finished_row(rows):
            continue
        cause = rows[-1]["error"] if rows else "not started"
        lines.append(
            f"Planned call `{report_name(*key)}` has no finished row: {cause}."
        )
    return lines


# ---------------------------------------------------------------- the files


def _number(value: float | None, digits: int = 3) -> str:
    return "not applicable" if value is None else f"{value:.{digits}f}"


def _missing(data: dict) -> str | None:
    """What the token and cost cells of an arm with no valid case read."""
    return TOO_FEW if data.get("no_valid_case") else None


def _cells(data: dict) -> list[str]:
    """The figure columns shared by the arm table and the per-case table."""
    return [
        _number(data.get("blocking_recall")),
        _number(data.get("all_defect_recall")),
        _number(data.get("precision")),
        _number(data.get("false_pass")),
        _number(data.get("false_block")),
        _missing(data)
        or (_number(data["tokens"], 0) if data["tokens_known"] else NOT_RECORDED),
        _number(data.get("seconds"), 1),
        _number(data.get("seconds_summed"), 1),
        _missing(data)
        or (_number(data["usd"], 4) if data["usd_known"] else NOT_RECORDED),
    ]


def _verdict(comparison: dict | None) -> str:
    if comparison is None:
        return "is the baseline"
    measure = comparison.get("measures", {}).get("blocking_recall")
    if not measure or measure["difference"] is None:
        return comparison["verdict"]
    low, high = measure["interval"]
    return (
        f"{measure['difference']:+.3f} [{low:+.3f}, {high:+.3f}] "
        f"{comparison['verdict']}"
    )


def _row(cells: list) -> str:
    return "| " + " | ".join(str(c) for c in cells) + " |"


def _table(head: list[str], rows: list[list]) -> list[str]:
    return [_row(head), _row(["---"] * len(head)), *(_row(r) for r in rows)]


def markdown(result: dict) -> str:
    bases = result["baselines"]
    figures = [LABELS[n] for n in LABELS]
    lines = ["# Model and combination results", ""]
    lines += [f"- {line}" for line in result["first_lines"]]
    lines += ["", "## Arms", ""]
    head = [
        "arm",
        "seats",
        "valid runs of attempted",
        *figures,
        "tokens of invalid runs",
        *(f"blocking recall against {b}" for b in bases),
        "Pareto mark",
    ]
    rows = [
        [
            aid,
            ", ".join(data["seats"]),
            f"{data['valid_runs']} of {data['attempted']}",
            *_cells(data),
            data["invalid_tokens"],
            *(_verdict(data["comparisons"].get(b)) for b in bases),
            data["pareto"],
        ]
        for aid, data in result["arms"].items()
    ]
    lines += _table(head, rows)
    lines += ["", "## Comparisons with the baselines", ""]
    rows = []
    for base in bases:
        for aid, data in result["arms"].items():
            comparison = data["comparisons"].get(base)
            if not comparison or "measures" not in comparison:
                continue
            for name, measure in comparison["measures"].items():
                if measure.get("too_few"):
                    rows.append([aid, base, LABELS[name], "-", TOO_FEW, TOO_FEW])
                    continue
                if measure.get("not_recorded"):
                    rows.append(
                        [aid, base, LABELS[name], "-", NOT_RECORDED, NOT_RECORDED]
                    )
                    continue
                if measure["difference"] is None:
                    continue
                low, high = measure["interval"]
                rows.append(
                    [
                        aid,
                        base,
                        LABELS[name],
                        measure["n"],
                        f"{measure['difference']:+.3f}",
                        f"[{low:+.3f}, {high:+.3f}]",
                    ]
                )
    lines += _table(
        ["arm", "baseline", "measure", "cases", "mean difference", "95% interval"], rows
    )
    lines += ["", "## Blocking recall tests", ""]
    rows = []
    for base in bases:
        for aid, data in result["arms"].items():
            c = data["comparisons"].get(base)
            if not c or "p" not in c:
                continue
            rows.append(
                [
                    aid,
                    base,
                    c["cases"],
                    f"{c['wins']} / {c['losses']}",
                    f"{c['p']:.4f}",
                    f"{c['p_corrected']:.4f}",
                    _number(c["detectable_change"]),
                    f"{c['smallest_p']:.4f}",
                    _number(c["first_holm_threshold"], 4),
                    c["verdict"],
                ]
            )
    lines += _table(
        [
            "arm",
            "baseline",
            "cases",
            "cases won / lost",
            "sign test p",
            "p after Holm correction",
            "detectable change (unadjusted normal approximation)",
            "smallest two-sided sign-test p at this case count",
            "first Holm threshold",
            "verdict",
        ],
        rows,
    )
    lines += ["", "## Per case", ""]
    rows = []
    for aid, data in result["arms"].items():
        for cid, entry in data["cases"].items():
            runs_of = f"{entry['valid_runs']} of {entry['attempted']}"
            figures_of = (
                [TOO_FEW] * len(LABELS) if entry.get("too_few") else _cells(entry)
            )
            rows.append([aid, cid, runs_of, *figures_of])
    lines += _table(["arm", "case", "valid runs of attempted", *figures], rows)
    lines += ["", "## Limits", ""]
    lines += [f"- {line}" for line in result["limits"]]
    return "\n".join(lines) + "\n"


def table(reports: Reports, base: Path, root: Path) -> dict:
    """Join the grades into arms and write `score.json` and `score.md`."""
    study = reports.study
    graded = read_grades(base, FIRST)
    attempts = combo.read_lines(base, base / ATTEMPTS)
    arms = {aid: arm_figures(reports, graded, aid) for aid in study.arms}
    compare(study, arms)
    pareto(study, arms)
    records = (
        studies.read_preflight(root) if (root / "preflight.json").is_file() else {}
    )
    authors = ", ".join(sorted({c.author for c in study.cases.values()}))
    first = removal_lines(records) or ["No model was removed at preflight."]
    first.append(f"The case documents and keys were written by `{authors}`.")
    first += gap_lines(reports, attempts)
    result = {
        "schema": "combo-eval-score/1",
        "baselines": study.baselines,
        "primary": study.primary,
        "first_lines": first,
        "limits": [
            *LIMITS,
            "The answer keys are model-written.",
            "Cost is a client-side estimate from Claude Code, not a bill; it reads "
            "`not recorded` when a call has no list or managed price.",
        ],
        "arms": arms,
    }
    for name, text in (
        ("score.json", studies.dumps(result)),
        ("score.md", markdown(result)),
    ):
        studies.write_text(base, base / name, text)
    return result
