5565f1e82f1f1e9e48a3fd59ab42eb1b6834483e
Review one task for spec compliance.

Task brief: ## Task 19: Build the producer self-check

Depends on: Task 18

Extend `iterplan.py` with `check map` and extend `test_map.py`. Implement MAP-1 to MAP-24 of `[REQ 7.6]` (lanes, owners, access, gates, assignees, dashes, bare numbers, time figures used as reasons (MAP-21), branch names and rulings) with MAP-12 in its DV13 form (every other assignee of a story stays unless an approved `assignee-remove` ruling names it, and its story file carries the claim's start check while it stays; since story files are not built in I-1, check the start-check flag in `map.json`), plus MAP-25 (exactly one task per (person, feature) pair that holds a story, ids unique, derived only from the allowed inputs, each merged task named in its host's `merged_from` and no other) and MAP-26 (every theme in exactly one feature with a reason from the closed list, a listed theme in its listed feature unless a `feature` ruling moved it, a theme in `other` only with `none` or `approver-choice`) of design section 8. It runs before any review and ends wave 7 (G8).

Acceptance criteria:
- `test_map.py` holds one failing fixture per MAP check from MAP-1 to MAP-26, each beside a passing map, including a time figure used as a reason failing MAP-21.
- `check map` exits 1 on any failure and 0 on the clean replay fixture.

