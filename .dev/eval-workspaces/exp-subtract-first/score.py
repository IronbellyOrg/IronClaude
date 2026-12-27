"""Pass rule, stop test, chance figures and report of the "remove first" experiment (issue 1670). No model call."""

from __future__ import annotations

import difflib
import json
import keyword
import math
import os
import random
import re
import secrets
import shutil
import subprocess
import tempfile
import threading
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from statistics import median, quantiles

import cases as past
import size

# the rule itself, as specification section 8 states it: fixed here, not read from the plan values
PAIRS_MIN, WINS, OF, CUT_MIN, LEFT_OUT_MAX = 10, 17, 24, Fraction(1, 5), 3
SEED = 1670  # of the simulation: the same call gives the same figures
SIDES = ("A", "B")
KINDS = ("input", "cache_write", "cache_read", "output")
SCENARIOS = {"accept": lambda v: 0 < v <= 1, "better_cut": lambda v: v < 1, "cut_spread": lambda v: v > 0,
             "better_tokens": lambda v: v > 0, "token_spread": lambda v: v > 0, "link": lambda v: 0 <= v <= 1}


IMAGE = "exp-subtract-first-checks"  # built by hand from checks.Dockerfile
RESULT = "result.json"  # the one file of the container's /out that reaches the host
RESULT_LIMIT = 1 << 20
# what untrusted code can fill is memory only, never a disk of this machine; a snapshot is about 1.3 GB
WORK_SIZE, OUT_SIZE, MEMORY = "3g", "2m", "5g"
# inside the container: a private copy of the tree, the command, then at most one byte over the limit of its result
INSIDE = ('cp -R /src/. /work/ || exit 1; "$@" >/dev/null 2>&1; code=$?; '
          f'[ -f /out/{RESULT} ] && head -c {RESULT_LIMIT + 1} /out/{RESULT}; exit $code')
SPENT: set = set()  # copies untrusted code has run in: the host writes and deletes nothing there again


def unlinked(root: Path, rel: str | Path) -> Path:
    """`root/rel` for a host read, write or delete inside a snapshot or a side's tree; a path any part of which is
    a link, or that leaves the tree, is refused. Removing a whole throwaway copy is not such a delete."""
    try:
        if not Path(rel).is_absolute() and (root / rel).resolve() == root.resolve() / rel:
            return root / rel
    except RuntimeError:  # a link loop
        pass
    raise ValueError(f"{rel}: the path passes through a link or leaves {root}")


def take(root: Path, rel: str | Path) -> bytes:
    """A host read of a file of a snapshot or a side's tree."""
    return unlinked(root, rel).read_bytes()


def fresh(root: Path) -> None:
    if root.resolve() in SPENT:
        raise ValueError(f"{root}: untrusted code has run in this copy; the host writes nothing there again")


def place(root: Path, rel: str | Path, data: bytes) -> None:
    fresh(root)
    path = unlinked(root, rel)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def drop(root: Path, rel: str | Path) -> None:
    fresh(root)
    unlinked(root, rel).unlink(missing_ok=True)


def bounded_output(command: list[str], seconds: float) -> tuple[int, bytes]:
    """Run `command`, keeping at most one byte over the result limit of what it prints; 124 at the time limit."""
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    late = threading.Event()
    timer = threading.Timer(seconds, lambda: (late.set(), process.kill()))
    timer.start()
    try:
        data = process.stdout.read(RESULT_LIMIT + 1)
        if len(data) > RESULT_LIMIT:
            process.kill()  # more than a result: read no further
        code = process.wait()
    finally:
        timer.cancel()
        process.kill()
        process.stdout.close()
    return (124 if late.is_set() else code), data


def confined(tree: Path, checks: Path, argv: list[str], seconds: int) -> tuple[int, bytes | None]:
    """Run `argv` on untrusted code in a container without network, on a copy in memory of `tree` at /work, with
    `checks` read-only at /checks and an empty /out. Nothing of this machine is mounted writable. Returns the exit
    code (124 at the time limit) and the result file. Raises, and runs nothing on the host, when it cannot
    confine."""
    tree, checks = tree.resolve(), checks.resolve()
    if tree.is_relative_to(past.ROOT.resolve()):
        raise ValueError(f"{tree} lies inside this checkout")
    docker = shutil.which("docker")
    if docker is None or subprocess.run([docker, "image", "inspect", IMAGE], capture_output=True).returncode:
        raise RuntimeError(f"no docker program or no image {IMAGE}: untrusted code is not run")
    SPENT.add(tree)
    name = "xsf-check-" + secrets.token_hex(8)
    user = f"uid={os.getuid()},gid={os.getgid()}"
    command = [docker, "run", "--pull", "never", "--name", name, "--user", f"{os.getuid()}:{os.getgid()}",
               "--network", "none", "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--read-only",
               "--tmpfs", "/tmp", "--tmpfs", f"/work:rw,exec,nosuid,nodev,size={WORK_SIZE},{user}",
               "--tmpfs", f"/out:rw,nosuid,nodev,size={OUT_SIZE},{user}", "--memory", MEMORY, "--pids-limit", "256",
               "--log-driver", "none", "--mount", f"type=bind,src={tree},dst=/src,readonly",
               "--mount", f"type=bind,src={checks},dst=/checks,readonly", "--workdir", "/work",
               IMAGE, "sh", "-c", INSIDE, "sh", *argv]
    try:
        code, data = bounded_output(command, seconds)
    finally:  # the client's end does not stop the container
        subprocess.run([docker, "rm", "--force", name], capture_output=True)
    if code == 124:
        return 124, None
    if code == 125:
        raise RuntimeError(f"the container of {IMAGE} did not start: untrusted code is not run")
    return code, data if data and len(data) <= RESULT_LIMIT else None


