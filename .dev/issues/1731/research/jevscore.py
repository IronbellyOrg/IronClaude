"""The winner rule and the scorer of the issue 1731 study. Reads saved files, writes nothing.

``jevscore.py <study data folder>`` prints the present form's saved figures.
``score`` also reads the candidate records that the runner of this issue saved.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import statistics
import sys
from dataclasses import dataclass
from pathlib import Path


def _load_forms():
    if "jev1731_forms" not in sys.modules:
        path = Path(__file__).resolve().with_name("jevforms.py")
        spec = importlib.util.spec_from_file_location("jev1731_forms", path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
    return sys.modules["jev1731_forms"]


forms = _load_forms()
study = forms.load("jev1731_study", forms.STUDY / "run.py")

SETS = {"s0": "s0", "holdout": "today"}  # set -> pool; s1k and s10k are never read
MARKS = ("Overlap", "Duplicate")
PRESENT_LIMIT = 0.23
LIMIT_RULE = {"margin": 0.08, "floor": 0.05, "ceiling": 1.0}
OTHERS = 60
SAMPLE_FORM_TOKENS = 5_000_000  # one form in the sample step
ALL_STEPS_TOKENS = 40_000_000


@dataclass(frozen=True)
class Check:
    """One new issue against one issue list, with what the saved runs say about it."""

    set_name: str
    new: int
    records: tuple  # the case list's issue records
    description: str
    targets: tuple  # one per pair
    marked: frozenset  # saved Overlap or Duplicate issues of any pair
    protected: frozenset
    withheld: frozenset  # secret-like lines: not sent, protect nothing
    present: dict  # number -> highest of the four saved answers
    tokens: int
    seconds: float

    @property
    def key(self) -> str:
        return f"{self.set_name}-{self.new}"

    @property
    def sendable(self) -> list[int]:
        return sorted(
            r["number"] for r in self.records if r["number"] not in self.withheld
        )

    @property
    def known(self) -> set[int]:
        """The targets and saved Overlap or Duplicate issues that can be sent."""
        return set(self.sendable) & (set(self.targets) | self.marked)


def _read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def records_root(data: Path) -> Path:
    found = sorted(p for p in (data / "records").iterdir() if p.is_dir())
    if len(found) != 1:
        raise SystemExit(
            f"expected one freeze folder in the records, found {len(found)}"
        )
    return found[0]


def _attempt(root: Path, arm: str, set_name: str, pair: str) -> dict:
    attempt = _read(root / arm / set_name / f"{pair}.json")["attempts"][-1]
    if attempt["status"] != "ok":
        raise SystemExit(f"saved {arm} record {set_name}/{pair} is not ok")
    return attempt


def load_checks(data: Path) -> list[Check]:
    root = records_root(data)
    checks = []
    for set_name, pool_name in SETS.items():
        pool = {r["number"]: r for r in _read(data / "pools" / f"{pool_name}.json")}
        grouped: dict[int, list] = {}
        for case in sorted((data / "cases" / set_name).iterdir()):
            info = _read(case / "case.json")
            grouped.setdefault(info["new"], []).append((info["existing"], case, info))
        for new, pairs in sorted(grouped.items()):
            pairs.sort()
            descriptions = {
                (case / "description.md").read_text(encoding="utf-8")
                for _, case, _ in pairs
            }
            lists = {tuple(sorted(info["numbers"])) for _, _, info in pairs}
            if len(descriptions) != 1 or len(lists) != 1:
                raise SystemExit(f"the pairs of {set_name}-{new} differ in their input")
            records = tuple(pool[n] for n in lists.pop())
            withheld = frozenset(forms.issue_lines("B", list(records))[1])
            marked, protected, scored = set(), set(), []
            for existing, case, _ in pairs:
                jev = _attempt(root, "jev", set_name, case.name)
                rulings = _attempt(root, "baseline", set_name, case.name)["rulings"]
                present = {int(n): max(p) for n, p in jev["jev_probabilities"].items()}
                found = {int(n) for n, ruling in rulings.items() if ruling in MARKS}
                marked |= found
                protected |= {
                    n
                    for n in found | {existing}
                    if present.get(n, 0) >= PRESENT_LIMIT and n not in withheld
                }
                scored.append((present, jev))
            # pairs[0] has the lowest existing number: its record stands for the check
            present, jev = scored[0]
            checks.append(
                Check(
                    set_name,
                    new,
                    records,
                    descriptions.pop(),
                    tuple(existing for existing, _, _ in pairs),
                    frozenset(marked),
                    frozenset(protected),
                    withheld,
                    present,
                    jev["jev_tokens"]["input"],
                    jev["seconds"]["screen"],
                )
            )
    return checks


def sample(check: Check) -> list[int]:
    """Every target and saved Overlap or Duplicate, plus 60 others in a fixed order."""

    def place(n: int) -> str:
        return hashlib.sha256(f"{check.set_name}:{check.new}:{n}".encode()).hexdigest()

    known = check.known
    others = sorted(set(check.sendable) - known, key=place)[:OTHERS]
    return sorted(known | set(others))


def step_numbers(check: Check, step: str) -> list[int]:
    return sample(check) if step == "sample" else check.sendable


def result_path(results: Path, form: str, step: str, check: Check) -> Path:
    return results / form / step / f"{check.key}.json"


def complete(form: str, record: dict, numbers: list[int]) -> bool:
    for n in numbers:
        answers = record["answers"].get(str(n), {})
        if not set(forms.question_names(form)) <= set(answers):
            return False
        if form == "D" and answers["shared_work"] >= forms.GATE:
            if not set(forms.question_names("D", 2)) <= set(answers):
                return False
    return True


def load_results(
    results: Path, form: str, step: str, checks: list[Check], freeze: str
) -> dict[str, dict]:
    """The complete records sent under this freeze, by check."""
    found = {}
    for check in checks:
        path = result_path(results, form, step, check)
        if not path.is_file():
            continue
        record = _read(path)
        if record["freeze"] == freeze and complete(
            form, record, step_numbers(check, step)
        ):
            found[check.key] = record
    return found


def _figures(checks: list[Check], scores: dict, limit: float) -> dict:
    """Counts only. ``scores`` maps a check to the scores of the issues it was asked."""
    kept = {
        c.key: {n for n, s in scores[c.key].items() if s >= limit}
        for c in checks
        if c.key in scores
    }
    lengths = [len(numbers) for numbers in kept.values()]
    return {
        "targets_kept": sum(
            t in kept.get(c.key, ()) for c in checks for t in c.targets
        ),
        "targets": sum(len(c.targets) for c in checks),
        "marked_kept": sum(len(c.marked & kept.get(c.key, set())) for c in checks),
        "marked": sum(len(c.marked) for c in checks),
        "median": statistics.median(lengths),
        "total": sum(lengths),
        "limit": limit,
    }


def present_row(step: str, checks: list[Check]) -> dict:
    """The present form's saved figures; tokens and seconds are those of the full list."""
    scores = {
        c.key: {n: c.present[n] for n in step_numbers(c, step) if n in c.present}
        for c in checks
    }
    return _figures(checks, scores, PRESENT_LIMIT) | {
        "checks": len(checks),
        "tokens": sum(c.tokens for c in checks),
        "seconds": round(sum(c.seconds for c in checks), 1),
        "passed": True,
    }


