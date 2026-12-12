84cfae32198394a925cc31c4890abd0ed491fd39
## review r2-1 (A2): blocking family owner-text-bare-key (F3.1)
defect form: free text copied into owner-facing tables (a detail, a ruling value, a note) is not run through the key-to-reference step, so a display key such as WEB-4 reaches PLAN.md or an overview
command: grep -n -E 'safe\(|keyed\(' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py
before-output:
40:def keyed(inp: Inputs, text: str) -> str:
46:    return ref(inp, key) if KEY.fullmatch(key) else safe(key)
50:    return safe(people_by_id(inp.cfg)[pid]["name"])
61:        scope = f", only {safe(b['scope'])} waits" if b["scope"] else ""
66:        parts.append(f"after {safe(a['predicate'])} ({safe(a['resolver'])})")
69:        parts.append(f"the claim stops while {', '.join(safe(x) for x in s['assignee_checks'])} is assigned; {remover} removes them first")
70:    parts += [keyed(inp, safe(n)) for n in s["notes"]]
77:    return "none" if story["gate"].strip() == "none" else safe(story["gate"])
97:               [[i, ref(inp, k), name_of(inp, st[k]["owner"]), start_text(inp, st[k]), WHY_IN.get(st[k]["why_in"], safe(st[k]["why_in"]))]
100:               [[ref(inp, q["key"]), safe(q["question"]), q["kind"], safe(q["answer"])] for q in inp.questions
111:    edge_rows = [[ref(inp, e["from"]), e["kind"], ref(inp, e["to"]) if e["to"] else safe(e["condition"]), safe(e["evidence"])]
120:    additions = bullets([f"feature {t['feature']}: add the theme {safe(t['theme'])} to `features[].themes`" for t in data["themes"] if t["reason"] == "meaning"])
123:    pairs = [[ref(inp, o["key_a"]), ref(inp, o["key_b"]), o["kind"], safe(o["evidence"])] for o in inp.overlaps]
130:                      table(["Issue", "Reason", "Detail"], [[ref(inp, r["key"]), r["reason"], safe(r["detail"])] for r in out_rows])])
133:               [[ref(inp, r["key"]), "yes" if r["in_out"] == "in" else "no", safe(inp.carry.get(r["key"], {}).get("remaining", "")) or "not recorded",
134:                 safe(inp.carry.get(r["key"], {}).get("why", "")) or "not recorded"] for r in carried])
136:                [[ref(inp, k), c["priority-proposal"], c["priority-change"], safe(c["priority-evidence"])] for k, c in sorted(inp.sel.cards.items(), key=lambda kv: ke
139:                    [[r["id"], r["kind"], subject(inp, r["key"]), safe(r["value"]), safe(r["reason"]), r["by"]] for r in inp.sel.rulings])
143:    roles = [f"{key}: {role} is {info['name']} (from {safe(info['source'])})" for key, repo in sorted(inp.facts["repositories"].items())
148:                                 + [f"the writer's Project write capability is {safe(inp.facts.get('project_write', 'unknown'))}"]
159:    values.update({"ITERATION": safe(data["iteration"]), "RUN_ID": run_id})
171:                rows.append([safe(feature_name.get(st[k]["feature"], st[k]["feature"])), safe(th["theme"]), ref(inp, k),
172:                             safe(st[k]["kind"].replace("-", " ")), st[k]["size"], start_text(inp, st[k])])
176:    text = fill(template, {"PERSON": name_of(inp, person), "ITERATION": safe(data["iteration"]), "RUN_ID": run_id,
coupled sites: every safe(...) cell in planrecord (questions, evidence, details, rulings, gates, start notes), keyed itself (F3.2: it must leave text alone when the prefix is not a configured repository key), gate_text callers, the tests of PLAN.md
after:
43:def keyed(inp: Inputs, text: str) -> str:
49:def say(inp: Inputs, text) -> str:
51:    return keyed(inp, safe(text))
55:    return ref(inp, key) if KEY.fullmatch(key) else say(inp, key)
59:    return say(inp, people_by_id(inp.cfg)[pid]["name"])
70:        scope = f", only {say(inp, b['scope'])} waits" if b["scope"] else ""
75:        parts.append(f"after {say(inp, a['predicate'])} ({say(inp, a['resolver'])})")
78:        parts.append(f"the claim stops while {', '.join(say(inp, x) for x in s['assignee_checks'])} is assigned; {remover} removes them first")
79:    parts += [say(inp, n) for n in s["notes"]]
86:    return "none" if story["gate"].strip() == "none" else say(inp, story["gate"])
106:               [[i, ref(inp, k), name_of(inp, st[k]["owner"]), start_text(inp, st[k]), WHY_IN.get(st[k]["why_in"], say(inp, st[k]["why_in"]))]
109:               [[ref(inp, q["key"]), say(inp, q["question"]), q["kind"], say(inp, q["answer"])] for q in inp.questions
120:    edge_rows = [[ref(inp, e["from"]), e["kind"], ref(inp, e["to"]) if e["to"] else say(inp, e["condition"]), say(inp, e["evidence"])]
129:    additions = bullets([f"feature {t['feature']}: add the theme {say(inp, t['theme'])} to `features[].themes`" for t in data["themes"] if t["reason"] == "meaning"])
132:    pairs = [[ref(inp, o["key_a"]), ref(inp, o["key_b"]), o["kind"], say(inp, o["evidence"])] for o in inp.overlaps]
139:                      table(["Issue", "Reason", "Detail"], [[ref(inp, r["key"]), r["reason"], say(inp, r["detail"])] for r in out_rows])])
142:               [[ref(inp, r["key"]), "yes" if r["in_out"] == "in" else "no", say(inp, inp.carry.get(r["key"], {}).get("remaining", "")) or "not recorded",
143:                 say(inp, inp.carry.get(r["key"], {}).get("why", "")) or "not recorded"] for r in carried])
145:                [[ref(inp, k), c["priority-proposal"], c["priority-change"], say(inp, c["priority-evidence"])] for k, c in sorted(inp.sel.cards.items(), key=lambda kv
148:                    [[r["id"], r["kind"], subject(inp, r["key"]), say(inp, r["value"]), say(inp, r["reason"]), r["by"]] for r in inp.sel.rulings])
152:    roles = [f"{key}: {role} is {info['name']} (from {say(inp, info['source'])})" for key, repo in sorted(inp.facts["repositories"].items())
157:                                 + [f"the writer's Project write capability is {say(inp, inp.facts.get('project_write', 'unknown'))}"]
168:    values.update({"ITERATION": say(inp, data["iteration"]), "RUN_ID": run_id})
180:                rows.append([say(inp, feature_name.get(st[k]["feature"], st[k]["feature"])), say(inp, th["theme"]), ref(inp, k),
181:                             say(inp, st[k]["kind"].replace("-", " ")), st[k]["size"], start_text(inp, st[k])])
185:    text = fill(template, {"PERSON": name_of(inp, person), "ITERATION": say(inp, data["iteration"]), "RUN_ID": run_id,