LAUNCH = """import contextlib, io, json, os, re, sys
import pytest  # before the tree joins the import path
sys.path[:0] = ["/work/src", "/work"]
os.environ["PYTHONPATH"] = "/work/src:/work"
seen = {"package": None, "tests": {}, "errors": []}
class Record:
    def pytest_runtest_logreport(self, report):
        if report.when == "call" or report.outcome != "passed":
            seen["tests"][report.nodeid] = report.outcome
        gone = "No module named|cannot import name|module '[^']+' has no attribute"
        if report.failed and re.search(gone, str(report.longrepr)):
            seen["errors"].append(str(report.longrepr)[-2000:])
    def pytest_collectreport(self, report):
        if report.failed:
            seen["errors"].append(str(report.longrepr)[-2000:])
try:
    import superclaude
    seen["package"] = superclaude.__file__
except ImportError:
    pass
said = io.StringIO()  # a failure before any test, like a broken conftest.py, is only printed: no hook sees it
with contextlib.redirect_stderr(said):
    code = pytest.main(["-c", "/checks/pytest.ini", "--rootdir=/work", "-p", "no:cacheprovider", *sys.argv[1:]],
                       plugins=[Record()])
if code not in (0, 1, 5) and not seen["tests"] and not seen["errors"]:
    seen["errors"].append(said.getvalue()[-2000:] or f"pytest ended with {code}")
json.dump(seen, open("/out/result.json", "w"))
"""


def run_tests(tree: Path, names: list[str], checks: Path, seconds: int = 600) -> tuple[int, dict | None]:
    """Run test files of `tree` confined; returns the exit code and what the launcher saw, None when unreadable."""
    checks.mkdir(parents=True, exist_ok=True)
    (checks / "launch.py").write_text(LAUNCH)
    (checks / "pytest.ini").write_text("[pytest]\n")
    code, data = confined(tree, checks, ["python", "-I", "/checks/launch.py", "--", *names], seconds)
    try:
        seen = json.loads(data)
        right = isinstance(seen["tests"], dict) and all(isinstance(e, str) for e in seen["errors"]) \
            and isinstance(seen["package"], str | None)
    except (TypeError, ValueError, KeyError, RecursionError):
        return code, None
    return code, seen if right else None


def hidden_checks(tree: Path, pack: Path) -> dict:
    """Run the check pack of a case on a copy of `tree`: `passed` only when every check id of `map.json` has its own
    recorded pass. Code under test runs in the same process and can still forge one: a known limit."""
    expected = sorted({check for checks in json.loads((pack / "map.json").read_text()).values() for check in checks})
    with tempfile.TemporaryDirectory(prefix="xsf-hidden-") as temp:
        copy, seen = Path(temp) / "tree", None
        shutil.copytree(tree, copy, symlinks=True)
        for root, folders, files in os.walk(copy):  # does not follow links
            for name in [n for n in folders if n in ("tests", "test")]:
                path = Path(root) / name
                path.unlink() if path.is_symlink() else shutil.rmtree(path)
                folders.remove(name)
            for name in files:
                if name in ("conftest.py", "pytest.ini", "tox.ini", "setup.cfg"):
                    (Path(root) / name).unlink()
        try:
            tests = []
            for source in sorted(pack.rglob("*")):
                rel = source.relative_to(pack).as_posix()
                if source.is_file() and rel not in ("map.json", "gate.json"):
                    place(copy, rel, take(pack, rel))
                    tests += [rel] if source.name.startswith("test_") and source.suffix == ".py" else []
            seen = run_tests(copy, tests, Path(temp) / "checks")[1]
        except (ValueError, OSError):  # the tree holds a link or a file where a check belongs
            pass
    failed = [check for check in expected if seen is None or seen["tests"].get(check) != "passed"]
    return {"passed": bool(expected) and not failed, "failed": failed}


def solution_only(test_text: str, criteria: str, start: Path, accepted: Path) -> set[str]:
    """The names a test file uses, quoted ones included, that only the historical solution has (the names rule)."""
    def texts(tree: Path) -> dict[str, str]:
        found = {}
        for path in tree.rglob("*"):
            rel = path.relative_to(tree).as_posix()
            if path.is_file() and not path.is_symlink() and not rel.startswith((".git/", ".dev/tasks/")) \
                    and "tests" not in rel.split("/")[:-1]:
                found[rel] = path.read_bytes().decode(errors="replace")
        return found

    def words(*some: str) -> set[str]:
        return {word for text in some for word in re.findall(r"[A-Za-z_]\w{2,}", text)}

    old, new = texts(start), texts(accepted)
    changed = [rel for rel, text in new.items() if old.get(rel) != text]
    only = words(*(new[rel] for rel in changed)) | {Path(rel).stem for rel in changed if rel not in old}
    only -= words(criteria, *old.values()) | {Path(rel).stem for rel in old} | set(keyword.kwlist)
    defined = set(re.findall(r"^\s*(?:async\s+)?(?:def|class)\s+(\w+)|^(\w+)\s*=", test_text, re.M))
    return words(test_text) & only - {name for pair in defined for name in pair}


