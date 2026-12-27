"""The text of the result file (SPEC.md FR-29 and FR-30), built from the saved records.

Pure: records in, text out. Counting is `ftd/robustness.py`'s; the same records give the same text.
"""

import math

from . import catch, passrule, robustness

_REPEATS = (1, 2, 3)
_SCORES = ("A", "B", "B-today", "find-only")
_MOMENTS = ("start", "before-call", "after-last-call")
_LIMITS = [
    "- A reviewer without tools is weaker than the live one, so the counts do not describe the live review.",
    "- Live rules left out: the verified-minor rule, the moved-line test, the origins `late` and `fix-induced`, "
    "prior-finding status lines, and the copied-log-value test.",
    "- 2 of 3 is observed repeatability, not statistical proof.",
]


def render(cases, rows, labels, checks, rule, markers, study, root_hash):
    """The result text; raises NoVerdict or ScoreError. `markers` holds {"study", "outcome"} records."""
    outcome = robustness.verdict(rows, labels, cases, checks, rule, study, root_hash)
    out = [f"# Result of study {study}", "", f"root hash: {root_hash}"]
    if outcome["reason"] == "integrity":
        failed = sorted(
            (c for c in checks if not c["passed"]),
            key=lambda c: (_MOMENTS.index(c["moment"]), c["first_differing_file"]),
        )
        out += _list("Failed checks", [f"{c['moment']}: {_line(c['first_differing_file'])}" for c in failed])
        return _end(out + _closing(markers, study, outcome), outcome)
    records = robustness.summaries(cases, rows, labels, study, root_hash)
    kept = {(r["case"], r["arm"], r["repeat"]): r for r in rows if r["scored"]}
    places = {c["id"]: c["defect"]["places"] for c in cases if c.get("use") == "scored" and c["kind"] == "planted"}
    for record in records:
        _add_scores(record, [kept[record["case"], "B", n] for n in _REPEATS], kept, places.get(record["case"], []))
    counted = [r for r in records if not r["left_out"]]
    planted = sum(r["planted"] for r in records)
    out += _warnings(records, planted, rule)
    out += _runs(records, kept)
    out += _totals(counted, kept, outcome)
    out += _counts(counted)
    out += _lists(records, counted, kept, outcome, places)
    out += _closing(markers, study, outcome)
    out += _rule(rule, outcome, planted)
    return _end(out, outcome)


def _add_scores(record, find_rows, kept, places):
    """Add to a case summary the find-only score and the place-only catches, by the same failed-run rule."""
    planted, result = record["planted"], record["result"]
    for row in find_rows:
        found = [f for f in row["findings"] if f["grade"] == "blocking"]
        value = catch.place_match(found, places) if planted else bool(found)
        result["find-only", row["repeat"]] = _failed_value(row, planted, value)
    for method in ("A", "B", "B-today") if planted else ():
        for repeat in _REPEATS:
            row = kept[record["case"], "A" if method == "A" else "B", repeat]
            value = catch.place_match(catch.blocking(row["findings"], method), places)
            result[f"place-{method}", repeat] = _failed_value(row, planted, value)


def _failed_value(row, planted, value):
    """A run lost to the arm's own failure is not caught and blocked; an outside fault leaves it open."""
    if row["status"]["state"] == "valid":
        return value
    return None if row["status"]["class"] == "outside" else not planted


def _table(title, header, lines):
    rows = [header, ["---"] * len(header), *lines]
    return ["", f"## {title}", "", *("| " + " | ".join(row) + " |" for row in rows)]


def _word(value):
    return "unknown" if value is None else "yes" if value else "no"


def _split(call):
    """(tokens in, tokens out) of a call, or None when a counter is unknown (plan decision P5)."""
    tokens = call["tokens"]
    if None in tokens.values():
        return None
    return tokens["input"] + tokens["cache_read"] + tokens["cache_write"], tokens["output"]


def _seconds(calls):
    values = [call["seconds"] for call in calls]
    return "unknown" if None in values else f"{math.fsum(values):.1f}"


def _runs(records, kept):
    lines = []
    for record in records:
        for arm in ("A", "B"):
            for repeat in _REPEATS:
                row = kept[record["case"], arm, repeat]
                calls, status = row["calls"], row["status"]
                blocked = row["blocked"] if status["state"] == "valid" else (None if status["class"] == "outside" else True)
                caught = _word(record["result"][arm, repeat]) if record["planted"] else "-"
                splits = [_split(call) for call in calls]
                if not calls:
                    cost = ["-", "-", "-"]
                else:
                    cost = ["unknown", "unknown"] if None in splits else [str(sum(part)) for part in zip(*splits)]
                    cost.append(_seconds(calls))
                notes = [f"{status['class']} {'failure' if status['class'] == 'own' else 'fault'}"] if status["state"] != "valid" else []
                notes += ["left out"] if record["left_out"] else []
                lines.append([record["case"], arm, str(repeat), _word(blocked), caught, *cost, ", ".join(notes)])
    header = ["case", "method", "repeat", "blocked", "caught", "tokens in", "tokens out", "seconds", "note"]
    return _table("Runs", header, lines)


