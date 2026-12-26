"""Commands of the "remove first" experiment (issue 1670). No command here calls a model."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import cases

from superclaude.cli.review.decide.eval.runner_env import (
    atomic_write,
    sha256_file,
    write_json_atomic,
)

ROLES = cases.ROLES
HERE = Path(__file__).resolve().parent
SEED = "exp-subtract-first"
LIST = ".dev/issues/1670/worker-spec/snapshot-list.tsv"


def prepare(root: Path = cases.ROOT, frozen: Path = HERE / "frozen", snapshot_list: Path | None = None) -> int:
    """Count the eligible past cases, draw their order and write `frozen/cases.json`."""
    copy = frozen / "snapshot-list.tsv"
    source = snapshot_list or (root / LIST if (root / LIST).exists() else copy)
    if not source.exists():
        print(f"error: no snapshot list to read ({root / LIST}, or its copy {copy}); nothing written", file=sys.stderr)
        return 2
    text = source.read_text()
    listed = {(r["package"], r["task"]): r for r in csv.DictReader(text.splitlines(), delimiter="\t")}
    rows = cases.eligible(cases.census(root))
    keep, left_out = [], []
    for r in rows:
        entry = listed.get((r["pkg"], r["task"]))
        if entry and all(entry[f"{role}_tree"] == r[role] for role in ROLES):
            keep.append(r)
            continue
        reason = "not on the snapshot list" if not entry else "differs from the snapshot list: " + ", ".join(
            f"{role} is {r[role]}, the list has {entry[f'{role}_tree']}"
            for role in ROLES if entry[f"{role}_tree"] != r[role])
        left_out.append({"case": f"{r['pkg']}/T{r['task']}", "reason": reason})
        print(f"left out: {left_out[-1]['case']}: {reason}")
    try:
        drawn = cases.draw(keep, SEED)
    except ValueError as err:
        print(f"eligible cases: {len(rows)} before the cap, {len(left_out)} left out; {err}; nothing written")
        return 1
    by_id = {f"{r['pkg']}/T{r['task']}": r for r in keep}
    print(f"eligible cases: {len(rows)} before the cap, {len(drawn['order'])} after the cap")
    write_json_atomic(frozen / "cases.json", {
        "seed": SEED, "eligible_before_cap": len(rows), "eligible_after_cap": len(drawn["order"]),
        "scored": drawn["scored"], "pilot": drawn["pilot"], "reserve": drawn["reserve"], "replaced": [],
        "left_out": left_out,
        "cases": {i: {"package": by_id[i]["pkg"], "task": by_id[i]["task"], **{k: by_id[i][k] for k in ROLES}}
                  for i in drawn["order"]},
    })
    if source != copy:
        atomic_write(copy, text)
    return 0


def save(root: Path = cases.ROOT, frozen: Path = HERE / "frozen", private: Path = HERE / "private",
         extra: list[str] | None = None) -> int:
    """Save the archives of the scored and pilot cases (and of `extra`) and write `frozen/snapshots.json`."""
    data = json.loads((frozen / "cases.json").read_text())
    target = frozen / "snapshots.json"

    def on_disk(entry: dict) -> bool:
        path = private / "archives" / f"{entry['tree']}.pack"
        return path.exists() and sha256_file(path) == entry["sha256"]

    old = json.loads(target.read_text()) if target.exists() else {}
    done = {case_id: roles for case_id, roles in old.items() if all(on_disk(e) for e in roles.values())}
    saved, failed = set(), 0
    for case_id in [*data["scored"], *data["pilot"], *(extra or [])]:
        try:
            if case_id not in data["cases"]:
                raise ValueError(f"no case {case_id} in {frozen / 'cases.json'}")
            try:
                done[case_id] = cases.save(data["cases"][case_id], private, root)
            except ValueError as err:
                # a damaged archive was removed by that call: the second call packs and proves it again
                print(f"saving {case_id} once more after: {err}")
                done[case_id] = cases.save(data["cases"][case_id], private, root)
            saved.add(case_id)
        except ValueError as err:
            failed += 1
            print(f"not saved: {case_id}: {err}")
    write_json_atomic(target, done)
    sizes = {e["tree"]: e["size"] for roles in done.values() for e in roles.values()}
    print(f"{len(saved)} cases saved, {len(done)} cases in snapshots.json, {len(sizes)} archive files, "
          f"{sum(sizes.values())} bytes in total")
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    one = commands.add_parser("prepare", help="count the eligible cases, draw the order, write frozen/cases.json")
    one.add_argument("--snapshot-list", type=Path, help=f"list of protected snapshot ids (default: {LIST})")
    two = commands.add_parser("save", help="save the snapshot archives, write frozen/snapshots.json")
    two.add_argument("--case", action="append", help="also save this case id (a reserve that replaces a case)")
    args = parser.parse_args(argv)
    if args.command == "save":
        return save(extra=args.case)
    return prepare(snapshot_list=args.snapshot_list)


if __name__ == "__main__":
    sys.exit(main())