AC ids (source order):
T19.AC1: `test_map.py` holds one failing fixture per MAP check from MAP-1 to MAP-26, each beside a passing map, including a time figure used as a reason failing MAP-21.
T19.AC2: `check map` exits 1 on any failure and 0 on the clean replay fixture.
Global constraints: ## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.
Start sha: 5565f1e82f1f1e9e48a3fd59ab42eb1b6834483e
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 6332652f3..5528d45e3 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -30,6 +30,7 @@ from lib import (  # noqa: E402
     config,
     intake,
     links,
+    mapcheck,
     planrecord,
     render,
     rulings,
@@ -874,7 +875,8 @@ def _build_map(ctx: Ctx) -> Result:
     if not state.ends_6(ctx.run):
         return Result("failed", 1, {"message": "the assignment is not complete: run assign first"}, errors=["wave 6 has not ended"])
     inp = workmap.load_inputs(ctx.run, cfg, facts)
-    data = workmap.build(inp)
+    old = ctx.run.p("plan", "map.json")
+    data = workmap.build(inp, json.loads(old.read_text(encoding="utf-8")) if old.is_file() else None)
     if data["problems"]:
         return Result("failed", 1, {"problems": len(data["problems"]), "first": data["problems"][0]}, errors=data["problems"])
     try:
@@ -904,5 +906,28 @@ def _build_map(ctx: Ctx) -> Result:
 register("build map", _build_map, 7)
 
 
+def _check_map(ctx: Ctx) -> Result:
+    """Wave 7, the producer self-check (G8): MAP-1 to MAP-26 on the map and the two owner-facing texts, before any review."""
+    cfg, facts = ctx.config(), _facts(ctx)
+    mp = ctx.run.p("plan", "map.json")
+    if not mp.is_file() or not ctx.run.p("PLAN.md").is_file():
+        return Result("failed", 1, {"message": "there is no map: run build map first"}, errors=["no plan/map.json or PLAN.md"])
+    inp = workmap.load_inputs(ctx.run, cfg, facts)
+    data = json.loads(mp.read_text(encoding="utf-8"))
+    fresh = workmap.build(inp, data)
+    if workmap.dumps(fresh) != mp.read_bytes():
+        return Result("failed", 1, {"message": "plan/map.json is older than the run's files: run build map again"}, errors=["the map is stale"])
+    plan = ctx.run.p("PLAN.md").read_text(encoding="utf-8")
+    overviews = {f.stem: f.read_text(encoding="utf-8") for f in sorted(ctx.run.p("overview").glob("*.md"))} if ctx.run.p("overview").is_dir() else {}
+    found = mapcheck.check(inp, data, plan, overviews, ctx.run)
+    inputs = ["plan/map.json", "PLAN.md", *[f"overview/{p}.md" for p in overviews]]
+    if found:
+        return Result("failed", 1, {"problems": len(found), "first": f"{found[0][0]}: {found[0][1]}"}, errors=[f"{c}: {m}" for c, m in found], inputs=inputs)
+    return Result("ok", 0, {"checks": len(mapcheck.CHECKS), "stories": len(data["stories"])}, inputs=inputs)
+
+
+register("check map", _check_map, 7)
+
+
 if __name__ == "__main__":
     sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py
new file mode 100644
index 000000000..e1ae359a0
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py
@@ -0,0 +1,404 @@
+"""Wave 7, `check map` (REQ 7.6 MAP-1 to MAP-24, design 8 MAP-25 and MAP-26): the producer self-check, run before any review.
+
+Every check is a pure function of the map as data (`plan/map.json`), the run's files as `workmap.Inputs` reads them, and the two owner-facing
+texts (`PLAN.md`, `overview/<person id>.md`). Each returns a list of messages; `check` joins them as (id, message) pairs, so a failure names
+the check that found it. Nothing here reaches GitHub, and no person, login or branch is named in this file.
+"""
+from __future__ import annotations
+
+import re
+
+from . import assignment, links, planrecord, render, rulings, selection
+from . import keys as keymod
+from .workmap import LANE_KINDS, Inputs, people_by_id, ref
+
+VOCAB = selection.VOCAB
+TIME_FIGURE = re.compile(r"(?i)\b\d+(?:\.\d+)?\s*(?:minutes?|mins?|hours?|hrs?|days?|weeks?|months?)\b|\b\d+\s*[hdw]\b(?!\w)")
+TIME_STAMP = re.compile(r"\b\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:?\d{2})?")
+FEATURE_REASONS = ("listed", "meaning", "none", "approver-choice")
+
+
+def section(plan: str, n: int) -> str:
+    m = re.search(rf"(?ms)^## {n}\. [^\n]*\n(.*?)(?=^## \d+\. |\Z)", plan)
+    return m.group(1).strip() if m else ""
+
+
+def text_lines(plan: str, overviews: dict) -> list:
+    return plan.split("\n") + [ln for t in overviews.values() for ln in t.split("\n")]
+
+
+def all_text(plan: str, overviews: dict) -> str:
+    return "\n".join([plan, *overviews.values()])
+
+
+def selected(inp: Inputs) -> set:
+    return {r["key"] for r in inp.selection_rows if r["in_out"] == "in"}
+
+
+# ---------------------------------------------------------------- MAP-1 to MAP-8
+def map_1(inp, data, plan, ov, run):
+    a, b, c = selected(inp), set(data["stories"]), set(inp.assignment)
+    return [] if a == b == c else [f"selected {len(a)}, map stories {len(b)}, assignment rows {len(c)} are not the same set"]
+
+
+def map_2(inp, data, plan, ov, run):
+    out = []
+    ending = (inp.facts.get("ending_iteration") or {}).get("title")
+    for k in data["stories"]:
+        if inp.keys.get(k, {}).get("state", "open") != "open":
+            out.append(f"{k} is not open")
+        board = inp.sel.board.get(k, "")
+        if board and board not in (data["iteration"], ending):
+            out.append(f"{k} is on the board in another iteration ({board})")
+    return out
+
+
+def map_3(inp, data, plan, ov, run):
+    expected = planrecord.sections(inp, data)
+    out = []
+    for n in (1, 5):
+        if section(plan, n) != planrecord.finish(inp, expected[f"SECTION_{n}"]).strip():
+            out.append(f"PLAN.md section {n} differs from plan/map.json (story, link, start line, lane, gate)")
+    return out
+
+
+def map_4(inp, data, plan, ov, run):
+    st = data["stories"]
+    out = []
+    for e in inp.edges:
+        if e["kind"] in LANE_KINDS and e["from"] in st and e["to"] in st and st[e["from"]]["owner"] == st[e["to"]]["owner"]:
+            a, b = st[e["from"]], st[e["to"]]
+            if a["lane"] != b["lane"] or b["position"] >= a["position"]:
+                out.append(f"{e['to']} must come before {e['from']} in one lane")
+    return out
+
+
+def map_5(inp, data, plan, ov, run):
+    out = []
+    for k, s in data["stories"].items():
+        st = s["start"]
+        waits = st["after"] or st["between_people"] or st["external"] or st["after_state"] or st["assignee_checks"]
+        if st["now"] and (s["position"] != 1 or waits):
+            out.append(f"{k} starts now but is not the first of its lane with nothing open before it")
+        for a in st["after_state"]:
+            if not str(a.get("resolver", "")).strip():
+                out.append(f"{k} waits for a world state and names no resolver")
+    return out
+
+
+def map_6(inp, data, plan, ov, run):
+    out, people = [], inp.cfg["people"]
+    writer = people_by_id(inp.cfg)[inp.facts["writer"]["person"]]
+    for k, s in data["stories"].items():
+        text = planrecord.start_text(inp, s)
+        allowed = {people_by_id(inp.cfg)[b["owner"]]["name"] for b in s["start"]["between_people"]}
+        if s["start"]["assignee_checks"]:
+            allowed.add(writer["name"])
+        for p in people:
+            if p["id"] != s["owner"] and p["name"] in text and p["name"] not in allowed:
+                out.append(f"the start line of {k} makes {p['name']} an actor; only the story owner acts")
+    return out
+
+
+def map_7(inp, data, plan, ov, run):
+    out, people = [], people_by_id(inp.cfg)
+    for k, owners in data.get("owner_history", {}).items():
+        s = data["stories"].get(k)
+        if not s or len(owners) < 2:
+            continue
+        line_ref = ref(inp, k)
+        for old in (o for o in owners if o != s["owner"] and o in people):
+            name = people[old]["name"]
+            for ln in plan.split("\n"):
+                body = re.sub(rf"\({re.escape(name)}'s, [^)]*\)", "", ln)           # a between-people mention is the one allowed place
+                if line_ref in ln and name in body:
+                    out.append(f"{k} moved from {name}, whose name is still on its row")
+    return out
+
+
+def map_8(inp, data, plan, ov, run):
+    st = data["stories"]
+    out = []
+    for e in inp.edges:
+        if e["from"] in st and e["to"] in st and ref(inp, e["from"]) not in section(plan, 5) + section(plan, 4):
+            out.append(f"the dependency of {e['from']} on {e['to']} is lost from PLAN.md")
+    for o in inp.overlaps:
+        if o["key_a"] in st and o["key_b"] in st and not (ref(inp, o["key_a"]) in section(plan, 7) and ref(inp, o["key_b"]) in section(plan, 7)):
+            out.append(f"the overlap of {o['key_a']} and {o['key_b']} is lost from PLAN.md")
+    return out
+
+
+# ---------------------------------------------------------------- MAP-9 to MAP-17
+def map_9(inp, data, plan, ov, run):
+    out = []
+    for k, s in data["stories"].items():
+        card_gate = inp.sel.cards[k]["gate"]
+        if s["gate"] != card_gate:
+            out.append(f"the gate of {k} in the map is not the card's gate")
+        if card_gate.strip() != "none" and planrecord.finish(inp, planrecord.gate_text(s)) not in section(plan, 11):
+            out.append(f"the gate of {k} is not shown in PLAN.md")
+    for k, c in inp.sel.cards.items():
+        if k not in data["stories"] and selection.gate_kind(c) not in ("none", "") and k in selected(inp):
+            out.append(f"a gate sits on {k}, which is outside the plan")
+    return out
+
+
+def map_10(inp, data, plan, ov, run):
+    out = []
+    for q in inp.questions:
+        s = data["stories"].get(q["key"])
+        if not s:
+            continue
+        if s["gate"].strip() != "none" and links.GATE_DECIDES.search(q["answer"]):
+            out.append(f"the recommended answer for {q['key']} decides its gate")
+        if re.search(r"(?i)\bstart(?:s)? now\b", q["answer"]) and not s["start"]["now"]:
+            out.append(f"the recommended answer for {q['key']} says to start now against its start line")
+    return out
+
+
+def map_11(inp, data, plan, ov, run):
+    out = []
+    for k, s in data["stories"].items():
+        for b in s["start"]["between_people"]:
+            other = data["stories"].get(b["story"])
+            if other and other["owner"] != b["owner"]:
+                out.append(f"{k} names {b['owner']} as the owner of {b['story']}, whose owner is {other['owner']}")
+    return out
+
+
+def map_12(inp, data, plan, ov, run):
+    out, people = [], people_by_id(inp.cfg)
+    adds = {(w["story"], w["value"].lower()) for w in data["writes"] if w["kind"] == "assignee-add"}
+    removes = {(w["story"], w["value"].lower()) for w in data["writes"] if w["kind"] == "assignee-remove"}
+    approved = {(r["key"], r["value"].lower()) for r in inp.sel.rulings if r["kind"] == "assignee-remove"}
+    for story, login in sorted(removes - approved):                    # a login leaves an issue only on an approved ruling
+        out.append(f"the planned removal of {login} from {story} has no approved assignee-remove ruling")
+    for k, s in data["stories"].items():
+        owner = people[s["owner"]]["login"].lower()
+        now = [a.lower() for a in inp.assignees.get(k, [])]
+        if owner not in now and (k, owner) not in adds:
+            out.append(f"the owner of {k} is neither assigned nor planned to be")
+        checks = [c.lower() for c in s["start"]["assignee_checks"]]
+        for login in (a for a in now if a != owner):
+            if (k, login) not in removes and login not in checks:
+                out.append(f"{login} stays on {k} with no ruled removal and no start check")
+    return out
+
+
+def map_13(inp, data, plan, ov, run):
+    out, people = [], people_by_id(inp.cfg)
+    helper = assignment.Inputs(sel=inp.sel, selected=[], shared_scope=set(), assignees=inp.assignees)
+    for k, s in data["stories"].items():
+        p = people[s["owner"]]
+        if p["status"] != "active":
+            out.append(f"{k} is owned by {p['name']}, who is {p['status']}")
+        elif not assignment.is_candidate(helper, p, k):
+            out.append(f"the owner of {k} has no write access or lacks a capability the card needs")
+    return out
+
+
+def map_14(inp, data, plan, ov, run):
+    out, people = [], people_by_id(inp.cfg)
+    helper = assignment.Inputs(sel=inp.sel, selected=[], shared_scope=set(), assignees=inp.assignees)
+    for k, s in data["stories"].items():
+        owner = assignment.area_owner(helper, k)
+        if owner and s["owner"] != owner and s["rule"] not in ("person-ruling", "picked-up") and assignment.is_candidate(helper, people[owner], k):
+            out.append(f"{k} belongs to the area owner {owner} but is given to {s['owner']} by rule {s['rule']}")
+    return out
+
+
+def map_15(inp, data, plan, ov, run):
+    return [] if run is None or links.repeat_safe(run) else ["apply links changes files on a second run"]
+
+
+def map_16(inp, data, plan, ov, run):
+    out, st = [], data["stories"]
+    for person, text in ov.items():
+        mine = [k for k, s in st.items() if s["owner"] == person]
+        want = {"Stories": len(mine), "Lanes": len(data["lanes"].get(person, []))}
+        m = re.search(r"Stories: (\d+)", text)
+        if not m or int(m.group(1)) != want["Stories"]:
+            out.append(f"overview of {person}: the story count is not {want['Stories']}")
+        m = re.search(r"Lanes: (\d+), of which (\d+) start now", text)
+        now = sum(1 for lane in data["lanes"].get(person, []) if st[lane["stories"][0]]["start"]["now"])
+        if not m or (int(m.group(1)), int(m.group(2))) != (want["Lanes"], now):
+            out.append(f"overview of {person}: the lane counts are not {want['Lanes']} and {now}")
+        sizes = ", ".join(f"{z} {n}" for z, n in ((z, sum(1 for k in mine if st[k]["size"] == z)) for z in VOCAB["card_sizes"]) if n) or "none"
+        if f"By size: {sizes}" not in text:
+            out.append(f"overview of {person}: the size counts are not {sizes}")
+        rows = [ln for ln in text.split("\n") if ln.startswith("| ") and not ln.startswith("| Feature") and not ln.startswith("|---")]
+        if len(rows) != len(mine):
+            out.append(f"overview of {person}: {len(rows)} table rows for {len(mine)} stories")
+    for person in {s["owner"] for s in st.values()} - set(ov):
+        out.append(f"{person} owns stories and has no overview")
+    return out
+
+
+def map_17(inp, data, plan, ov, run):
+    out = []
+    for k in data["stories"]:
+        row = inp.keys.get(k)
+        if not row or not row.get("number") or not any(r["key"] == keymod.parse_key(k)[0] for r in inp.cfg["repositories"]):
+            out.append(f"{k} has no repository or number to link")
+    if re.search("…|\\.\\.\\.", all_text(plan, ov)):
+        out.append("a note is cut off")
+    return out
+
+
+# ---------------------------------------------------------------- MAP-18 to MAP-24
+def map_18(inp, data, plan, ov, run):
+    return [f"a dash wider than a hyphen in {name}" for name, t in [("PLAN.md", plan), *ov.items()] if render.EM_DASH in t or render.EN_DASH in t]
+
+
+def map_19(inp, data, plan, ov, run):
+    return [f"{p} in {name}" for name, t in [("PLAN.md", plan), *ov.items()] for p in render.problems(t) if "dash" not in p]
+
+
+def map_20(inp, data, plan, ov, run):
+    """A time reads as `render.time_label` writes it: the zone's short name, then the configured zone in brackets."""
+    label = re.compile(r"\s*\S+ \(([A-Za-z0-9_+-]+(?:/[A-Za-z0-9_+-]+)*)\)")
+    zone = inp.cfg["time_zone"]
+    out = []
+    for name, t in [("PLAN.md", plan), *ov.items()]:
+        for m in TIME_STAMP.finditer(t):
+            got = label.match(t[m.end():])
+            if not got:
+                out.append(f"a time without its zone label in {name}: {m.group()}")
+            elif got.group(1) != zone:
+                out.append(f"a time labelled {got.group(1)} in {name}, not the configured zone {zone}: {m.group()}")
+    return out
+
+
+def map_21(inp, data, plan, ov, run):
+    out = []
+    reasons = [("selection", r["detail"] + " " + r["reason"]) for r in inp.selection_rows] + [("assignment", r["detail"]) for r in inp.assignment.values()]
+    reasons += [("ruling", r["reason"]) for r in inp.sel.rulings] + [("card", c.get("fit-reason", "")) for k, c in inp.sel.cards.items() if k in data["stories"]]
+    reasons += [("answer", q["answer"]) for q in inp.questions]
+    for where, text in reasons:
+        if TIME_FIGURE.search(text or ""):
+            out.append(f"a time figure used as a reason ({where}): {TIME_FIGURE.search(text).group()}")
+    return out
+
+
+def map_22(inp, data, plan, ov, run):
+    names = {info["name"] for repo in inp.facts["repositories"].values() for info in (repo.get("roles") or {}).values() if info.get("name")}
+    names |= {b for og in inp.sel.ongoing.values() for b in og.get("branches", "").split(",") if b}
+    names = {n for n in names if len(n) >= 3}
+    body = re.sub(r"(?m)^- [^\n]* is [^\n]* \(from [^\n]*\)$", "", plan)                    # the generated branch-role lines are the one allowed place
+    return [f"a branch name ({n}) in a story's text" for n in sorted(names) if n in body or any(n in t for t in ov.values())]
+
+
+def map_23(inp, data, plan, ov, run):
+    out, ids = [], {p["id"] for p in inp.cfg["people"]} | {"session"}
+    approver = next((p["id"] for p in inp.cfg["people"] if p["role"] == "approver"), None)
+    for r in inp.sel.rulings:
+        if r["kind"] not in VOCAB["ruling_kinds"]:
+            out.append(f"ruling {r['id']}: {r['kind']!r} is not a ruling kind")
+        if not r["reason"].strip() or not r["source"].strip():
+            out.append(f"ruling {r['id']}: a reason and a source are required")
+        if r["by"] not in ids:
+            out.append(f"ruling {r['id']}: by {r['by']!r} is not a person id or session")
+        if r["kind"] in rulings.APPROVER_ONLY and (r["by"] != approver or not rulings.RE_QUOTE.search(r["source"])):
+            out.append(f"ruling {r['id']}: {r['kind']} needs the approver's quoted words")
+    return out
+
+
+def map_24(inp, data, plan, ov, run):
+    out = []
+    for person, lanes in data["lanes"].items():
+        for lane in lanes:
+            owners = {data["stories"][k]["owner"] for k in lane["stories"]}
+            if owners != {person}:
+                out.append(f"lane {lane['id']} holds stories of {sorted(owners)}")
+    return out
+
+
+# ---------------------------------------------------------------- MAP-25 and MAP-26
+def map_25(inp, data, plan, ov, run):
+    out, st = [], data["stories"]
+    tasks = data["tasks"]
+    ids = [t["id"] for t in tasks]
+    if len(ids) != len(set(ids)):
+        out.append("two tasks share an id")
+    merged = [m for t in tasks for m in t["merged_from"]]
+    if len(merged) != len(set(merged)):
+        out.append("a merged task is named in more than one host")
+    live = set(ids)
+    for m in merged:
+        if m in live:
+            out.append(f"{m} is merged into a host and is also a task")
+    pairs = {(s["owner"], s["feature"]) for s in st.values()}
+    for person, feature in pairs:
+        tid = f"{feature}-{person}"
+        if tid not in live and tid not in merged:
+            out.append(f"{person} holds stories in {feature} and no task or host names {tid}")
+    for t in tasks:
+        if t["person"] not in {s["owner"] for s in st.values()}:
+            out.append(f"task {t['id']} has no story of its person")
+        if t["id"] != f"{t['feature']}-{t['person']}":
+            out.append(f"task {t['id']} is not <feature>-<person>")
+        for m in t["merged_from"]:
+            if not m.endswith("-" + t["person"]):
+                out.append(f"{m} is merged across people into {t['id']}")
+    held = [k for t in tasks for th in t["themes"] for k in th["stories"]]
+    if sorted(held) != sorted(st) or any(st[k]["task"] not in live for k in st):
+        out.append("the stories of the tasks are not the stories of the plan")
+    by_id = {t["id"]: t for t in tasks}
+    for k, s in st.items():                                           # a story sits in its own person's task: its feature's, or the host that merged it
+        t = by_id.get(s["task"])
+        own = f"{s['feature']}-{s['owner']}"
+        if t and (s["owner"] != t["person"] or (own != t["id"] and own not in t["merged_from"])):
+            out.append(f"{k} (owner {s['owner']}, feature {s['feature']}) sits in task {t['id']}, which is neither its task nor a host that merged it")
+    recorded = {(m["task"], m["host"]) for m in data["task_merges"]}
+    named = {(m, t["id"]) for t in tasks for m in t["merged_from"]}
+    for task, host in sorted(recorded - named):
+        out.append(f"{task} is recorded as merged into {host}, which does not list it in merged_from")
+    for task, host in sorted(named - recorded):
+        out.append(f"{host} lists {task} in merged_from and the record holds no merge of it into {host}")
+    approved = {(r["key"], r["value"]) for r in inp.sel.rulings if r["kind"] == "task-merge"}
+    for task, host in sorted(recorded | named):
+        if (task, host) not in approved:
+            out.append(f"{task} is merged into {host} without a task-merge ruling")
+    return out
+
+
+def map_26(inp, data, plan, ov, run):
+    out = []
+    configured = {f["id"] for f in inp.cfg["features"]} | {VOCAB["feature_other_id"]}
+    listed = {th: f["id"] for f in inp.cfg["features"] for th in f["themes"]}
+    moved = {r["key"] for r in inp.sel.rulings if r["kind"] == "feature"}
+    seen = set()
+    for t in data["themes"]:
+        name = t["theme"]
+        if name in seen:
+            out.append(f"theme {name} is in the record twice")
+        seen.add(name)
+        if t["feature"] not in configured:
+            out.append(f"theme {name} is in {t['feature']!r}, which is no feature")
+        if t["reason"] not in FEATURE_REASONS:
+            out.append(f"theme {name} has the reason {t['reason']!r}")
+        if name in listed and name not in moved and (t["feature"] != listed[name] or t["reason"] != "listed"):
+            out.append(f"theme {name} is listed in {listed[name]} and must stay there")
+        if t["feature"] == VOCAB["feature_other_id"] and t["reason"] not in ("none", "approver-choice"):
+            out.append(f"theme {name} is in other with the reason {t['reason']}")
+        if t["reason"] == "none" and t["feature"] != VOCAB["feature_other_id"]:
+            out.append(f"theme {name} has the reason none but is not in other")
+    by_theme = {t["theme"]: t["feature"] for t in data["themes"]}
+    for k, s in data["stories"].items():
+        if by_theme.get(s["theme"]) != s["feature"]:
+            out.append(f"{k} is in feature {s['feature']} but its theme is in {by_theme.get(s['theme'])}")
+    return out
+
+
+CHECKS = [(f"MAP-{i}", globals()[f"map_{i}"]) for i in range(1, 27)]
+
+
+def check(inp: Inputs, data: dict, plan: str, overviews: dict, run=None) -> list:
+    """Every failure as (check id, message); an empty list is a clean map."""
+    found = []
+    for cid, fn in CHECKS:
+        try:
+            found += [(cid, msg) for msg in fn(inp, data, plan, overviews, run)]
+        except (KeyError, IndexError, TypeError, ValueError, StopIteration) as exc:      # a broken map is a failure, not a crash
+            found.append((cid, f"the check could not read the map: {type(exc).__name__} {exc}"))
+    return found
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py
index ad8508de8..beca107e2 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py
@@ -310,7 +310,8 @@ def write_intents(inp: Inputs, stories: dict) -> tuple:
 
 
 # ---------------------------------------------------------------- the map
-def build(inp: Inputs) -> dict:
+def build(inp: Inputs, prior: dict | None = None) -> dict:
+    """The map as data. `prior` is the map of the last build, kept only for the owners a story has had (MAP-7)."""
     cfg = inp.cfg
     owner_rank = {p["id"]: i for i, p in enumerate(cfg["people"])}
     keys = selected_keys(inp)
@@ -365,7 +366,12 @@ def build(inp: Inputs) -> dict:
               "lanes_start_now": {p: sum(1 for ln in lanes if stories[ln["stories"][0]]["start"]["now"]) for p, lanes in lanes_out.items()},
               "by_owner": {p: sum(1 for s in stories.values() if s["owner"] == p) for p in lanes_out},
               "by_size": {z: sum(1 for s in stories.values() if s["size"] == z) for z in VOCAB["card_sizes"] if any(s["size"] == z for s in stories.values())}}
