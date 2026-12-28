"""Write the records, the raw-file index and `result.md` of the scored runs (issue 1667, part 08): exit 0, 3, 2."""

import csv
import hashlib
import io
import json
import re
import statistics
import subprocess
import sys
from pathlib import Path

import freeze
import score

SUITE = Path(score.__file__).resolve().parent
PLAN = SUITE / "PLAN.md"
FIGURES = ("seconds", "USD", "input", "output", "cache_read", "cache_write")
KEY = re.compile(r"gh[pousr]_[A-Za-z0-9]{16,}|github_pat_[A-Za-z0-9_]{20,}|(?:AKIA|ASIA)[0-9A-Z]{16}")
DEPARTURES = ("Departure from FR-16", "F3, second", "Job J4 adjusted", "J4 was not refused", "J5 and J6")

def figures(r):
    usd = [step.get("usd") for step in r.get("steps") or []]
    short = any(key.startswith("tokens:") for key in r.get("nulls") or {})
    tokens = {} if short else r.get("tokens") or {}
    total = None if not usd or None in usd else round(sum(usd), 3)
    return {"seconds": r.get("seconds"), "USD": total, **{kind: tokens.get(kind) for kind in FIGURES[2:]}}

def shown(value):
    return "not recorded" if value is None else str(value).replace("|", "\\|")

def table(head, rows):
    return ["| " + " | ".join(map(shown, row)) + " |" for row in (head, ["---"] * len(head), *rows)]

def section(title):
    body = PLAN.read_text(encoding="utf-8").split(f"\n## {title}")[1]
    return body.split("\n", 1)[1].split("\n## ")[0].strip()

def index(runs):
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(("path", "bytes", "lines", "sha256"))
    for path in sorted(p for p in runs.rglob("*") if p.is_file() and p != runs / "raw-index.csv"):
        data = path.read_bytes()
        count = data.count(b"\n") + (bool(data) and not data.endswith(b"\n"))
        writer.writerow((path.relative_to(runs).as_posix(), len(data), count, hashlib.sha256(data).hexdigest()))
    return out.getvalue()

def unrecorded(runs, ids):
    for started in sorted(runs.glob("*/started.json")):
        try:
            frozen = json.loads(started.read_text(encoding="utf-8")).get("manifest_sha256")
        except (OSError, ValueError, AttributeError):
            frozen = freeze.manifest_hash()
        if frozen == freeze.manifest_hash() and started.parent.name not in ids:
            yield f"- {started.parent.name}"

def left_out(everything, used):
    frozen, left, before = freeze.manifest_hash(), set(), 0
    for r in everything:
        if r.get("freeze") != frozen:
            before += 1
        elif r.get("run_id") not in used:
            why = ("seeded run" if r.get("seeded") else "broken attempt" if r.get("outcome") == "BROKEN"
                   else "not counted: a stand-in record in a real arm, or other commands in arm A" if not score.counts(r, frozen)
                   else "a repeat of the baseline, or a clean copy that did not pass" if r.get("arm") == "A" else "extra run of a filled cell")  # fmt: skip
            left.add(f"- {r.get('run_id')}: {why} ({', '.join(r.get('reasons') or []) or 'no reason recorded'})")
    return [*sorted(left), f"- {before} record(s) from before the freeze: calibration and trial runs, never scored"]

def spread(chosen):
    groups = {}
    for (arm, job, fault, _), r in chosen.items():
        groups.setdefault((arm, job or "-", fault or "-"), []).append(r)
    for group, runs_of in groups.items():
        outcomes = ", ".join(shown(r.get("outcome", "noticed" if r.get("noticed") else "missed")) if r else "no verdict" for r in runs_of)
        for name in FIGURES:
            values = [v for r in runs_of if r and (v := figures(r)[name]) is not None]
            low = (min(values), statistics.median(values), max(values)) if values else (None, None, None)
            yield (*group, outcomes, name, *low, f"{len(values)} of {len(runs_of)}")

