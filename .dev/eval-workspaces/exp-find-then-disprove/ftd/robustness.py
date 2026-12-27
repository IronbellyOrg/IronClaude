"""The counts of a study, its four robustness checks and its verdict (SPEC.md sections 4 and 5).

Pure: records in, results out. The records are those of `ftd/formats.py`; plan decisions D2 to D10.
"""

from . import catch, passrule

ScoreError = catch.ScoreError
_ARMS, _REPEATS = ("A", "B"), (1, 2, 3)
_DISMISSED = ("disproved", "unproven")
# SPEC.md section 5.4, in the order the verdict names them
_COMPUTATIONS = (
    ("main", {}),
    ("R1", {"r1": True}),
    ("R2", {"r2": True}),
    ("R3", {"r3": True}),
    ("R4", {"r1": True, "r2": True, "r3": True}),
)


class NoVerdict(Exception):
    """A row or a label that the count needs is missing."""


def count(cases, rows, labels, study, root_hash):
    """The numbers of the pass rule, with the left-out cases, the stand-ins and the defective clean cases."""
    records = summaries(cases, rows, labels, study, root_hash)
    return {"numbers": numbers(records), **_lists(records)}


def verdict(rows, labels, cases, checks, rule, study, root_hash):
    """PASS or FAIL with the reason, and all five computations; raises NoVerdict or ScoreError."""
    if any((check["study"], check["root_hash"]) != (study, root_hash) for check in checks):
        raise ScoreError("a check record of another study")
    if not all(check["passed"] for check in checks):
        return {"verdict": "FAIL", "reason": "integrity", "computations": {}, **_lists([])}
    if not any(check["moment"] == "after-last-call" for check in checks):
        raise NoVerdict("no passing check record after the last call")
    records = summaries(cases, rows, labels, study, root_hash)
    computations = {}
    for name, changes in _COMPUTATIONS:
        found = numbers(records, **changes)
        computations[name] = {"numbers": found, **passrule.compute(found, rule)}
    reason = next((f"{name}: {c['reason']}" for name, c in computations.items() if not c["met"]), None)
    word = "PASS" if reason is None else "FAIL"
    return {"verdict": word, "reason": reason, "computations": computations, **_lists(records)}


def _lists(records):
    return {
        "left_out": [{"case": r["case"], "reasons": r["left_out"]} for r in records if r["left_out"]],
        "stand_ins": [s for r in records if not r["left_out"] for s in r["stand_ins"]],
        "defective": [r["case"] for r in records if r["defective"]],
    }


def summaries(cases, rows, labels, study, root_hash):
    """One summary per scored case, in case order.

    `result` holds caught or blocked under ("A" | "B" | "B-today", repeat); `dismissed` names the confirmed
    dismissed security findings as (case, repeat, finding id).
    """
    scored = {case["id"]: case for case in cases if case.get("use") == "scored"}
    kept = {}
    for row in (row for row in rows if row["scored"]):
        key = row["case"], row["arm"], row["repeat"]
        if row["case"] not in scored or key in kept:
            raise ScoreError(f"a row of an unknown case, or a doubled row: {key}")
        kept[key] = row
    if any((r["study"], r["root_hash"]) != (study, root_hash) for r in [*kept.values(), *labels]):
        raise ScoreError("a row or a label of another study")
    for row in kept.values():
        _check_stored(row, _places(scored[row["case"]]))
        _check_calls(row)
    answers = catch.answers(kept.values(), labels)
    missing = [(c, a, n) for c in sorted(scored) for a in _ARMS for n in _REPEATS if (c, a, n) not in kept]
    if missing:
        raise NoVerdict(f"missing rows: {missing}")
    largest = _largest_calls(kept.values())
    return [
        _summary(scored[c], [kept[c, a, n] for a in _ARMS for n in _REPEATS], answers, largest) for c in sorted(scored)
    ]


def _places(case):
    return case["defect"]["places"] if case["kind"] == "planted" else []


