"""Pass rule, stop test, chance figures and report of the "remove first" experiment (issue 1670). No model call."""

from __future__ import annotations

import json
import math
import random
import re
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from statistics import median, quantiles

# the rule itself, as specification section 8 states it: fixed here, not read from the plan values
PAIRS_MIN, WINS, OF, CUT_MIN, LEFT_OUT_MAX = 10, 17, 24, Fraction(1, 5), 3
SEED = 1670  # of the simulation: the same call gives the same figures
SIDES = ("A", "B")
KINDS = ("input", "cache_write", "cache_read", "output")
SCENARIOS = {"accept": lambda v: 0 < v <= 1, "better_cut": lambda v: v < 1, "cut_spread": lambda v: v > 0,
             "better_tokens": lambda v: v > 0, "token_spread": lambda v: v > 0, "link": lambda v: 0 <= v <= 1}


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
