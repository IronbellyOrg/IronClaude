5a1711e34c20d6fe2e40e5648e1bd250a2ad1aa7

## family non-finite-seconds
defect form: a float that is not finite passes number() and then breaks show()
command: grep -n -E def number|number\(|def show|show\( .dev/eval-workspaces/exp-subtract-first/score.py .dev/eval-workspaces/exp-subtract-first/tests/test_score.py
before:
.dev/eval-workspaces/exp-subtract-first/score.py:27:def number(value: object) -> bool:
.dev/eval-workspaces/exp-subtract-first/score.py:90:        ("a wrong seconds", not number(line.get("seconds")) and (valid or "seconds" in line)),
.dev/eval-workspaces/exp-subtract-first/score.py:246:def show(value: object) -> str:
.dev/eval-workspaces/exp-subtract-first/score.py:267:        *(str(line["tokens"][kind]) for kind in KINDS), show(line["seconds"]),
.dev/eval-workspaces/exp-subtract-first/score.py:282:    return ", ".join(f"{name} {show(v)}" for name, v in zip(names, (min(values), low, mid, high, max(values)), strict=True))
.dev/eval-workspaces/exp-subtract-first/score.py:322:    each = ", ".join(f"{s} {show(Fraction(spent_live[s], rule['accepted'][s])) if rule['accepted'][s] else 'no accepted run'}"
.dev/eval-workspaces/exp-subtract-first/score.py:324:    seconds = ", ".join(f"{s} {show(sum(x.get('seconds', 0) for x in live if x['side'] == s))}" for s in SIDES)
.dev/eval-workspaces/exp-subtract-first/score.py:359:            f"Median of the per-pair token ratios (B divided by A): {show(median(ratios)) if ratios else 'none'}{skipped}",
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:420:def test_report_of_a_failing_run_names_the_line_that_failed_with_its_number():
coupled sites: score.py number() is read by checked() for seconds; show() is read by run_row, five and report

## family pair-row-cut
defect form: a complete pair that is not both-accepted shows - instead of its cut
command: grep -n -E PAIR_HEAD|"-"\)|Complete pairs .dev/eval-workspaces/exp-subtract-first/score.py .dev/eval-workspaces/exp-subtract-first/tests/test_score.py
before:
.dev/eval-workspaces/exp-subtract-first/score.py:239:PAIR_HEAD = ["case", "repeat", "both accepted", "B smaller", "cut"]
.dev/eval-workspaces/exp-subtract-first/score.py:336:        "## Complete pairs", "",
.dev/eval-workspaces/exp-subtract-first/score.py:337:        *table(PAIR_HEAD, [[p["case"], str(p["repeat"]), *(("yes", "yes" if r[2] else "no", f"{r[3]} ({float(r[3]):.1%})")
.dev/eval-workspaces/exp-subtract-first/score.py:338:                                                           if r[0] and r[1] else ("no", "no", "-"))]
coupled sites: score.py PAIR_HEAD and the Complete pairs table in report(); the test of the pair table

## family pair-row-win-label
defect form: the column headed B smaller prints the win, not whether B is smaller
command: grep -n -F -e B smaller .dev/eval-workspaces/exp-subtract-first/score.py .dev/eval-workspaces/exp-subtract-first/tests/test_score.py
before:
.dev/eval-workspaces/exp-subtract-first/score.py:140:    """What the pass lines read of one complete pair: accepted A, accepted B, B smaller, cut, tokens A, tokens B."""
.dev/eval-workspaces/exp-subtract-first/score.py:239:PAIR_HEAD = ["case", "repeat", "both accepted", "B smaller", "cut"]
coupled sites: score.py PAIR_HEAD; tests that read the head

## family cut-format
defect form: a cut printed without fraction and percentage
command: grep -n -E median cut|five\(|:\.1%|"cut" .dev/eval-workspaces/exp-subtract-first/score.py .dev/eval-workspaces/exp-subtract-first/tests/test_score.py
before:
.dev/eval-workspaces/exp-subtract-first/score.py:151:    return {"accepted": {"A": a, "B": b}, "n": n, "w": w, "cut": cut, "tokens": {"A": a_tokens, "B": b_tokens},
.dev/eval-workspaces/exp-subtract-first/score.py:183:        "line_cut": f"median cut {held['cut']} over {n} pairs, at least {CUT_MIN}" if n else none,
.dev/eval-workspaces/exp-subtract-first/score.py:239:PAIR_HEAD = ["case", "repeat", "both accepted", "B smaller", "cut"]
.dev/eval-workspaces/exp-subtract-first/score.py:276:def five(values: list) -> str:
.dev/eval-workspaces/exp-subtract-first/score.py:289:    return f"{wins} of {n} ({wins / n:.1%}), 95% range {max(0.0, mid - half):.1%} to {min(1.0, mid + half):.1%}"
.dev/eval-workspaces/exp-subtract-first/score.py:317:        "cut": [r[3] for _, r in both], "tokens of A": [r[4] for _, r in both], "tokens of B": [r[5] for _, r in both],
.dev/eval-workspaces/exp-subtract-first/score.py:337:        *table(PAIR_HEAD, [[p["case"], str(p["repeat"]), *(("yes", "yes" if r[2] else "no", f"{r[3]} ({float(r[3]):.1%})")
.dev/eval-workspaces/exp-subtract-first/score.py:355:        *listed("Spread over the both-accepted pairs", [f"{title}: {five(values)}" for title, values in measures.items()]),
coupled sites: score.py pass_rule line_cut number, five() for the cut row, the pair table; tests that read median cut

after (non-finite-seconds):
.dev/eval-workspaces/exp-subtract-first/score.py:27:def number(value: object) -> bool:
.dev/eval-workspaces/exp-subtract-first/score.py:90:        ("a wrong seconds", not number(line.get("seconds")) and (valid or "seconds" in line)),
.dev/eval-workspaces/exp-subtract-first/score.py:246:def show(value: object) -> str:
.dev/eval-workspaces/exp-subtract-first/score.py:256:    return f"{cut} ({show(cut * 100)}%)"
.dev/eval-workspaces/exp-subtract-first/score.py:275:        *(str(line["tokens"][kind]) for kind in KINDS), show(line["seconds"]),
.dev/eval-workspaces/exp-subtract-first/score.py:290:    return ", ".join(f"{name} {show(v)}" for name, v in zip(names, (min(values), low, mid, high, max(values)), strict=True))
.dev/eval-workspaces/exp-subtract-first/score.py:330:    each = ", ".join(f"{s} {show(Fraction(spent_live[s], rule['accepted'][s])) if rule['accepted'][s] else 'no accepted run'}"
.dev/eval-workspaces/exp-subtract-first/score.py:332:    seconds = ", ".join(f"{s} {show(sum(x.get('seconds', 0) for x in live if x['side'] == s))}" for s in SIDES)
.dev/eval-workspaces/exp-subtract-first/score.py:367:            f"Median of the per-pair token ratios (B divided by A): {show(median(ratios)) if ratios else 'none'}{skipped}",
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:422:def test_report_shows_large_decimals_in_full_and_refuses_seconds_that_are_no_number():
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:426:    assert score.show(score.Fraction(10 ** 400, 3)) == f"{10 ** 400}/3" and score.show(float("inf")) == "inf"
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:433:def test_report_of_a_failing_run_names_the_line_that_failed_with_its_number():

after (pair-row-cut):
.dev/eval-workspaces/exp-subtract-first/score.py:239:PAIR_HEAD = ["case", "repeat", "both accepted", "win", "cut"]
.dev/eval-workspaces/exp-subtract-first/score.py:344:        "## Complete pairs", "",
.dev/eval-workspaces/exp-subtract-first/score.py:345:        *table(PAIR_HEAD, [[p["case"], str(p["repeat"]), *("yes" if x else "no" for x in (r[0] and r[1], all(r[:3]))),

after (pair-row-win-label):
.dev/eval-workspaces/exp-subtract-first/score.py:140:    """What the pass lines read of one complete pair: accepted A, accepted B, B smaller, cut, tokens A, tokens B."""

after (cut-format):
.dev/eval-workspaces/exp-subtract-first/score.py:151:    return {"accepted": {"A": a, "B": b}, "n": n, "w": w, "cut": cut, "tokens": {"A": a_tokens, "B": b_tokens},
.dev/eval-workspaces/exp-subtract-first/score.py:183:        "line_cut": f"median cut {part(held['cut'])} over {n} pairs, at least {part(CUT_MIN)}" if n else none,
.dev/eval-workspaces/exp-subtract-first/score.py:239:PAIR_HEAD = ["case", "repeat", "both accepted", "win", "cut"]
.dev/eval-workspaces/exp-subtract-first/score.py:284:def five(values: list, show=show) -> str:
.dev/eval-workspaces/exp-subtract-first/score.py:297:    return f"{wins} of {n} ({wins / n:.1%}), 95% range {max(0.0, mid - half):.1%} to {min(1.0, mid + half):.1%}"
.dev/eval-workspaces/exp-subtract-first/score.py:325:        "cut": [r[3] for _, r in both], "tokens of A": [r[4] for _, r in both], "tokens of B": [r[5] for _, r in both],
.dev/eval-workspaces/exp-subtract-first/score.py:362:        *listed("Spread over the both-accepted pairs", [f"{title}: {five(values, part if title == 'cut' else show)}"
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:419:    assert "- line-cut line: met (median cut 1/2 (50%) over 24 pairs, at least 1/5 (20%))" in text
