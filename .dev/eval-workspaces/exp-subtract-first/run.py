"""Commands of the "remove first" experiment (issue 1670). Only the commands `run` and `trial` start a model."""

from __future__ import annotations

import argparse
import collections
import contextlib
import csv
import fcntl
import functools
import json
import os
import re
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
    import freeze  # here, because freeze imports this module

    freeze.tie(folder)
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
    import freeze  # here, because freeze imports this module

    before = freeze.tie(folder)
    plan, lines, drawn = loaded(folder)
    *head, last = score.report(lines, plan, drawn).rstrip("\n").split("\n")
    hashes = [f"Freeze hash recorded before the run: {before or 'none, no result line yet'}",
              f"Freeze hash computed now: {freeze.require(folder)}", ""]
    text = "\n".join([*head, *hashes, last]) + "\n"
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


def cannot(role: str, code: int, seen: dict | None, tree: Path, changed: list[str]) -> str:
    """Why this snapshot of a case cannot run; the empty text when it can, failing tests included."""
    if code == 124 or seen is None:
        return "time limit" if code == 124 else "no result"
    if (tree / "src/superclaude").is_dir() and not str(seen["package"]).startswith("/work/"):
        return f"another copy of the package was imported: {seen['package']}"
    for error in seen["errors"]:
        absent = re.search(r"No module named '?([\w.]*\w)", error)
        name = re.search(r"cannot import name '(\w+)' from (?:partially initialized module )?'([\w.]+)'", error)
        attribute = re.search(r"module '([\w.]+)' has no attribute '(\w+)'", error)
        # on the other two snapshots, a module or name the task itself adds is expected to be missing
        files = []
        if absent:
            module = "/" + absent[1].replace(".", "/")
            files = [module + ".py", module + "/"]
        elif name or attribute:
            where, what = (name[2], name[1]) if name else (attribute[1], attribute[2])
            module = "/" + where.replace(".", "/")
            files = [module + ".py", module + "/__init__.py", f"{module}/{what}.py", f"{module}/{what}/"]
        own = any(file in "/" + path for file in files for path in changed)
        if role == "accepted" or not own:
            return f"collection error: {error[-300:]}"
    return "no test ran" if role == "accepted" and not seen["tests"] else ""


@scored
def check_env(folder: Path = HERE, work: Path | None = None) -> int:
    """Run the old tests of every planned case on its accepted, failed and start snapshot, confined and with no
    model, and write `frozen/check-env.json` (NFR-3)."""
    drawn = json.loads((folder / "frozen/cases.json").read_text())
    snapshots = json.loads((folder / "frozen/snapshots.json").read_text())
    rows = []

    def export(case: str, role: str, dest: Path) -> Path:
        tree = snapshots[case][role]["tree"]
        return cases.export(folder / "private/archives" / f"{tree}.pack", tree, dest)

    with working(work) as place:
        for n, case in enumerate(score.planned_cases(drawn) + score.planned_cases(drawn, pilot=True)):
            at = place / f"xsf-env-{n}"
            source = export(case, "accepted", at / "source")  # read from, never run in
            start = snapshots[case]["start"]["tree"]
            pack = folder / "private/archives" / f"{start}.pack"
            if cases.git(source, "index-pack", "--stdin", data=pack.read_bytes()).returncode:
                raise ValueError(f"the start archive of {case} cannot be loaded")
            changed = cases.git(source, "diff", "--no-renames", "--name-only", "--diff-filter=AM", "-z", start,
                                snapshots[case]["accepted"]["tree"]).stdout.decode().split("\0")
            old = [x for x in changed if x.startswith("tests/") or x.endswith(".py") and Path(x).name.startswith("test_")]
            names = [x for x in old if Path(x).name.startswith("test_") and x.endswith(".py")]
            for role in ("accepted", "failed", "start"):
                try:
                    tree = export(case, role, at / role)
                    for name in old:
                        score.place(tree, name, score.take(source, name))
                    if not names:
                        raise ValueError("the case has no old test file")
                    why = cannot(role, *score.run_tests(tree, names, at / f"{role}-checks"), tree, changed)
                except RuntimeError as err:  # no container: nothing is run and nothing is written
                    print(f"error: {err}", file=sys.stderr)
                    return 2
                except ValueError as err:
                    why = str(err)
                rows.append({"case": case, "snapshot": role, "ok": not why, "reason": why})
                if why:
                    print(f"cannot run: {case} on {role}: {why}")
    write_json_atomic(folder / "frozen/check-env.json", rows)
    return 0 if all(row["ok"] for row in rows) else 1