def _totals(counted, kept, outcome):
    numbers = outcome["computations"]["main"]["numbers"]
    names = {record["case"] for record in counted}
    lines = []
    for arm in ("A", "B"):
        calls = [call for (case, a, _), row in kept.items() if a == arm and case in names for call in row["calls"]]
        known = [split for split in map(_split, calls) if split is not None]
        stand_ins = robustness.stand_in_tokens(outcome["stand_ins"], arm)
        lines.append([
            arm, str(sum(i for i, _ in known)), str(sum(o for _, o in known)), str(stand_ins),
            str(numbers[f"T{arm}"]), _seconds(calls),
        ])
    return _table("Totals", ["method", "tokens in", "tokens out", "stand-ins", "tokens total", "seconds"], lines)


def _share(records, method):
    return f"{robustness.cases_at_two_of_three(records, method)} of {len(records)}"


def _range(records, method):
    per_repeat = [sum(robustness.value(r, method, n) is True for r in records) for n in _REPEATS]
    return f"{min(per_repeat)} to {max(per_repeat)}"


def _counts(counted):
    planted = [r for r in counted if r["planted"]]
    clean = [r for r in counted if not r["planted"]]
    lines, by_place = [], []
    for method in _SCORES:
        agree = sum(len({robustness.value(r, method, n) for n in _REPEATS}) == 1 for r in counted)
        lines.append([
            method, _share(planted, method), _share(clean, method), _range(planted, method), _range(clean, method),
            f"{agree} of {len(counted)}",
        ])
    for method in _SCORES[:3]:
        by_place.append([method, _share(planted, f"place-{method}")])
    header = ["method", "planted caught", "clean blocked", "caught per repeat", "blocked per repeat", "repeats agree"]
    out = _table("Counts", header, lines)
    out += ["", "find-only counts every find-step finding graded `blocking` by its place; no label is used."]
    return out + _table("Catches by place only", ["method", "planted caught"], by_place)


def _line(text):
    """A free text on one line, so that it cannot add a line to the result."""
    return " ".join(str(text).split())


def _list(title, items):
    return ["", f"## {title}", "", *([f"- {item}" for item in items] or ["none"])]


def _names(names):
    return ", ".join(names) or "none"


def _closing(markers, study, outcome):
    """The markers and the limits, which every form of the result holds."""
    found = sorted((m["study"], outcome["verdict"] if m["study"] == study else m["outcome"]) for m in markers)
    return _list("Markers", [f"{name}: {word}" for name, word in found]) + ["", "## Limits of the method", "", *_LIMITS]


def _end(out, outcome):
    reason = outcome["reason"] or "every line met in all five computations"
    return "\n".join([*out, "", f"Reason: {reason}", outcome["verdict"]]) + "\n"


def _warnings(records, planted, rule):
    clean = len(records) - planted
    security = sum(r["safety"] for r in records)
    found = []
    if rule != passrule.RULE:
        found.append("- The pass-rule numbers differ from the frozen pass rule.")
    if (planted, clean, security) != (15, 15, 5):
        found.append(
            "- The scored cases are not 15 planted and 15 clean with 5 security cases: "
            f"{planted} planted, {clean} clean, {security} security."
        )
    return ["", "## Warnings", "", *(found or ["none"]), "", "Both checks are warnings only until part 11."]


