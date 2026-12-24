"""Runner of the issue 1731 study: freeze the inputs, send to Jev, score.

jevrun.py freeze [--again] --data <study data folder>
jevrun.py send --step sample|full --forms BCDEF [--first N] [--dry-run] --data <...>
jevrun.py score --data <study data folder>

``send`` spends money, so only the coordinator runs it. No request is retried within
a run: the first call that is not ``ok`` stops the run after its wave of 8. A check is
saved only when all its replies are in, so a later run sends an unsaved check again in
full.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import json
import sys
import time
import uuid
from pathlib import Path

sys.dont_write_bytecode = True  # the earlier study's folder is read-only


def _load_score():
    if "jev1731_score" not in sys.modules:
        path = Path(__file__).resolve().with_name("jevscore.py")
        spec = importlib.util.spec_from_file_location("jev1731_score", path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
    return sys.modules["jev1731_score"]


jevscore = _load_score()
forms, study = jevscore.forms, jevscore.study
study.JEV_WAITS = ()  # call_jev then sends each request exactly once

HERE = Path(__file__).resolve().parent
WAVE = 8
BYTES_PER_TOKEN = 3.5
CONF = {"settings": study.read_json(forms.STUDY / "manifest.json")["settings"]}
CONF["settings"]["parallel_calls"] = WAVE
DECISIONS = {
    "first": "which forms are worth sampling, and whether one or two forms can fit "
    "on the full list inside 40 million tokens",
    "sample": "which one or two forms go to the full list",
    "full": "which form, if any, replaces the present one",
}


class Stop(Exception):
    """The command cannot go on. ``code`` 2: nothing was sent; 1: stopped part way."""

    def __init__(self, message: str, code: int = 2):
        super().__init__(message)
        self.code = code


def estimate(requests: list) -> int:
    return round(sum(forms.body_bytes(*r) for r in requests) / BYTES_PER_TOKEN)


# --------------------------------------------------------------------------- freeze


def inputs(data: Path) -> dict[str, Path]:
    """Every file the forms and the scorer read, and the code that reads them."""
    files = {
        path.name: path
        for path in (HERE / "jevforms.py", HERE / "jevscore.py", HERE / "jevrun.py")
    }
    for path in (
        forms.STUDY / "run.py",
        forms.STUDY / "manifest.json",
        forms.SCRIPTS / "fetch_candidates.py",
        forms.SCRIPTS / "comment_scan.py",
    ):
        files[path.name] = path
    found = []
    root = jevscore.records_root(data)
    for set_name, pool in jevscore.SETS.items():
        found += [data / "pools" / f"{pool}.json"]
        found += (data / "cases" / set_name).glob("*/case.json")
        found += (data / "cases" / set_name).glob("*/description.md")
        found += (root / "jev" / set_name).glob("*.json")
        found += (root / "baseline" / set_name).glob("*.json")
    for path in found:
        files[f"data/{path.relative_to(data).as_posix()}"] = path
    return files


def hashes(data: Path) -> dict[str, str]:
    out = {name: study.sha256_file(path) for name, path in inputs(data).items()}
    # form E reads code fences with this package
    out["markdown-it-py"] = importlib.metadata.version("markdown-it-py")
    return dict(sorted(out.items()))


def protect(research: Path) -> Path:
    """Issue text and scores stay out of git: data/ ignores itself before it holds any."""
    data = research / "data"
    data.mkdir(parents=True, exist_ok=True)
    (data / ".gitignore").write_text("*\n", encoding="utf-8")
    return data


def cmd_freeze(research: Path, args) -> int:
    path = research / "freeze.json"
    number = 1
    files = hashes(args.data)  # before anything moves: a wrong folder changes nothing
    if path.is_file():
        number = study.read_json(path)["number"]
        if entries(research):
            if not args.again:
                raise Stop(
                    "a request is logged: only the coordinator may order freeze --again"
                )
            path.replace(research / f"freeze-{number}.json")
            number += 1
    protect(research)
    study.write_json(path, {"number": number, "files": files})
    print(f"freeze {number}: {study.sha256_file(path)}")
    return 0


def check_freeze(research: Path, data: Path) -> str:
    """The sha256 of freeze.json, once every frozen input still matches it."""
    path = research / "freeze.json"
    if not path.is_file():
        raise Stop("no freeze.json: run freeze first")
    frozen, now = study.read_json(path)["files"], hashes(data)
    changed = sorted(n for n in set(frozen) | set(now) if frozen.get(n) != now.get(n))
    if changed:
        raise Stop(f"changed since the freeze: {', '.join(changed[:5])}")
    return study.sha256_file(path)


# --------------------------------------------------------------------------- ledger


def entries(research: Path) -> list[dict]:
    path = research / "data/ledger.jsonl"
    if not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line]


def spent(research: Path, form: str | None = None, step: str | None = None) -> int:
    """Reported input tokens; a wave with no settled line counts at its estimate."""
    waves = {e["wave"]: e for e in entries(research)}  # the last line of a wave wins
    return sum(
        e["tokens"]
        for e in waves.values()
        if form in (None, e["form"]) and step in (None, e["step"])
    )


def log(path: Path, entry: dict) -> None:
    with open(path, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry) + "\n")


def check_limits(research: Path, step: str, by_form: dict[str, int]) -> None:
    """Raise when the estimates on top of what is spent would pass a limit."""
    if step == "sample":
        for form, tokens in by_form.items():
            if spent(research, form, "sample") + tokens > jevscore.SAMPLE_FORM_TOKENS:
                raise Stop(
                    f"form {form} would pass 5 million tokens in the sample step"
                )
    if spent(research) + sum(by_form.values()) > jevscore.ALL_STEPS_TOKENS:
        raise Stop("this would pass 40 million tokens in all")


# --------------------------------------------------------------------------- send


def build(form: str, check, step: str, stage: int = 1, only=None) -> list:
    numbers = set(jevscore.step_numbers(check, step) if only is None else only)
    lines, _ = forms.issue_lines(
        form, [r for r in check.records if r["number"] in numbers]
    )
    return forms.requests(form, check.description, lines, stage)


def planned(form: str, check, step: str) -> list:
    """Every request a check may need; form D's pass two is counted for every issue."""
    requests = build(form, check, step)
    if form == "D":
        requests += build(form, check, step, stage=2)
    return requests


