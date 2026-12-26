5a1711e34c20d6fe2e40e5648e1bd250a2ad1aa7

## family oversize-number
defect form: a number too large for a decimal passes whole() or number() and then breaks the arithmetic of report()
command: grep -n -E 'def whole|def number|whole\(|number\(|quantiles\(|sum\(x.get' .dev/eval-workspaces/exp-subtract-first/score.py .dev/eval-workspaces/exp-subtract-first/tests/test_score.py
before:
.dev/eval-workspaces/exp-subtract-first/score.py:22:def whole(value: object, least: int = 0) -> bool:
.dev/eval-workspaces/exp-subtract-first/score.py:27:def number(value: object) -> bool:
.dev/eval-workspaces/exp-subtract-first/score.py:42:        "allowance": whole(plan.get("allowance")) and plan["allowance"] <= 1,
.dev/eval-workspaces/exp-subtract-first/score.py:44:        "planned_pairs": whole(plan.get("planned_pairs"), 2) and plan["planned_pairs"] % 2 == 0,
.dev/eval-workspaces/exp-subtract-first/score.py:45:        "no_product_change": isinstance(gone, dict) and all(whole(gone.get(k)) for k in ("scored", "pilot")),
.dev/eval-workspaces/exp-subtract-first/score.py:82:        ("a repeat that is not 1 or 2", not (whole(line.get("repeat"), 1) and line["repeat"] <= 2)),
.dev/eval-workspaces/exp-subtract-first/score.py:87:                                         and all(whole(added.get(k)) for k in ("total", "code", "tests")))),
.dev/eval-workspaces/exp-subtract-first/score.py:89:            whole(tokens.get(k)) or (not valid and k not in tokens) for k in KINDS)) and (valid or tokens is not None)),
.dev/eval-workspaces/exp-subtract-first/score.py:90:        ("a wrong seconds", not number(line.get("seconds")) and (valid or "seconds" in line)),
.dev/eval-workspaces/exp-subtract-first/score.py:270:    counted = isinstance(rulings, dict) and whole(rulings.get("not_keep")) and whole(rulings.get("came_back"))
.dev/eval-workspaces/exp-subtract-first/score.py:274:        str(added["chars"]) if whole(added.get("chars")) else NOT_RECORDED,
.dev/eval-workspaces/exp-subtract-first/score.py:288:    low, mid, high = quantiles(values, n=4, method="inclusive") if len(values) > 1 else values * 3
.dev/eval-workspaces/exp-subtract-first/score.py:312:                          for v in map(x["tokens"].get, KINDS) if whole(v)) for side in SIDES}
.dev/eval-workspaces/exp-subtract-first/score.py:332:    seconds = ", ".join(f"{s} {show(sum(x.get('seconds', 0) for x in live if x['side'] == s))}" for s in SIDES)
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:422:def test_report_shows_large_decimals_in_full_and_refuses_seconds_that_are_no_number():
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:433:def test_report_of_a_failing_run_names_the_line_that_failed_with_its_number():
coupled sites: score.py whole() and number() are read by checked() and plan_values(); five() divides whole numbers in quantiles; report() adds seconds

after (oversize-number):
.dev/eval-workspaces/exp-subtract-first/score.py:23:def whole(value: object, least: int = 0) -> bool:
.dev/eval-workspaces/exp-subtract-first/score.py:28:def number(value: object) -> bool:
.dev/eval-workspaces/exp-subtract-first/score.py:43:        "allowance": whole(plan.get("allowance")) and plan["allowance"] <= 1,
.dev/eval-workspaces/exp-subtract-first/score.py:45:        "planned_pairs": whole(plan.get("planned_pairs"), 2) and plan["planned_pairs"] % 2 == 0,
.dev/eval-workspaces/exp-subtract-first/score.py:46:        "no_product_change": isinstance(gone, dict) and all(whole(gone.get(k)) for k in ("scored", "pilot")),
.dev/eval-workspaces/exp-subtract-first/score.py:83:        ("a repeat that is not 1 or 2", not (whole(line.get("repeat"), 1) and line["repeat"] <= 2)),
.dev/eval-workspaces/exp-subtract-first/score.py:88:                                         and all(whole(added.get(k)) for k in ("total", "code", "tests")))),
.dev/eval-workspaces/exp-subtract-first/score.py:90:            whole(tokens.get(k)) or (not valid and k not in tokens) for k in KINDS)) and (valid or tokens is not None)),
.dev/eval-workspaces/exp-subtract-first/score.py:91:        ("a wrong seconds", not number(line.get("seconds")) and (valid or "seconds" in line)),
.dev/eval-workspaces/exp-subtract-first/score.py:271:    counted = isinstance(rulings, dict) and whole(rulings.get("not_keep")) and whole(rulings.get("came_back"))
.dev/eval-workspaces/exp-subtract-first/score.py:275:        str(added["chars"]) if whole(added.get("chars")) else NOT_RECORDED,
.dev/eval-workspaces/exp-subtract-first/score.py:289:    low, mid, high = quantiles(values, n=4, method="inclusive") if len(values) > 1 else values * 3
.dev/eval-workspaces/exp-subtract-first/score.py:313:                          for v in map(x["tokens"].get, KINDS) if whole(v)) for side in SIDES}
.dev/eval-workspaces/exp-subtract-first/score.py:333:    seconds = ", ".join(f"{s} {show(sum(x.get('seconds', 0) for x in live if x['side'] == s))}" for s in SIDES)
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:422:def test_report_shows_large_decimals_in_full_and_refuses_seconds_that_are_no_number():
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:445:def test_report_of_a_failing_run_names_the_line_that_failed_with_its_number():