def pack_names(pack: Path, criteria: str, start: Path, accepted: Path) -> set[str]:
    """The names rule over the full text of every file of a finished pack, helpers and hand-written checks too."""
    left: set[str] = set()
    for path in pack.rglob("*"):
        if path.is_file() and path.name not in ("map.json", "gate.json"):
            text = take(pack, path.relative_to(pack)).decode(errors="replace")
            left |= solution_only(text, criteria, start, accepted)
    return left


def matches(finding: dict, fault: dict) -> bool:
    """Whether a judge finding {criterion, file, line} is the fault of the old second review: same criterion, and in
    its lines when the fault has a place. A `scope` fault matches on the place alone. No model decides this."""
    if fault["criterion"] != "scope" and finding["criterion"] != fault["criterion"]:
        return False
    if not fault.get("file"):
        return fault["criterion"] != "scope"
    return finding["file"] == fault["file"] and fault["lines"][0] <= finding["line"] <= fault["lines"][1]


def gate_reasons(numbers: list[str], mapping: dict, gate: dict, accepted: dict, failed: dict,
                 findings: list | None = None, on_accepted: list | None = None, leftover: set = frozenset()) -> list[str]:
    """Why a case is not valid (empty when it is): `accepted` and `failed` are what `hidden_checks` returned for those
    results, `findings` and `on_accepted` the judge's on the failed and on the accepted one (None while the judge is
    pending), `leftover` what `pack_names` returned."""
    reasons = [] if accepted["passed"] else ["the checks fail on the accepted result"]
    if on_accepted:
        reasons.append("the judge rejects the accepted result")
    if leftover:
        reasons.append(f"the pack uses names only the historical solution has: {', '.join(sorted(leftover))}")
    reasons += [f"no check for {number}" for number in numbers if not mapping.get(number)]
    for fault in gate["faults"]:
        if fault["criterion"] == "scope" and not fault.get("file"):
            reasons.append(f"{fault['id']}: a scope fault needs a place")
        elif fault.get("check") not in failed["failed"] and findings is not None \
                and not any(matches(finding, fault) for finding in findings):
            reasons.append(f"no check and no judge finding rejects {fault['id']}")
    return reasons


def goal_reasons(text: str, sources: list[str]) -> list[str]:
    """Why a goal file is refused: three labelled lines, each a word-for-word quote of the plan or source file (FR-5)."""
    labels, lines = ("Goal:", "Why it matters:", "Not a goal:"), text.strip().splitlines()
    if len(lines) != 3 or not all(line.startswith(label) for line, label in zip(lines, labels)):
        return ["not three lines with the three labels"]
    wrong = []
    for line, label in zip(lines, labels):
        quote = line.removeprefix(label).strip()
        if not (label == labels[2] and quote == "none stated") and not (quote and any(quote in s for s in sources)):
            wrong.append(f"{label} not a quote")
    return wrong


class JudgeFailed(RuntimeError):
    """No readable answer in two tries. Never "not accepted": the run stays held and is judged at the next start."""


FINDING = re.compile(r"F\d+ criterion=(C\d+|scope) file=(\S+) line=(\d+) quote: (.+)")


def change(start: Path, tree: Path, shown) -> str:
    """The change from the `start` folder to the side's `tree`, as text for the judge: no git, no link followed."""
    def read(root: Path) -> dict[str, str]:
        found = {}
        for path in root.rglob("*"):
            rel = path.relative_to(root).as_posix()
            if rel.startswith(".git/") or not shown(rel):
                continue
            if path.is_symlink():
                found[rel] = f"link to {os.readlink(path)}"
            elif path.is_file():
                data = path.read_bytes()
                found[rel] = f"(binary file, {len(data)} bytes)" if b"\0" in data else data.decode(errors="replace")
        return found

    old, new = read(start), read(tree)
    parts = []
    for rel in sorted(old.keys() | new.keys()):
        if old.get(rel) == new.get(rel):
            continue
        part = "\n".join(difflib.unified_diff(old.get(rel, "").splitlines(), new.get(rel, "").splitlines(),
                                              rel, rel, lineterm=""))
        if not part and (rel in old) != (rel in new):  # an empty file has no line to show
            part = f"--- {rel}: empty file {'added' if rel in new else 'deleted'}"
        parts.append(part)
    return "\n".join(parts)


def link_line(tree: Path, name: str) -> list[str]:
    """The one line `change` shows for a link at `name`, its target never followed; none for anything else."""
    try:
        at = unlinked(tree, Path(name).parent) / Path(name).name
        return [f"link to {os.readlink(at)}"]
    except (ValueError, OSError):  # a linked folder on the way, or not a link
        return []


def read_answer(text: str, tree: Path, asked: str, numbers: list[str]) -> list[dict] | None:
    """The findings that count (a criterion of the case or `scope`, and their quote stands where they say), or None
    for an answer in no readable shape."""
    lines = [line.strip() for line in text.splitlines()]
    verdicts = [line for line in lines if line in ("verdict: pass", "verdict: fail")]
    found = [FINDING.fullmatch(line) for line in lines if re.match(r"F\d+\b", line)]
    if len(verdicts) != 1 or not all(found) or verdicts[0] == "verdict: fail" and not found:
        return None
    counted = []
    for criterion, file, line, quote in (match.groups() for match in found):
        quote, number = quote.strip(), int(line)
        if file == "absent":
            stands = bool(quote) and quote in asked
        else:
            held = sides_module().read_lines(tree, file) or link_line(tree, file)
            stands = bool(quote) and 1 <= number <= len(held) and quote in held[number - 1]
        if stands and criterion in (*numbers, "scope"):
            counted.append({"criterion": criterion, "file": file, "line": number, "quote": quote})
    return counted