def unlink_leaf(tree: Path, name: str | Path) -> None:
    """Remove a link of the start tree at `name` itself, never its target; a linked folder on the way is refused."""
    at = score.unlinked(tree, Path(name).parent) / Path(name).name
    if at.is_symlink():
        at.unlink()


def judge_held(folder: Path = HERE, scored: bool = False):
    """What `run_cases` takes as `judge`: held records in, result lines out, each judged on its rebuilt tree."""
    def judge(given: list[dict]) -> list[dict]:
        check = None
        if scored:  # ahead of every judge try: the files are still those of the freeze this batch started under
            import freeze  # here, because freeze imports this module

            check = functools.partial(freeze.require, folder, freeze.require(folder))
        drawn = json.loads((folder / "frozen/cases.json").read_text())
        snapshots = json.loads((folder / "frozen/snapshots.json").read_text())
        plan = sides.seats(score.plan_values(folder / "PLAN.md"))
        lines = []
        for one in given:
            code = one.pop("code")
            if one.get("accepted") is False:  # a limit, a refused ruling, a dispute: it stays not accepted
                lines.append(one)
                continue
            case_id, saved = one["case"], folder / "private/runs" / code
            start = snapshots[case_id]["start"]["tree"]
            case = {"id": case_id, "folder": folder, "start": (folder / "private/archives" / f"{start}.pack", start),
                    "inputs": cases.inputs(drawn["cases"][case_id], cases.ROOT)}
            with tempfile.TemporaryDirectory(prefix="xsf-judged-") as temp:
                tree = cases.export(*case["start"], Path(temp) / "tree")
                for name in json.loads((saved / "deleted.json").read_text()):
                    unlink_leaf(tree, name)
                    score.drop(tree, name)
                    for parent in Path(name).parents[:-1]:  # an emptied folder goes, so a file can take its place
                        try:
                            (tree / parent).rmdir()
                        except OSError:
                            break
                for path in sorted((saved / "final").rglob("*")):
                    name = path.relative_to(saved / "final")
                    if path.is_symlink():  # a link stays a link; it is made, never followed
                        at = score.unlinked(tree, name.parent) / name.name
                        at.parent.mkdir(parents=True, exist_ok=True)
                        at.unlink(missing_ok=True)
                        os.symlink(os.readlink(path), at)
                    elif path.is_file():
                        unlink_leaf(tree, name)
                        score.place(tree, name, path.read_bytes())
                        (tree / name).chmod(path.stat().st_mode & 0o777)
                checks = score.hidden_checks(tree, folder / "frozen/checks" / case_id.replace("/", "--"))
                verdict = score.judge(code, tree, case, plan, check)
            line = {**one, "checks": checks, "judge": verdict}
            lines.append({**line, "accepted": score.accepted(line)})
        return lines

    import sides  # here, because sides imports this module

    return judge


# the one place of the coordinator's word and of the record: the package of part 06, also after it is archived
PACKAGE, CALL_CAP, MISSES_MAX = "TASK-WF-part06Source-20261227-110147", 152, 2


def trial_folder() -> Path:
    tasks = cases.ROOT / ".dev/tasks"
    home = tasks / "done" / PACKAGE
    return (home if home.is_dir() else tasks / "to-do" / PACKAGE) / "artifacts"