def send_waves(research: Path, form: str, step: str, requests: list) -> dict:
    """Send in waves of 8; the answers, the reported tokens and the issue count."""
    answers: dict[str, dict] = {}
    total = issues = 0
    ledger = research / "data/ledger.jsonl"
    for start in range(0, len(requests), WAVE):
        wave = requests[start : start + WAVE]
        guess = estimate(wave)
        try:
            check_limits(research, step, {form: guess})
        except Stop as stop:
            raise Stop(f"stopped before a wave: {stop}", code=1) from None
        entry = {"wave": uuid.uuid4().hex, "form": form, "step": step}
        log(ledger, entry | {"tokens": guess})
        calls = study.send_jev(CONF, wave)
        used = [
            call.tokens.get("input", estimate([request]))
            for call, request in zip(calls, wave)
        ]
        log(ledger, entry | {"tokens": sum(used)})
        failed = sorted({call.reason for call in calls if call.status != "ok"})
        if failed:
            raise Stop(f"Jev did not answer: {'; '.join(failed)}", code=1)
        total += sum(used)
        for call, (state, _) in zip(calls, wave):
            issues += len(state["existing_issues"])
            for qid, value in call.answers.items():
                number, name = qid[1:].split("_", 1)
                answers.setdefault(number, {})[name] = value
    return {"answers": answers, "tokens": total, "issues": issues}