def sides_module():
    import sides  # here, because sides imports run, which imports this module

    return sides


def judge(code: str, tree: Path, case: dict, plan: dict, before=None) -> dict:
    """One paid call (two at most) of the judge seat on the change of `tree`, under `code` alone (FR-14). `case`
    holds `id`, `inputs`, `folder` and `start` (archive, tree id); `before` is told ahead of each try."""
    sides, folder, given = sides_module(), case["folder"], case["inputs"]
    delivered = json.loads((folder / "frozen/judge-delivered.json").read_text()).get(case["id"])
    if delivered is None:
        raise ValueError(f"case {case['id']}: no entry in the delivered list judge-delivered.json")

    def shown(rel: str) -> bool:  # under .dev/ only what the task delivers: every record of an old run stays out
        if any(size.match(rel, pattern) for pattern in sides.EXCLUDE) and rel not in delivered:
            return False
        return not rel.startswith(".dev/") or any(size.match(rel, pattern) for pattern in delivered)

    with tempfile.TemporaryDirectory(prefix="xsf-judge-") as temp:
        start = past.export(*case["start"], Path(temp) / "start")
        asked = "\n".join((given["task_text"], given["constraints"], given["criteria"]))
        numbers = sides.criteria_ids(given["criteria"])
        text = sides.prompt("judge", sides.InputGuard(), code=code, task=given["task_text"],
                            constraints=given["constraints"], criteria=given["criteria"],
                            last=numbers[-1][1:], change=change(start, tree, shown))
        for n in (1, 2):
            empty = Path(temp) / f"empty-{n}"
            empty.mkdir()
            if before:
                before()
            got = sides.call_model(role="judge", model=plan["seats"]["judge"], prompt=text, tools="",
                                   limits=plan["limits"]["judge"], cwd=empty, scratch=Path(temp) / f"call-{n}",
                                   keep=folder / "private/judge" / f"{code}-{n}.jsonl")
            findings = None if got["broken"] or got["limit"] else read_answer(got["text"], tree, asked, numbers)
            if findings is not None:
                return {"findings": findings, "served": got["served"], "tokens": got["tokens"]}
    raise JudgeFailed(f"case {case['id']}: the judge gave no readable answer in two tries")


def whole(value: object, least: int = 0) -> bool:
    """A whole number of at least `least`; true and false are never whole numbers."""
    return type(value) is int and value >= least


def number(value: object) -> bool:
    return type(value) in (int, float) and value >= 0 and value != math.inf  # not-a-number fails the first test


def plan_values(path: Path) -> dict:
    """The checked values of the first `json` block of the plan file; a missing or wrong value raises."""
    found = re.search(r"^```json\n(.*?)^```$", path.read_text(), re.S | re.M)
    try:
        plan = json.loads(found.group(1)) if found else None
    except ValueError:
        plan = None
    if not isinstance(plan, dict):
        raise ValueError(f"{path}: no json block that holds an object")
    ways, gone, texts = plan.get("scenarios"), plan.get("no_product_change"), plan.get("differences")
    right = {
        "allowance": whole(plan.get("allowance")) and plan["allowance"] <= 1,
        "size_over": plan.get("size_over") == "both-accepted",
        "planned_pairs": whole(plan.get("planned_pairs"), 2) and plan["planned_pairs"] % 2 == 0,
        "no_product_change": isinstance(gone, dict) and all(whole(gone.get(k)) for k in ("scored", "pilot")),
        "differences": isinstance(texts, list) and bool(texts) and all(isinstance(t, str) and t.strip() for t in texts),
        **{f"scenarios.{key}": isinstance(ways, dict) and type(ways.get(key)) in (int, float) and abs(ways[key]) < math.inf
           and fits(ways[key])  # not-a-number and both infinities fail the comparison with infinity
           for key, fits in SCENARIOS.items()},
    }
    if wrong := [key for key, ok in right.items() if not ok]:
        raise ValueError(f"{path}: plan value missing or wrong: {', '.join(wrong)}")
    return plan


def planned_cases(cases: dict, pilot: bool = False) -> list[str]:
    """The scored cases (or the pilot cases) of the case file after its replacements, in draw order."""
    for key in ("scored", "pilot", "reserve", "replaced"):
        held = cases.get(key, [])
        if not (isinstance(held, list) and (key == "replaced" or all(isinstance(c, str) for c in held))):
            raise ValueError(f"the case file's {key} is not a list" + ("" if key == "replaced" else " of case names"))
    lists ={name: list(cases.get(name, [])) for name in ("scored", "pilot")}
    first = lists["scored"] + lists["pilot"]
    if len(set(first)) != len(first):
        raise ValueError("the case file names a case twice in scored and pilot")
    used: set[str] = set()
    for entry in cases.get("replaced", []):
        if not (isinstance(entry, dict) and all(isinstance(entry.get(k), str) for k in ("case", "by", "reason"))):
            raise ValueError(f"replaced entry without the texts case, by and reason: {entry!r}")
        case, by = entry["case"], entry["by"]
        home = next((names for names in lists.values() if case in names), None)
        if home is None:
            raise ValueError(f"replaced case {case} is not a planned case at that point")
        if by not in cases.get("reserve", []) or by in first or by in used:
            raise ValueError(f"{by}, named for {case}, is not a reserve that is still unused")
        home[home.index(case)] = by
        used.add(by)
    return lists["pilot" if pilot else "scored"]


