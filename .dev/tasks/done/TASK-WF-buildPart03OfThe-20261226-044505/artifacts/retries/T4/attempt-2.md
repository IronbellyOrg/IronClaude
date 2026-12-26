argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1670 diff --no-renames --patch-with-stat 5a1711e34c20d6fe2e40e5648e1bd250a2ad1aa7 40e652a62ab42b9f4ac566656dccddaa6a398377 -- ':(literal).dev/eval-workspaces/exp-subtract-first/score.py' ':(literal).dev/eval-workspaces/exp-subtract-first/tests/test_score.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=384 of=384 truncated=no
raw: .dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/attempt-2-20261226T055209Z-42e407c3.log sha256=42e407c3d60e9d7f9d51b7e424303728c92f8106e96edd44d4a5d8ab1b77c5bd bytes=23205 lines=384 redactions=0
@@ raw 1-384 sha256=42e407c3d60e9d7f9d51b7e424303728c92f8106e96edd44d4a5d8ab1b77c5bd
 .dev/eval-workspaces/exp-subtract-first/score.py   | 158 ++++++++++++++++++-
 .../exp-subtract-first/tests/test_score.py         | 173 +++++++++++++++++++++
 2 files changed, 326 insertions(+), 5 deletions(-)

diff --git a/.dev/eval-workspaces/exp-subtract-first/score.py b/.dev/eval-workspaces/exp-subtract-first/score.py
index 2163ec22e..cc739d0b3 100644
--- a/.dev/eval-workspaces/exp-subtract-first/score.py
+++ b/.dev/eval-workspaces/exp-subtract-first/score.py
@@ -8,11 +8,12 @@ import random
 import re
 from fractions import Fraction
 from pathlib import Path
-from statistics import median
+from statistics import median, quantiles
 
 # the rule itself, as specification section 8 states it: fixed here, not read from the plan values
 PAIRS_MIN, WINS, OF, CUT_MIN, LEFT_OUT_MAX = 10, 17, 24, Fraction(1, 5), 3
 SEED = 1670  # of the simulation: the same call gives the same figures