def send_check(research: Path, form: str, check, step: str, freeze: str) -> None:
    requests = build(form, check, step)
    started = time.monotonic()  # first request to last reply
    first = send_waves(research, form, step, requests)
    answers, passes = first["answers"], [first]
    if form == "D":
        gate = forms.passed_gate({int(n): a for n, a in answers.items()})
        if gate:
            second = send_waves(
                research, form, step, build(form, check, step, stage=2, only=gate)
            )
            passes.append(second)
            for number, by_name in second["answers"].items():
                answers[number] |= by_name
    study.write_json(
        jevscore.result_path(research / "data/results", form, step, check),
        {
            "freeze": freeze,
            "answers": answers,
            "passes": [{k: p[k] for k in ("issues", "tokens")} for p in passes],
            "seconds": time.monotonic() - started,
        },
        indent=None,
    )


def cmd_send(research: Path, args) -> int:
    letters = list(dict.fromkeys(args.forms))
    if not letters or set(letters) - set(forms.FORMS):
        raise Stop(f"--forms takes letters of {forms.FORMS}")
    if args.first is not None and args.first < 1:
        raise Stop("--first takes a number of checks from 1")
    freeze = "" if args.dry_run else check_freeze(research, args.data)
    checks = jevscore.load_checks(args.data)
    wanted = checks[: args.first]
    pending = {}
    for form in letters:
        saved = (
            {}
            if args.dry_run
            else jevscore.load_results(
                research / "data/results", form, args.step, checks, freeze
            )
        )
        pending[form] = [c for c in wanted if c.key not in saved]

    by_form, requests = {}, 0
    for form in letters:
        built = [r for c in pending[form] for r in planned(form, c, args.step)]
        by_form[form] = estimate(built)
        requests += len(built)
        print(
            f"form {form}: checks={len(pending[form])} requests={len(built)} "
            f"estimated_tokens={by_form[form]}"
        )
    size = {
        "step": args.step,
        "forms": "".join(letters),
        "checks": len({c.key for form in letters for c in pending[form]}),
        "requests": requests,
        "estimated_tokens": sum(by_form.values()),
        "by_form": by_form,
        "decision": DECISIONS["first" if args.first else args.step],
    }
    print(
        f"step={size['step']} forms={size['forms']} checks={size['checks']} "
        f"requests={requests} estimated_tokens={size['estimated_tokens']}"
    )
    print(f"decision this can change: {size['decision']}")
    if args.dry_run or not requests:
        return 0

    check_limits(research, args.step, by_form)
    flagged = [
        c.key
        for form in letters
        for c in pending[form]
        if forms.scan.kinds_found(forms.new_issue(c.description))
    ]
    if flagged:
        raise Stop(f"a new issue holds a secret-like line: {flagged[0]}")
    refusal = study.jev_refusal()
    if refusal:
        raise Stop(refusal)
    protect(research)
    log(research / "sizes.jsonl", size)
    for form in letters:
        for check in pending[form]:
            send_check(research, form, check, args.step, freeze)
            print(f"saved {form} {check.key} spent={spent(research)}", flush=True)
    return 0


# --------------------------------------------------------------------------- score


def cmd_score(research: Path, args) -> int:
    freeze = check_freeze(research, args.data)
    total = spent(research)
    out = jevscore.score(args.data, research / "data/results", freeze, total)
    print(jevscore.render(out))
    print(f"spent={total}")
    return 0


def main(argv: list[str] | None = None, research: Path = HERE) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    freeze = commands.add_parser("freeze")
    freeze.add_argument("--again", action="store_true")
    send = commands.add_parser("send")
    send.add_argument("--step", choices=("sample", "full"), required=True)
    send.add_argument("--forms", required=True)
    send.add_argument("--first", type=int)
    send.add_argument("--dry-run", action="store_true")
    score = commands.add_parser("score")
    for command, run in (
        (freeze, cmd_freeze),
        (send, cmd_send),
        (score, cmd_score),
    ):
        command.add_argument("--data", type=Path, required=True)
        command.set_defaults(run=run)
    args = parser.parse_args(argv)
    try:
        return args.run(research, args)
    except Stop as stop:
        print(f"STOP: {stop}", file=sys.stderr)
        return stop.code


if __name__ == "__main__":
    sys.exit(main())