def accepted(line: dict) -> bool:
    """The hidden checks passed and the judge confirmed no blocking fault."""
    return line["checks"]["passed"] is True and not line["judge"]["findings"]


def checked(line: dict, planned: list[str]) -> None:
    """Raise when a result line that is not superseded lacks a field the scorer reads, or holds a wrong one."""
    valid, added, tokens = line.get("state") == "valid", line.get("added"), line.get("tokens")
    wrong = [what for what, bad in (
        ("a case that is not planned", line.get("case") not in planned),
        ("a side that is not A or B", line.get("side") not in SIDES),
        ("a repeat that is not 1 or 2", not (whole(line.get("repeat"), 1) and line["repeat"] <= 2)),
        ("a state that is not valid or broken", line.get("state") not in ("valid", "broken")),
        ("no reason text", not isinstance(line.get("reason"), str)),
        ("an accepted that is not true or false", valid and type(line.get("accepted")) is not bool),
        ("a wrong checks or judge", "checks" in line and not (type(line["checks"].get("passed")) is bool
                                                              and isinstance(line.get("judge", {}).get("findings"), list))),
        ("a wrong added", valid and not (isinstance(added, dict)
                                         and all(whole(added.get(k)) for k in ("total", "code", "tests")))),
        ("a wrong tokens", not (isinstance(tokens, dict) and all(
            whole(tokens.get(k)) or (not valid and k not in tokens) for k in KINDS)) and (valid or tokens is not None)),
        ("a wrong seconds", not number(line.get("seconds")) and (valid or "seconds" in line)),
    ) if bad]
    if wrong:
        raise ValueError(f"result line with {', '.join(wrong)}: {line!r:.300}")


def pairs(lines: list[dict], plan: dict, cases: dict) -> dict:
    """Sort result lines into complete, left-out and half-run pairs (specification section 10, "Broken runs")."""
    planned = planned_cases(cases)
    if 2 * len(planned) != plan["planned_pairs"]:
        raise ValueError(f"planned_pairs is {plan['planned_pairs']}, the case file plans {2 * len(planned)} pairs")
    sides = {(case, repeat): {side: {"valid": None, "broken": []} for side in SIDES}
             for case in planned for repeat in (1, 2)}
    out: dict = {"complete": [], "left_out": [], "half": [], "broken": [], "late": []}
    for line in lines:
        if not isinstance(line, dict) or type(line.get("superseded", False)) is not bool:
            raise ValueError(f"result line that is no object, or whose superseded is not true or false: {line!r:.300}")
        if line.get("superseded"):
            continue
        checked(line, planned)
        side = sides[line["case"], line["repeat"]][line["side"]]
        if line["state"] == "broken":
            out["broken"].append({k: line[k] for k in ("case", "side", "repeat", "reason")})
        if len(side["broken"]) >= 2:
            out["late"].append(line)  # broken twice is final
        elif side["valid"]:
            raise ValueError(f"result line after the valid line of the same side: {line!r:.300}")
        elif line["state"] == "valid":
            side["valid"] = line
        else:
            side["broken"].append(line)
    for (case, repeat), pair in sorted(sides.items()):
        twice = [s for s in SIDES if len(pair[s]["broken"]) >= 2]
        ready = {s: pair[s]["valid"] for s in SIDES if pair[s]["valid"]}
        if twice:
            out["left_out"].append({"case": case, "repeat": repeat, "sides": twice,
                                    "reason": [x["reason"] for s in twice for x in pair[s]["broken"]],
                                    "kept": next(iter(ready.values()), None)})
        elif ready:
            out["complete" if len(ready) == 2 else "half"].append({"case": case, "repeat": repeat, **ready})
    out["open"] = plan["planned_pairs"] - len(out["complete"]) - len(out["left_out"])
    return out


def spent(line: dict) -> int:
    """All tokens of one run; a kind that a broken line lacks counts as 0."""
    return sum((line.get("tokens") or {}).get(kind, 0) for kind in KINDS)


def row(pair: dict) -> tuple:
    """What the pass lines read of one complete pair: accepted A, accepted B, B smaller, cut, tokens A, tokens B."""
    a, b = pair["A"]["added"]["total"], pair["B"]["added"]["total"]
    return (pair["A"]["accepted"], pair["B"]["accepted"], b < a, Fraction(a - b, a) if a else Fraction(0),
            Fraction(spent(pair["A"])), Fraction(spent(pair["B"])))


def four_lines(rows: list[tuple], allowance: int) -> dict:
    """The four pass lines over complete pairs given as `row` tuples; the simulation feeds drawn pairs."""
    both = [r for r in rows if r[0] and r[1]]
    a, b, n, w = sum(r[0] for r in rows), sum(r[1] for r in rows), len(both), sum(r[2] for r in both)
    cut, a_tokens, b_tokens = (median(r[i] for r in both) if both else None for i in (3, 4, 5))
    return {"accepted": {"A": a, "B": b}, "n": n, "w": w, "cut": cut, "tokens": {"A": a_tokens, "B": b_tokens},
            "met": {"acceptance": b >= a - allowance, "size": n >= PAIRS_MIN and w * OF >= WINS * n,
                    "line_cut": n > 0 and cut >= CUT_MIN, "tokens": n > 0 and b_tokens <= a_tokens}}


