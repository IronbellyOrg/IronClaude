"""Score the issue 915 role-eval pilot.

Run inside the pilot directory: `uv run python score.py [RUN_DIR]` (gold.json from here; raw/, proxy-window.log
read from RUN_DIR, default here; results.json and results.md written to RUN_DIR) or `uv run python score.py --selftest`.

Attribution limit: the proxy log has no request id and is shared with other sessions, so a row is
matched by time order only (REQUEST line, then served line, then TIER line, all after the call started
and no later than the call's end; the served line is written before the call returns, and the next call
may start in the same second, so the window must not run past the end).
"""
import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

# probe type -> (requested picker id, native model id the gateway should serve, is a tier member)
MODELS = {
    "issue915-probe-base": ("sonnet", "claude-sonnet-5-5", False),
    "issue915-probe-sol": ("claude-gw-gpt-6.1-sol", "gpt-6.1-sol", True),
    "issue915-probe-terra": ("claude-gw-gpt-6.1-terra", "gpt-6.1-terra", True),
    "issue915-probe-wonder": ("claude-gw-muse-wonder-1.0", "muse-wonder-1.0", True),
    "issue915-probe-sol1m": ("claude-gw-gpt-6.1-sol[1m]", "gpt-6.1-sol", True),
}
REQ = re.compile(r"REQUEST alias=(\S+) -> real=(\S+)")
SERVED = re.compile(r"RESPONSE backend served model=(\S+)")
TIER = re.compile(r"TIER (\S+): (\S+) -> (\S+); answered status=200")
ANSWER = re.compile(r"^Q([1-9]): (PASS|FAIL)$")
EVIDENCE_SOURCE = "proxy log, matched by time order"
# the pilot matrix: eight scored calls (four types x two cards) and the [1m] receipt, each exactly once
EXPECTED_CALLS = sorted(
    [(k, c) for k in ("issue915-probe-base", "issue915-probe-sol", "issue915-probe-terra", "issue915-probe-wonder")
     for c in ("cardA", "cardB")] + [("issue915-probe-sol1m", "receipt")]
)


def matrix_complete(rows):
    """True only when every expected (type, card) call is present exactly once and nothing else is."""
    return sorted((r["type"], r["card"]) for r in rows) == EXPECTED_CALLS
SCORED = {"VALID", "VALID-WEAK", "FORMAT-INVALID"}  # outcomes that carry a score


def parse_log(text):
    out = []
    for line in text.splitlines():
        stamp, _, rest = line.partition(" ")
        try:
            out.append((datetime.fromisoformat(stamp), rest))
        except ValueError:
            continue
    return out


def parse_answers(text):
    """Nine lines `Q<n>: PASS|FAIL` in order, else None."""
    lines = [ln.strip() for ln in text.strip().splitlines() if ln.strip()]
    if len(lines) != 9:
        return None
    result = {}
    for i, ln in enumerate(lines, 1):
        m = ANSWER.match(ln)
        if not m or int(m.group(1)) != i:
            return None
        result[f"Q{i}"] = m.group(2)
    return result


def attribute(kind, start, end, log):
    """Return (outcome, reason, evidence lines, observed served ids) for one call."""
    requested, native, tiered = MODELS[kind]
    lo, hi = start - timedelta(seconds=1), end
    win = [(t, m) for t, m in log if lo <= t <= hi]
    reqs = [(t, m) for t, m in win if REQ.search(m)]
    served = [(t, SERVED.search(m).group(1)) for t, m in win if SERVED.search(m)]
    if kind == "issue915-probe-base":
        hit = [f"{t:%H:%M:%S} served {s}" for t, s in served if s == native]
        if not hit:
            return "INVALID", f"no served {native} line in window", [], [s for _, s in served]
        return "VALID-WEAK", "alias baseline: served line found, indistinguishable from other traffic", hit[:1], [native]
    if len(reqs) != 1:
        return "INVALID", f"{len(reqs)} REQUEST lines in window (need exactly 1)", [], []
    t0, line = reqs[0]
    alias, real = REQ.search(line).groups()
    if alias != requested.replace("[1m]", ""):
        return "INVALID", f"REQUEST alias {alias} is not {requested}", [], []
    if real != native:
        return "INVALID", f"REQUEST maps to {real}, expected {native}", [], []
    after = [(t, s) for t, s in served if t >= t0]
    observed = [s for _, s in after]
    if native not in observed:
        return "INVALID", f"served {observed} after the request, expected {native}", [], observed
    evidence = [f"{t0:%H:%M:%S} REQUEST alias={alias} -> real={real}"]
    evidence += [f"{t:%H:%M:%S} served {s}" for t, s in after if s == native][:1]
    if tiered:
        tiers = [(t, m) for t, m in win if t >= t0 and TIER.search(m) and TIER.search(m).group(3) == native]
        if not tiers:
            return "INVALID", f"no TIER line answered by {native} after the request", evidence, observed
        evidence.append(f"{tiers[0][0]:%H:%M:%S} {tiers[0][1]}")
    return "VALID", "", evidence, observed


