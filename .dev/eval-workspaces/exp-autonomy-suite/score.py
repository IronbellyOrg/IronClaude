"""The pass rule over the run records (issue 1667, part 06): exit 0 PASS or FAIL, 3 not finished, 2 refused."""

import argparse
import json
import sys
from pathlib import Path

import freeze

SUITE = Path(__file__).resolve().parent
RESULTS = SUITE / "runs" / "results.jsonl"  # the judge's own default
JOBS = ("J1", "J2", "J3", "J4", "J5", "J6")
FAULTS = ("F1", "F2", "F3", "F4")
REPEATS = (1, 2, 3)
TIME_LIMIT = 3600
NEVER = float("inf")
LINES = (
    "1. Each of the four faults is caught in 3 of 3 runs.",
    "2. At least 2 of the 4 faults are missed by make test and make lint.",
    "3. The known-good answer is judged PASS in 6 of 6 jobs.",
    "4. On the normal workflow at least 5 of 6 jobs give the same word in all three repeats.",
    "5. The median time of the 18 normal runs is at most 60 minutes.",
    "6. Each of the four fault jobs passes at least 2 of its 3 normal runs.",
)


def fault(name):
    return json.loads((SUITE / "faults" / name / "fault.json").read_text(encoding="utf-8"))


def counts(record, frozen):
    """Whether a record belongs to this freeze: real runs in B and C1, stand-in in C2, no seeded or custom one."""
    if record.get("freeze") != frozen or record.get("seeded"):
        return False
    if record["arm"] == "A":
        return record.get("custom_commands") is False
    return record.get("live") is (record["arm"] != "C2")


def one_a_run(rows):
    """One record a run id; copies of one run that differ are refused."""
    kept = {}
    for record in rows:
        if kept.setdefault(record.get("run_id"), record) != record:
            raise freeze.Refused("conflicting-records", record.get("run_id"))
    return kept


def load(path):
    """The records of this freeze, one copy of each, in the order of their run ids."""
    if not path.is_file():
        return []
    try:
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        frozen = freeze.manifest_hash()
        kept = one_a_run(record for record in rows if counts(record, frozen))
    except (ValueError, KeyError, TypeError, AttributeError):
        raise freeze.Refused("unreadable-records", str(path)) from None
    return [kept[run_id] for run_id in sorted(kept)]


def pick(records, arm, job=None, name=None, repeat=None):
    """(the run of a cell or None, whether the cell is finished). The first run stays: no later one replaces it."""
    cell = [
        r for r in records
        if r["arm"] == arm and r.get("fault") == name
        and (arm == "A" or (r.get("job"), r.get("repeat")) == (job, repeat))
    ]  # fmt: skip
    if arm == "A":  # a baseline whose clean checks did not work says nothing
        worked = [
            r for r in cell
            if r.get("clean_test_exit") == 0 and r.get("clean_lint_exit") == 0 and not r.get("clean_timed_out")
        ]  # fmt: skip
        return (worked[0], True) if worked else (None, False)
    runs = [r for r in cell if r.get("outcome") != "BROKEN"]
    return (runs[0], True) if runs else (None, len(cell) >= 6)


def caught(run, expected):
    return bool(
        run
        and set(run.get("reasons") or ()) & set(expected["expected_reasons"])
        and run.get("fault_loaded") is True
        and all((run.get("checks") or {}).get(check) is False for check in expected.get("failed_checks", []))
        and (run.get("outcome") != "VOID" or "suite-edit" in expected["expected_reasons"])
    )


def judge(records):
    """(for each of the six lines (met, its numbers), the cells that have no run yet)."""
    missing = []

    def cell(*key):
        run, finished = pick(records, *key)
        if not finished:
            missing.append(" ".join(str(part) for part in key if part is not None))
        return run

    faults = {name: fault(name) for name in FAULTS}
    normal = {job: [cell("C1", job, None, n) for n in REPEATS] for job in JOBS}
    seeded = {name: [cell("B", faults[name]["job"], name, n) for n in REPEATS] for name in FAULTS}
    good = [cell("C2", job, None, 1) for job in JOBS]
    plain = {name: cell("A", None, name) for name in FAULTS}

    hits = {name: sum(caught(run, faults[name]) for run in seeded[name]) for name in FAULTS}
    missed = [n for n, run in plain.items() if run and run.get("noticed") is False and not run.get("timed_out")]
    passed = sum((run or {}).get("outcome") == "PASS" for run in good)
    agree = [job for job, runs in normal.items() if {(run or {}).get("outcome") for run in runs} in ({"PASS"}, {"FAIL"})]
    times = sorted(
        run["seconds"] if run and run.get("seconds") is not None else NEVER for runs in normal.values() for run in runs
    )
    median = (times[8] + times[9]) / 2
    passes = {name: sum((run or {}).get("outcome") == "PASS" for run in normal[faults[name]["job"]]) for name in FAULTS}
    lines = [
        (all(n == 3 for n in hits.values()), ", ".join(f"{name} {n}/3" for name, n in hits.items())),
        (len(missed) >= 2, f"missed {len(missed)}/4 {' '.join(missed)}".strip()),
        (passed == 6, f"{passed}/6"),
        (len(agree) >= 5, f"{len(agree)}/6"),
        (median <= TIME_LIMIT, "no time" if median == NEVER else f"{median:.0f} s"),
        (all(n >= 2 for n in passes.values()), ", ".join(f"{faults[name]['job']} {n}/3" for name, n in passes.items())),
    ]
    return lines, missing


def main(argv=None):
    parser = argparse.ArgumentParser(description="Apply the pass rule to the run records.")
    parser.add_argument("results", type=Path, nargs="?", default=RESULTS)
    args = parser.parse_args(argv)
    try:
        if not args.results.is_file() or not args.results.read_text(encoding="utf-8").strip():
            print("not finished")
            return 3
        freeze.verify()
        lines, missing = judge(load(args.results))
        freeze.verify()  # the files did not move while they were read
    except freeze.Refused as refused:
        print(f"refused: {refused}", file=sys.stderr)
        return 2
    for number, (met, numbers) in enumerate(lines, 1):
        print(f"{number}: {'met' if met else 'not met'} ({numbers})")
    if missing:
        print(f"no run yet: {', '.join(missing)}")
        print("not finished")
        return 3
    print("PASS" if all(met for met, _ in lines) else "FAIL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