def within_reach(got: dict) -> bool:
    """Whether PASS can still be reached in the best case for the pairs not yet run to the end."""
    if len(got["left_out"]) > LEFT_OUT_MAX:
        return True  # no verdict is given in that state, so there is nothing to stop with
    rows = [row(pair) for pair in got["complete"]]
    n, w = sum(r[0] and r[1] for r in rows), sum(r[0] and r[1] and r[2] for r in rows)
    ends = [next(pair[side] for side in SIDES if side in pair) for pair in got["half"]]
    # an accepted A that added nothing can still give a both-accepted pair, never a win
    no_win = sum("A" in pair and pair["A"]["accepted"] and not pair["A"]["added"]["total"] for pair in got["half"])
    best = got["open"] - no_win - sum(not line["accepted"] for line in ends)
    return n + best + no_win >= PAIRS_MIN and (w + best) * OF >= WINS * (n + best + max(0, PAIRS_MIN - n - best))


def reachable(lines: list[dict], plan: dict, cases: dict) -> bool:
    """False means: stop with FAIL (specification section 8, "Stopping")."""
    return within_reach(pairs(lines, plan, cases))


def pass_rule(lines: list[dict], plan: dict, cases: dict) -> dict:
    """Counts, the four pass lines with their numbers, and the verdict PASS, FAIL or incomplete."""
    got = pairs(lines, plan, cases)
    held = four_lines([row(pair) for pair in got["complete"]], plan["allowance"])
    a, b, n, w, left = held["accepted"]["A"], held["accepted"]["B"], held["n"], held["w"], len(got["left_out"])
    none = "no both-accepted pair"
    numbers = {
        "acceptance": f"B {b}, A {a}, allowance {plan['allowance']}",
        "size": f"{w} wins in {n} both-accepted pairs, at least {PAIRS_MIN} pairs ({w * OF} against {WINS * n})",
        "line_cut": f"median cut {part(held['cut'])} over {n} pairs, at least {part(CUT_MIN)}" if n else none,
        "tokens": f"median tokens B {show(held['tokens']['B'])}, A {show(held['tokens']['A'])}" if n else none,
    }
    unmet = [name for name, met in held["met"].items() if not met]
    if left > LEFT_OUT_MAX:
        verdict, why = "incomplete", f"{left} pairs are left out, more than {LEFT_OUT_MAX}: no verdict is given."
    elif got["open"] and not within_reach(got):  # a stop needs a pair that is still open
        verdict, why = "FAIL", "PASS cannot be reached, even in the best case for the pairs not yet run to the end."
    elif got["open"]:
        verdict, why = "incomplete", f"{got['open']} planned pairs have not run to the end; there is no early PASS."
    else:
        verdict = "FAIL" if unmet else "PASS"
        why = f"Pass lines not met: {', '.join(unmet)}." if unmet else "All four pass lines are met."
    return {"planned": plan["planned_pairs"], "complete": len(got["complete"]), "left_out": left, "open": got["open"],
            "accepted": held["accepted"], "n": n, "w": w, "verdict": verdict, "why": why,
            "b_only": [{"case": p["case"], "repeat": p["repeat"]} for p in got["complete"]
                       if p["B"]["accepted"] and not p["A"]["accepted"]],
            "lines": {name: {"met": met, "number": numbers[name]} for name, met in held["met"].items()}}