def build(records, everything, csv_text, runs):
    lines, missing = score.judge(records)
    if missing:
        return None, missing
    cells = [("C1", job, None, n) for job in score.JOBS for n in score.REPEATS]
    cells += [("B", score.fault(f)["job"], f, n) for f in score.FAULTS for n in score.REPEATS]
    cells += [("C2", job, None, 1) for job in score.JOBS] + [("A", None, f, None) for f in score.FAULTS]
    chosen = {cell: score.pick(records, *cell)[0] for cell in cells}
    model = [r for r in records if r["arm"] != "A"]
    bad = [f"- {r['run_id']}: {r['outcome']} ({', '.join(r['reasons'])})" for r in model if r["outcome"] != "PASS"]
    asked = [f"- {r['run_id']} {q.get('step')} {q.get('signal')} (counts: {q.get('counts')}): {' '.join(str(q.get('text')).split())}" for r in records for q in r.get("questions") or []]  # fmt: skip
    departures = [p for p in section("Calibration").split("\n\n") if p.startswith(DEPARTURES)]
    if len(departures) != len(DEPARTURES):
        raise freeze.Refused("departures-not-found", str(PLAN))
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=score.SUITE, capture_output=True, text=True).stdout.strip()
    keys = ("fault", "noticed", "tests_noticed", "lint_noticed", "timed_out", "clean_test_exit", "clean_lint_exit", "clean_timed_out")
    note = SUITE / "result-note.md"  # what happened while the runs were made
    parts = {
        "In plain words": [f"Background: {len(model)} judged runs of six small jobs, with and without four planted faults, the known-right answers (no model) among them.", "What each answer does: No answer needed.", f"Risks: {sum(ok for ok, _ in lines)} of 6 lines of the pass rule are met. It shows only what these jobs and faults can show."],
        "Pass rule": [f"{n}: {'met' if ok else 'not met'} ({said}). Rule: {score.LINES[n - 1][3:]}" for n, (ok, said) in enumerate(lines, 1)],
        "Each job and arm": ["Only the run the scorer uses for each cell.", "", *table(("arm", "job", "fault", "outcomes", "figure", "lowest", "median", "highest", "had a value"), spread(chosen))],
        "Each run": table(("run", "arm", "outcome", *FIGURES), [(r["run_id"], r["arm"], r["outcome"], *figures(r).values()) for r in model]),
        "Broken, void and failed runs": bad or ["None."],
        "Records left out": left_out(everything, {r["run_id"] for r in chosen.values() if r}),
        "Run folders with no record": list(unrecorded(runs, {r.get("run_id") for r in everything})) or ["None."],
        "Closing texts flagged as questions": asked or ["None."],
        "Ordinary checks (arm A)": table(keys, [[r.get(k) for k in keys] for r in records if r["arm"] == "A"]),
        "Known-right answers (arm C2)": table(("job", "outcome"), [(r["job"], r["outcome"]) for r in records if r["arm"] == "C2"]),
        "Differences from live use": [section("Differences from live use"), "", f"Jobs running at once in the scored model runs, as recorded: {', '.join(sorted({str(r.get('parallel')) for r in model if r['arm'] != 'C2'}))}. The known-right runs use no model and ran one at a time."],
        "Departures": ["The paragraphs below, up to the remarks on the runs, are copied from the calibration note: they describe the unscored trial runs made before the freeze.", "", "\n\n".join(departures), *(["", note.read_text(encoding="utf-8").strip()] if note.is_file() else [])],
        "What the numbers can and cannot show": [section("What the numbers can and cannot show").replace("The result must state that isolation", "Isolation"), "", "A fault missed by `make test` and `make lint` is not thereby missed by all of today's checks."],
        "Records": [
            f"`freeze.py verify` passed at commit {head}. The merged branch holds newer code under `src/`.",
            f"Raw-file index: `runs/raw-index.csv`, {csv_text.count(chr(10))} lines, sha256 {hashlib.sha256(csv_text.encode()).hexdigest()}; it stays out of git.",
            "The raw records exist only in this worktree, which is kept.",
        ],
    }  # fmt: skip
    out = ["# Result of the unattended-job suite (issue 1667)"]
    for title, body in parts.items():
        out += ["", f"## {title}", "", *body]
    return "\n".join([*out, "", "PASS" if all(ok for ok, _ in lines) else "FAIL", ""]), []

def main(argv=None):
    runs = SUITE / "runs"
    try:
        if (runs / "report-draft").exists():
            raise freeze.Refused("draft-left", "remove runs/report-draft before the index is made")
        freeze.verify()
        records = score.load(runs / "results.jsonl")
        everything = [json.loads(line) for line in (runs / "results.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
        csv_text = index(runs)
        result, missing = build(records, everything, csv_text, runs)
        if missing:
            print(f"not finished, no run yet: {', '.join(missing)}", file=sys.stderr)
            return 3
        kept = "".join(json.dumps(r, sort_keys=True) + "\n" for r in records)
        if KEY.search(kept) or KEY.search(result):
            raise freeze.Refused("key-found", "a record holds a GitHub or AWS key; nothing is written")
        freeze.verify()
    except freeze.Refused as refused:
        print(f"refused: {refused}", file=sys.stderr)
        return 2
    for path, body in ((runs / "raw-index.csv", csv_text), (SUITE / "results.jsonl", kept), (SUITE / "result.md", result)):
        path.write_text(body, encoding="utf-8")
    print(result.splitlines()[-1])
    return 0

if __name__ == "__main__":
    sys.exit(main())
