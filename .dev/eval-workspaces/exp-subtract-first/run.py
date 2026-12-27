"""Commands of the "remove first" experiment (issue 1670). Only the commands `run` and `trial` start a model."""

from __future__ import annotations

import argparse
import collections
import contextlib
import csv
import functools
import json
import os
import secrets
import shutil
import signal
import sys
import tempfile
from pathlib import Path

import cases
import counter
import score
import size

from superclaude.cli.review.decide.eval.runner_env import (
    atomic_write,
    run_order,
    sha256_file,
    write_json_atomic,
)

ROLES = cases.ROLES
# PLAN.md, "Limits of the runner": set to True only once a sandbox holds those two seats, or on the owner's own words
UNCONFINED_SEATS_ALLOWED = False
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


def scored(command):
    """A scoring command: a file that is absent or holds what the scorer refuses gives one message and 2."""
    @functools.wraps(command)
    def guarded(folder: Path = HERE, **more) -> int:
        try:
            return command(folder, **more)
        except (OSError, ValueError) as err:
            print(f"error: {err}; nothing written", file=sys.stderr)
            return 2
    return guarded


def records(path: Path) -> list:
    """The result lines of a result file."""
    lines = []
    # only the newline ends a record: splitlines() would also cut at U+2028, U+2029 and U+0085 inside a text
    for n, text in enumerate(path.read_text().split("\n"), 1):
        try:
            lines += [json.loads(text)] if text.strip() else []
        except ValueError as err:
            raise ValueError(f"{path} line {n} is not JSON ({err})") from None
    return lines


def loaded(folder: Path) -> tuple[dict, list, dict]:
    """The plan values, the result lines and the case file of the experiment folder."""
    plan, lines = score.plan_values(folder / "PLAN.md"), records(folder / "results.jsonl")
    drawn = json.loads((folder / "frozen" / "cases.json").read_text())
    if not isinstance(drawn, dict):
        raise ValueError(f"{folder / 'frozen' / 'cases.json'} holds no object")
    return plan, lines, drawn


@scored
def verdict(folder: Path) -> int:
    """Print the counts, the four pass lines and the verdict of the recorded result lines. It writes nothing."""
    plan, lines, drawn = loaded(folder)
    rule = score.pass_rule(lines, plan, drawn)
    print("\n".join([
        f"planned {rule['planned']}, complete {rule['complete']}, left out {rule['left_out']}, open {rule['open']}",
        f"accepted: A {rule['accepted']['A']}, B {rule['accepted']['B']}; both-accepted pairs (n) {rule['n']}, "
        f"wins (w) {rule['w']}",
        *(f"{score.LINE_NAMES[key]}: {'met' if one['met'] else 'not met'} ({one['number']})"
          for key, one in rule["lines"].items()),
        *(["stop: PASS cannot be reached"] if rule["open"] and not score.reachable(lines, plan, drawn) else []),
        rule["why"], rule["verdict"]]))
    return 0


@scored
def write_report(folder: Path) -> int:
    """Write `results.md` from the recorded result lines and print its path and its last word."""
    plan, lines, drawn = loaded(folder)
    text = score.report(lines, plan, drawn)
    atomic_write(folder / "results.md", text)
    print(f"{folder / 'results.md'}: {text.splitlines()[-1]}")
    return 0


@scored
def chances(folder: Path, runs: int = 200_000) -> int:
    """Print how often the pass rule passes a truly better and a truly equal side B. It writes nothing."""
    if runs < 1:
        raise ValueError("--runs must be at least 1")
    try:
        got = score.simulate(score.plan_values(folder / "PLAN.md"), runs)
    except OverflowError as err:  # a finite scenario value can still be beyond what the simulation computes
        raise ValueError(f"a scenario value is too large to simulate ({err})") from None
    print("\n".join([
        *(f"A truly {kind} side B passes in {got[kind]['independent']:.1%} of the runs when the pairs are independent, "
          f"in {got[kind]['linked']:.1%} when the two pairs of a case are linked." for kind in ("better", "equal")),
        f"runs {got['runs']}, seed {got['seed']}",
        "Scenario values (assumed, not measured): " + ", ".join(f"{k} {v}" for k, v in got["scenarios"].items()),
        "Limits: the figures hold only for the assumed values; left-out pairs and the stop are not simulated. "
        + score.NOT_INDEPENDENT]))
    return 0


