5565f1e82f1f1e9e48a3fd59ab42eb1b6834483e
## review r2-1 (A2): blocking family map25-merged-from (F2.1)
defect form: map_25 checks a merge in one direction only
command: grep -n -E 'task_merges|merged_from|task-merge' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py tests/skills/iteration_plan/test_map.py
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:320:    merged = [m for t in tasks for m in t["merged_from"]]
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:335:        if not t["merged_from"] and t["id"] != f"{t['feature']}-{t['person']}":
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:337:        for m in t["merged_from"]:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:343:    approved = {(r["key"], r["value"]) for r in inp.sel.rulings if r["kind"] == "t
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:344:    for m in data["task_merges"]:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:346:            out.append(f"{m['task']} is merged into {m['host']} without a task-mer
tests/skills/iteration_plan/test_map.py:167:    assert len(data["tasks"]) == 4 and not data["task_merges"]
tests/skills/iteration_plan/test_map.py:179:    wrong = workmap.build(mkmap(spec, theme_feature=tf, min_stories=2, rulings=[ruling("task-merge", "web-lou", "oth
tests/skills/iteration_plan/test_map.py:180:    assert wrong["task_merges"] == [] and len(wrong["tasks"]) == len(plain["tasks"])                       # not the
tests/skills/iteration_plan/test_map.py:181:    data = workmap.build(mkmap(spec, theme_feature=tf, min_stories=2, rulings=[ruling("task-merge", "web-lou", "bill
tests/skills/iteration_plan/test_map.py:183:    assert host["merged_from"] == ["web-lou"] and host["stories"] == 4 and "web-lou" not in {t["id"] for t in data["
tests/skills/iteration_plan/test_map.py:186:    assert data["task_merges"] == [{"task": "web-lou", "host": "billing-lou"}]
coupled sites: map_25 merged_from, task_merges and ruling checks, per-task story ownership; the MAP-25 fixture
after:

## review r2-1 (A2): blocking family map12-dv13-unruled-remove (F2.2)
defect form: map_12 trusts the map's own removal writes instead of the approved rulings
command: grep -n -E 'assignee-remove|removes|approved' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py
before-output:
172:    removes = {(w["story"], w["value"].lower()) for w in data["writes"] if w["kind"] == "assignee-remove"}
180:            if (k, login) not in removes and login not in checks:
343:    approved = {(r["key"], r["value"]) for r in inp.sel.rulings if r["kind"] == "task-merge"}
345:        if (m["task"], m["host"]) not in approved:
coupled sites: map_12 removes and the MAP-12 fixtures
after:
172:    removes = {(w["story"], w["value"].lower()) for w in data["writes"] if w["kind"] == "assignee-remove"}
173:    approved = {(r["key"], r["value"].lower()) for r in inp.sel.rulings if r["kind"] == "assignee-remove"}
174:    for story, login in sorted(removes - approved):                    # a login leaves an issue only on an approved ruling
175:        out.append(f"the planned removal of {login} from {story} has no approved assignee-remove ruling")
183:            if (k, login) not in removes and login not in checks:
323:    merged = [m for t in tasks for m in t["merged_from"]]
340:        for m in t["merged_from"]:
350:        if t and (s["owner"] != t["person"] or (own != t["id"] and own not in t["merged_from"])):
352:    recorded = {(m["task"], m["host"]) for m in data["task_merges"]}
353:    named = {(m, t["id"]) for t in tasks for m in t["merged_from"]}
355:        out.append(f"{task} is recorded as merged into {host}, which does not list it in merged_from")
357:        out.append(f"{host} lists {task} in merged_from and the record holds no merge of it into {host}")
358:    approved = {(r["key"], r["value"]) for r in inp.sel.rulings if r["kind"] == "task-merge"}
360:        if (task, host) not in approved:
361:            out.append(f"{task} is merged into {host} without a task-merge ruling")
