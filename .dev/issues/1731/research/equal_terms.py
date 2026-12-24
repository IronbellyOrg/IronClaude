"""Exploratory, made after the result was known: all six forms on the same terms.

``equal_terms.py <study data folder>`` reads the saved sample records of this freeze and
the present form's saved records. It sends nothing and prints counts only.
"""

from __future__ import annotations

import importlib.util
import statistics
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("jev1731_score", HERE / "jevscore.py")
jevscore = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = jevscore
spec.loader.exec_module(jevscore)
study = jevscore.study


def main(data: Path) -> None:
    checks = jevscore.load_checks(data)
    freeze = study.sha256_file(HERE / "freeze.json")
    scores = {
        "A": {
            (c.key, n): c.present[n]
            for c in checks
            for n in jevscore.sample(c)
            if n in c.present
        }
    }
    for form in jevscore.forms.FORMS:
        records = jevscore.load_results(
            HERE / "data/results", form, "sample", checks, freeze
        )
        if len(records) != len(checks):
            raise SystemExit(f"form {form}: {len(records)} of {len(checks)} checks")
        scores[form] = {
            (key, int(n)): max(answers.values())
            for key, record in records.items()
            for n, answers in record["answers"].items()
        }
    protected = [(c.key, n) for c in checks for n in sorted(c.protected)]
    targets = [(c.key, t) for c in checks for t in c.targets]
    marked = [(c.key, n) for c in checks for n in sorted(c.marked)]

    def row(form: str, limit: float) -> str:
        kept = {k for k, s in scores[form].items() if s >= limit}
        return (
            f"limit={limit:.2f} list_total={len(kept)} "
            f"protected_lost={sum(k not in kept for k in protected)} "
            f"targets={sum(k in kept for k in targets)}/{len(targets)} "
            f"marked={sum(k in kept for k in marked)}/{len(marked)}"
        )

    print(f"sample issues={len(scores['B'])} protected={len(protected)}")
    for margin in (0.08, 0.0):
        print(f"same margin for all six: {margin:.2f}")
        rule = jevscore.LIMIT_RULE | {"margin": margin}
        for form, found in scores.items():
            limit = study.threshold_for([found[k] for k in protected], rule)
            print(f"  {form} {row(form, limit)}")
    print("form D when the weakest protected issues may be lost")
    weakest = sorted(scores["D"][k] for k in protected)
    for lose in (1, 2, 3):
        print(f"  may_lose={lose} {row('D', weakest[lose])}")
    print("at the present limit 0.23")
    for form in scores:
        print(f"  {form} {row(form, jevscore.PRESENT_LIMIT)}")

    # A and B ask the same words; A repeats the issue line in each question. The groups
    # are picked without favouring either form (the 20 lowest by the two added up).
    known = [(c.key, n) for c in checks for n in sorted(c.known)]
    known = [k for k in known if k in scores["A"] and k in scores["B"]]
    others = [k for k in scores["B"] if k not in set(known) and k in scores["A"]]
    for name, keys in (
        (
            "the 20 weakest targets or saved matches",
            sorted(known, key=lambda k: scores["A"][k] + scores["B"][k])[:20],
        ),
        ("all targets or saved matches", known),
        ("all other sample issues", others),
    ):
        gaps = [scores["A"][k] - scores["B"][k] for k in keys]
        print(
            f"A minus B, {name}: issues={len(gaps)} "
            f"A_higher={sum(g > 0 for g in gaps)} B_higher={sum(g < 0 for g in gaps)} "
            f"median={statistics.median(gaps):+.2f}"
        )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