@scored
def judge_trial(folder: Path = HERE, pilot: bool = False, artifacts: Path | None = None) -> int:
    """The judge grades the accepted and the failed result of every planned case (specification section 10). Starts
    only on the coordinator's word, saves each call before it starts and each grade as it arrives."""
    import sides  # here, because sides imports this module

    artifacts = artifacts or trial_folder()
    word, record = artifacts / "judge-trial-word.md", artifacts / "judge-trial.md"
    if not (word.is_file() and word.read_text().strip()):
        print(f"error: the trial waits for the coordinator's word in {word}; nothing started", file=sys.stderr)
        return 2
    drawn = json.loads((folder / "frozen/cases.json").read_text())
    snapshots = json.loads((folder / "frozen/snapshots.json").read_text())
    planned = score.planned_cases(drawn, pilot=True)
    planned = planned if pilot else score.planned_cases(drawn) + planned
    passed = collections.Counter(row["case"] for row in json.loads((folder / "frozen/check-env.json").read_text())
                                 if row["ok"])
    if unchecked := [case for case in planned if passed[case] != 3]:
        print(f"error: check-env did not pass {', '.join(unchecked)}; nothing started", file=sys.stderr)
        return 2
    plan = sides.seats(score.plan_values(folder / "PLAN.md"))
    prompt, kind = sha256_file(folder / "prompts/judge.md"), "pilot" if pilot else "full"

    def events(name: str) -> list[dict]:
        lines = record.read_text().splitlines() if record.exists() else []
        return [one for one in (json.loads(x) for x in lines if x.startswith("{")) if one["event"] == name]

    def note(text: str) -> None:
        old = record.read_text() if record.exists() else "# Judge trial record\n\n"
        atomic_write(record, old + text + "\n")

    def mine() -> dict:
        return {(g["case"], g["role"], g["tree"]): g for g in events("grade")
                if (g["prompt"], g["kind"]) == (prompt, kind)}

    def before(case: str, role: str) -> None:
        if len(events("call")) >= CALL_CAP:
            raise RuntimeError(f"{CALL_CAP} judge calls are on the record; no further call")
        note(json.dumps({"event": "call", "case": case, "role": role, "kind": kind}))

    lock = (artifacts / "judge-trial.lock").open("w")  # held until this function returns or the process ends
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("error: one judge trial at a time; nothing started", file=sys.stderr)
        return 2
    for case in planned:
        for role in ("accepted", "failed"):
            tree = snapshots[case][role]["tree"]
            if (case, role, tree) in mine():
                continue
            start = snapshots[case]["start"]["tree"]
            held = {"id": case, "folder": folder, "start": (folder / "private/archives" / f"{start}.pack", start),
                    "inputs": cases.inputs(drawn["cases"][case], cases.ROOT)}
            with tempfile.TemporaryDirectory(prefix="xsf-trial-") as temp:
                result = cases.export(folder / "private/archives" / f"{tree}.pack", tree, Path(temp) / role)
                try:
                    got = score.judge(secrets.token_hex(8), result, held, plan,
                                      before=functools.partial(before, case, role))
                except RuntimeError as err:
                    print(f"error: {case} {role}: {err}", file=sys.stderr)
                    return 1
            miss = bool(got["findings"]) == (role == "accepted")
            note(json.dumps({"event": "grade", "case": case, "role": role, "tree": tree, "kind": kind, "prompt": prompt,
                             "miss": miss, "served": got["served"], "findings": got["findings"]}))
    # every grade of this prompt and kind counts, a replaced case's too: a replacement does not erase a miss
    misses = sum(g["miss"] for g in mine().values())
    note(f"\n{kind} run: grades: {len(mine())}, misses: {misses}, calls so far: {len(events('call'))}")
    print(f"{kind} run: grades: {len(mine())}, misses: {misses}")
    return 0 if misses <= MISSES_MAX else 1