def tidy(work: Path) -> None:
    """Remove the entries of the work folder that the runner made: those named `xsf-...`, and no other."""
    for entry in work.glob("xsf-*"):
        shutil.rmtree(entry) if entry.is_dir() and not entry.is_symlink() else entry.unlink()


@contextlib.contextmanager
def working(work: Path | None):
    """The work folder of one start of `run` or `trial`, for one process at a time: its `xsf-` entries are
    removed at the start and at the end, also after an error, an interruption or a terminate signal."""
    named = work or Path(tempfile.gettempdir()) / "exp-subtract-first-work"
    work = named.resolve()
    root, home = cases.ROOT.resolve(), Path.home().resolve()
    if root in (work, *work.parents) or work in (home, *root.parents, *home.parents):
        raise ValueError(f"the work folder {work} lies inside this checkout, or is or contains it or the home folder")
    if named.is_symlink():  # asked of the name as given: resolve() has already followed the link
        raise ValueError(f"the work folder {named} is a link; name the folder itself with --work")
    work.mkdir(parents=True, exist_ok=True, mode=0o700)
    made = work.stat()  # the default name lies in the shared temporary folder, where any user can make it first
    if work.is_symlink() or made.st_uid != os.getuid() or made.st_mode & 0o022:  # also a link made just now
        raise ValueError(f"the work folder {work} belongs to another user or others may write to it; name your own with --work")
    work.chmod(0o700)
    lock = work / "xsf-run.lock"
    owner = lock.read_text().strip() if lock.is_file() else ""
    if owner.isdigit():
        try:
            os.kill(int(owner), 0)
        except ProcessLookupError:
            pass
        except PermissionError:
            owner = "alive"  # a process of another user
        else:
            owner = "alive"
    if owner == "alive":
        raise ValueError(f"one run at a time: the process named in {lock} is alive")
    tidy(work)
    lock.write_text(str(os.getpid()))  # shortcut: check and write are two steps, two starts in the same instant both pass
    before = signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    try:
        yield work
    finally:
        signal.signal(signal.SIGTERM, before)
        tidy(work)