+TOO_LARGE = 2 ** 53  # a count or a time from here up is refused, so the report's sums and quartiles cannot overflow
 SIDES = ("A", "B")
 KINDS = ("input", "cache_write", "cache_read", "output")
 SCENARIOS = {"accept": lambda v: 0 < v <= 1, "better_cut": lambda v: v < 1, "cut_spread": lambda v: v > 0,
@@ -21,11 +22,11 @@ SCENARIOS = {"accept": lambda v: 0 < v <= 1, "better_cut": lambda v: v < 1, "cut
 
 def whole(value: object, least: int = 0) -> bool:
     """A whole number of at least `least`; true and false are never whole numbers."""
-    return type(value) is int and value >= least
+    return type(value) is int and least <= value < TOO_LARGE
 
 
 def number(value: object) -> bool:
-    return type(value) in (int, float) and value >= 0
+    return type(value) in (int, float) and 0 <= value < TOO_LARGE  # infinity and not-a-number are no numbers here
 
 
 def plan_values(path: Path) -> dict:
@@ -180,13 +181,13 @@ def pass_rule(lines: list[dict], plan: dict, cases: dict) -> dict:
     numbers = {
         "acceptance": f"B {b}, A {a}, allowance {plan['allowance']}",
         "size": f"{w} wins in {n} both-accepted pairs, at least {PAIRS_MIN} pairs ({w * OF} against {WINS * n})",
-        "line_cut": f"median cut {held['cut']} over {n} pairs, at least {CUT_MIN}" if n else none,
+        "line_cut": f"median cut {part(held['cut'])} over {n} pairs, at least {part(CUT_MIN)}" if n else none,
         "tokens": f"median tokens B {held['tokens']['B']}, A {held['tokens']['A']}" if n else none,
     }
     unmet = [name for name, met in held["met"].items() if not met]
     if left > LEFT_OUT_MAX:
         verdict, why = "incomplete", f"{left} pairs are left out, more than {LEFT_OUT_MAX}: no verdict is given."
-    elif not within_reach(got):
+    elif got["open"] and not within_reach(got):  # with no open pair, out of reach is the same as: size line not met
         verdict, why = "FAIL", "PASS cannot be reached, even in the best case for the pairs not yet run to the end."
     elif got["open"]:
         verdict, why = "incomplete", f"{got['open']} planned pairs have not run to the end; there is no early PASS."
@@ -230,3 +231,150 @@ def simulate(plan: dict, runs: int = 200_000) -> dict:
     return {"better": {"independent": share(True, False), "linked": share(True, True)},
             "equal": {"independent": share(False, False), "linked": share(False, True)},
             "runs": runs, "seed": SEED, "scenarios": plan["scenarios"]}
+
+
+NOT_RECORDED = "not recorded"
+RUN_HEAD = ["case", "repeat", "side", "result", "reason", "lines added (code/tests)", "characters added",
+            "input tokens", "cache write tokens", "cache read tokens", "output tokens", "seconds", "models served",
+            "repair ran", "rulings"]
+PAIR_HEAD = ["case", "repeat", "both accepted", "win", "cut"]
+LINE_NAMES = {"acceptance": "acceptance line", "size": "size line", "line_cut": "line-cut line", "tokens": "token line"}
+NOT_INDEPENDENT = "The two pairs of one case are not independent, so 24 pairs are less evidence than 24 separate cases."
+CLAIM = ["This result covers code tasks with tests that failed review twice, under the frozen configuration only.",
+         "Later attempts and easy tasks: not tested.", "A PASS adopts nothing."]
+
+
+def show(value: object) -> str:
+    """A number rounded for reading; nothing is decided on it."""
+    try:
+        return str(int(value)) if value == int(value) else f"{float(value):.4f}".rstrip("0").rstrip(".")
+    except (OverflowError, ValueError):  # too large for a decimal: shown as it is
+        return str(value)
+
+
+def part(cut: Fraction) -> str:
+    """A cut as a fraction and a percentage."""
+    return f"{cut} ({show(cut * 100)}%)"
+
+
+def clean(text: object) -> str:
+    return str(text).replace("|", "/").replace("\n", " ")
+
+
+def table(head: list[str], rows: list[list[str]]) -> list[str]:
+    return ["| " + " | ".join(r) + " |" for r in (head, ["---"] * len(head), *rows)] if rows else ["none"]
+
+
+def run_row(line: dict) -> list[str]:
+    """One valid run as a table row; a field only the report reads is `not recorded` when absent or misshapen."""
+    added, served, repair, rulings = line["added"], line.get("served"), line.get("repair"), line.get("rulings")
+    counted = isinstance(rulings, dict) and whole(rulings.get("not_keep")) and whole(rulings.get("came_back"))
+    return [
+        line["case"], str(line["repeat"]), line["side"], "accepted" if line["accepted"] else "not accepted",
+        clean(line["reason"]) or "-", f"{added['total']} ({added['code']}/{added['tests']})",
+        str(added["chars"]) if whole(added.get("chars")) else NOT_RECORDED,
+        *(str(line["tokens"][kind]) for kind in KINDS), show(line["seconds"]),
+        clean(", ".join(dict.fromkeys(served))) if isinstance(served, list) and all(isinstance(s, str) for s in served)
+        else NOT_RECORDED,
+        ("yes" if repair else "no") if type(repair) is bool else NOT_RECORDED,
+        "-" if line["side"] == "A" else f"not keep {rulings['not_keep']}, came back {rulings['came_back']}" if counted
+        else NOT_RECORDED,
+    ]
+
+
+def five(values: list, show=show) -> str:
+    """Smallest value, quartiles and largest value of one measure over the both-accepted pairs."""
+    if not values:
+        return "no both-accepted pair"
+    low, mid, high = quantiles(values, n=4, method="inclusive") if len(values) > 1 else values * 3
+    names = ("smallest", "lower quartile", "median", "upper quartile", "largest")
+    return ", ".join(f"{name} {show(v)}" for name, v in zip(names, (min(values), low, mid, high, max(values)), strict=True))
+
+
+def wilson(wins: int, n: int) -> str:
+    """The share of wins with its 95% Wilson score range."""
+    z2 = 1.96 ** 2
+    mid, half = (wins + z2 / 2) / (n + z2), 1.96 * math.sqrt(wins * (n - wins) / n + z2 / 4) / (n + z2)
+    return f"{wins} of {n} ({wins / n:.1%}), 95% range {max(0.0, mid - half):.1%} to {min(1.0, mid + half):.1%}"
+
+
+def report(lines: list[dict], plan: dict, cases: dict) -> str:
+    """The text of `results.md` (FR-16). For every input that `pairs` accepts it returns a text."""
+    got, rule = pairs(lines, plan, cases), pass_rule(lines, plan, cases)
+    both = [(p, r) for p, r in ((p, row(p)) for p in got["complete"]) if r[0] and r[1]]
+    live, old = ([x for x in lines if bool(x.get("superseded")) is flag] for flag in (False, True))
+
+    def name(pair: dict) -> str:
+        return f"{pair['case']} repeat {pair['repeat']}"
+
+    def tokens(some: list[dict]) -> dict:
+        # summed over the lines themselves, each line once; a superseded line may hold anything
+        return {side: sum(v for x in some if x.get("side") == side and isinstance(x.get("tokens"), dict)
+                          for v in map(x["tokens"].get, KINDS) if whole(v)) for side in SIDES}
+
+    def seen(line: dict, key: str) -> str:
+        return clean(line[key]) if type(line.get(key)) in (str, int) else NOT_RECORDED
+
+    def listed(title: str, items: list[str], note: str = "") -> list[str]:
+        return [f"## {title}", "", *([note, ""] if note else []), *([f"- {item}" for item in items] or ["none"]), ""]
+
+    done = {(p["case"], p["repeat"]) for p in got["complete"] + got["left_out"]}
+    half = {(p["case"], p["repeat"]): next(side for side in SIDES if side in p) for p in got["half"]}
+    spent_live, spent_old, measures = tokens(live), tokens(old), {
+        "lines added by A": [p["A"]["added"]["total"] for p, _ in both],
+        "lines added by B": [p["B"]["added"]["total"] for p, _ in both],
+        "cut": [r[3] for _, r in both], "tokens of A": [r[4] for _, r in both], "tokens of B": [r[5] for _, r in both],
+        "seconds of A": [p["A"]["seconds"] for p, _ in both], "seconds of B": [p["B"]["seconds"] for p, _ in both]}
+    ratios = [r[5] / r[4] for _, r in both if r[4]]
+    gone = len(both) - len(ratios)
+    skipped = f" ({gone} pair{'s' * (gone > 1)} skipped: A spent no tokens)" if gone else ""
+    each = ", ".join(f"{s} {show(Fraction(spent_live[s], rule['accepted'][s])) if rule['accepted'][s] else 'no accepted run'}"
+                     for s in SIDES)
+    seconds = ", ".join(f"{s} {show(sum(x.get('seconds', 0) for x in live if x['side'] == s))}" for s in SIDES)
+    out = [
+        '# Result of the "remove first" experiment (issue 1670)', "", "## In plain words", "",
+        "Background: the experiment replays the third attempt of past tasks twice: side A is today's step, side B adds "
+        f'a "what can be removed" list. This file is written from the recorded result lines: {rule["complete"]} of '
+        f"{rule['planned']} planned pairs ran to the end. The last line is the verdict of the pass rule.",
+        "What each answer does: No answer needed.",
+        "Risks: the figures hold for the frozen configuration only, and a verdict of incomplete is no result. "
+        + NOT_INDEPENDENT, "",
+        "## Runs of complete pairs", "", *table(RUN_HEAD, [run_row(p[s]) for p in got["complete"] for s in SIDES]), "",
+        "## Runs of pairs that did not finish", "", "These runs count in no pass line.", "",
+        *table(RUN_HEAD, [run_row(p[half[p["case"], p["repeat"]]]) for p in got["half"]]), "",
+        "## Complete pairs", "",
+        *table(PAIR_HEAD, [[p["case"], str(p["repeat"]), *("yes" if x else "no" for x in (r[0] and r[1], all(r[:3]))),
+                            part(r[3])] for p, r in ((p, row(p)) for p in got["complete"])]), "",
+        "B accepted and A not accepted (these pairs are not wins): "
+        + ("; ".join(name(p) for p in rule["b_only"]) or "none"), "",
+        *listed("Left-out pairs", [f"{name(p)}: side {' and '.join(p['sides'])} broke twice; reasons: "
+                                   + "; ".join(map(clean, p["reason"])) for p in got["left_out"]]),
+        "Valid lines kept from left-out pairs; they count on neither side:", "",
+        *table(RUN_HEAD, [run_row(p["kept"]) for p in got["left_out"] if p["kept"]]), "",
+        *listed("Broken runs", [f"{name(x)} side {x['side']}: {clean(x['reason'])}" for x in got["broken"]]),
+        *listed("Lines that came after a side broke twice",
+                [f"{name(x)} side {x['side']}, {x['state']}: {clean(x['reason']) or '-'}" for x in got["late"]]),
+        *listed("Superseded lines", [", ".join(f"{key} {seen(x, key)}" for key in ("case", "side", "repeat", "state", "reason"))
+                                     for x in old]),
+        *listed("Replaced cases", [f"{clean(e['case'])} replaced by {clean(e['by'])}: {clean(e['reason'])}"
+                                   for e in cases.get("replaced", [])]),
+        *listed("Pairs not run to the end", [f"{c} repeat {r}" + (f" (side {half[c, r]} is in)" if (c, r) in half else "")
+                                             for c in planned_cases(cases) for r in (1, 2) if (c, r) not in done]),
+        *listed("Spread over the both-accepted pairs", [f"{title}: {five(values, part if title == 'cut' else show)}"
+                                                        for title, values in measures.items()]),
+        *listed("Reported, not judged", [
+            f"Tokens of all runs that are not superseded: A {spent_live['A']}, B {spent_live['B']}. "
+            f"Tokens of superseded lines: A {spent_old['A']}, B {spent_old['B']}.",
+            f"Median of the per-pair token ratios (B divided by A): {show(median(ratios)) if ratios else 'none'}{skipped}",
+            f"Tokens per accepted result: {each}.",
+            f"Seconds of all runs that are not superseded: {seconds}.",
+            f"Share of both-accepted pairs where B is smaller: {wilson(rule['w'], rule['n']) if rule['n'] else 'none'}. "
+            + NOT_INDEPENDENT]),
+        f"Cases that changed no file under src/, scripts/ or plugins/: {plan['no_product_change']['scored']} of the "
+        f"scored cases, {plan['no_product_change']['pilot']} of the pilot cases.", "",
+        *listed("Differences from today's live step", plan["differences"]),
+        "## What this result may claim", "", *CLAIM, "",
+        *listed("Pass lines", [f"{LINE_NAMES[key]}: {'met' if line['met'] else 'not met'} ({line['number']})"
+                               for key, line in rule["lines"].items()]),
+        rule["why"], "", rule["verdict"], ""]
+    return "\n".join(out)
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_score.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_score.py
index 8e28b57d3..910210bd5 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_score.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_score.py
@@ -392,3 +392,176 @@ def test_simulate_writes_nothing(tmp_path, monkeypatch):
     before = sorted(tmp_path.rglob("*"))
     chances(50)
     assert sorted(tmp_path.rglob("*")) == before and (tmp_path / "kept.txt").read_text() == "x"
+
+
+LINE_NAMES = ("acceptance line", "size line", "line-cut line", "token line")
+PLAIN = " | not recorded | 100 | 0 | 0 | 0 | 1.5 | not recorded | not recorded | "  # a run row with nothing extra
+
+
+def told(lines, cases=CASES):
+    return score.report(lines, PLAN, cases)
+
+
+def last(text):
+    return text.splitlines()[-1]
+
+
+def test_report_of_a_passing_run_shows_every_run_every_pair_and_ends_in_pass():
+    text = told(pairs_of(24))
+    assert last(text) == "PASS" and text.endswith("\nPASS\n")
+    for case in CASES["scored"]:
+        for repeat in (1, 2):
+            assert text.count(f"| {case} | {repeat} | A | accepted | - | 10 (10/0)") == 1
+            assert text.count(f"| {case} | {repeat} | B | accepted | - | 5 (5/0)") == 1
+            assert text.count(f"| {case} | {repeat} | yes | yes | 1/2 (50%) |") == 1
+    assert all(f"- {name}: met (" in text for name in LINE_NAMES)
+    assert "| case | repeat | both accepted | win | cut |" in text
+    assert "- line-cut line: met (median cut 1/2 (50%) over 24 pairs, at least 1/5 (20%))" in text
+
+
+def test_report_shows_large_decimals_in_full_and_refuses_seconds_that_are_no_number():
+    lines = pair(0)
+    lines[0]["seconds"] = 123456.5
+    assert "| 123456.5 |" in told(lines)
+    assert score.show(score.Fraction(10 ** 400, 3)) == f"{10 ** 400}/3" and score.show(float("inf")) == "inf"
+    for bad in (float("inf"), float("nan"), 10 ** 400):
+        lines[0]["seconds"] = bad
+        with pytest.raises(ValueError):
+            told(lines)
+    for key in ("total", "code"):
+        huge = pair(0) + pair(1)
+        huge[0]["added"][key] = 10 ** 400
+        with pytest.raises(ValueError):
+            told(huge)
+    huge = pair(0) + pair(1)
+    huge[0]["tokens"]["output"] = 2 ** 53
+    with pytest.raises(ValueError):
+        told(huge)
+    huge[0]["tokens"]["output"] = huge[0]["added"]["total"] = 2 ** 53 - 1
+    huge[0]["seconds"] = 2.0 ** 52
+    assert told(huge).endswith("\nincomplete\n")
+
+
+def test_report_of_a_failing_run_names_the_line_that_failed_with_its_number():
+    lines = pairs_of(24, bt=10)
+    text = told(lines)
+    assert last(text) == "FAIL"
+    assert f"- size line: not met ({rule(lines)['lines']['size']['number']})" in text and "0 wins in 24" in text
+
+
+def test_report_with_four_left_out_pairs_is_incomplete_and_lists_them():
+    lines = [line("P00/T1", "A", total=77, tokens=4321), broken("P00/T1", "B", reason="wrong served model"),
+             broken("P00/T1", "B", reason="service error"), *(x for i in range(1, 4) for x in out(i))]
+    text = told(lines)
+    assert last(text) == "incomplete"
+    assert "- P00/T1 repeat 1: side B broke twice; reasons: wrong served model; service error" in text
+    assert all(f"- {case} repeat {repeat}: side B broke twice" in text for case, repeat in (("P00/T1", 2), ("P01/T1", 1),
+                                                                                            ("P01/T1", 2)))
+    assert all(f"- {name}: " in text for name in LINE_NAMES)
+    kept = text.index("count on neither side")
+    assert text.index("| P00/T1 | 1 | A | accepted | - | 77 (77/0) | not recorded | 4321 | 0 | 0 | 0 |") > kept
+
+
+def test_report_run_row_shows_reason_token_kinds_models_repair_and_rulings():
+    a = line("P00/T1", "A", accepted=False, reason="hidden check 3 failed", served=["m-1", "m-2", "m-1"], repair=True)
+    a["tokens"], a["added"] = {"input": 11, "cache_write": 22, "cache_read": 33, "output": 44}, {**a["added"], "chars": 321}
+    b = line("P00/T1", "B", total=5, rulings={"not_keep": 2, "came_back": 1}, repair=False)
+    b["added"]["chars"] = -1
+    bare = pair(1)
+    bare[1]["rulings"] = "two"
+    text = told([a, b, *bare])
+    assert ("| P00/T1 | 1 | A | not accepted | hidden check 3 failed | 10 (10/0) | 321 | 11 | 22 | 33 | 44 | 1.5 | "
+            "m-1, m-2 | yes | - |") in text
+    assert ("| P00/T1 | 1 | B | accepted | - | 5 (5/0) | not recorded | 100 | 0 | 0 | 0 | 1.5 | not recorded | no | "
+            "not keep 2, came back 1 |") in text
+    assert f"| P00/T1 | 2 | A | accepted | - | 10 (10/0){PLAIN}- |" in text
+    assert f"| P00/T1 | 2 | B | accepted | - | 5 (5/0){PLAIN}not recorded |" in text
+
+
+def test_report_lists_broken_late_b_only_replaced_and_not_run():
+    cases = replaced(("P03/T1", "R1/T1"))
+    lines = [*pair(0, a=False, bt=1), broken("P01/T1", "A", reason="wrong served model"), *out(4),
+             line("P02/T1", "B"), line("R1/T1", "A")]
+    text = told(lines, cases)
+    assert "- P01/T1 repeat 1 side A: wrong served model" in text
+    assert "- P02/T1 repeat 1 side B, valid: " in text
+    assert "B accepted and A not accepted (these pairs are not wins): P00/T1 repeat 1" in text
+    assert "| P00/T1 | 1 | no | no | 9/10 (90%) |" in text
+    assert "- P03/T1 replaced by R1/T1: tests cannot run" in text
+    assert "- R1/T1 repeat 1 (side A is in)" in text and "- P11/T1 repeat 2\n" in text and "- P00/T1 repeat 2\n" in text
+    with pytest.raises(ValueError):
+        told([line("P03/T1", "A")], cases)
+
+
+def test_report_shows_the_finished_side_of_a_pair_that_did_not_finish():
+    lines = pairs_of(7, bt=10) + [line("P04/T1", "A", accepted=False, reason="judge found a blocking fault"),
+                                  broken("P04/T1", "B")]
+    text = told(lines)
+    row = f"| P04/T1 | 1 | A | not accepted | judge found a blocking fault | 10 (10/0){PLAIN}- |"
+    assert text.index("## Runs of pairs that did not finish") < text.index("count in no pass line") < text.index(row)
+    assert last(text) == "FAIL"
+
+
+def test_report_spread_and_token_totals_on_known_values():
+    lines = sized((10, 5), (20, 5), (30, 5), (40, 5), (50, 5)) + [broken("P10/T1", "A", tokens={"input": 7})]
+    text = told(lines)
+    assert "- lines added by A: smallest 10, lower quartile 20, median 30, upper quartile 40, largest 50" in text
+    assert "- cut: smallest 1/2 (50%), lower quartile 3/4 (75%), median 5/6 (83.3333%), upper quartile 7/8 (87.5%)" in text
+    assert "Tokens of all runs that are not superseded: A 507, B 500." in text
+
+
+def test_report_takes_the_median_of_the_ratios_not_the_ratio_of_the_medians():
+    assert "(B divided by A): 2\n" in told(spent([1, 100, 100], [2, 50, 300]))
+
+
+def test_report_lists_superseded_lines_and_keeps_them_out_of_the_pass_lines():
+    old = [line("P00/T1", "A", superseded=True), broken("P00/T1", "B", reason="first", superseded=True,
+                                                          tokens={"input": 40}),
+           broken("P00/T1", "B", reason="second", superseded=True),
+           {"superseded": True, "side": "C", "tokens": "many"}]
+    text = told(old + pair(0))
+    assert "- case P00/T1, side B, repeat 1, state broken, reason first" in text
+    assert "- case P00/T1, side B, repeat 1, state broken, reason second" in text
+    assert "- case not recorded, side C, repeat not recorded, state not recorded, reason not recorded" in text
+    assert "Tokens of superseded lines: A 100, B 40." in text
+    assert rule(old + pair(0)) == rule(pair(0))
+    three = told([broken("P00/T1", "A", tokens={"input": 10})] * 3)
+    assert "Tokens of all runs that are not superseded: A 30, B 0." in three
+
+
+NO_PAIR = "no both-accepted pair"
+
+
+@pytest.mark.parametrize(("lines", "needles"), [
+    ([], ["- P00/T1 repeat 1\n", "- P11/T1 repeat 2\n"]),
+    ([broken("P00/T1", "A")], ["- P00/T1 repeat 1 side A: service error"]),
+    (pairs_of(2, a=False), [f"- lines added by A: {NO_PAIR}", f"- seconds of B: {NO_PAIR}", "(B divided by A): none\n",
+                            "where B is smaller: none."]),
+    (pair(0), ["- lines added by A: smallest 10, lower quartile 10, median 10, upper quartile 10, largest 10"]),
+    (pair(0, atok=0), ["(B divided by A): none (1 pair skipped: A spent no tokens)"]),
+    (pairs_of(2, b=False), ["Tokens per accepted result: A 100, B no accepted run."]),
+    (pair(0) + pairs_of(15, 1, a=False, b=False), ["\nFAIL\n"]),
+])
+def test_report_is_written_in_the_thin_cases(lines, needles):
+    text = told(lines)
+    assert last(text) == rule(lines)["verdict"] and all(needle in text for needle in needles)
+    assert rule([])["verdict"] == "incomplete" and told([]).count(" repeat ") == 24
+
+
+def test_report_states_the_unjudged_facts_and_the_claim():
+    text = told(pairs_of(24))
+    assert ("Cases that changed no file under src/, scripts/ or plugins/: 3 of the scored cases, 1 of the pilot "
+            "cases.") in text
+    assert "## Differences from today's live step\n\n- first difference\n- second difference\n" in text
+    assert ("This result covers code tasks with tests that failed review twice, under the frozen configuration "
+            "only.") in text
+    assert "Later attempts and easy tasks: not tested." in text and "A PASS adopts nothing." in text
+    assert "24 pairs are less evidence than 24 separate cases" in text
+
+
+def test_report_opens_in_plain_words_and_holds_no_checkbox():
+    rows = told(pairs_of(3)).splitlines()
+    assert rows.index("## In plain words") < 3
+    assert all(any(row.startswith(label) for row in rows[:8]) for label in ("Background:", "Risks:"))
+    assert "What each answer does: No answer needed." in rows[:8]
+    assert not any(row.lstrip().startswith(("- [", "* [")) for row in rows)