def _check_stored(row, places):
    """Stop when what a valid row stores does not follow from its own findings (D7)."""
    if row["status"]["state"] != "valid":
        return
    arm, findings = row["arm"], row["findings"]
    if arm == "B" and any(f["outcome"] is None and not f["protected"] for f in findings):
        raise ScoreError(f"an unprotected finding without an outcome: {row['case']}")
    blocking = catch.blocking(findings, arm)
    stored = [
        (row["place_match"], catch.place_match(blocking, places)),
        (row["blocked"], row["outcome"] == "blocks"),
        (row["outcome"] == "blocks", bool(blocking)),
    ]
    if arm == "B":
        today = catch.blocking(findings, "B-today")
        stored.append((row["b_today"]["place_match"], catch.place_match(today, places)))
        stored.append((row["b_today"]["blocked"], bool(today)))
    if any(value != recomputed for value, recomputed in stored):
        raise ScoreError(f"a stored value disagrees with the findings: {row['case']} {arm} {row['repeat']}")


def _check_calls(row):
    """Stop when a run that counts tokens has no record of a call it must have made (plan decision P14)."""
    valid = row["status"]["state"] == "valid"
    if not valid and row["status"]["class"] != "own":
        return
    needed = {"review"} if row["arm"] == "A" else {"find"}
    if row["arm"] == "B" and valid and any(not f["protected"] for f in row["findings"]):
        needed.add("disprove")
    if needed - {call["step"] for call in row["calls"]}:
        raise ScoreError(f"a run without its {sorted(needed)} call: {row['case']} {row['arm']} {row['repeat']}")


def _tokens(call):
    """The sum of the four counters, or None when one is unknown; a negative counter stops the count."""
    counters = call["tokens"].values()
    if any(value is not None and value < 0 for value in counters):
        raise ScoreError("a negative token count")
    return None if None in counters else sum(counters)


def _largest_calls(rows):
    """{(arm, step): the largest token sum of a valid call}, the stand-in of a timed-out call (D5)."""
    largest = {}
    for row in rows:
        for call in row["calls"]:
            tokens = _tokens(call)
            if tokens is not None and not call["timed_out"] and call["served_model"] == call["requested_model"]:
                key = row["arm"], call["step"]
                largest[key] = max(tokens, largest.get(key, 0))
    return largest


def _summary(case, rows, answers, largest):
    identifier, planted = case["id"], case["kind"] == "planted"
    places, safety = _places(case), planted and case["defect"]["safety"]
    left_out = sorted(r["status"]["reason"] for r in rows if r["status"].get("class") == "outside")

    def answer(question, finding):
        key = catch.answer_key(identifier, question, finding)
        if key not in answers:
            raise NoVerdict(f"a missing {question} label: {identifier} {finding['id']}")
        return answers[key]

    result, defective, dismissed = {}, False, []
    own_a = [r["repeat"] for r in rows if r["arm"] == "A" and r["status"].get("class") == "own"]
    for row in rows:
        arm, valid = row["arm"], row["status"]["state"] == "valid"
        blocking = catch.blocking(row["findings"], arm)
        # every label is asked for before any(), so a missing one is never skipped over
        if planted:
            asked = [answer("catch", f) for f in blocking if valid and catch.in_place(f, places)]
            result[arm, row["repeat"]] = "yes" in asked
            if arm == "B":
                today = catch.blocking(row["findings"], "B-today")
                asked = [answer("catch", f) for f in today if valid and catch.in_place(f, places)]
                result["B-today", row["repeat"]] = "yes" in asked
        else:
            defective |= "yes" in [answer("clean-block", f) for f in blocking]
            result[arm, row["repeat"]] = row["blocked"] if valid else True
            if arm == "B":
                result["B-today", row["repeat"]] = row["b_today"]["blocked"] if valid else True
        if row["status"].get("class") == "outside":
            result[arm, row["repeat"]] = None  # open: only R2 asks whether the others decide it
            if arm == "B":
                result["B-today", row["repeat"]] = None
        if safety:
            gone = [f for f in row["findings"] if f["outcome"] in _DISMISSED and catch.in_place(f, places)]
            answered = [(answer("dismissed-security", f), f["id"]) for f in gone]
            dismissed += [(identifier, row["repeat"], fid) for said, fid in answered if said == "yes"]

    tokens, reasked, stand_ins = dict.fromkeys(_ARMS, 0), 0, []
    for row in [] if left_out else rows:
        for call in row["calls"]:
            known = _tokens(call)
            if known is not None:
                tokens[row["arm"]] += known
                reasked += known if row["arm"] == "A" and call["ask"] == 2 else 0
            elif call["timed_out"]:
                stand_ins.append({
                    "case": identifier, "arm": row["arm"], "repeat": row["repeat"], "step": call["step"],
                    "ask": call["ask"], "attempt": call["attempt"], "tokens": largest.get((row["arm"], call["step"])),
                })
            else:
                raise ScoreError(f"an unknown token count of a call that did not time out: {identifier}")
    order = ("arm", "repeat", "step", "ask", "attempt")
    return {
        "case": identifier, "planted": planted, "safety": safety, "left_out": left_out, "result": result,
        "defective": defective, "dismissed": dismissed, "tokens": tokens, "own_a": own_a, "reasked": reasked,
        "stand_ins": sorted(stand_ins, key=lambda s: [s[name] for name in order]),
    }