@scored
def run_cases(folder: Path, pilot: bool = False, work: Path | None = None, judge=None) -> int:
    """Make every planned run that is not finished, held or left out, in the drawn order. A finished run is held
    under `private/held/` until `judge` (part 06) turns it into a valid line; 3 when a side broke twice."""
    import freeze as lock  # here, because freeze and sides import this module
    import sides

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

    def sound() -> None:  # a scored call starts only while the files are the frozen ones
        if not pilot:
            lock.require(folder, freeze)

    def judged(keys=None) -> None:
        wanted = dict(sorted(waiting(keys).items(), key=lambda item: (*key(item[1])[::2], item[1]["side"])))
        if judge is None or not wanted or (keys and len(wanted) < len(keys)):
            return
        # the judge needs each record's code to find its saved files; it never stands in a result line
        given = [{**{k: v for k, v in one.items() if k != "freeze"}, "code": code} for code, one in wanted.items()]
        sound()
        judging.append(1)  # stays set when the judging itself is stopped: the exit path does not start it again
        results = judge(given)
        sound()  # results judged while a file changed are not written
        for (code, one), line in zip(wanted.items(), results, strict=True):
            write_json_atomic(held_dir / f"{code}.json", {**one, "line": line})  # the mark first, then the line
            append(line)
        judging.clear()

    with working(work) as place:
        if not pilot:
            lock.tie(folder, write=True)
        present = [{k: v for k, v in x.items() if k != "superseded"} for x in (records(target) if target.exists() else [])]
        for one in held().values():  # a stop between the mark and the append is made good
            if one.get("freeze") == freeze and "line" in one and one["line"] not in present:
                append(one["line"])
        try:
            for repeat in (1, 2):
                for case_id, side in run_order(freeze, repeat, planned, ["A", "B"]):
                    me, name = (case_id, side, repeat), f"{case_id} repeat {repeat} side {side}"
                    while True:
                        if not pilot and not score.reachable(live(), plan, drawn):
                            print("stopped: PASS is out of reach; no further side is started")
                            return 0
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
                        sound()
                        record = sides.run_side(case, side, repeat, plan, folder, place, code)
                        sound()  # a side that ran while a file changed is not kept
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
            sound()  # once more after the last call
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
    env = commands.add_parser("check-env", help="run the old tests of every planned case, confined; starts no model")
    env.add_argument("--work", type=Path, help="work folder outside this checkout (default as for run)")
    graded = commands.add_parser("judge-trial", help="the judge grades the old results (starts models), on the word file")
    graded.add_argument("--pilot", action="store_true", help="grade the two pilot cases only")
    commands.add_parser("freeze", help="write frozen/manifest.json, the hashes of every input; starts no model")
    commands.add_parser("verify", help="say what differs from frozen/manifest.json; writes nothing, starts no model")
    commands.add_parser("estimate", help="print what the scored run costs, from pilot.jsonl; writes nothing")
    args = parser.parse_args(argv)
    if args.command == "run":
        if not UNCONFINED_SEATS_ALLOWED:
            print("error: run is refused: the executor and fixer seats have no sandbox (PLAN.md, Limits of the runner); "
                  "nothing started", file=sys.stderr)
            return 2
        return run_cases(pilot=args.pilot, work=args.work, judge=judge_held(scored=not args.pilot))
    if args.command == "judge-trial":
        return judge_trial(pilot=args.pilot)
    if args.command == "check-env":
        return check_env(work=args.work)
    if args.command == "trial":
        return trial(ids=args.id, work=args.work)
    if args.command in ("freeze", "verify", "estimate"):
        import freeze  # here, because freeze imports this module's neighbours and is imported by it

        return {"freeze": freeze.freeze, "verify": freeze.check, "estimate": freeze.estimate}[args.command](HERE)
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