def form_row(checks: list[Check], records: dict[str, dict]) -> dict:
    scores = {
        key: {int(n): max(answers.values()) for n, answers in r["answers"].items()}
        for key, r in records.items()
    }
    protected = [
        scores[c.key][n] for c in checks if c.key in scores for n in c.protected
    ]
    limit = study.threshold_for(protected, LIMIT_RULE) if protected else PRESENT_LIMIT
    return _figures(checks, scores, limit) | {
        "checks": len(records),
        "tokens": sum(p["tokens"] for r in records.values() for p in r["passes"]),
        "seconds": round(sum(r["seconds"] for r in records.values()), 1),
        "passed": len(records) == len(checks) and all(s >= limit for s in protected),
    }


def project(form: str, checks: list[Check], records: dict[str, dict]) -> dict[str, int]:
    """Tokens of the sample step and of the full list, from the sample records.

    A check with a record is scaled from its own tokens; one without takes the
    pooled rate of those that have one, with every known issue passing the gate.
    """

    def gate(check: Check, record: dict) -> tuple[int, int, int]:
        """Known issues and other issues past form D's gate, and the others asked."""
        passed = {
            n
            for n in sample(check)
            if record["answers"][str(n)]["shared_work"] >= forms.GATE
        }
        others = set(sample(check)) - check.known
        return len(passed & check.known), len(passed & others), len(others)

    got = [(c, records[c.key]) for c in checks if c.key in records]

    def pooled(stage: int, field: str) -> int:
        return sum(
            r["passes"][stage][field] for _, r in got if len(r["passes"]) > stage
        )

    rate = pooled(0, "tokens") / pooled(0, "issues")
    per_second, share = 0.0, 0.0
    if form == "D":
        counts = [gate(c, r) for c, r in got]
        share = sum(p for _, p, _ in counts) / max(1, sum(t for _, _, t in counts))
        if pooled(1, "issues"):
            per_second = pooled(1, "tokens") / pooled(1, "issues")

    totals = {"sample": 0.0, "full": 0.0}
    for check in checks:
        record = records.get(check.key)
        known = len(check.known)
        first, again, k, r = rate, per_second, known, share
        if record:
            passes = record["passes"]
            first = passes[0]["tokens"] / passes[0]["issues"]
            if form == "D":
                k, passed, others = gate(check, record)
                r = passed / max(1, others)
                again = (
                    passes[1]["tokens"] / passes[1]["issues"]
                    if len(passes) > 1
                    else 0.0
                )
        for step in totals:
            size = len(step_numbers(check, step))
            totals[step] += first * size
            if form == "D":
                totals[step] += again * (k + r * (size - known))
    return {step: round(value) for step, value in totals.items()}