@scored
def run_cases(folder: Path, pilot: bool = False, work: Path | None = None, judge=None) -> int:
    """Make every planned run that is not finished, held or left out, in the drawn order. A finished run is held
    under `private/held/` until `judge` (part 06) turns it into a valid line; 3 when a side broke twice."""
    import sides  # here, because sides imports this module

    kind, target = ("pilot", folder / "pilot.jsonl") if pilot else ("scored", folder / "results.jsonl")
    manifest = folder / "frozen/manifest.json"
    freeze = SEED if pilot else json.loads(manifest.read_text()).get("overall") if manifest.is_file() else None
    if not (isinstance(freeze, str) and freeze):
        raise ValueError(f"the scored run needs the freeze of part 07 ({manifest} with a text under overall)")
    plan, drawn = score.plan_values(folder / "PLAN.md"), json.loads((folder / "frozen/cases.json").read_text())
    planned = score.planned_cases(drawn, pilot=pilot)
    absent = [str(p) for p in (folder / "frozen/goals" / f"{c.replace('/', '--')}.md" for c in planned) if not p.is_file()]
    if absent:
        raise ValueError("side B needs the goal file of every planned case; absent: " + ", ".join(absent))
    snapshots = json.loads((folder / "frozen/snapshots.json").read_text())
    held_dir, codes = folder / "private/held" / kind, folder / "private/codes.json"

    def key(one: dict) -> tuple:
        return one.get("case"), one.get("side"), one.get("repeat")

    def held() -> dict:
        return {p.stem: json.loads(p.read_text()) for p in sorted(held_dir.glob("*.json"))}

    def waiting(keys=None) -> dict:
        """The held records that count: of this freeze text and of a planned case, without a line, by code."""
        return {code: one for code, one in held().items() if one.get("freeze") == freeze and "line" not in one
                and one.get("case") in planned and (keys is None or key(one) in keys)}

    def live() -> list:
        return [x for x in (records(target) if target.exists() else []) if not x.get("superseded")]

    def append(line: dict) -> None:
        old = target.read_text() if target.exists() else ""  # the lines that exist are kept byte for byte
        atomic_write(target, old + ("" if old.endswith("\n") or not old else "\n") + json.dumps(line) + "\n")

    judging: list = []

    def judged(keys=None) -> None:
        wanted = dict(sorted(waiting(keys).items(), key=lambda item: (*key(item[1])[::2], item[1]["side"])))
        if judge is None or not wanted or (keys and len(wanted) < len(keys)):
            return
        given = [{k: v for k, v in one.items() if k != "freeze"} for one in wanted.values()]
        judging.append(1)  # stays set when the judging itself is stopped: the exit path does not start it again
        for (code, one), line in zip(wanted.items(), judge(given), strict=True):
            write_json_atomic(held_dir / f"{code}.json", {**one, "line": line})  # the mark first, then the line
            append(line)
        judging.clear()

    with working(work) as place:
        present = [{k: v for k, v in x.items() if k != "superseded"} for x in (records(target) if target.exists() else [])]
        for one in held().values():  # a stop between the mark and the append is made good
            if one.get("freeze") == freeze and "line" in one and one["line"] not in present:
                append(one["line"])
        try:
            for repeat in (1, 2):
                for case_id, side in run_order(freeze, repeat, planned, ["A", "B"]):
                    me, name = (case_id, side, repeat), f"{case_id} repeat {repeat} side {side}"
                    while True:
                        lines = live()
                        broke = collections.Counter(key(x) for x in lines if x.get("state") == "broken")
                        why = ("it has a valid line" if any(key(x) == me and x.get("state") == "valid" for x in lines)
                               else "it has a held record" if waiting({me})
                               else "it broke twice" if broke[me] >= 2
                               else "the other side of its pair broke twice" if max(broke[(case_id, s, repeat)] for s in "AB") >= 2
                               else "")
                        if why:
                            print(f"skipped: {name}: {why}")
                            break
                        code = secrets.token_hex(8)
                        write_json_atomic(codes, {**(json.loads(codes.read_text()) if codes.exists() else {}),
                                                  code: {"case": case_id, "side": side, "repeat": repeat}})
                        case = {"id": case_id, "snapshots": snapshots[case_id],
                                "inputs": cases.inputs(drawn["cases"][case_id], cases.ROOT)}
                        record = sides.run_side(case, side, repeat, plan, folder, place, code)
                        if record["state"] != "broken":
                            write_json_atomic(held_dir / f"{code}.json", {**record, "freeze": freeze})
                            print(f"ran: {name}")
                            break
                        append(record)
                        print(f"broken: {name}: {record['reason']}")
                        if broke[me]:
                            print(f"paused: {name} broke twice; the pair is left out")
                            return 3
                    judged({(case_id, s, repeat) for s in "AB"})
        finally:  # however the run ends (pause, error, interruption), every finished side still held is judged
            judging or judged()
        other = sum(one.get("freeze") != freeze for one in held().values())
        print(f"valid lines {sum(x.get('state') == 'valid' for x in live())}, held records waiting {len(waiting())}, "
              f"held records of another freeze text {other}")
    return 0


