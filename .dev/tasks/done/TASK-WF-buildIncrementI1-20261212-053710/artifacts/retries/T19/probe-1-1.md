5565f1e82f1f1e9e48a3fd59ab42eb1b6834483e
## review r1-1 (A1): blocking family map12-dv13 (F1.1)
defect form: a check clause the task names has no failing fixture, so deleting its code leaves every test green
command: grep -n -E 'MAP-12|map_12|assignee_checks|assignee-remove' tests/skills/iteration_plan/test_map.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py
before-output:
tests/skills/iteration_plan/test_map.py:194:    rl = [ruling("assignee-remove", "WEB-2", "max-sample")]
tests/skills/iteration_plan/test_map.py:197:        ("WEB-1", "assignee-add", "lou-sample", "owner"), ("WEB-2", "assignee-add", "lou-sample", "owner"), ("WEB-2", "assigne
tests/skills/iteration_plan/test_map.py:198:    assert data["stories"]["WEB-1"]["start"]["assignee_checks"] == ["max-sample"] and not data["stories"]["WEB-1"]["start"]["n
tests/skills/iteration_plan/test_map.py:199:    assert data["stories"]["WEB-2"]["start"]["assignee_checks"] == ["stranger"]
tests/skills/iteration_plan/test_map.py:474:    "MAP-12": mutate(lambda inp, d, p, o: d.update(writes=[])),
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:80:        waits = st["after"] or st["between_people"] or st["external"] or st["after_state"] or
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:95:        if s["start"]["assignee_checks"]:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:169:def map_12(inp, data, plan, ov, run):
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:172:    removes = {(w["story"], w["value"].lower()) for w in data["writes"] if w["kind"] == "ass
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:178:        checks = [c.lower() for c in s["start"]["assignee_checks"]]
coupled sites: the MAP-12 fixture in FAILS and the DV13 loop of map_12; the other clauses of map_12 are covered by the same fixture family
after:

## review r1-1 (A1): blocking family map20-zone (F1.2)
defect form: MAP-20 checks that a label follows a time but not that the label names the configured time_zone, and its label pattern is narrower than render.time_label
command: grep -n -E 'TIME_STAMP|map_20|time_zone|UTC|WET' tests/skills/iteration_plan/test_map.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py
before-output:
tests/skills/iteration_plan/test_map.py:481:    "MAP-20": lambda inp, d, p, o: (inp, d, p + " at 2026-12-12 05:56 UTC", o),
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:17:TIME_STAMP = re.compile(r"\b\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:?\d{2})
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:254:def map_20(inp, data, plan, ov, run):
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:258:        for m in TIME_STAMP.finditer(t):
coupled sites: map_20, its regexes, the MAP-20 fixture, the time_zone of the test config
after:
tests/skills/iteration_plan/test_map.py:24:    cfg = {"people": people or [person("lou"), person("max")], "areas": [], "light_profile": None, "tasks": {"min_stories": min
tests/skills/iteration_plan/test_map.py:475:    "MAP-12 (DV13)": mutate(lambda inp, d, p, o: inp.assignees.update({"WEB-1": ["max-sample"]})),
tests/skills/iteration_plan/test_map.py:476:    "MAP-12 (outside the config)": mutate(lambda inp, d, p, o: inp.assignees.update({"WEB-1": ["stranger"]})),
tests/skills/iteration_plan/test_map.py:484:    "MAP-20 (zone)": lambda inp, d, p, o: (inp, d, p + " at " + render.time_label("2026-12-12T05:56:00Z", "Europe/Paris"), o),
tests/skills/iteration_plan/test_map.py:522:def test_a_time_in_the_configured_zone_with_the_skills_own_label_passes_map_20():
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:254:def map_20(inp, data, plan, ov, run):
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:255:    """A time reads as `render.time_label` writes it: the zone's short name, then the config
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:257:    zone = inp.cfg["time_zone"]
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:263:                out.append(f"a time without its zone label in {name}: {m.group()}")
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:264:            elif got.group(1) != zone:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:265:                out.append(f"a time labelled {got.group(1)} in {name}, not the configured zo
