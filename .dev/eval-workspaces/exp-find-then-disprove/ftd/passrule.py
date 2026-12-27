"""Lines 1 to 6 of the pass rule (SPEC.md section 5.2), in whole numbers. A pure function over counted numbers."""

# Plan decision D8: the rule's numbers are data; part 11 writes them to `plan/pass-rule.json` with these keys.
RULE = {
    "catch_margin": 3,
    "false_block_floor": 2,
    "false_block_factor": 2,
    "security_miss_max": 0,
    "security_cases_min": 4,
    "token_num": 3,
    "token_den": 2,
    "left_out_max": 3,
    "dismissed_max": 0,
    "catches_min": 1,
    "standin_max": 3,
}


def compute(numbers, rule):
    """{"lines": [...], "met": bool, "reason": text or None} for one computation.

    `numbers` holds CA, CB, FA, FB, S, NS, E, TA, TB, L, standins_b and standin_missing.
    """
    n = numbers
    one_a = n["CB"] >= n["CA"] + rule["catch_margin"] and n["FB"] <= n["FA"]
    one_b = (
        n["CB"] >= n["CA"]
        and n["FA"] >= rule["false_block_floor"]
        and rule["false_block_factor"] * n["FB"] <= n["FA"]
    )
    no_miss = n["S"] <= rule["security_miss_max"]
    enough_cases = n["NS"] >= rule["security_cases_min"]
    cheap = n["TA"] > 0 and rule["token_den"] * n["TB"] <= rule["token_num"] * n["TA"]
    standins_fit = n["standins_b"] <= rule["standin_max"] and not n["standin_missing"]
    table = [
        ("1a", one_a, ("CA", "CB", "FA", "FB")),
        ("1b", one_b, ("CA", "CB", "FA", "FB")),
        ("2", no_miss and enough_cases, ("S", "NS")),
        ("3", cheap and standins_fit, ("TA", "TB", "standins_b", "standin_missing")),
        ("4", n["L"] <= rule["left_out_max"], ("L",)),
        ("5", n["E"] <= rule["dismissed_max"], ("E",)),
        ("6", n["CB"] >= rule["catches_min"], ("CB",)),
    ]
    lines = [{"line": line, "met": met, "numbers": {key: n[key] for key in keys}} for line, met, keys in table]
    # each failed line with the word it has when it fails alone for that cause (plan decision D9)
    failed = [] if one_a or one_b else [("1", None)]
    if not (no_miss and enough_cases):
        failed.append(("2", "incomplete" if no_miss else None))
    if not (cheap and standins_fit):
        failed.append(("3", None if standins_fit else "incomplete"))
    if not lines[4]["met"]:
        failed.append(("4", "incomplete"))
    if not lines[5]["met"]:
        failed.append(("5", "protection"))
    if not lines[6]["met"]:
        failed.append(("6", "no signal"))
    words = {word for _, word in failed}
    if not failed:
        reason = None
    elif words == {"incomplete"} or (len(failed) == 1 and failed[0][1]):
        reason = failed[0][1]
    else:
        reason = "lines " + ", ".join(line for line, _ in failed)
    return {"lines": lines, "met": not failed, "reason": reason}
