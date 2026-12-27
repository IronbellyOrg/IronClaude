"""The freeze of the experiment (part 07, specification section 9): the one list of everything a scored run reads,
and the check that the files still are what `frozen/manifest.json` says. Nothing here starts a model."""

from __future__ import annotations

import csv
import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path
from statistics import median

import cases
import score

from superclaude.cli.pipeline import process
from superclaude.cli.review.decide.eval import runner_env

MANIFEST = "frozen/manifest.json"


def planned(folder: Path) -> tuple[dict, list[str]]:
    """The case file and its planned cases, scored and pilot."""
    drawn = json.loads(score.take(folder, "frozen/cases.json"))
    return drawn, score.planned_cases(drawn) + score.planned_cases(drawn, pilot=True)


def listed(folder: Path) -> tuple[dict[str, str], list[str]]:
    """The sha256 of every input, computed from the folders as they are now, and why the list could not be made
    whole. A link in a listed place is refused, never followed."""
    items, wrong = {}, []

    def add(name: str, path: Path, inside: bool = True) -> None:
        try:
            path = score.unlinked(folder, name) if inside else path
            if path.exists() and not path.is_file():
                raise ValueError("not a regular file")
            items[name] = runner_env.sha256_file(path)
        except (OSError, ValueError) as err:
            wrong.append(f"{name}: {err}")

    # Python would import these instead of a listed file: a package folder or a compiled module beside the runner
    for path in folder.iterdir():
        if path.name not in ("tests", "prompts", "frozen", "private", "__pycache__") and (
                path.is_dir() and path.name.isidentifier() or path.suffix in (".so", ".pyc", ".pyd")):
            wrong.append(f"not listed in the manifest, and Python would import it: {path.name}")
    names = {p.name for p in folder.glob("*.py")} | {"PLAN.md", "conftest.py", "checks.Dockerfile"}
    for place in ("prompts", "frozen"):
        if (folder / place).is_symlink():
            wrong.append(f"{place}: a link")
            continue
        names |= {p.relative_to(folder).as_posix() for p in (folder / place).rglob("*")
                  if p.is_symlink() or not p.is_dir()}
    try:
        snapshots = json.loads(score.take(folder, "frozen/snapshots.json"))
        names |= {f"private/archives/{entry['tree']}.pack" for one in snapshots.values() for entry in one.values()}
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RecursionError) as err:
        wrong.append(f"the case archives cannot be listed: {err}")
    for name in sorted(names - {MANIFEST}):
        add(name, folder / name)
    for module in (runner_env, process):
        add(f"source:{Path(module.__file__).name}", Path(module.__file__), inside=False)
    try:  # what a run sees of each case is read from the repository, so it is locked as one text per case
        drawn, ids = planned(folder)
        for case_id in ids:
            seen = json.dumps(cases.inputs(drawn["cases"][case_id], cases.ROOT), sort_keys=True)
            items[f"inputs:{case_id}"] = hashlib.sha256(seen.encode()).hexdigest()
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError) as err:
        wrong.append(f"the case inputs cannot be read: {err}")
    return items, wrong


def overall(items: dict) -> str:
    return hashlib.sha256(json.dumps(items, sort_keys=True).encode()).hexdigest()


def manifest(folder: Path) -> dict:
    """The written manifest; a missing or unreadable one raises."""
    try:
        held = json.loads(score.unlinked(folder, MANIFEST).read_text())
    except (OSError, ValueError, RecursionError) as err:
        raise ValueError(f"no readable manifest at {folder / MANIFEST}: {err}") from None
    if not (isinstance(held, dict) and isinstance(held.get("items"), dict) and isinstance(held.get("overall"), str)):
        raise ValueError(f"no readable manifest at {folder / MANIFEST}: it lacks items or overall")
    return held


def verify(folder: Path) -> list[str]:
    """Every reason the current files are not the frozen ones; empty when they are."""
    try:
        held = manifest(folder)
    except ValueError as err:
        return [str(err)]
    items, wrong = listed(folder)
    old = held["items"]
    wrong += [f"changed: {name}" for name in sorted(old.keys() & items.keys()) if old[name] != items[name]]
    wrong += [f"missing: {name}" for name in sorted(old.keys() - items.keys())]
    wrong += [f"not listed in the manifest: {name}" for name in sorted(items.keys() - old.keys())]
    if held["overall"] != overall(old):
        wrong.append("the overall hash does not match the listed items")
    return wrong


def require(folder: Path, expect: str | None = None) -> str:
    """The overall hash, or a refusal that names every reason `verify` finds; with `expect`, a manifest written
    again since that hash was read is refused too."""
    wrong = verify(folder)
    if wrong:
        raise ValueError("the freeze check failed: " + "; ".join(wrong))
    now = json.loads(score.take(folder, MANIFEST))["overall"]
    if expect and now != expect:
        raise ValueError("the freeze check failed: the manifest was rewritten during this run")
    return now