def order(entries: dict, present: tuple[int, int]) -> list[str]:
    """Rank forms from ``{form: (list length, tokens)}``; ``present`` is the same pair.

    A longer list than the present form's is out, and so is a list within 5 percent
    of the present form's that does not use fewer tokens than it.
    """
    left = {
        form: (length, tokens)
        for form, (length, tokens) in entries.items()
        if length <= present[0]
        and not (present[0] * 100 <= length * 105 and tokens >= present[1])
    }
    ranked = []
    while left:
        shortest = min(length for length, _ in left.values())
        tied = [f for f, (length, _) in left.items() if length * 100 <= shortest * 105]
        best = min(tied, key=lambda f: (left[f][1], left[f][0], f))
        ranked.append(best)
        del left[best]
    return ranked


def advance(ranked: list[str], projected: dict[str, int], spent: int) -> list[str]:
    """The first form that fits, and the next one in the order if both fit."""
    for place, form in enumerate(ranked):
        total = spent + projected[form]
        if total <= ALL_STEPS_TOKENS:
            after = ranked[place + 1 : place + 2]
            return [form] + [
                f for f in after if total + projected[f] <= ALL_STEPS_TOKENS
            ]
    return []


def score(data: Path, results: Path, freeze: str, spent: int) -> dict:
    """Every figure of both steps, which forms advance, and the winner."""
    checks = load_checks(data)
    out: dict = {
        "pairs": sum(len(c.targets) for c in checks),
        "checks": len(checks),
        "targets_protected": sum(t in c.protected for c in checks for t in c.targets),
        "withheld": sum(len(c.withheld) for c in checks),
    }
    for step in ("sample", "full"):
        present = present_row(step, checks)
        rows, records = {}, {}
        for form in forms.FORMS:
            records[form] = load_results(results, form, step, checks, freeze)
            if records[form]:
                rows[form] = form_row(checks, records[form])
        out[step] = {"A": present} | rows
        passed = [f for f, row in rows.items() if row["passed"]]
        if step == "sample":
            out["projected"] = {f: project(f, checks, records[f]) for f in rows}
            tokens = {f: out["projected"][f]["full"] for f in passed}
        else:
            tokens = {f: rows[f]["tokens"] for f in passed}
        ranked = order(
            {f: (rows[f]["total"], tokens[f]) for f in passed},
            (present["total"], present["tokens"]),
        )
        if step == "sample":
            out["order"] = ranked
            out["advance"] = advance(ranked, tokens, spent)
            # A form is only left partly sampled when it would pass its sample limit.
            unfinished = [
                f
                for f, row in rows.items()
                if row["checks"] < len(checks)
                and out["projected"][f]["sample"] <= SAMPLE_FORM_TOKENS
            ]
            none_goes = rows and not unfinished and not out["advance"]
            out["winner"] = "A" if none_goes else None
        elif rows:
            out["winner"] = ranked[0] if ranked else "A"
    return out


def render(out: dict) -> str:
    """The report as text: counts and totals only."""
    lines = [
        f"pairs={out['pairs']} checks={out['checks']} "
        f"targets_protected={out['targets_protected']}/{out['pairs']} "
        f"withheld_lines={out['withheld']}"
    ]
    for step in ("sample", "full"):
        for form, row in out.get(step, {}).items():
            lines.append(
                f"{step} {form}: checks={row['checks']} "
                f"targets={row['targets_kept']}/{row['targets']} "
                f"marked={row['marked_kept']}/{row['marked']} "
                f"list_median={row['median']} list_total={row['total']} "
                f"tokens={row['tokens']} seconds={row['seconds']} "
                f"limit={row['limit']:.2f} {'pass' if row['passed'] else 'fail'}"
            )
    for form, tokens in out.get("projected", {}).items():
        lines.append(
            f"projected {form}: sample={tokens['sample']} full={tokens['full']}"
        )
    for name in ("order", "advance", "winner"):
        if name in out:
            lines.append(f"{name}={out[name]}")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: jevscore.py <study data folder>", file=sys.stderr)
        return 2
    checks = load_checks(Path(argv[0]))
    print(
        render(
            {
                "pairs": sum(len(c.targets) for c in checks),
                "checks": len(checks),
                "targets_protected": sum(
                    t in c.protected for c in checks for t in c.targets
                ),
                "withheld": sum(len(c.withheld) for c in checks),
                "full": {"A": present_row("full", checks)},
            }
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
