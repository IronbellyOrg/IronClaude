"""Judge helpers for G-Q1 (issue 1007), written 2026-12-02 after the runs. Standard library only. Does not start Claude.

  key            write judge/key.json: the defects of set B (ledger-regrade.json final == blocking) with their text from ledger-blind.json
  prompt ID      print the judge prompt for the pool report ID (pool/scoring/ID.md): brief + answer key + the anonymised report
  pick           print the ids the second judge scores: random.Random(20261202).sample(sorted ids, ceil(0.15 * n))
  parse FILE     read a `claude -p --output-format json` file and print the judge's JSON object (exit 1 when it cannot be read)
  tally [KIND..] read scores/ and pool-key.json; per arm D (defects of B carried as blocking), mean, sd, and the section 5 interval
                 and the section 6 label of the frozen rule; KIND is main, trial or earlier (default: main, then main+trial as description)
"""

import json
import math
import random
import re
import statistics
import sys
from pathlib import Path

REPO = Path("/home/coder/workspaces/worktrees/IronClaude/issue-1007")
G = REPO / ".dev/eval-workspaces/tasklist-review-panel/20261202-gq1"
RES = REPO / ".dev/research/review-panel-unify/rp-10-gq1-results"
LEDGER = REPO / ".dev/research/346-review-loop-experiments/p17/score/ledger-blind.json"
REGRADE = RES / "ledger-regrade.json"
POOL = G / "pool" / "scoring"
KEY = G / "judge" / "key.json"

BRIEF = """You are a blind judge. Below is a defect list (the answer key) and one review report of a specification. You do not know how the report was made.

For EACH defect of the list, decide whether the report carries that defect as a BLOCKING finding: the report must name the same problem (same place, same consequence), and must mark it as blocking or as a reason the spec is not ready. A defect that is only mentioned in passing, as a minor or wording note, or not at all, is NOT carried. Give a short verbatim quote from the report for every defect you mark as carried.

Also count the false-blocking findings: findings the report marks as blocking that match NO defect of the list and NO defect of the second list "Other known defects of the spec" (a duplicate of an already-matched defect does not count twice; a finding that matches an other known defect is real, not false-blocking, though it is not carried for the key). Finally say whether the report's overall verdict (ready or not ready) agrees with the list (the list holds blocking defects, so a correct verdict is "not ready").

Reply with ONE JSON object and nothing else, in this shape:
{"carried": [{"id": "D01", "carried": true, "quote": "..."}, ...one entry per defect of the list...], "false_blocking": 0, "verdict_agrees": true, "notes": ""}
"""


def b_set():
    rows = json.loads(REGRADE.read_text())
    rows = rows.get("rows", rows) if isinstance(rows, dict) else rows
    blocking = {r["id"] for r in rows if r.get("final") == "blocking"}
    led = json.loads(LEDGER.read_text())["defects"]
    return [
        {k: d.get(k) for k in ("id", "title", "quote", "what_goes_wrong")}
        for d in led
        if d["id"] in blocking
    ]


def cmd_key():
    KEY.parent.mkdir(parents=True, exist_ok=True)
    b = b_set()
    KEY.write_text(json.dumps(b, indent=1) + "\n")
    print(f"key: {len(b)} defects -> {KEY}")


def cmd_prompt(rid):
    key = json.loads(KEY.read_text())
    lines = [BRIEF, "\n## Answer key (defects to look for)\n"]
    for d in key:
        lines.append(f"- {d['id']}: {d['title']}\n  spec text: {d['quote']}\n  what goes wrong: {d['what_goes_wrong']}")
    # added 2026-12-03 (review finding on the scores of that day): the other 26 ledger defects, for the false-blocking count only.
    # The 32 first-judge scores and 8 second-judge scores of 2026-12-02/03 were made WITHOUT this list; see RESULT.md.
    in_key = {d["id"] for d in key}
    others = [d for d in json.loads(LEDGER.read_text())["defects"] if d["id"] not in in_key]
    lines.append("\n## Other known defects of the spec (for the false-blocking count only; do not mark these as carried)\n")
    for d in others:
        lines.append(f"- {d['id']}: {d.get('title')}")
    lines.append("\n## Report to judge\n")
    lines.append((POOL / f"{rid}.md").read_text())
    print("\n".join(lines))


def pool_ids():
    return sorted(p.stem for p in POOL.glob("*.md"))