@scored
def trial(folder: Path, ids: list[str] | None = None, work: Path | None = None) -> int:
    """Make one short call per model id (default: the different ids of the seats) and write what answered to
    `private/trial.json`. 0 when every id was served by itself with the four token kinds of a result record;
    an id that fails is reported, and no other id is tried in its place."""
    import sides  # here, because sides imports this module

    seats = sides.seats(score.plan_values(folder / "PLAN.md"))["seats"]
    order = ("helper", "adviser_a", "adviser_b", "executor", "reviewer", "judge")
    entries, failed = [], 0
    with working(work) as place:
        for n, model in enumerate(ids or dict.fromkeys(seats[seat] for seat in order), 1):
            cwd = place / f"xsf-trial-{n}"
            cwd.mkdir()
            got = sides.call_model(role="trial", model=model, prompt="Reply with the one word: ready", tools="",
                                   limits={"turns": 1, "seconds": 120}, cwd=cwd, scratch=place / f"xsf-trial-{n}-call",
                                   keep=folder / "private/trial" / f"{n}.jsonl")
            keys = ("broken",) if got["broken"] else ("served", "tokens", "partial", "seconds", "models", "timed")
            entries.append({"requested": model, **{key: got[key] for key in keys}})
            good = not got["broken"] and got["served"] == model and bool(got["tokens"]) and not got["partial"]
            failed += not good
            print(f"{model}: " + ("served by itself, four token kinds" if good else "not confirmed: "
                                  + (": ".join(got["broken"]) if got["broken"] else f"served {got['served']}, tokens "
                                     f"{'partial' if got['partial'] else 'reported' if got['tokens'] else 'absent'}")))
    write_json_atomic(folder / "private/trial.json", entries)
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    one = commands.add_parser("prepare", help="count the eligible cases, draw the order, write frozen/cases.json")
    one.add_argument("--snapshot-list", type=Path, help=f"list of protected snapshot ids (default: {LIST})")
    two = commands.add_parser("save", help="save the snapshot archives, write frozen/snapshots.json")
    two.add_argument("--case", action="append", help="also save this case id (a reserve that replaces a case)")
    commands.add_parser("counts", help="print added lines and earlier same-place fixes of the past cases; writes nothing")
    commands.add_parser("score", help="print the four pass lines and the verdict of results.jsonl; writes nothing")
    commands.add_parser("report", help="write results.md from results.jsonl")
    odds = commands.add_parser("chances", help="print how often the pass rule passes a better and an equal side B")
    odds.add_argument("--runs", type=int, default=200_000, help="simulated runs per figure (default: 200000)")
    go = commands.add_parser("run", help="make the planned runs that are not finished or held (starts models); restartable")
    go.add_argument("--pilot", action="store_true", help="run the pilot cases into pilot.jsonl (default: the scored cases)")
    probe = commands.add_parser("trial", help="make one short call per model id (starts models), write private/trial.json")
    probe.add_argument("--id", action="append", help="try this model id (may be given several times; default: the ids of the seats)")
    for one in (go, probe):
        one.add_argument("--work", type=Path, help="work folder outside this checkout (default: exp-subtract-first-work in the temporary folder)")
    args = parser.parse_args(argv)
    if args.command == "run":
        if not UNCONFINED_SEATS_ALLOWED:
            print("error: run is refused: the executor and fixer seats have no sandbox (PLAN.md, Limits of the runner); "
                  "nothing started", file=sys.stderr)
            return 2
        return run_cases(pilot=args.pilot, work=args.work)
    if args.command == "trial":
        return trial(ids=args.id, work=args.work)
    if args.command in ("score", "report"):
        return verdict() if args.command == "score" else write_report()
    if args.command == "chances":
        return chances(runs=args.runs)
    if args.command == "counts":
        return counts()
    if args.command == "save":
        return save(extra=args.case)
    return prepare(snapshot_list=args.snapshot_list)


if __name__ == "__main__":
    sys.exit(main())