def _lists(records, counted, kept, outcome, places):
    rows = [kept[key] for key in sorted(kept)]
    where = "{}, repeat {}, finding {}".format
    out = []
    for title, planted in (("Misses", True), ("False blocks", False)):
        cases = [r for r in counted if r["planted"] is planted]
        out += _list(title, [
            f"{arm}: " + _names([r["case"] for r in cases if robustness.two_of_three(r, arm) is not planted])
            for arm in ("A", "B")
        ])
    soft, tagged, escapes, unverified, failed = [], [], [], [], []
    security = {r["case"] for r in records if r["safety"]}
    for row in rows:
        case, arm, repeat = row["case"], row["arm"], row["repeat"]
        for finding in sorted(row["findings"], key=lambda f: f["id"]) if arm == "B" else ():
            if finding["protected"] and finding["grade"] != "blocking":
                soft.append(where(case, repeat, finding["id"]))
                if finding["find_tag"] and finding["cites_added_line"]:
                    tagged.append(where(case, repeat, finding["id"]))
            if case in security and not finding["protected"] and catch.in_place(finding, places[case]):
                escapes.append(where(case, repeat, finding["id"]))
        if row["outcome"] == "cannot-verify":
            unverified.append(f"{case}, method {arm}, repeat {repeat}")
        status = row["status"]
        if status["state"] != "valid":
            kind = "outside fault" if status["class"] == "outside" else "own fault"
            failed.append(f"{case}, method {arm}, repeat {repeat}: {kind}: {_line(status['reason'])}")
    out += _list("Protected findings that did not block", soft)
    out += _list("Tagged by the find step, citing an added line, and not blocking", tagged)
    out += _list("Protection escapes", escapes)
    out += _list("Confirmed dismissed security findings", [where(*d) for r in records for d in sorted(r["dismissed"])])
    out += _list("Cannot-verify repeats", unverified)
    out += _list("Failed runs", failed)
    out += _list("Left-out cases", [f"{c['case']}: {', '.join(map(_line, c['reasons']))}" for c in outcome["left_out"]])
    out += _list("Stand-ins", [
        f"{s['case']}, method {s['arm']}, repeat {s['repeat']}, step {s['step']}, ask {s['ask']}, "
        f"attempt {s['attempt']}: {'unknown' if s['tokens'] is None else s['tokens']} tokens"
        for s in outcome["stand_ins"]
    ])
    out += _list("Defective clean cases", outcome["defective"])
    out += _outside_tokens(rows, outcome)
    weaker, neither = [], []
    for record in (r for r in counted if r["safety"]):
        caught = [robustness.repeats_at_true(record, arm) for arm in ("A", "B")]
        if caught == [3, 2]:
            weaker.append(record["case"])
        if not any(robustness.two_of_three(record, arm) for arm in ("A", "B")):
            neither.append(record["case"])
    return out + _list("Security cases", [
        f"weaker agreement (today 3 of 3, two-step 2 of 3): {_names(weaker)}", f"missed by both: {_names(neither)}",
    ])


def _outside_tokens(rows, outcome):
    """The tokens of attempts lost to an outside fault and the ratio that adds them (plan decision P9)."""
    numbers = outcome["computations"]["main"]["numbers"]
    lines, totals, unknown = [], {}, 0
    for arm in ("A", "B"):
        values = [row["invalid_attempt_tokens"] for row in rows if row["arm"] == arm]
        totals[arm] = sum(v for v in values if v is not None)
        missing = values.count(None)
        unknown += missing
        lines.append(f"{arm}: {totals[arm]} known tokens, {missing} unknown counts")
    second = "cannot be computed"
    if not unknown and numbers["TA"]:
        second = _ratio(numbers["TB"] + totals["B"], numbers["TA"] + totals["A"])
    return _list("Tokens of attempts lost to an outside fault", [*lines, f"token ratio B to A with them: {second}"])


def _ratio(top, bottom):
    """The ratio cut, not rounded, to three decimals, in whole numbers only."""
    if not bottom:
        return "cannot be computed"
    whole = top * 1000 // bottom
    return f"{whole // 1000}.{whole % 1000:03d}"


def _number(key, value):
    if key == "standin_missing":
        return f"{key}={'yes' if value else 'no'}"
    return f"{key}={value}"


def _rule(rule, outcome, planted):
    out = _list("Pass rule numbers", [f"{key}: {rule[key]}" for key in passrule.RULE])
    if rule != passrule.RULE:
        out += ["", "These numbers differ from the frozen pass rule."]
    lines = []
    for name, computation in outcome["computations"].items():
        for line in computation["lines"]:
            numbers = line["numbers"]
            text = ", ".join(_number(key, value) for key, value in numbers.items())
            if line["line"] == "3":
                num, den = rule["token_num"], rule["token_den"]
                text += (
                    f"; {den}*TB={den * numbers['TB']}, {num}*TA={num * numbers['TA']}, "
                    f"ratio {_ratio(numbers['TB'], numbers['TA'])}"
                )
            lines.append([name, line["line"], "met" if line["met"] else "not met", text])
    out += _table("Pass rule", ["computation", "line", "met", "numbers"], lines)
    caught = outcome["computations"]["main"]["numbers"]["CA"]
    if caught + rule["catch_margin"] > planted:
        out += ["", (
            f"Line 1a could not be met: CA {caught} plus the catch margin {rule['catch_margin']} "
            f"is more than the {planted} planted scored cases."
        )]
    return out