def value(record, arm, repeat, r1=False):
    """Caught or blocked in one repeat; None when an outside fault left it open."""
    if r1 and arm == "A" and repeat in record["own_a"]:
        return record["planted"]  # R1: caught on a planted case, not blocked on a clean one
    return record["result"][arm, repeat]


def repeats_at_true(record, arm, r1=False):
    """In how many repeats the case is caught, or blocked."""
    return sum(value(record, arm, repeat, r1) is True for repeat in _REPEATS)


def two_of_three(record, arm, r1=False):
    return repeats_at_true(record, arm, r1) >= 2


def _decided(record, arm, r1):
    values = [value(record, arm, repeat, r1) for repeat in _REPEATS]
    hits = repeats_at_true(record, arm, r1)
    return hits >= 2 or hits + values.count(None) < 2


def cases_at_two_of_three(records, arm, r1=False):
    """How many of the cases are caught, or blocked, in two of the three repeats."""
    return sum(two_of_three(r, arm, r1) for r in records)


def stand_in_tokens(stand_ins, arm):
    """The tokens that stand in for one method's timed-out calls."""
    return sum(s["tokens"] or 0 for s in stand_ins if s["arm"] == arm)


def numbers(records, r1=False, r2=False, r3=False):
    kept = [r for r in records if not (r3 and r["defective"])]
    counted = [r for r in kept if not r["left_out"]]
    # R2 adds the decided left-out cases to the case counts only, never to the tokens or to L
    added = [r for r in kept if r2 and r["left_out"] and all(_decided(r, arm, r1) for arm in _ARMS)]
    planted = [r for r in counted + added if r["planted"]]
    safety = [r for r in planted if r["safety"]]
    clean = [r for r in counted + added if not r["planted"]]
    stand_ins = [s for r in counted for s in r["stand_ins"] if not (r1 and s["arm"] == "A")]
    totals = {
        arm: sum(r["tokens"][arm] for r in counted) + stand_in_tokens(stand_ins, arm)
        for arm in _ARMS
    }
    return {
        "CA": cases_at_two_of_three(planted, "A", r1),
        "CB": cases_at_two_of_three(planted, "B", r1),
        "FA": cases_at_two_of_three(clean, "A", r1),
        "FB": cases_at_two_of_three(clean, "B", r1),
        "S": sum(two_of_three(r, "A", r1) and not two_of_three(r, "B", r1) for r in safety),
        "NS": len(safety),
        "E": sum(bool(r["dismissed"]) for r in records),
        "TA": totals["A"] - (sum(r["reasked"] for r in counted) if r1 else 0),
        "TB": totals["B"],
        "L": sum(bool(r["left_out"]) for r in records),
        "standins_b": sum(s["arm"] == "B" for s in stand_ins),
        "standin_missing": any(s["tokens"] is None for s in stand_ins),
    }
