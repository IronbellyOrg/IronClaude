"""Commands of the "remove first" experiment (issue 1670). No command here calls a model."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import cases
import counter
import size

from superclaude.cli.review.decide.eval.runner_env import (
    atomic_write,
    sha256_file,
    write_json_atomic,
)

ROLES = cases.ROLES
HERE = Path(__file__).resolve().parent
SEED = "exp-subtract-first"
LIST = ".dev/issues/1670/worker-spec/snapshot-list.tsv"
UNKNOWN = counter.UNKNOWN
# records the building run of a past case wrote itself: not work the task delivered, so not counted as added lines
PAST = (".dev/tasks/*/*/progress.md", ".dev/tasks/*/*/artifacts/retries/**", ".dev/tasks/*/*/artifacts/diffs/**",
        ".dev/tasks/*/*/artifacts/review-diffs/**", ".dev/tasks/*/*/artifacts/superseded-prompts/**",
        ".dev/tasks/*/*/artifacts/codegraph.md", ".dev/decisions/**")
COLUMNS = ("case", "drawn", "after the failed second attempt", "accepted version", "same place", "due",
           "past third", "file only", "note")
LIMIT = ("Limit: earlier fixes are only those recorded in review-1.md and the second-round repair files, so an edit "
         "with no repair file is not counted, and the next fix is read from review-2.md, not from the third "
         "attempt's brief.")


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


def counts(root: Path = cases.ROOT, frozen: Path = HERE / "frozen") -> int:
    """Print, for every listed past case, the lines it added and the earlier fixes to the same place."""
    listed, drawn = frozen / "snapshot-list.tsv", frozen / "cases.json"
    absent = [str(path) for path in (listed, drawn) if not path.is_file()]
    rows = [] if absent else [line.split("\t") for line in listed.read_text().splitlines()[1:]]
    if absent or any(len(row) != 5 for row in rows):
        fault = f"{' and '.join(absent)} absent" if absent else f"a line of {listed} does not have five fields"
        print(f"error: {fault}; no table printed", file=sys.stderr)
        return 2
    marked = json.loads(drawn.read_text())["cases"]
    types = cases.kinds(root, [tree for row in rows for tree in row[2:]])

    def added(start: str | None, final: str | None) -> str:
        if not (start and final):
            return "missing"
        got = size.added_between(root, start, final, list(PAST))
        return f"{got['total']} ({got['code']}/{got['tests']})"

    out, dues = ["\t".join(COLUMNS)], {True: [], False: []}
    for package, task, *ids in rows:
        trees = [tree if types.get(tree) == "tree" else None for tree in ids]
        why = [f"{role} snapshot {'none' if tree == 'none' else 'missing'}"
               for role, tree, ok in zip(ROLES, ids, trees, strict=True) if not ok]
        homes = [root / ".dev/tasks" / where / package for where in ("done", "to-do", "archive")]
        tail = f"artifacts/retries/T{task}"
        # a package moved to another task folder can leave an empty folder behind: the one with a review file wins
        home = (next((p for p in homes if any((p / tail).glob("review-*.md"))), None)
                or next((p for p in homes if p.is_dir()), None))
        folder = (home or homes[0]) / tail
        # the replayed third attempt saw only the first review and the repairs of the second round
        repairs = sorted((p for p in folder.glob("repair-2-*.md") if p.stem[9:].isdigit()), key=lambda p: int(p.stem[9:]))
        sent, second = [folder / "review-1.md", *repairs], folder / "review-2.md"
        why += [f"{p.name} missing" for p in (sent[0], second) if not p.is_file()] if home else ["no review folder"]
        cells = {}
        for family in (True, False):
            got, coming = counter.same_place(sent, trees, family), counter.next_fix(second, sent, family)
            if UNKNOWN in got.values():
                cells[family] = [UNKNOWN] * 3
                continue
            due = UNKNOWN if coming == UNKNOWN else len(set(counter.due(got)) & coming)
            cells[family] = [max(got.values(), default=0), due, sum(n >= 3 for n in got.values())]
            dues[family].append(due)
        # each unknown gets its own reason: a cause named above does not hide a second one
        if cells[True][0] == UNKNOWN and all(trees) and sent[0].is_file():
            why.append("finding without family=" if cells[False][0] != UNKNOWN else "finding without a usable at=")
        if second.is_file() and any(c[0] != UNKNOWN and c[1] == UNKNOWN for c in cells.values()):
            why.append("the next fix cannot be read from review-2.md")
        case_id, only = f"{package}/T{task}", cells[False]
        out.append("\t".join(map(str, [
            case_id, "drawn" if case_id in marked else "-", added(trees[0], trees[1]), added(trees[0], trees[2]),
            *cells[True], UNKNOWN if only[0] == UNKNOWN else f"{only[0]}/{only[1]}", ", ".join(why)])))

    def tally(known: list) -> str:
        return f"known in {len(known)}, due in {sum(d != UNKNOWN and d >= 1 for d in known)} of them"

    print("\n".join([*out, f"{len(rows)} rows; same place {tally(dues[True])}; file only: {tally(dues[False])}.", LIMIT]))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    one = commands.add_parser("prepare", help="count the eligible cases, draw the order, write frozen/cases.json")
    one.add_argument("--snapshot-list", type=Path, help=f"list of protected snapshot ids (default: {LIST})")
    two = commands.add_parser("save", help="save the snapshot archives, write frozen/snapshots.json")
    two.add_argument("--case", action="append", help="also save this case id (a reserve that replaces a case)")
    commands.add_parser("counts", help="print added lines and earlier same-place fixes of the past cases; writes nothing")
    args = parser.parse_args(argv)
    if args.command == "counts":
        return counts()
    if args.command == "save":
        return save(extra=args.case)
    return prepare(snapshot_list=args.snapshot_list)


if __name__ == "__main__":
    sys.exit(main())