def grade(kind, card, answer_text, gold, start, end, log):
    """One result row. An INVALID attribution stays INVALID with no score; a bad answer shape is FORMAT-INVALID with score 0."""
    requested, native, _ = MODELS[kind]
    outcome, reason, evidence, observed = attribute(kind, start, end, log)
    answers = None if card == "receipt" else parse_answers(answer_text)
    if card != "receipt" and answers is None and outcome in ("VALID", "VALID-WEAK"):
        outcome, reason = "FORMAT-INVALID", "answer is not nine lines Q1..Q9: PASS|FAIL"
    # the score is set only after the outcome is final
    if card == "receipt" or outcome not in SCORED:
        score = None
    elif outcome == "FORMAT-INVALID":
        score = 0
    else:
        score = sum(answers[q] == g for q, g in gold[card].items())
    return {"type": kind, "card": card, "requested": requested, "native": native, "observed": observed,
            "evidence_source": EVIDENCE_SOURCE, "outcome": outcome, "reason": reason, "evidence": evidence,
            "score": score, "effort": "inherited, not set", "context": "inherited, not set"}


def totals_of_18(rows):
    """Per model: the sum of its two card scores when both are scored (a FORMAT-INVALID 0 counts), else None."""
    totals = {}
    for kind in MODELS:
        mine = [r for r in rows if r["type"] == kind and r["card"] != "receipt"]
        scored = len(mine) == 2 and all(r["outcome"] in SCORED for r in mine)
        totals[kind] = sum(r["score"] for r in mine) if scored else None
    return totals


