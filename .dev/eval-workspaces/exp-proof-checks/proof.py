"""Command line of the proof checks runner (issue 1672). A step with no code yet fails by name.
A check module `<name>.check` has `pool(repo, rule)` or `cases(repo, rule)`, `screen(case, box)`, `run(case, box)` and `controls(box)`."""

from __future__ import annotations

import argparse
import importlib
import json
import sys
import time
from pathlib import Path

import common
import items
import live
import readers
import score

from superclaude.cli.evidence.secrets import redact

CHECKS = {name: f"{name}.check" for name in ("weaker_tests", "hook_replay", "fix_removed", "repro_first")}
COMMANDS = ("prepare", "pilot", "history", "freeze", "run", "read", "score", "report")
VERIFIED = ("run", "read", "score", "report")
READ = ("weaker_tests", "hook_replay")  # the checks whose flags readers judge in part 06


def _module(check: str, step: str, need: str, root: Path):
    """The check module for a step without a freeze; a missing module or function fails by name."""
    if not (root / check / "check.py").is_file():
        raise ValueError(f"no module {CHECKS[check]}")
    sys.path.insert(0, str(root))
    module = importlib.import_module(CHECKS[check])
    if not hasattr(module, need):
        raise ValueError(f"the {step} step for {check} is not written yet")
    return module


def prepare(check: str, root: Path) -> None:
    """Draw the cases, replace those that cannot run from the reserve, and write them once."""
    module = _module(check, "prepare", "screen", root)
    target = root / check / "cases.json"
    if target.exists():
        raise ValueError(f"already prepared: {target.name}")
    listed = hasattr(module, "cases")  # a check that lists its cases draws nothing
    rule = {**common.load_rule(root / "rules" / "shared.json"),
            **common.load_rule(root / "rules" / f"{check}.json", () if listed else ("scored", "pilot"))}
    repo = getattr(module, "REPO", common.REPO)
    pool = [] if listed else module.pool(repo, rule)
    drawn = module.cases(repo, rule) if listed else common.draw(check, pool, rule)
    reserve, replaced, chosen = iter(drawn["reserve"]), [], {"scored": [], "pilot": []}
    for role in chosen:
        for case in drawn[role]:
            with common.box() as box:
                while case and (reason := module.screen(case, box)):
                    following = next(reserve, None)
                    replaced.append({"case": case, "reason": reason, "replaced_by": following})
                    case = following
            if case:
                chosen[role].append(case)
    parts = [f'"{name}": [\n' + ",\n".join(map(json.dumps, items)) + "\n]"
             for name, items in {**chosen, "replaced": replaced}.items()]
    target.write_text("{\n" + ",\n".join(parts) + "\n}\n", encoding="utf-8")
    print(f"pool {len(pool) or len(drawn['scored'])}, scored {len(chosen['scored'])}, pilot {len(chosen['pilot'])}, replaced {len(replaced)}")


def pilot(check: str, root: Path) -> None:
    """Run the controls, then the pilot cases; a failed control stops before any case."""
    module = _module(check, "pilot", "run", root)
    listed = root / check / "cases.json"
    if not listed.is_file():  # before the old results are removed
        raise ValueError(f"no {listed}: run prepare first")
    cases = json.loads(listed.read_text(encoding="utf-8"))["pilot"]
    out = root / "results" / f"{check}.pilot.jsonl"
    out.unlink(missing_ok=True)
    with common.box() as box:
        rows = module.controls(box)
    for row in rows:
        common.write_row(out, row)
    if failed := [row["case"] for row in rows if row["state"] != "ok"]:
        raise ValueError(f"a control failed: {', '.join(failed)}")
    for case in cases:
        with common.box() as box:
            start = time.monotonic()
            row = module.run(case, box)
        common.write_row(out, {**row, "role": "pilot", "seconds": round(time.monotonic() - start, 3), "freeze": "pilot"})
    print(out)