-    data = {"schema": SCHEMA, "iteration": inp.facts["iteration"]["title"],
+    history: dict = {}
+    for k in stories:
+        old = (prior or {}).get("owner_history", {}).get(k, [])
+        was = ((prior or {}).get("stories", {}).get(k) or {}).get("owner")
+        history[k] = sorted({*old, *([was] if was else []), stories[k]["owner"]})
+    data = {"schema": SCHEMA, "iteration": inp.facts["iteration"]["title"], "owner_history": dict(sorted(history.items(), key=lambda kv: keymod.parse_key(kv[0]))),
             "stories": {k: stories[k] for k in sorted(stories, key=keymod.parse_key)}, "lanes": lanes_out, "themes": theme_rows,
             "features": feats, "tasks": tasks, "task_merge_proposals": proposals, "task_merges": merges, "writes": intents, "counts": counts,
             "problems": problems}
diff --git a/tests/skills/iteration_plan/test_map.py b/tests/skills/iteration_plan/test_map.py
index 2dc3846c1..a8828e6a5 100644
--- a/tests/skills/iteration_plan/test_map.py
+++ b/tests/skills/iteration_plan/test_map.py
@@ -1,11 +1,12 @@
 """The work map, wave 7 (REQ 5.5, design 7.2): lanes, start lines, tasks and merges, write intents, `PLAN.md` and the overviews."""
+import copy
 import json
 import re
 
 import iterplan  # noqa: E402
 import pytest
 from lib import keys as keymod  # noqa: E402
-from lib import planrecord, render, state, tables, workmap  # noqa: E402
+from lib import links, mapcheck, planrecord, render, state, tables, workmap  # noqa: E402
 
 from .snapworld import World, install_home, issue, item, make_run  # noqa: E402
 from .test_select import build, card_text, ruling  # noqa: E402
@@ -13,14 +14,14 @@ from .test_select import build, card_text, ruling  # noqa: E402
 CARDX = {"kind": "bug-fix", "priority-change": "same", "priority-evidence": "none", "area": "none"}
 
 
-def person(pid, access="write"):
-    return {"id": pid, "name": f"{pid.title()} Sample", "login": f"{pid}-sample", "status": "active", "access": {"WEB": access},
+def person(pid, access="write", role="member"):
+    return {"id": pid, "name": f"{pid.title()} Sample", "login": f"{pid}-sample", "role": role, "status": "active", "access": {"WEB": access},
             "capabilities": ["billing"], "load": "normal", "share": 1}
 
 
 def mkmap(spec, edges=(), merge_scope=(), rulings=(), min_stories=0, assignees=None, theme_feature=None, people=None, out=(), overlaps=()):
     """spec: key -> {"owner", "theme", ...card changes}. edges: (from, to, kind): `from` needs `to`."""
-    cfg = {"people": people or [person("lou"), person("max")], "areas": [], "light_profile": None, "tasks": {"min_stories": min_stories},
+    cfg = {"people": people or [person("lou"), person("max")], "areas": [], "light_profile": None, "tasks": {"min_stories": min_stories}, "time_zone": "Europe/Lisbon",
            "repositories": [{"key": "WEB", "repo": "sample-org/web", "in_scope": True, "handoff_home": True}],
            "features": [{"id": "billing", "name": "Billing", "meaning": "money", "themes": []}, {"id": "web", "name": "Web pages", "meaning": "pages", "themes": []}]}
     cards = {k: {**CARDX, **{c: v for c, v in s.items() if c != "owner"}} for k, s in spec.items()}
@@ -391,3 +392,230 @@ def test_the_real_loader_feeds_lanes_from_merge_scope_overlaps_only_never_from_s
     assert inp.merge_scope == [("WEB-2", "WEB-3")] and sorted(inp.assignment) == ["WEB-1", "WEB-2", "WEB-3"]
     data = workmap.build(inp)
     assert [lane["stories"] for lane in data["lanes"]["lou"]] == [["WEB-1"], ["WEB-2", "WEB-3"]]
+
+
+# ---------------------------------------------------------------- check map (MAP-1 to MAP-26)
+def clean_map():
+    """A map with two owners, a lane, a cross-owner wait, all three theme reasons and one ruling: every check passes on it."""
+    spec = {"WEB-1": story("lou", "A"), "WEB-2": story("lou", "A"), "WEB-3": story("max", "B"), "WEB-4": story("lou", "C")}
+    tf = {"A": ("billing", "listed"), "B": ("web", "meaning"), "C": ("other", "none")}
+    note = {"id": "R1", "time": "", "kind": "note", "key": "WEB-1", "before": "", "value": "a note", "reason": "because", "source": "chat", "by": "session", "supersedes": ""}
+    people = [person("lou", role="approver"), person("max")]
+    inp = mkmap(spec, edges=[("WEB-2", "WEB-1", "hard"), ("WEB-3", "WEB-1", "hard")], theme_feature=tf, rulings=[note], out=["WEB-7"], people=people,
+                overlaps=[{"key_a": "WEB-1", "key_b": "WEB-3", "kind": "merge-scope", "evidence": "same file"}])
+    inp.cfg["features"][0]["themes"] = ["A"]
+    inp.keys = {k: {**v, "state": "open"} for k, v in inp.keys.items()}
+    inp.questions = [{"key": "WEB-1", "question": "Which format?", "kind": "design", "answer": "use csv"}]
+    data = workmap.build(inp)
+    tpl = (workmap.SKILL_BASE / "templates" / "build" / "plan-record.md").read_text(encoding="utf-8")
+    otpl = (workmap.SKILL_BASE / "templates" / "build" / "overview.md").read_text(encoding="utf-8")
+    plan = planrecord.plan_text(inp, data, tpl, "run-1")
+    overviews = {p: planrecord.overview_text(inp, data, p, otpl, "run-1") for p in ("lou", "max")}
+    return inp, data, plan, overviews
+
+
+def ids(found):
+    return {c for c, _m in found}
+
+
+def test_a_clean_map_passes_all_twenty_six_checks():
+    inp, data, plan, ov = clean_map()
+    assert [c for c, _ in mapcheck.CHECKS] == [f"MAP-{i}" for i in range(1, 27)]
+    assert mapcheck.check(inp, data, plan, ov) == []
+
+
+def lane_of(data, key):
+    return data["stories"][key]["lane"]
+
+
+def f_map_7(inp, data, plan, ov):
+    data["owner_history"]["WEB-2"] = ["lou", "max"]
+    return inp, data, plan + f"\n| {workmap.ref(inp, 'WEB-2')} | Max Sample |", ov
+
+
+def f_map_14(inp, data, plan, ov):
+    inp.cfg["areas"] = [{"id": "billing", "owner": "lou", "meaning": "m", "title_words": []}]
+    inp.sel.cards["WEB-3"]["area"] = "billing"
+    return inp, data, plan, ov
+
+
+def f_map_22(inp, data, plan, ov):
+    inp.facts["repositories"]["WEB"]["roles"] = {"role": {"name": "planted-name", "source": "c"}}
+    return inp, data, plan + "\nstory text with planted-name inside", ov
+
+
+def mutate(fn):
+    def apply(inp, data, plan, ov):
+        fn(inp, data, plan, ov)
+        return inp, data, plan, ov
+    return apply
+
+
+def drop_story(inp, data, plan, ov):
+    del data["stories"]["WEB-4"]
+
+
+def two_lanes_owner(inp, data, plan, ov):
+    data["lanes"]["lou"][0]["stories"].append("WEB-3")
+
+
+FAILS = {
+    "MAP-1": mutate(drop_story),
+    "MAP-2": mutate(lambda inp, d, p, o: inp.keys["WEB-1"].update(state="closed")),
+    "MAP-3": lambda inp, d, p, o: (inp, d, p.replace("lou-1", "lou-9"), o),
+    "MAP-4": mutate(lambda inp, d, p, o: d["stories"]["WEB-1"].update(position=5)),
+    "MAP-5": mutate(lambda inp, d, p, o: d["stories"]["WEB-2"]["start"].update(now=True)),
+    "MAP-6": mutate(lambda inp, d, p, o: d["stories"]["WEB-2"]["start"].update(notes=["Max Sample decides"])),
+    "MAP-7": f_map_7,
+    "MAP-8": lambda inp, d, p, o: (inp, d, p.replace(workmap.ref(inp, "WEB-2"), "gone"), o),
+    "MAP-9": mutate(lambda inp, d, p, o: d["stories"]["WEB-1"].update(gate="hold: x")),
+    "MAP-10": mutate(lambda inp, d, p, o: inp.questions[0].update(key="WEB-2", answer="start now, then ship")),
+    "MAP-11": mutate(lambda inp, d, p, o: d["stories"]["WEB-3"]["start"]["between_people"][0].update(owner="max")),
+    "MAP-12": mutate(lambda inp, d, p, o: d.update(writes=[])),
+    "MAP-12 (DV13)": mutate(lambda inp, d, p, o: inp.assignees.update({"WEB-1": ["max-sample"]})),
+    "MAP-12 (unruled removal)": mutate(lambda inp, d, p, o: d["writes"].append({"story": "WEB-1", "kind": "assignee-remove", "value": "max-sample", "reason": "reassign",
+                                                                                   "restricted": "no", "who": ""})),
+    "MAP-12 (outside the config)": mutate(lambda inp, d, p, o: inp.assignees.update({"WEB-1": ["stranger"]})),
+    "MAP-13": mutate(lambda inp, d, p, o: inp.cfg["people"][1].update(status="leaving")),
+    "MAP-14": f_map_14,
+    "MAP-16": lambda inp, d, p, o: (inp, d, p, {**o, "lou": o["lou"].replace("Stories: 3", "Stories: 9")}),
+    "MAP-17": mutate(lambda inp, d, p, o: inp.keys["WEB-1"].update(number="")),
+    "MAP-18": lambda inp, d, p, o: (inp, d, p + " a " + render.EM_DASH + " b", o),
+    "MAP-19": lambda inp, d, p, o: (inp, d, p + " see #12 now", o),
+    "MAP-20": lambda inp, d, p, o: (inp, d, p + " at 2026-12-12 05:56 UTC", o),
+    "MAP-20 (zone)": lambda inp, d, p, o: (inp, d, p + " at " + render.time_label("2026-12-12T05:56:00Z", "Europe/Paris"), o),
+    "MAP-21": mutate(lambda inp, d, p, o: inp.selection_rows[-1].update(detail="12 days left")),
+    "MAP-22": f_map_22,
+    "MAP-23": mutate(lambda inp, d, p, o: inp.sel.rulings[0].update(reason="")),
+    "MAP-24": mutate(two_lanes_owner),
+    "MAP-25": mutate(lambda inp, d, p, o: d["tasks"].append(copy.deepcopy(d["tasks"][0]))),
+    "MAP-26": mutate(lambda inp, d, p, o: d["themes"][0].update(reason="bogus")),
+}
+
+
+@pytest.mark.parametrize("name", sorted(FAILS, key=lambda c: (int(c.split()[0].split("-")[1]), c)))
+def test_each_map_check_has_a_failing_fixture_beside_the_passing_map(name):
+    inp, data, plan, ov = FAILS[name](*copy.deepcopy(clean_map()))
+    found = mapcheck.check(inp, data, plan, ov)
+    assert name.split()[0] in ids(found) and not any("could not read" in m for c, m in found if c == name.split()[0])
+
+
+def regenerate(inp):
+    """The map and both texts rebuilt from the (changed) inputs, as `build map` would."""
+    data = workmap.build(inp)
+    tpl = (workmap.SKILL_BASE / "templates" / "build" / "plan-record.md").read_text(encoding="utf-8")
+    otpl = (workmap.SKILL_BASE / "templates" / "build" / "overview.md").read_text(encoding="utf-8")
+    return data, planrecord.plan_text(inp, data, tpl, "run-1"), {p: planrecord.overview_text(inp, data, p, otpl, "run-1") for p in ("lou", "max")}
+
+
+def test_map_12_dv13_passes_when_an_assignee_is_removed_by_ruling_or_named_in_a_start_check():
+    inp, data, plan, ov = clean_map()
+    inp.assignees["WEB-1"] = ["max-sample", "stranger"]
+    data, plan, ov = regenerate(inp)                                    # no ruling: both stay and the story's start checks name them
+    assert data["stories"]["WEB-1"]["start"]["assignee_checks"] == ["max-sample", "stranger"]
+    assert "MAP-12" not in ids(mapcheck.check(inp, data, plan, ov))
+    inp.sel.rulings.append({"id": "R2", "time": "", "kind": "assignee-remove", "key": "WEB-1", "before": "", "value": "max-sample", "reason": "moved",
+                            "source": "\"remove him\"", "by": "lou", "supersedes": ""})
+    data, plan, ov = regenerate(inp)
+    assert [w["value"] for w in data["writes"] if w["kind"] == "assignee-remove"] == ["max-sample"]
+    assert data["stories"]["WEB-1"]["start"]["assignee_checks"] == ["stranger"] and "MAP-12" not in ids(mapcheck.check(inp, data, plan, ov))
+
+
+def test_a_time_in_the_configured_zone_with_the_skills_own_label_passes_map_20():
+    inp, data, plan, ov = clean_map()
+    for iso in ("2026-12-12T05:56:00Z", "2026-07-01T12:00:00Z"):
+        assert "MAP-20" not in ids(mapcheck.check(inp, data, plan + " at " + render.time_label(iso, "Europe/Lisbon"), ov))
+
+
+def test_map_15_fails_when_apply_links_would_change_files(monkeypatch):
+    inp, data, plan, ov = clean_map()
+    monkeypatch.setattr(links, "repeat_safe", lambda run: False)
+    assert "MAP-15" in ids(mapcheck.check(inp, data, plan, ov, run=object()))
+    monkeypatch.setattr(links, "repeat_safe", lambda run: True)
+    assert "MAP-15" not in ids(mapcheck.check(inp, data, plan, ov, run=object()))
+
+
+def test_every_check_id_has_a_failing_fixture():
+    assert {n.split()[0] for n in FAILS} | {"MAP-15"} == {c for c, _ in mapcheck.CHECKS}
+
+
+def test_a_time_figure_used_as_a_reason_fails_map_21_and_a_plain_number_does_not():
+    inp, data, plan, ov = clean_map()
+    inp.assignment["WEB-1"]["detail"] = "waits 3 weeks for the vendor"
+    assert "MAP-21" in ids(mapcheck.check(inp, data, plan, ov))
+    inp.assignment["WEB-1"]["detail"] = "the second of two rules"
+    assert "MAP-21" not in ids(mapcheck.check(inp, data, plan, ov))
+
+
+def test_a_move_of_a_story_to_another_owner_is_remembered_in_the_map_history():
+    inp, data, plan, ov = clean_map()
+    inp.assignment["WEB-4"]["person"] = "max"
+    moved = workmap.build(inp, data)
+    assert moved["owner_history"]["WEB-4"] == ["lou", "max"] and moved["owner_history"]["WEB-1"] == ["lou"]
+    assert workmap.dumps(workmap.build(inp, moved)) == workmap.dumps(moved)            # a rebuild with the same inputs changes nothing
+
+
+def test_the_verb_check_map_exits_1_on_a_failure_and_0_on_the_replayed_clean_run(box, capsys, monkeypatch):
+    monkeypatch.setattr(state, "ends_6", lambda run: True)
+    inp, data, plan, ov = clean_map()
+    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: inp)
+    monkeypatch.setattr(links, "repeat_safe", lambda run: True)
+
+    def run_verb(*argv):
+        code = iterplan.main([*argv, "--run", str(box.path), "--session", "s1"])
+        return code, [ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")][0]
+
+    assert run_verb("check", "map")[0] == 1                                          # no map yet
+    assert run_verb("build", "map")[0] == 0
+    code, line = run_verb("check", "map")
+    assert code == 0 and "checks=26" in line
+    box.p("PLAN.md").write_text(box.p("PLAN.md").read_text(encoding="utf-8") + " see #12 now", encoding="utf-8")
+    code, line = run_verb("check", "map")
+    assert code == 1 and "MAP-" in line
+    inp.assignment["WEB-4"]["person"] = "max"                                       # the inputs moved after the build: the map is stale
+    box.p("PLAN.md").write_text(box.p("PLAN.md").read_text(encoding="utf-8").replace(" see #12 now", ""), encoding="utf-8")
+    code, line = run_verb("check", "map")
+    assert code == 1 and "older" in line
+
+
+def merged_map():
+    """The tiny-task map after an approved merge of web-lou into billing-lou: every check passes on it."""
+    spec, tf = tiny_spec()
+    rl = [{**ruling("task-merge", "web-lou", "billing-lou", "small-task"), "id": "R9", "source": "\"merge it\"", "by": "lou"}]
+    people = [person("lou", role="approver"), person("max")]
+    inp = mkmap(spec, theme_feature=tf, min_stories=2, rulings=rl, people=people)
+    data = workmap.build(inp)
+    tpl = (workmap.SKILL_BASE / "templates" / "build" / "plan-record.md").read_text(encoding="utf-8")
+    otpl = (workmap.SKILL_BASE / "templates" / "build" / "overview.md").read_text(encoding="utf-8")
+    return inp, data, planrecord.plan_text(inp, data, tpl, "run-1"), {p: planrecord.overview_text(inp, data, p, otpl, "run-1") for p in ("lou", "max")}
+
+
+def test_a_merged_map_passes_every_check():
+    inp, data, plan, ov = merged_map()
+    assert data["task_merges"] == [{"task": "web-lou", "host": "billing-lou"}] and mapcheck.check(inp, data, plan, ov) == []
+
+
+MERGE_FAILS = {
+    "the record holds no merge": lambda inp, d: d.update(task_merges=[]),
+    "does not list it in merged_from": lambda inp, d: next(t for t in d["tasks"] if t["id"] == "billing-lou").update(merged_from=[]),
+    "the record holds no merge of it into other-lou": lambda inp, d: (next(t for t in d["tasks"] if t["id"] == "billing-lou").update(merged_from=[]),
+                                                next(t for t in d["tasks"] if t["id"] == "other-lou").update(merged_from=["web-lou"])),
+    "without a task-merge ruling": lambda inp, d: inp.sel.rulings.clear(),
+    "sits in task": lambda inp, d: d["stories"]["WEB-6"].update(task="billing-lou"),
+    "is not <feature>-<person>": lambda inp, d: next(t for t in d["tasks"] if t["id"] == "billing-lou").update(feature="web"),
+}
+
+
+@pytest.mark.parametrize("message", sorted(MERGE_FAILS))
+def test_map_25_checks_a_merge_in_both_directions(message):
+    inp, data, plan, ov = merged_map()
+    MERGE_FAILS[message](inp, data)
+    found = [m for c, m in mapcheck.check(inp, data, plan, ov) if c == "MAP-25"]
+    assert any(message in m for m in found), found
+
+
+def test_map_12_refuses_a_planned_removal_that_no_approved_ruling_names():
+    inp, data, plan, ov = clean_map()
+    inp.assignees["WEB-1"] = ["max-sample"]
+    data["writes"].append({"story": "WEB-1", "kind": "assignee-remove", "value": "max-sample", "reason": "reassign", "restricted": "no", "who": ""})
+    assert any("no approved assignee-remove ruling" in m for c, m in mapcheck.check(inp, data, plan, ov) if c == "MAP-12")


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py
index b5f1d5ff5..e1ae359a0 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py
@@ -170,6 +170,9 @@ def map_12(inp, data, plan, ov, run):
     out, people = [], people_by_id(inp.cfg)
     adds = {(w["story"], w["value"].lower()) for w in data["writes"] if w["kind"] == "assignee-add"}
     removes = {(w["story"], w["value"].lower()) for w in data["writes"] if w["kind"] == "assignee-remove"}
+    approved = {(r["key"], r["value"].lower()) for r in inp.sel.rulings if r["kind"] == "assignee-remove"}
+    for story, login in sorted(removes - approved):                    # a login leaves an issue only on an approved ruling
+        out.append(f"the planned removal of {login} from {story} has no approved assignee-remove ruling")
     for k, s in data["stories"].items():
         owner = people[s["owner"]]["login"].lower()
         now = [a.lower() for a in inp.assignees.get(k, [])]
@@ -332,7 +335,7 @@ def map_25(inp, data, plan, ov, run):
     for t in tasks:
         if t["person"] not in {s["owner"] for s in st.values()}:
             out.append(f"task {t['id']} has no story of its person")
-        if not t["merged_from"] and t["id"] != f"{t['feature']}-{t['person']}":
+        if t["id"] != f"{t['feature']}-{t['person']}":
             out.append(f"task {t['id']} is not <feature>-<person>")
         for m in t["merged_from"]:
             if not m.endswith("-" + t["person"]):
@@ -340,10 +343,22 @@ def map_25(inp, data, plan, ov, run):
     held = [k for t in tasks for th in t["themes"] for k in th["stories"]]
     if sorted(held) != sorted(st) or any(st[k]["task"] not in live for k in st):
         out.append("the stories of the tasks are not the stories of the plan")
+    by_id = {t["id"]: t for t in tasks}
+    for k, s in st.items():                                           # a story sits in its own person's task: its feature's, or the host that merged it
+        t = by_id.get(s["task"])
+        own = f"{s['feature']}-{s['owner']}"
+        if t and (s["owner"] != t["person"] or (own != t["id"] and own not in t["merged_from"])):
+            out.append(f"{k} (owner {s['owner']}, feature {s['feature']}) sits in task {t['id']}, which is neither its task nor a host that merged it")
+    recorded = {(m["task"], m["host"]) for m in data["task_merges"]}
+    named = {(m, t["id"]) for t in tasks for m in t["merged_from"]}
+    for task, host in sorted(recorded - named):
+        out.append(f"{task} is recorded as merged into {host}, which does not list it in merged_from")
+    for task, host in sorted(named - recorded):
+        out.append(f"{host} lists {task} in merged_from and the record holds no merge of it into {host}")
     approved = {(r["key"], r["value"]) for r in inp.sel.rulings if r["kind"] == "task-merge"}
-    for m in data["task_merges"]:
-        if (m["task"], m["host"]) not in approved:
-            out.append(f"{m['task']} is merged into {m['host']} without a task-merge ruling")
+    for task, host in sorted(recorded | named):
+        if (task, host) not in approved:
+            out.append(f"{task} is merged into {host} without a task-merge ruling")
     return out
 
 
diff --git a/tests/skills/iteration_plan/test_map.py b/tests/skills/iteration_plan/test_map.py
index b22094cc7..a8828e6a5 100644
--- a/tests/skills/iteration_plan/test_map.py
+++ b/tests/skills/iteration_plan/test_map.py
@@ -473,6 +473,8 @@ FAILS = {
     "MAP-11": mutate(lambda inp, d, p, o: d["stories"]["WEB-3"]["start"]["between_people"][0].update(owner="max")),
     "MAP-12": mutate(lambda inp, d, p, o: d.update(writes=[])),
     "MAP-12 (DV13)": mutate(lambda inp, d, p, o: inp.assignees.update({"WEB-1": ["max-sample"]})),
+    "MAP-12 (unruled removal)": mutate(lambda inp, d, p, o: d["writes"].append({"story": "WEB-1", "kind": "assignee-remove", "value": "max-sample", "reason": "reassign",
+                                                                                   "restricted": "no", "who": ""})),
     "MAP-12 (outside the config)": mutate(lambda inp, d, p, o: inp.assignees.update({"WEB-1": ["stranger"]})),
     "MAP-13": mutate(lambda inp, d, p, o: inp.cfg["people"][1].update(status="leaving")),
     "MAP-14": f_map_14,
@@ -574,3 +576,46 @@ def test_the_verb_check_map_exits_1_on_a_failure_and_0_on_the_replayed_clean_run
     box.p("PLAN.md").write_text(box.p("PLAN.md").read_text(encoding="utf-8").replace(" see #12 now", ""), encoding="utf-8")
     code, line = run_verb("check", "map")
     assert code == 1 and "older" in line
+
+
+def merged_map():
+    """The tiny-task map after an approved merge of web-lou into billing-lou: every check passes on it."""
+    spec, tf = tiny_spec()
+    rl = [{**ruling("task-merge", "web-lou", "billing-lou", "small-task"), "id": "R9", "source": "\"merge it\"", "by": "lou"}]
+    people = [person("lou", role="approver"), person("max")]
+    inp = mkmap(spec, theme_feature=tf, min_stories=2, rulings=rl, people=people)
+    data = workmap.build(inp)
+    tpl = (workmap.SKILL_BASE / "templates" / "build" / "plan-record.md").read_text(encoding="utf-8")
+    otpl = (workmap.SKILL_BASE / "templates" / "build" / "overview.md").read_text(encoding="utf-8")
+    return inp, data, planrecord.plan_text(inp, data, tpl, "run-1"), {p: planrecord.overview_text(inp, data, p, otpl, "run-1") for p in ("lou", "max")}
+
+
+def test_a_merged_map_passes_every_check():
+    inp, data, plan, ov = merged_map()
+    assert data["task_merges"] == [{"task": "web-lou", "host": "billing-lou"}] and mapcheck.check(inp, data, plan, ov) == []
+
+
+MERGE_FAILS = {
+    "the record holds no merge": lambda inp, d: d.update(task_merges=[]),
+    "does not list it in merged_from": lambda inp, d: next(t for t in d["tasks"] if t["id"] == "billing-lou").update(merged_from=[]),
+    "the record holds no merge of it into other-lou": lambda inp, d: (next(t for t in d["tasks"] if t["id"] == "billing-lou").update(merged_from=[]),
+                                                next(t for t in d["tasks"] if t["id"] == "other-lou").update(merged_from=["web-lou"])),
+    "without a task-merge ruling": lambda inp, d: inp.sel.rulings.clear(),
+    "sits in task": lambda inp, d: d["stories"]["WEB-6"].update(task="billing-lou"),
+    "is not <feature>-<person>": lambda inp, d: next(t for t in d["tasks"] if t["id"] == "billing-lou").update(feature="web"),
+}
+
+
+@pytest.mark.parametrize("message", sorted(MERGE_FAILS))
+def test_map_25_checks_a_merge_in_both_directions(message):
+    inp, data, plan, ov = merged_map()
+    MERGE_FAILS[message](inp, data)
+    found = [m for c, m in mapcheck.check(inp, data, plan, ov) if c == "MAP-25"]
+    assert any(message in m for m in found), found
+
+
+def test_map_12_refuses_a_planned_removal_that_no_approved_ruling_names():
+    inp, data, plan, ov = clean_map()
+    inp.assignees["WEB-1"] = ["max-sample"]
+    data["writes"].append({"story": "WEB-1", "kind": "assignee-remove", "value": "max-sample", "reason": "reassign", "restricted": "no", "who": ""})
+    assert any("no approved assignee-remove ruling" in m for c, m in mapcheck.check(inp, data, plan, ov) if c == "MAP-12")
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:320-346 anchor="each merged task named in its host's `merged_from` and no other" chk=n,n,n,y family=map25-merged-from first=A2 origin=new: map_25 does not tie task_merges to the hosts' merged_from in both directions, nor each story to its task's person and feature
F2.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:172 anchor="every other assignee of a story stays unless an approved `assignee-remove` ruling names it" chk=n,n,n,y family=map12-dv13-unruled-remove first=A2 origin=new: map_12 reads removals from the map's own writes, so a planned removal with no approved ruling passes
Saved-probe re-check hit locations (may be empty): F2.1 and F2.2: recheck map_25 (merged_from and task_merges both ways, each story in its own person task, host id), map_12 (a planned removal needs an approved assignee-remove ruling), and the new tests (merged_map, MERGE_FAILS, the MAP-12 unruled removal fixtures).

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