def tie(folder: Path, write: bool = False) -> str | None:
    """The overall hash `results.freeze` holds for the result lines that are not superseded; refuses lines of
    another freeze. With no such line a runner (`write`) records the current hash."""
    import run  # here, because run imports this module

    now = require(folder)
    mark, target = folder / "results.freeze", folder / "results.jsonl"
    held = score.take(folder, mark.name).decode().strip() if mark.exists() else None
    if target.exists() and any(isinstance(x, dict) and not x.get("superseded") for x in run.records(target)):
        if held != now:
            raise ValueError(f"{target.name} holds lines of another freeze than {now} ({mark.name}: {held})")
        return held
    if write:
        runner_env.atomic_write(mark, now + "\n")
        return now
    return None


def redraw(folder: Path) -> list[str]:
    """PLAN.md, "Rerun rule": why a fresh draw on a throwaway copy of `frozen/` differs from the frozen case lists."""
    import run  # here, because run imports this module

    with tempfile.TemporaryDirectory(prefix="xsf-freeze-") as temp:
        copy = Path(temp) / "frozen"
        shutil.copytree(folder / "frozen", copy, symlinks=True)
        code = run.prepare(root=cases.ROOT, frozen=copy)
        if code:  # it wrote nothing, so the copy still holds the old lists
            return [f"prepare returned {code}: the draw could not be repeated"]
        old, new = (json.loads((place / "cases.json").read_text()) for place in (folder / "frozen", copy))
    return [f"prepare now draws another {key} list" for key in ("scored", "pilot", "reserve") if old[key] != new[key]]


def absent(folder: Path) -> list[str]:
    """What a scored run needs and the folder does not hold, or refuses."""
    import sides  # here, because sides imports run

    sides.seats(score.plan_values(folder / "PLAN.md"))  # raises and names the key
    delivered = json.loads(score.take(folder, "frozen/judge-delivered.json"))
    snapshots = json.loads(score.take(folder, "frozen/snapshots.json"))
    wrong = []
    drawn, ids = planned(folder)
    for case_id in ids:
        name = case_id.replace("/", "--")
        wrong += [f"missing: {path}" for path in (f"frozen/goals/{name}.md", f"frozen/checks/{name}/map.json")
                  if not (folder / path).is_file()]
        saved, case = snapshots.get(case_id) or {}, drawn["cases"][case_id]
        wrong += [f"no saved archive of the {role} tree of {case_id} in frozen/snapshots.json" for role in cases.ROLES
                  if (saved.get(role) or {}).get("tree") != case[role]]
        if not (isinstance(delivered, dict) and isinstance(delivered.get(case_id), list)):
            wrong.append(f"no list for {case_id} in frozen/judge-delivered.json")
    return wrong


def freeze(folder: Path) -> int:
    """The command `freeze`: write the manifest, or name every reason against it and write nothing."""
    items, wrong = listed(folder)
    try:
        wrong = wrong or redraw(folder) + absent(folder)
        if not wrong:
            runner_env.write_json_atomic(folder / MANIFEST, {"overall": overall(items), "items": items})
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError, csv.Error) as err:
        wrong = [str(err)]
    if wrong:
        print("\n".join(f"error: not frozen: {reason}" for reason in wrong), file=sys.stderr)
        return 1
    print(f"frozen: {len(items)} inputs, overall {overall(items)}")
    return 0


def estimate(folder: Path) -> int:
    """The command `estimate`: the median pilot pair times the planned 24 pairs, plus a quarter (specification 10)."""
    import run  # here, because run imports this module

    pairs: dict = {}
    try:
        for line in run.records(folder / "pilot.jsonl"):
            if not line.get("superseded"):
                sides_of = pairs.setdefault((line.get("case"), line.get("repeat")), {})
                if line.get("state") == "valid":
                    judged = (line.get("judge") or {}).get("tokens") or {}
                    sides_of[line["side"]] = {**{k: line["tokens"][k] + judged.get(k, 0) for k in score.KINDS},
                                              "seconds": line["seconds"]}
        whole = [pair for pair in pairs.values() if set(pair) >= set(score.SIDES)]
        if not whole:
            raise ValueError("pilot.jsonl holds no pair with a valid line of both sides")
        total = {key: median(sum(side[key] for side in pair.values()) for pair in whole) * score.OF * 5 / 4
                 for key in (*score.KINDS, "seconds")}
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        print(f"error: no estimate: {err}", file=sys.stderr)
        return 1
    left = [f"left out, not a whole pair: {case} repeat {repeat}" for (case, repeat), pair in pairs.items()
            if set(pair) < set(score.SIDES)]
    print("\n".join([f"scored run, estimated: the median of {len(whole)} pilot pairs times {score.OF}, plus a quarter",
                     *(f"{kind} tokens: {total[kind]:.0f}" for kind in score.KINDS),
                     f"wall time: {total['seconds']:.0f} seconds", *left,
                     "The seconds leave out the time between calls and the judge's time."]))
    return 0


def check(folder: Path) -> int:
    """The command `verify`: print every reason, write nothing."""
    wrong = verify(folder)
    print("\n".join(wrong) if wrong else f"the frozen files are unchanged, overall {manifest(folder)['overall']}")
    return 1 if wrong else 0