def run_cases(check: str, round_: int, root: Path, module) -> None:
    """Controls, then every scored case, as rows of this frozen round; a case already `ok` is not run again."""
    listed = root / check / "cases.json"
    if not listed.is_file():
        raise ValueError(f"no {listed}: run prepare first")
    cases = json.loads(listed.read_text(encoding="utf-8"))["scored"]
    rule = {**common.load_rule(root / "rules" / "shared.json", ()),
            **common.load_rule(root / "rules" / f"{check}.json", ("case_seconds_below",))}
    out, freeze = root / "results" / f"{check}.jsonl", f"{check}-{round_}"
    old = [json.loads(line) for line in out.read_text(encoding="utf-8").splitlines()] if out.is_file() else []
    done = {(row["role"], row["case"]) for row in old if row["freeze"] == freeze and row["state"] == "ok"}
    with common.box() as box:
        controls = module.controls(box)
    for row in controls:
        if ("control", row["case"]) not in done:
            common.write_row(out, {**row, "role": "control", "freeze": freeze})

    def timed(case: str) -> tuple[dict, float]:
        with common.box() as box:
            start = time.monotonic()
            row = module.run(case, box)
            return row, time.monotonic() - start

    for case in cases:
        if ("scored", case) in done:
            continue
        limit = rule.get("case_seconds_below_by_hook", {}).get(case.split("@")[0], rule["case_seconds_below"])
        try:
            row, seconds = timed(case)
            if seconds >= limit:  # the machine is busy: the smaller of two times counts
                seconds = min(seconds, timed(case)[1])
        except Exception as err:  # one case that cannot run must not end the run
            row, seconds = {"check": check, "case": case, "state": "broken", "reason": redact(str(err)),
                            "outcome": "none", "flags": []}, 0
        common.write_row(out, {**row, "role": "scored", "seconds": round(seconds, 3), "freeze": freeze})
    print(out)


def _items(check: str, round_: int, root: Path) -> list[dict]:
    """The reader items of one round; every scored case must have a row."""
    saved, out = root / check / "private" / "history.json", root / "results" / f"{check}.jsonl"
    for path in (saved, out, root / check / "cases.json"):
        if not path.is_file():
            raise ValueError(f"no {path}")
    freeze = f"{check}-{round_}"
    rows = [json.loads(line) for line in out.read_text(encoding="utf-8").splitlines()]
    rows = [row for row in rows if row["freeze"] == freeze and row["role"] == "scored"]
    cases = json.loads((root / check / "cases.json").read_text(encoding="utf-8"))["scored"]
    if missing := set(cases) - {row["case"] for row in rows}:
        raise ValueError(f"{len(missing)} scored cases of {check} have no row for {freeze}: run first")
    return items.locations(check, [row for row in rows if row["state"] == "ok"],
                           json.loads(saved.read_text(encoding="utf-8")))