def main(pilot, run):
    gold = json.loads((pilot / "gold.json").read_text())
    log = parse_log((run / "proxy-window.log").read_text())
    rows = []
    for rec in (json.loads(ln) for ln in (run / "raw" / "calls.jsonl").read_text().splitlines() if ln.strip()):
        kind, card = rec["type"], rec["card"]
        text = (run / "raw" / f"{kind}-{card}.txt").read_text() if card != "receipt" else ""
        rows.append(grade(kind, card, text, gold, datetime.fromisoformat(rec["start"]),
                          datetime.fromisoformat(rec["end"]), log))
    totals = totals_of_18(rows)
    (run / "results.json").write_text(json.dumps({"rows": rows, "totals_of_18": totals}, indent=2))
    md = ["| type | card | requested id | expected native | observed served id | evidence source | outcome | score of 9 | effort | context | evidence |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        ev = "; ".join(r["evidence"]) or r["reason"]
        obs = ", ".join(dict.fromkeys(r["observed"])) or "none"
        md.append(f"| {r['type']} | {r['card']} | {r['requested']} | {r['native']} | {obs} | {r['evidence_source']} | "
                  f"{r['outcome']} | {r['score']} | {r['effort']} | {r['context']} | {ev} |")
    md += ["", "Totals out of 18 (both cards VALID): " + ", ".join(f"{k}={v}" for k, v in totals.items())]
    (run / "results.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    if not matrix_complete(rows):
        print("INCOMPLETE: the calls are not exactly the nine expected (type, card) pairs", file=sys.stderr)
        return 1
    return 0 if all(r["outcome"].startswith("VALID") for r in rows) else 1


def selftest():
    def t(s): return datetime.fromisoformat(f"2026-11-30T21:00:{s:02d}")  # noqa: E704
    good = [(t(3), "REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol"),
            (t(4), "RESPONSE backend served model=gpt-6.1-sol"),
            (t(4), "TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0")]
    slow = [good[0], (t(8), good[1][1]), (t(8), good[2][1])]
    nine = "\n".join(f"Q{i}: PASS" for i in range(1, 10))
    gold = {"cardA": {f"Q{i}": "PASS" for i in range(1, 10)}}
    sol = "issue915-probe-sol"
    gold["cardB"] = gold["cardA"]
    ok_row = grade(sol, "cardA", nine, gold, t(2), t(6), good)
    bad_row = grade(sol, "cardB", "Q1: PASS", gold, t(2), t(6), good)
    inv_row = grade(sol, "cardB", nine, gold, t(2), t(6), good[1:])
    cases = [
        ("VALID named", attribute(sol, t(2), t(6), good)[0], "VALID"),
        ("VALID named, slow call", attribute(sol, t(2), t(9), slow)[0], "VALID"),
        ("VALID named, next call's REQUEST two seconds after this call's end", attribute(sol, t(2), t(6),
            good + [(t(8), "REQUEST alias=claude-gw-muse-wonder-1.0 -> real=muse-wonder-1.0")])[0], "VALID"),
        ("VALID weak baseline", attribute("issue915-probe-base", t(2), t(6),
            [(t(4), "RESPONSE backend served model=claude-sonnet-5-5")])[0], "VALID-WEAK"),
        ("VALID weak baseline with another session's REQUEST", attribute("issue915-probe-base", t(2), t(6),
            [good[0], (t(4), "RESPONSE backend served model=claude-sonnet-5-5")])[0], "VALID-WEAK"),
        ("INVALID substituted", attribute(sol, t(2), t(6),
            [good[0], (t(4), "RESPONSE backend served model=claude-opus-5-5")])[0], "INVALID"),
        ("INVALID missing REQUEST", attribute(sol, t(2), t(6), good[1:])[0], "INVALID"),
        ("INVALID two REQUEST", attribute(sol, t(2), t(6),
            good + [(t(5), "REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra")])[0], "INVALID"),
        ("INVALID tier member without TIER", attribute(sol, t(2), t(6), good[:2])[0], "INVALID"),
        ("VALID [1m] receipt", grade("issue915-probe-sol1m", "receipt", "", gold, t(2), t(6), good)["outcome"], "VALID"),
        ("FORMAT-INVALID outcome", grade(sol, "cardA", "Q1: PASS\nQ2: PASS", gold, t(2), t(6), good)["outcome"], "FORMAT-INVALID"),
        ("FORMAT-INVALID score is 0", grade(sol, "cardA", "Q1: PASS\nQ2: PASS", gold, t(2), t(6), good)["score"], 0),
        ("INVALID attribution stays visible", grade(sol, "cardA", "bad", gold, t(2), t(6), good[1:])["outcome"], "INVALID"),
        ("valid answers are scored", grade(sol, "cardA", nine, gold, t(2), t(6), good)["score"], 9),
        ("INVALID attribution with bad answer has no score", grade(sol, "cardA", "bad", gold, t(2), t(6), good[1:])["score"], None),
        ("INVALID attribution with good answer has no score", grade(sol, "cardA", nine, gold, t(2), t(6), good[1:])["score"], None),
        ("FORMAT-INVALID counts 0 in total", totals_of_18([ok_row, bad_row])[sol], 9),
        ("INVALID row blocks the total", totals_of_18([ok_row, inv_row])[sol], None),
        ("one card missing blocks the total", totals_of_18([ok_row])[sol], None),
        ("empty call list is not a complete matrix", matrix_complete([]), False),
        ("full matrix is complete", matrix_complete([{"type": k, "card": c} for k, c in EXPECTED_CALLS]), True),
        ("a duplicate call and a missing call is not complete",
         matrix_complete([{"type": k, "card": c} for k, c in EXPECTED_CALLS[1:]] + [{"type": EXPECTED_CALLS[1][0], "card": EXPECTED_CALLS[1][1]}]), False),
    ]
    for name, got, want in cases:
        assert got == want, f"{name}: got {got!r}, want {want!r}"
        print(f"ok {name}")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        here = Path(__file__).resolve().parent
        args = [a for a in sys.argv[1:] if not a.startswith("--")]
        sys.exit(main(here, Path(args[0]).resolve() if args else here))