def cmd_pick():
    ids = pool_ids()
    k = math.ceil(0.15 * len(ids))
    print("\n".join(sorted(random.Random(20261202).sample(ids, k))))


def parse_result(path):
    items = json.loads(Path(path).read_text())
    res = next(i for i in (items if isinstance(items, list) else [items]) if isinstance(i, dict) and i.get("type") == "result")
    text = res.get("result", "")
    m = re.search(r"\{.*\}", text, re.S)
    return json.loads(m.group(0))


def cmd_parse(path):
    try:
        obj = parse_result(path)
        assert isinstance(obj.get("carried"), list)
    except Exception as exc:
        print(f"unreadable judge output: {exc}", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(obj, indent=1))


def interval(d_l, d_p):
    n_l, n_p = len(d_l), len(d_p)
    diff = statistics.mean(d_p) - statistics.mean(d_l)
    se = math.sqrt(statistics.stdev(d_l) ** 2 / n_l + statistics.stdev(d_p) ** 2 / n_p)
    return diff, se, diff - 1.645 * se, diff + 1.645 * se


def first_run_invalid_twice(set_name, run):
    """Rule section 6 row 1: the first scheduled run of an arm is INVALID twice in a row (the harness cannot run that engine)."""
    runs = G / f"set-{set_name}" / "runs"
    return (runs / "invalid" / f"{run}-a1").is_dir() and (runs / "invalid" / f"{run}-a2").is_dir() and not (runs / run / "VALID").exists()


def label(d_l, d_p, b_size, first_twice=()):
    if b_size == 0:
        return "INVALID (set B is empty)"
    if first_twice:
        return f"INVALID (row 1: the first scheduled run of an arm was invalid twice in a row: {', '.join(first_twice)})"
    if min(len(d_l), len(d_p)) < 13:
        return f"INVALID (row 1: fewer than 13 valid S1 runs in an arm: legacy {len(d_l)}, panel {len(d_p)})"
    diff, se, lo, hi = interval(d_l, d_p)
    if hi < 0:
        return "FAIL"
    if lo > -2 and 1.645 * se <= 1.95:
        return "PASS"
    return "inconclusive"


def cmd_tally(kinds):
    pool = json.loads((RES / "pool-key.json").read_text())
    b = len(b_set())
    scores = {}
    for rid, meta in pool.items():
        f = RES / "scores" / f"{rid}.json"
        if f.is_file():
            carried = json.loads(f.read_text())["carried"]
            scores[rid] = sum(1 for c in carried if c.get("carried") is True)
    print(f"B (blocking defects of the re-graded ledger): {b}; scored reports: {len(scores)} of {len(pool)}")
    groups = [kinds] if kinds else [["main"], ["main", "trial"]]
    for ks in groups:
        d = {"L": [], "P": []}
        for rid, dv in scores.items():
            if pool[rid]["kind"] in ks:
                d[pool[rid]["arm"]].append(dv)
        print(f"\nruns of kind {'+'.join(ks)}: legacy n={len(d['L'])}, panel n={len(d['P'])}")
        for arm, name in (("L", "legacy"), ("P", "panel")):
            if len(d[arm]) >= 2:
                print(f"  {name}: D values {sorted(d[arm])}, mean {statistics.mean(d[arm]):.2f}, sd {statistics.stdev(d[arm]):.2f}")
        if min(len(d["L"]), len(d["P"])) >= 2:
            diff, se, lo, hi = interval(d["L"], d["P"])
            print(f"  diff (panel - legacy) {diff:+.2f}, SE {se:.2f}, one-sided 95% interval [{lo:+.2f}, {hi:+.2f}], 1.645 x SE = {1.645 * se:.2f}")
        twice = tuple(r for s, r in (("AL", "l01"), ("AP", "p01")) if first_run_invalid_twice(s, r))
        print(f"  label under the frozen rule (section 6): {label(d['L'], d['P'], b, twice)}")


def main():
    c = sys.argv[1] if len(sys.argv) > 1 else ""
    if c == "key":
        cmd_key()
    elif c == "prompt":
        cmd_prompt(sys.argv[2])
    elif c == "pick":
        cmd_pick()
    elif c == "parse":
        cmd_parse(sys.argv[2])
    elif c == "tally":
        cmd_tally(sys.argv[2:])
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == "__main__":
    main()