def trial(rng: random.Random, plan: dict, better: bool, linked: bool) -> list:
    """The drawn pairs of one simulated run as `row` tuples, the two pairs of a case next to each other."""
    ways = plan["scenarios"]
    cut, ratio = (ways["better_cut"], ways["better_tokens"]) if better else (0, 1)

    def draw() -> tuple:
        size = math.exp(rng.gauss(math.log(1 - cut), ways["cut_spread"]))  # lines added by B over those by A
        a_tokens = math.exp(rng.gauss(0, ways["token_spread"]))
        b_tokens = a_tokens * math.exp(rng.gauss(math.log(ratio), ways["token_spread"]))
        return (rng.random() < ways["accept"], rng.random() < ways["accept"], size < 1, 1 - size, a_tokens, b_tokens)

    rows = []
    for _ in range(plan["planned_pairs"] // 2):
        first = draw()
        rows += [first, first if linked and rng.random() < ways["link"] else draw()]
    return rows


def simulate(plan: dict, runs: int = 200_000) -> dict:
    """How often the whole rule passes a truly better and a truly equal B (FR-22). The scenario values are
    assumptions; left-out pairs and the stop are not simulated. It writes nothing and prints nothing."""
    rng = random.Random(SEED)

    def share(better: bool, linked: bool) -> float:
        return sum(all(four_lines(trial(rng, plan, better, linked), plan["allowance"])["met"].values())
                   for _ in range(runs)) / runs

    return {"better": {"independent": share(True, False), "linked": share(True, True)},
            "equal": {"independent": share(False, False), "linked": share(False, True)},
            "runs": runs, "seed": SEED, "scenarios": plan["scenarios"]}


NOT_RECORDED = "not recorded"
RUN_HEAD = ["case", "repeat", "side", "result", "reason", "lines added (code/tests)", "characters added",
            "input tokens", "cache write tokens", "cache read tokens", "output tokens", "seconds", "models served",
            "repair ran", "rulings"]
PAIR_HEAD = ["case", "repeat", "both accepted", "win", "cut"]
LINE_NAMES = {"acceptance": "acceptance line", "size": "size line", "line_cut": "line-cut line", "tokens": "token line"}
NOT_INDEPENDENT = "The two pairs of one case are not independent, so 24 pairs are less evidence than 24 separate cases."
CLAIM = ["This result covers code tasks with tests that failed review twice, under the frozen configuration only.",
         "Later attempts and easy tasks: not tested.", "A PASS adopts nothing."]


def show(value: object) -> str:
    """A number of any size, rounded to four decimals for reading; str() alone refuses over 4300 digits."""
    units = round(Fraction(value) * 10_000)
    full, rest = divmod(abs(units), 10_000)
    return "-" * (units < 0) + str(Decimal(full)) + (f".{rest:04}".rstrip("0") if rest else "")


def part(cut: Fraction) -> str:
    """A cut as a fraction and a percentage."""
    below = f"/{show(cut.denominator)}" if cut.denominator > 1 else ""
    return f"{show(cut.numerator)}{below} ({show(cut * 100)}%)"


def cell(value: object) -> str:
    """A text on one line that a table and a UTF-8 file can hold, a whole number in full, else `not recorded`."""
    if type(value) is int:
        return show(value)
    if not isinstance(value, str):
        return NOT_RECORDED
    return " ".join(value.splitlines()).replace("|", "/").encode("utf-8", "replace").decode()


def table(head: list[str], rows: list[list[str]]) -> list[str]:
    return ["| " + " | ".join(r) + " |" for r in (head, ["---"] * len(head), *rows)] if rows else ["none"]


def run_row(line: dict) -> list[str]:
    """One valid run as a table row; a field only the report reads is `not recorded` when absent or misshapen."""
    added, served, repair, rulings = line["added"], line.get("served"), line.get("repair"), line.get("rulings")
    counted = isinstance(rulings, dict) and whole(rulings.get("not_keep")) and whole(rulings.get("came_back"))
    return [
        cell(line["case"]), str(line["repeat"]), line["side"], "accepted" if line["accepted"] else "not accepted",
        cell(line["reason"]) or "-", f"{show(added['total'])} ({show(added['code'])}/{show(added['tests'])})",
        show(added["chars"]) if whole(added.get("chars")) else NOT_RECORDED,
        *(show(line["tokens"][kind]) for kind in KINDS), show(line["seconds"]),
        cell(", ".join(dict.fromkeys(served))) if isinstance(served, list) and all(isinstance(s, str) for s in served)
        else NOT_RECORDED,
        ("yes" if repair else "no") if type(repair) is bool else NOT_RECORDED,
        "-" if line["side"] == "A"
        else f"not keep {show(rulings['not_keep'])}, came back {show(rulings['came_back'])}" if counted
        else NOT_RECORDED,
    ]


def five(values: list[Fraction], show=show) -> str:
    """Smallest value, quartiles and largest value of one measure over the both-accepted pairs, as exact fractions."""
    if not values:
        return "no both-accepted pair"
    low, mid, high = quantiles(values, n=4, method="inclusive") if len(values) > 1 else values * 3
    names = ("smallest", "lower quartile", "median", "upper quartile", "largest")
    return ", ".join(f"{name} {show(v)}" for name, v in zip(names, (min(values), low, mid, high, max(values)), strict=True))


def wilson(wins: int, n: int) -> str:
    """The share of wins with its 95% Wilson score range."""
    z2 = 1.96 ** 2
    mid, half = (wins + z2 / 2) / (n + z2), 1.96 * math.sqrt(wins * (n - wins) / n + z2 / 4) / (n + z2)
    return f"{wins} of {n} ({wins / n:.1%}), 95% range {max(0.0, mid - half):.1%} to {min(1.0, mid + half):.1%}"


def report(lines: list[dict], plan: dict, cases: dict) -> str:
    """The text of `results.md` (FR-16). For every input that `pairs` accepts it returns a text."""
    got, rule = pairs(lines, plan, cases), pass_rule(lines, plan, cases)
    both = [(p, r) for p, r in ((p, row(p)) for p in got["complete"]) if r[0] and r[1]]
    live, old = ([x for x in lines if bool(x.get("superseded")) is flag] for flag in (False, True))

    def name(pair: dict) -> str:
        return f"{cell(pair['case'])} repeat {pair['repeat']}"

    def tokens(some: list[dict]) -> dict:
        # summed over the lines themselves, each line once; a superseded line may hold anything
        return {side: sum(v for x in some if x.get("side") == side and isinstance(x.get("tokens"), dict)
                          for v in map(x["tokens"].get, KINDS) if whole(v)) for side in SIDES}

    def listed(title: str, items: list[str], note: str = "") -> list[str]:
        return [f"## {title}", "", *([note, ""] if note else []), *([f"- {item}" for item in items] or ["none"]), ""]

    done = {(p["case"], p["repeat"]) for p in got["complete"] + got["left_out"]}
    half = {(p["case"], p["repeat"]): next(side for side in SIDES if side in p) for p in got["half"]}
    spent_live, spent_old, measures = tokens(live), tokens(old), {
        # exact fractions: quartiles and sums of plain numbers would pass through floats, which overflow
        "lines added by A": [Fraction(p["A"]["added"]["total"]) for p, _ in both],
        "lines added by B": [Fraction(p["B"]["added"]["total"]) for p, _ in both],
        "cut": [r[3] for _, r in both], "tokens of A": [r[4] for _, r in both], "tokens of B": [r[5] for _, r in both],
        "seconds of A": [Fraction(p["A"]["seconds"]) for p, _ in both],
        "seconds of B": [Fraction(p["B"]["seconds"]) for p, _ in both]}
    ratios = [r[5] / r[4] for _, r in both if r[4]]
    gone = len(both) - len(ratios)
    skipped = f" ({gone} pair{'s' * (gone > 1)} skipped: A spent no tokens)" if gone else ""
    each = ", ".join(f"{s} {show(Fraction(spent_live[s], rule['accepted'][s])) if rule['accepted'][s] else 'no accepted run'}"
                     for s in SIDES)
    seconds = ", ".join(f"{s} {show(sum((Fraction(x.get('seconds', 0)) for x in live if x['side'] == s), Fraction(0)))}"
                        for s in SIDES)
    out = [
        '# Result of the "remove first" experiment (issue 1670)', "", "## In plain words", "",
        "Background: the experiment replays the third attempt of past tasks twice: side A is today's step, side B adds "
        f'a "what can be removed" list. This file is written from the recorded result lines: {rule["complete"]} of '
        f"{rule['planned']} planned pairs ran to the end. The last line is the verdict of the pass rule.",
        "What each answer does: No answer needed.",
        "Risks: the figures hold for the frozen configuration only, and a verdict of incomplete is no result. "
        + NOT_INDEPENDENT, "",
        "## Runs of complete pairs", "", *table(RUN_HEAD, [run_row(p[s]) for p in got["complete"] for s in SIDES]), "",
        "## Runs of pairs that did not finish", "", "These runs count in no pass line.", "",
        *table(RUN_HEAD, [run_row(p[half[p["case"], p["repeat"]]]) for p in got["half"]]), "",
        "## Complete pairs", "",
        *table(PAIR_HEAD, [[cell(p["case"]), str(p["repeat"]), *("yes" if x else "no" for x in (r[0] and r[1], all(r[:3]))),
                            part(r[3])] for p, r in ((p, row(p)) for p in got["complete"])]), "",
        "B accepted and A not accepted (these pairs are not wins): "
        + ("; ".join(name(p) for p in rule["b_only"]) or "none"), "",
        *listed("Left-out pairs", [f"{name(p)}: side {' and '.join(p['sides'])} broke twice; reasons: "
                                   + "; ".join(map(cell, p["reason"])) for p in got["left_out"]]),
        "Valid lines kept from left-out pairs; they count on neither side:", "",
        *table(RUN_HEAD, [run_row(p["kept"]) for p in got["left_out"] if p["kept"]]), "",
        *listed("Broken runs", [f"{name(x)} side {x['side']}: {cell(x['reason'])}" for x in got["broken"]]),
        *listed("Lines that came after a side broke twice",
                [f"{name(x)} side {x['side']}, {x['state']}: {cell(x['reason']) or '-'}" for x in got["late"]]),
        *listed("Superseded lines", [", ".join(f"{key} {cell(x.get(key))}"
                                               for key in ("case", "side", "repeat", "state", "reason")) for x in old]),
        *listed("Replaced cases", [f"{cell(e['case'])} replaced by {cell(e['by'])}: {cell(e['reason'])}"
                                   for e in cases.get("replaced", [])]),
        *listed("Pairs not run to the end", [f"{cell(c)} repeat {r}" + (f" (side {half[c, r]} is in)" if (c, r) in half else "")
                                             for c in planned_cases(cases) for r in (1, 2) if (c, r) not in done]),
        *listed("Spread over the both-accepted pairs", [f"{title}: {five(values, part if title == 'cut' else show)}"
                                                        for title, values in measures.items()]),
        *listed("Reported, not judged", [
            f"Tokens of all runs that are not superseded: A {show(spent_live['A'])}, B {show(spent_live['B'])}. "
            f"Tokens of superseded lines: A {show(spent_old['A'])}, B {show(spent_old['B'])}.",
            f"Median of the per-pair token ratios (B divided by A): {show(median(ratios)) if ratios else 'none'}{skipped}",
            f"Tokens per accepted result: {each}.",
            f"Seconds of all runs that are not superseded: {seconds}.",
            f"Share of both-accepted pairs where B is smaller: {wilson(rule['w'], rule['n']) if rule['n'] else 'none'}. "
            + NOT_INDEPENDENT]),
        f"Cases that changed no file under src/, scripts/ or plugins/: {show(plan['no_product_change']['scored'])} of "
        f"the scored cases, {show(plan['no_product_change']['pilot'])} of the pilot cases.", "",
        *listed("Differences from today's live step", map(cell, plan["differences"])),
        "## What this result may claim", "", *CLAIM, "",
        *listed("Pass lines", [f"{LINE_NAMES[key]}: {'met' if line['met'] else 'not met'} ({line['number']})"
                               for key, line in rule["lines"].items()]),
        rule["why"], "", rule["verdict"], ""]
    return "\n".join(out)