def read_flags(check: str, round_: int, root: Path) -> None:
    """Ask the readers about this check's flags, inside what is left of the ceilings of the whole part."""
    rule = {**common.load_rule(root / "rules" / "shared.json", ("readers",)),
            **common.load_rule(root / "rules" / f"{check}.json", ())}
    limits, results = rule["readers"], root / "results"

    def needed(flags: list) -> int:
        """The smallest number of calls: four known-item packets, then two per packet."""
        return 4 + 2 * -(-len(flags) // limits["flags_per_packet"]) if flags else 0

    mine = _items(check, round_, root)
    held = sum(needed(_items(other, round_, root)) for other in READ
               if other != check and not list(results.glob(f"{other}.round*.locations.json")))
    spent = [json.loads(line) for path in results.glob("*.replies.jsonl")
             for line in path.read_text(encoding="utf-8").splitlines()]
    calls, usd = limits["calls_max"] - len(spent), limits["usd_max"] - sum(line["usd"] for line in spent)
    print(f"{len(mine)} locations, at least {needed(mine)} calls, {held} held for the other check; "
          f"{len(spent)} calls and {limits['usd_max'] - usd:.2f} USD spent")
    if mine and (needed(mine) + held > calls or usd - held * readers.FAILED_USD <= 0):
        raise ValueError("this would pass the ceiling: no call is made")
    out = results / f"{check}.round{round_}.replies.jsonl"
    if not mine:
        (results / f"{check}.round{round_}.locations.json").write_text("[]\n", encoding="utf-8")
        return
    rule["readers"] = {**limits, "calls_max": calls - held, "usd_max": usd - held * readers.FAILED_USD}
    with live.live_caller() as caller:
        readers.read(check, mine, items.controls(check, root), rule, caller, out)


def _judge(check: str, round_: int, root: Path, rerun: bool) -> tuple[dict, dict]:
    """The verdict of one round from the saved files, and the rule values it used."""
    results, freeze = root / "results", f"{check}-{round_}"
    paths = {"rows": results / f"{check}.jsonl", "cases": root / check / "cases.json",
             "shared": root / "rules" / "shared.json", "rule": root / "rules" / f"{check}.json"}
    if check != "repro_first":
        paths["locations"] = results / f"{check}.round{round_}.locations.json"
    for path in paths.values():
        if not path.is_file():
            raise ValueError(f"no {path}")
    rows = [json.loads(line) for line in paths["rows"].read_text(encoding="utf-8").splitlines()]
    locations = json.loads(paths["locations"].read_text(encoding="utf-8")) if "locations" in paths else []
    cases = json.loads(paths["cases"].read_text(encoding="utf-8"))["scored"]
    rule = {**common.load_rule(paths["shared"], ()), **common.load_rule(paths["rule"], ())}
    path = results / f"{check}.round{round_}.figures.json"
    figures = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    rows = [row for row in rows if row["freeze"] == freeze and row["role"] in ("scored", "control")]
    return score.score(check, rows, locations, cases, rule, figures, rerun), rule


def main(argv: list[str] | None = None, root: Path = common.ROOT) -> int:
    parser = argparse.ArgumentParser(prog="proof.py")
    parser.add_argument("command", choices=COMMANDS)
    parser.add_argument("--check", required=True, choices=CHECKS)
    parser.add_argument("--round", type=int)
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args(argv)
    if args.round is None and args.command in ("freeze", *VERIFIED):
        parser.error(f"{args.command} needs --round")
    try:
        if args.command == "freeze":
            print(common.freeze(args.check, args.round, root))
            return 0
        if args.command in ("prepare", "pilot"):
            {"prepare": prepare, "pilot": pilot}[args.command](args.check, root)
            return 0
        if args.command == "history":
            items.history(args.check, root)
            return 0
        if args.command in VERIFIED:
            # A plain file test: looking the module up would import its package before the verify.
            if not (root / args.check / "check.py").is_file():
                raise ValueError(f"no module {CHECKS[args.check]}")
            common.verify(args.check, args.round, root)
            sys.path.insert(0, str(root))
            module = importlib.import_module(CHECKS[args.check])
        if args.command == "run":
            run_cases(args.check, args.round, root, module)
            common.verify(args.check, args.round, root)  # nothing changed while the cases ran
            return 0
        if args.command == "read":
            if not args.live:
                raise ValueError("read makes paid calls: give --live")
            read_flags(args.check, args.round, root)
            return 0
        if args.command in ("score", "report"):
            result, rule = _judge(args.check, args.round, root, args.rerun)
            if args.command == "score":
                out = root / "results" / f"{args.check}.round{args.round}.verdict.json"
                out.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
                print(result["verdict"])
            else:
                text = score.report(result, args.check, rule) + f"Freeze: {args.check}-{args.round}"
                common.verify(args.check, args.round, root)  # nothing changed while the files were read
                print(text)
            return 0
        raise ValueError(f"the {args.command} step for {args.check} is not written yet")
    except ValueError as err:
        print(f"proof.py: {err}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
