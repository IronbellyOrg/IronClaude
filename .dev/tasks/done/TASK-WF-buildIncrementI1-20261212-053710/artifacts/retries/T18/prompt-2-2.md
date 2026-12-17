84cfae32198394a925cc31c4890abd0ed491fd39
Review one task for spec compliance.

Task brief: ## Task 18: Build the work map

Depends on: Task 17

Extend `iterplan.py` with `build map`; create `<skill>/templates/build/plan-record.md` and `<skill>/templates/build/overview.md` (class B, marker `{{NAME}}`, no Status line). Implement design sections 7 ("Order and lanes", the sort key list of `[REQ 5.5]` with the DV9 wording) and 7.2: `plan/map.json` with per-owner topological lanes over `hard`, `partial`, `planned-order` and `merge-scope` edges and cross-owner edges as "between people" start checks, the generation counter rising when `map.json` changes, the write intents, the theme-to-feature record with each theme's feature and reason, and the tasks (one per (person, feature) pair that holds a story, id `<feature id>-<person id>`, derived only from the assignment, the theme-to-feature record and approved `task-merge` rulings; `tasks.min_stories` above 0 proposes merging a smaller task into the same person's largest task, a tie going to the feature listed first with `other` last, and the merge happens only on the ruling, with the host task listing `merged_from` and counts still adding up), `PLAN.md` in the 12 sections of the plan-record row of `[REQ 8.2]` (its section 4 listing the tasks and its section 6 each theme's feature and reason and suggested `features[].themes` additions), and `overview/<person id>.md`. The plan hash covers an empty `handoff/` folder. Create `test_map.py` (map and task cases).

Acceptance criteria:
- `test_map.py` shows lanes are topological per owner, one task per person and feature with a story, a `task-merge` proposal only above `tasks.min_stories` and only into the person's largest task, a merge only with the ruling, and story and feature counts that still add up after a merge.
- `PLAN.md` and each overview render owner-facing text through `render.py` with no bare issue number.
- Rebuilding with unchanged inputs leaves `map.json` byte-equal and the generation unchanged.

AC ids (source order):
T18.AC1: `test_map.py` shows lanes are topological per owner, one task per person and feature with a story, a `task-merge` proposal only above `tasks.min_stories` and only into the person's largest task, a merge only with the ruling, and story and feature counts that still add up after a merge.
T18.AC2: `PLAN.md` and each overview render owner-facing text through `render.py` with no bare issue number.
T18.AC3: Rebuilding with unchanged inputs leaves `map.json` byte-equal and the generation unchanged.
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
Start sha: 84cfae32198394a925cc31c4890abd0ed491fd39
Diff against the start snapshot: diff --git a/.gitignore b/.gitignore
index dacb5120c..c32f433eb 100644
--- a/.gitignore
+++ b/.gitignore
@@ -13,6 +13,8 @@ eggs/
 lib/
 # the iteration planning skill keeps its library modules in scripts/lib (the rule above would hide them)
 !src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/
+# and its generated-file templates sit in templates/build (the build/ rule at the top would hide them)
+!src/superclaude/skills/sc-iteration-plan-protocol/templates/build/
 lib64/
 parts/
 sdist/
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 2a59af89b..6332652f3 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -30,6 +30,8 @@ from lib import (  # noqa: E402
     config,
     intake,
     links,
+    planrecord,
+    render,
     rulings,
     selection,
     snapshot,
@@ -37,6 +39,7 @@ from lib import (  # noqa: E402
     tables,
     themes,
     workers,
+    workmap,
 )
 from lib import gh as ghmod  # noqa: E402
 from lib.branches import BranchError  # noqa: E402
@@ -865,5 +868,41 @@ def _assign(ctx: Ctx) -> Result:
 register("assign", _assign, 6)
 
 
+def _build_map(ctx: Ctx) -> Result:
+    """Wave 7: `plan/map.json` (lanes, start lines, tasks, write intents), `PLAN.md` and `overview/<person id>.md`. Nothing is written when any of them fails."""
+    cfg, facts = ctx.config(), _facts(ctx)
+    if not state.ends_6(ctx.run):
+        return Result("failed", 1, {"message": "the assignment is not complete: run assign first"}, errors=["wave 6 has not ended"])
+    inp = workmap.load_inputs(ctx.run, cfg, facts)
+    data = workmap.build(inp)
+    if data["problems"]:
+        return Result("failed", 1, {"problems": len(data["problems"]), "first": data["problems"][0]}, errors=data["problems"])
+    try:
+        plan = planrecord.plan_text(inp, data, (TEMPLATES / "build" / "plan-record.md").read_text(encoding="utf-8"), ctx.run.id)
+        owners = sorted({s["owner"] for s in data["stories"].values()})
+        overview = {p: planrecord.overview_text(inp, data, p, (TEMPLATES / "build" / "overview.md").read_text(encoding="utf-8"), ctx.run.id) for p in owners}
+    except (workmap.MapError, render.RenderError) as exc:
+        return Result("failed", 1, {"message": exc.message}, errors=[exc.message])
+    ctx.run.p("plan").mkdir(exist_ok=True)
+    blob = workmap.dumps(data)
+    ctx.run.p("plan", "map.json").write_bytes(blob)
+    generation = state.note_map_written(ctx.run, blob)
+    ctx.run.p("PLAN.md").write_text(plan, encoding="utf-8")
+    folder = ctx.run.p("overview")
+    folder.mkdir(exist_ok=True)
+    for stale in folder.glob("*.md"):
+        if stale.stem not in overview:
+            stale.unlink()                                     # a person who no longer owns a story has no overview
+    for pid, text in overview.items():
+        (folder / f"{pid}.md").write_text(text, encoding="utf-8")
+    c = data["counts"]
+    return Result("ok", 0, {"stories": c["stories"], "tasks": c["tasks"], "features": c["features"], "lanes": c["lanes"], "generation": generation,
+                            "merges": len(data["task_merges"])},
+                  outputs=["plan/map.json", "PLAN.md", *[f"overview/{p}.md" for p in owners]])
+
+
+register("build map", _build_map, 7)
+
+
 if __name__ == "__main__":
     sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py
new file mode 100644
index 000000000..b3640bcb9
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py
@@ -0,0 +1,189 @@
+"""The owner-facing text of wave 7: `PLAN.md` (the 12 sections of the plan record, REQ 8.2) and `overview/<person id>.md`.
+
+Both are class B templates filled in one pass (`{{NAME}}`), and every issue is named through `lib/render.py`: `<repository> #<n> (<title>)`,
+never a bare number. The text is checked by `render.check_text` before it is written. No time figure and no wide dash appears.
+"""
+from __future__ import annotations
+
+import re
+
+from . import keys as keymod
+from . import render, selection
+from .workmap import KEY, Inputs, MapError, people_by_id, ref, safe
+
+WHY_IN = {"ready": "ready now", "after-dependency": "after a prerequisite", "answered-in-work": "decided inside the work",
+          "carried-over": "carried over from the ending iteration", "owner-added": "added by the approver"}
+
+
+def fill(template: str, values: dict) -> str:
+    out = template
+    for name, value in values.items():
+        out = out.replace("{{" + name + "}}", value)
+    left = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", out)))
+    if left:
+        raise MapError("the template has fields nobody filled: " + ", ".join(left))
+    return out
+
+
+def table(headers: list, rows: list) -> str:
+    if not rows:
+        return "None."
+    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
+    lines += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
+    return "\n".join(lines)
+
+
+def bullets(items: list) -> str:
+    return "\n".join(f"- {i}" for i in items) if items else "None."
+
+
+KEYED = re.compile(r"(?<![A-Za-z0-9-])([A-Z][A-Z0-9]{1,7})-([1-9][0-9]*)(?![A-Za-z0-9])")
+
+
+def keyed(inp: Inputs, text: str) -> str:
+    """Replace every issue key of a configured repository in a line of text by its full reference; other text (`UTF-8`) stays."""
+    prefixes = {r["key"] for r in inp.cfg["repositories"]}
+    return KEYED.sub(lambda m: ref(inp, m.group()) if m.group(1) in prefixes else m.group(), text)
+
+
+def say(inp: Inputs, text) -> str:
+    """Free text for an owner-facing cell: one line, no wide dash, no `#123`, and no display key left standing alone."""
+    return keyed(inp, safe(text))
+
+
+def subject(inp: Inputs, key: str) -> str:
+    return ref(inp, key) if KEY.fullmatch(key) else say(inp, key)
+
+
+def name_of(inp: Inputs, pid: str) -> str:
+    return say(inp, people_by_id(inp.cfg)[pid]["name"])
+
+
+def start_text(inp: Inputs, story: dict) -> str:
+    s = story["start"]
+    if s["now"] and not s["notes"]:
+        return "now"
+    parts = []
+    if s["after"]:
+        parts.append("after " + " and ".join(ref(inp, k) for k in s["after"]))
+    for b in s["between_people"]:
+        scope = f", only {say(inp, b['scope'])} waits" if b["scope"] else ""
+        parts.append(f"after {ref(inp, b['story'])} ({name_of(inp, b['owner'])}'s, {b['kind']}{scope})")
+    if s["external"]:
+        parts.append("after " + " and ".join(ref(inp, k) for k in s["external"]))
+    for a in s["after_state"]:
+        parts.append(f"after {say(inp, a['predicate'])} ({say(inp, a['resolver'])})")
+    if s["assignee_checks"]:
+        remover = name_of(inp, inp.facts["writer"]["person"])
+        parts.append(f"the claim stops while {', '.join(say(inp, x) for x in s['assignee_checks'])} is assigned; {remover} removes them first")
+    parts += [say(inp, n) for n in s["notes"]]
+    if s["now"]:
+        return "now (" + "; ".join(parts) + ")"
+    return "; ".join(parts)
+
+
+def gate_text(inp: Inputs, story: dict) -> str:
+    return "none" if story["gate"].strip() == "none" else say(inp, story["gate"])
+
+
+def ordered_keys(data: dict, inp: Inputs) -> list:
+    """Keys by owner (config order), then lane, then position."""
+    out = []
+    for p in inp.cfg["people"]:
+        for lane in data["lanes"].get(p["id"], []):
+            out += lane["stories"]
+    return out
+
+
+# ---------------------------------------------------------------- PLAN.md
+def sections(inp: Inputs, data: dict) -> dict:
+    st = data["stories"]
+    keys = ordered_keys(data, inp)
+    s1 = table(["Issue", "Owner", "Lane", "Starts", "Gate"],
+               [[ref(inp, k), name_of(inp, st[k]["owner"]), st[k]["lane"], start_text(inp, st[k]), gate_text(inp, st[k])] for k in keys])
+    by_rank = sorted(st, key=lambda k: st[k]["rank"])
+    s2 = table(["Order", "Issue", "Owner", "Needed first", "Why in"],
+               [[i, ref(inp, k), name_of(inp, st[k]["owner"]), start_text(inp, st[k]), WHY_IN.get(st[k]["why_in"], say(inp, st[k]["why_in"]))]
+                for i, k in enumerate(by_rank, 1)])
+    s3 = table(["Issue", "Question", "Kind", "Recommended answer"],
+               [[ref(inp, q["key"]), say(inp, q["question"]), q["kind"], say(inp, q["answer"])] for q in inp.questions
+                if q["key"] in st and q["answer"] not in ("not-now", "issue-owner-decides")])
+    tasks = table(["Task", "Person", "Feature", "Stories", "Merged from"],
+                  [[t["id"], name_of(inp, t["person"]), t["feature"], t["stories"], ", ".join(t["merged_from"]) or "none"] for t in data["tasks"]])
+    props = bullets([f"task {a} would merge into {b}; it happens only on a task-merge ruling" for a, b in data["task_merge_proposals"].items()
+                     if not any(m["task"] == a for m in data["task_merges"])])
+    s4 = "\n\n".join([table(["Issue", "Owner", "Rule", "Split rule", "Task"],
+                            [[ref(inp, k), name_of(inp, st[k]["owner"]), st[k]["rule"], st[k]["split_rule"] or "none", st[k]["task"]] for k in keys]),
+                      "Tasks:", tasks, "Proposed task merges:", props])
+    lane_rows = [[lane["id"], name_of(inp, p), " then ".join(ref(inp, k) for k in lane["stories"])]
+                 for p in (q["id"] for q in inp.cfg["people"]) for lane in data["lanes"].get(p, [])]
+    edge_rows = [[ref(inp, e["from"]), e["kind"], ref(inp, e["to"]) if e["to"] else say(inp, e["condition"]), say(inp, e["evidence"])]
+                 for e in inp.edges if e["from"] in st]
+    between = bullets([f"{ref(inp, k)} waits for {ref(inp, b['story'])} ({name_of(inp, b['owner'])}'s, {b['kind']})"
+                       for k in keys for b in st[k]["start"]["between_people"]])
+    s5 = "\n\n".join([table(["Lane", "Owner", "Stories in order"], lane_rows), "Dependencies:",
+                      table(["Story", "Needs (kind)", "Prerequisite", "Evidence"], edge_rows),
+                      "Between people:", between])
+    trows = [[t["theme"], t["feature"], t["reason"], name_of(inp, t["owner"]) if t["owner"] else "none", len(t["stories"])] for t in data["themes"]]
+    other = bullets([t["theme"] for t in data["themes"] if t["feature"] == "other"])
+    additions = bullets([f"feature {t['feature']}: add the theme {say(inp, t['theme'])} to `features[].themes`" for t in data["themes"] if t["reason"] == "meaning"])
+    s6 = "\n\n".join([table(["Theme", "Feature", "Reason", "Proposed owner", "Stories"], trows), "Themes in other:", other,
+                      "Suggested additions to `features[].themes`:", additions])
+    pairs = [[ref(inp, o["key_a"]), ref(inp, o["key_b"]), o["kind"], say(inp, o["evidence"])] for o in inp.overlaps]
+    s7 = table(["Issue", "Issue", "Kind", "Evidence"], pairs)
+    out_rows = [r for r in inp.selection_rows if r["in_out"] == "out"]
+    reasons: dict = {}
+    for r in out_rows:
+        reasons[r["reason"]] = reasons.get(r["reason"], 0) + 1
+    s8 = "\n\n".join([table(["Reason", "Count"], [[k, v] for k, v in sorted(reasons.items())]),
+                      table(["Issue", "Reason", "Detail"], [[ref(inp, r["key"]), r["reason"], say(inp, r["detail"])] for r in out_rows])])
+    carried = [r for r in inp.selection_rows if r["reason"] == "carried-over"]
+    s9 = table(["Issue", "Still in the plan", "Remaining", "Why it was not done"],
+               [[ref(inp, r["key"]), "yes" if r["in_out"] == "in" else "no", say(inp, inp.carry.get(r["key"], {}).get("remaining", "")) or "not recorded",
+                 say(inp, inp.carry.get(r["key"], {}).get("why", "")) or "not recorded"] for r in carried])
+    s10 = table(["Issue", "Priority", "Proposed change", "Evidence"],
+                [[ref(inp, k), c["priority-proposal"], c["priority-change"], say(inp, c["priority-evidence"])] for k, c in sorted(inp.sel.cards.items(), key=lambda kv: keymod.parse_key(kv[0]))
+                 if k in st and c["priority-change"] != "same"])
+    rulings = table(["Ruling", "Kind", "About", "Value", "Reason", "By"],
+                    [[r["id"], r["kind"], subject(inp, r["key"]), say(inp, r["value"]), say(inp, r["reason"]), r["by"]] for r in inp.sel.rulings])
+    gates = table(["Issue", "Gate"], [[ref(inp, k), gate_text(inp, st[k])] for k in keys if st[k]["gate"].strip() != "none"])
+    s11 = "\n\n".join([rulings, "Gates:", gates])
+    access = sorted((pid, repo) for pid, repos in (inp.facts.get("people_access") or {}).items() for repo, v in repos.items() if v == "unknown")
+    roles = [f"{key}: {role} is {info['name']} (from {say(inp, info['source'])})" for key, repo in sorted(inp.facts["repositories"].items())
+             for role, info in sorted((repo.get("roles") or {}).items())]
+    unset = sum(1 for k in st if inp.sel.cards[k]["priority-proposal"] not in ("Urgent", "High", "Medium", "Low"))
+    s12 = "\n\n".join([
+        "Not verified:", bullets([f"access of {name_of(inp, pid)} to {repo} could not be read; the config value is used" for pid, repo in access]
+                                 + [f"the writer's Project write capability is {say(inp, inp.facts.get('project_write', 'unknown'))}"]
+                                 + ([f"{unset} stories have no Priority"] if unset else [])),
+        "Changes since the snapshot:", "None known at this wave; the live read of wave 10 lists them.",
+        "Branch roles:", bullets(roles),
+        "After approval:", bullets(["the approver reads the brief and approves the plan hash",
+                                    "waves 11 and 12 write to GitHub only rows the approval covers, in a later version of this skill"])])
+    return {f"SECTION_{i}": text for i, text in enumerate([s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12], 1)}
+
+
+def plan_text(inp: Inputs, data: dict, template: str, run_id: str) -> str:
+    values = sections(inp, data)
+    values.update({"ITERATION": say(inp, data["iteration"]), "RUN_ID": run_id})
+    return render.check_text(fill(template, values))
+
+
+# ---------------------------------------------------------------- overview/<person>.md
+def overview_text(inp: Inputs, data: dict, person: str, template: str, run_id: str) -> str:
+    st = data["stories"]
+    feature_name = {f["id"]: f["name"] for f in inp.cfg["features"]} | {"other": "Other"}
+    rows = []
+    for t in (t for t in data["tasks"] if t["person"] == person):
+        for th in t["themes"]:
+            for k in th["stories"]:
+                rows.append([say(inp, feature_name.get(st[k]["feature"], st[k]["feature"])), say(inp, th["theme"]), ref(inp, k),
+                             say(inp, st[k]["kind"].replace("-", " ")), st[k]["size"], start_text(inp, st[k])])
+    counts = data["counts"]
+    sizes = ", ".join(f"{z} {n}" for z, n in ((z, sum(1 for k in st if st[k]["owner"] == person and st[k]["size"] == z)) for z in selection.VOCAB["card_sizes"]) if n)
+    lanes = len(data["lanes"].get(person, []))
+    text = fill(template, {"PERSON": name_of(inp, person), "ITERATION": say(inp, data["iteration"]), "RUN_ID": run_id,
+                           "TABLE": table(["Feature", "Theme", "Issue", "What", "Size", "Starts"], rows),
+                           "COUNTS": bullets([f"Stories: {counts['by_owner'].get(person, 0)}", f"By size: {sizes or 'none'}",
+                                              f"Lanes: {lanes}, of which {counts['lanes_start_now'].get(person, 0)} start now"])})
+    return render.check_text(text)
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py
new file mode 100644
index 000000000..ad8508de8
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py
@@ -0,0 +1,422 @@
+"""Wave 7, the work map (REQ 5.5, design 7 "Order and lanes" and 7.2): lanes, start lines, tasks, write intents, `plan/map.json`.
+
+Everything here is a pure function of the run's files, so a rebuild with unchanged inputs gives the same bytes. Lanes are per owner: the
+connected pieces of one owner's stories over `hard`, `partial`, `planned-order` and `merge-scope` edges, each in topological order with
+the sort key of REQ 5.5 as the tie-break. An edge between two owners never shares a lane: it becomes a "between people" start check.
+Nothing here reaches GitHub, and no time figure is read.
+"""
+from __future__ import annotations
+
+import heapq
+import json
+import re
+from dataclasses import dataclass, field
+from pathlib import Path
+
+from . import keys as keymod
+from . import render, selection, state, tables, themes
+
+SKILL_BASE = Path(__file__).resolve().parents[2]
+VOCAB = selection.VOCAB
+SCHEMA = "iteration-plan-map/1"
+PRIORITY_RANK = {"Urgent": 0, "High": 1, "Medium": 2, "Low": 3}
+KIND_RANK = {k: i for i, k in enumerate(["gap-closer", "enhancement", "bug-fix", "docs", "test", "chore", "decision"])}
+COMPLEXITY_RANK = {"Simple": 0, "Medium": 1, "Complex": 2}
+SIZE_RANK = {s: i for i, s in enumerate(VOCAB["card_sizes"])}
+LANE_KINDS = {"hard", "partial", "planned-order"}
+KEY = re.compile(r"[A-Z][A-Z0-9]{1,7}-[1-9][0-9]*")
+
+
+class MapError(Exception):
+    def __init__(self, message: str):
+        self.message = message
+        super().__init__(message)
+
+
+@dataclass
+class Inputs:
+    cfg: dict
+    facts: dict
+    sel: selection.Inputs                              # cards, rulings, edges, ongoing ... as `select` read them
+    selection_rows: list                               # every row of plan/selection.tsv
+    assignment: dict                                   # key -> assignment.tsv row
+    theme_rows: list                                   # themes.tsv rows
+    keys: dict                                         # key -> keys.tsv row (every issue the run knows)
+    assignees: dict                                    # key -> logins assigned now (issues.tsv)
+    edges: list = field(default_factory=list)          # {from, to, kind, scope, condition, evidence}: `from` needs `to`
+    merge_scope: list = field(default_factory=list)    # (key_a, key_b)
+    overlaps: list = field(default_factory=list)       # overlaps.tsv rows
+    questions: list = field(default_factory=list)      # questions.tsv rows
+    carry: dict = field(default_factory=dict)          # key -> carryover.tsv row
+    fields: dict = field(default_factory=dict)         # key -> {field name: value} from the board
+    base_dir: Path | None = None
+
+
+# ---------------------------------------------------------------- small helpers
+def theme_base(name: str) -> str:
+    m = themes.PART.match(name)
+    return m.group(1) if m else name
+
+
+def safe(text) -> str:
+    """One line with nothing the owner-facing rules refuse: no wide dash, no `#123`, no `PR 123`, no table bar."""
+    t = render.one_line(str(text if text is not None else ""))
+    t = t.replace(render.EM_DASH, "-").replace(render.EN_DASH, "-").replace("|", "/")
+    t = re.sub(r"#(\d+)", r"number \1", t)
+    return re.sub(r"\bPR (\d+)", r"pull request \1", t)
+
+
+def people_by_id(cfg: dict) -> dict:
+    return {p["id"]: p for p in cfg["people"]}
+
+
+def repo_of(cfg: dict, key: str) -> str:
+    prefix = keymod.parse_key(key)[0]
+    return next(r["repo"] for r in cfg["repositories"] if r["key"] == prefix)
+
+
+def ref(inp: Inputs, key: str) -> str:
+    """`<repository> #<number> (<title>)`: the one way an issue is named to an owner."""
+    row = inp.keys.get(key)
+    number = int(row["number"]) if row else keymod.parse_key(key)[1]
+    title = safe(row["title"]) if row else "not read in this run"
+    return render.issue_ref(repo_of(inp.cfg, key), number, title)
+
+
+def sort_tuple(inp: Inputs, key: str, unblocks: dict) -> tuple:
+    card = inp.sel.cards[key]
+    fields = inp.fields.get(key, {})
+    return (PRIORITY_RANK.get(card["priority-proposal"], 4), KIND_RANK.get(card.get("kind", "chore"), 9), -unblocks.get(key, 0),
+            COMPLEXITY_RANK.get(fields.get("Complexity", ""), 3), SIZE_RANK.get(card["size"], 9), keymod.parse_key(key))
+
+
+# ---------------------------------------------------------------- edges and lanes
+def selected_keys(inp: Inputs) -> list:
+    return sorted((k for k in inp.assignment), key=keymod.parse_key)
+
+
+def reachable(adj: dict, start: str, goal: str) -> bool:
+    seen, stack = set(), [start]
+    while stack:
+        n = stack.pop()
+        if n == goal:
+            return True
+        if n not in seen:
+            seen.add(n)
+            stack.extend(adj.get(n, ()))
+    return False
+
+
+def lanes_for(inp: Inputs, person: str, keys: list, sorts: dict) -> tuple:
+    """([(lane id, [keys in order])], problems) of one owner."""
+    own = set(keys)
+    before: dict = {k: set() for k in keys}                    # key -> keys that must come first
+    after: dict = {k: set() for k in keys}
+    for e in inp.edges:
+        if e["kind"] in LANE_KINDS and e["from"] in own and e["to"] in own and e["from"] != e["to"]:
+            before[e["from"]].add(e["to"])
+            after[e["to"]].add(e["from"])
+    problems = []
+    for a, b in sorted(inp.merge_scope):                       # a partner pair is ordered by the sort key unless that closes a cycle
+        if a in own and b in own and a != b:
+            first, second = sorted((a, b), key=lambda k: sorts[k])
+            if reachable(after, second, first) or second in before[first] or first in before[second]:
+                continue
+            before[second].add(first)
+            after[first].add(second)
+    parent = {k: k for k in keys}
+
+    def find(x: str) -> str:
+        while parent[x] != x:
+            parent[x] = parent[parent[x]]
+            x = parent[x]
+        return x
+
+    for k in keys:
+        for p in before[k]:
+            parent[find(k)] = find(p)
+    comps: dict = {}
+    for k in keys:
+        comps.setdefault(find(k), []).append(k)
+    lanes = []
+    for members in comps.values():
+        indeg = {k: len(before[k]) for k in members}
+        heap = [(sorts[k], k) for k in members if indeg[k] == 0]
+        heapq.heapify(heap)
+        out = []
+        while heap:
+            _s, k = heapq.heappop(heap)
+            out.append(k)
+            for d in sorted(after[k]):
+                indeg[d] -= 1
+                if indeg[d] == 0:
+                    heapq.heappush(heap, (sorts[d], d))
+        if len(out) != len(members):
+            problems.append(f"{person}: a cycle among " + ", ".join(sorted(set(members) - set(out))))
+            out += sorted(set(members) - set(out), key=lambda k: sorts[k])
+        lanes.append(out)
+    lanes.sort(key=lambda lane: min(sorts[k] for k in lane))      # a lane follows its best story
+    return [(f"{person}-{i}", lane) for i, lane in enumerate(lanes, 1)], problems
+
+
+def start_info(inp: Inputs, key: str, pos: int, lane_keys: list, owner_of: dict, sorts: dict) -> dict:
+    """The start line of one story as data: `now`, or what it waits for."""
+    waits, between, external, after_state, notes = [], [], [], [], []
+    seen = set()
+    for e in inp.edges:
+        if e["from"] != key or e["to"] == key or (e["kind"], e["to"]) in seen:
+            continue
+        seen.add((e["kind"], e["to"]))
+        to = e["to"]
+        if e["kind"] == "after-state":
+            continue
+        if inp.sel.state_of.get(to) == "closed":
+            continue
+        if e["kind"] == "completion":
+            notes.append(f"Finish after {to}")
+        elif e["kind"] == "conditional":
+            notes.append(f"If {safe(e['condition'])}: after {to}")
+        elif e["kind"] == "partial":
+            notes.append(f"Only {safe(e['scope'])} waits for {to}")
+            if to in owner_of and owner_of[to] != owner_of[key]:
+                between.append({"story": to, "owner": owner_of[to], "kind": "partial", "scope": e["scope"]})
+        elif e["kind"] in ("hard", "planned-order"):
+            if to in owner_of and owner_of[to] == owner_of[key]:
+                waits.append(to)
+            elif to in owner_of:
+                between.append({"story": to, "owner": owner_of[to], "kind": e["kind"], "scope": ""})
+            else:
+                external.append(to)
+    for e in inp.edges:
+        if e["kind"] == "after-state" and e["from"] == key:
+            after_state.append({"predicate": e["condition"], "resolver": e.get("resolver", e["scope"])})
+    for a, b in inp.merge_scope:
+        if key in (a, b):
+            other = b if key == a else a
+            if other in owner_of and owner_of[other] != owner_of[key] and sorts[key] > sorts[other]:   # the later story of the pair waits, never both
+                between.append({"story": other, "owner": owner_of[other], "kind": "merge-scope", "scope": ""})
+    if pos > 0 and not waits:
+        waits.append(lane_keys[pos - 1])                                   # a lane runs in sequence: after the story before it
+    now = not waits and not between and not external and not after_state
+    return {"now": now, "after": sorted(set(waits), key=keymod.parse_key), "between_people": sorted(between, key=lambda b: (keymod.parse_key(b["story"]), b["kind"])),
+            "external": sorted(set(external), key=keymod.parse_key), "after_state": after_state, "notes": sorted(set(notes))}
+
+
+# ---------------------------------------------------------------- features and tasks
+def feature_order(cfg: dict) -> list:
+    return [f["id"] for f in cfg["features"]] + [VOCAB["feature_other_id"]]
+
+
+def theme_features(inp: Inputs) -> dict:
+    """theme base name -> (feature id, reason, proposed owner): themes.tsv with the approver's `feature` rulings applied."""
+    out = {}
+    for t in inp.theme_rows:
+        out[t["theme"]] = (t["feature"], t["feature_reason"], t["owner"])
+    for r in inp.sel.rulings:
+        if r["kind"] == "feature" and r["key"] in out:
+            out[r["key"]] = (r["value"], "approver-choice", out[r["key"]][2])
+    return out
+
+
+def build_tasks(inp: Inputs, stories: dict, owner_rank: dict) -> tuple:
+    """(tasks, proposals, merges): one task per (person, feature) holding a story; merges only on a `task-merge` ruling."""
+    order = {f: i for i, f in enumerate(feature_order(inp.cfg))}
+    groups: dict = {}
+    for k, s in stories.items():
+        groups.setdefault((s["owner"], s["feature"]), []).append(k)
+    tasks = {}
+    for (person, feature), ks in groups.items():
+        by_theme: dict = {}
+        for k in ks:
+            by_theme.setdefault(stories[k]["theme"], []).append(k)
+        tid = f"{feature}-{person}"
+        tasks[tid] = {"id": tid, "feature": feature, "person": person, "themes": by_theme, "merged_from": []}
+    proposals = {}
+    minimum = (inp.cfg.get("tasks") or {}).get("min_stories", 0)
+    if minimum > 0:
+        for person in {t["person"] for t in tasks.values()}:
+            mine = [t for t in tasks.values() if t["person"] == person]
+            count = lambda t: sum(len(v) for v in t["themes"].values())  # noqa: E731
+            host = sorted(mine, key=lambda t: (-count(t), order.get(t["feature"], 99)))[0]
+            for t in mine:
+                if t["id"] != host["id"] and count(t) < minimum:
+                    proposals[t["id"]] = host["id"]
+    merges = []
+    for r in inp.sel.rulings:
+        if r["kind"] == "task-merge" and proposals.get(r["key"]) == r["value"] and r["key"] in tasks and r["value"] in tasks:
+            merges.append((r["key"], r["value"]))
+    for small, host in dict.fromkeys(merges):
+        if small not in tasks:
+            continue
+        for theme, ks in tasks[small]["themes"].items():
+            tasks[host]["themes"].setdefault(theme, []).extend(ks)
+        tasks[host]["merged_from"].append(small)
+        del tasks[small]
+    out = []
+    for t in tasks.values():
+        ks = [k for v in t["themes"].values() for k in v]
+        for k in ks:
+            stories[k]["task"] = t["id"]
+        best = min(stories[k]["rank"] for k in ks)
+        themes_out = []
+        for name, tk in t["themes"].items():
+            tk = sorted(tk, key=lambda k: stories[k]["rank"])
+            themes_out.append({"theme": name, "stories": tk, "_best": stories[tk[0]]["rank"]})
+        themes_out.sort(key=lambda x: x["_best"])
+        for x in themes_out:
+            del x["_best"]
+        out.append({"id": t["id"], "feature": t["feature"], "person": t["person"], "merged_from": sorted(t["merged_from"]),
+                    "themes": themes_out, "stories": sum(len(x["stories"]) for x in themes_out), "_best": best, "_owner": owner_rank[t["person"]]})
+    out.sort(key=lambda t: (t["_owner"], t["_best"]))
+    for t in out:
+        del t["_best"], t["_owner"]
+    return out, dict(sorted(proposals.items())), [{"task": a, "host": b} for a, b in dict.fromkeys(merges)]
+
+
+# ---------------------------------------------------------------- write intents
+def writer_restricted(inp: Inputs, key: str) -> dict:
+    writer = inp.facts["writer"]["person"]
+    people = people_by_id(inp.cfg)
+    repo_key = keymod.parse_key(key)[0]
+    if selection.effective_access(inp.sel, people[writer], repo_key) == "write":
+        return {"restricted": "no", "who": ""}
+    who = next((p["id"] for p in inp.cfg["people"] if p["status"] == "active" and p["id"] != writer
+                and selection.effective_access(inp.sel, p, repo_key) == "write"), "")
+    return {"restricted": "yes", "who": who}
+
+
+def write_intents(inp: Inputs, stories: dict) -> tuple:
+    """(intents, start checks): an owner's `assignee-add`, a ruled `assignee-remove`; every other assignee is a start check."""
+    people = people_by_id(inp.cfg)
+    by_login = {p["login"].lower(): p for p in inp.cfg["people"]}
+    ruled = {(r["key"], r["value"].lower()) for r in inp.sel.rulings if r["kind"] == "assignee-remove"}
+    intents, checks = [], {}
+    for k in sorted(stories, key=keymod.parse_key):
+        owner = people[stories[k]["owner"]]
+        now = [a for a in inp.assignees.get(k, [])]
+        restricted = writer_restricted(inp, k)
+        if owner["login"].lower() not in [a.lower() for a in now]:
+            intents.append({"story": k, "kind": "assignee-add", "value": owner["login"], "reason": "owner", **restricted})
+        for login in now:
+            if login.lower() == owner["login"].lower():
+                continue
+            if (k, login.lower()) in ruled:
+                who = by_login.get(login.lower())
+                intents.append({"story": k, "kind": "assignee-remove", "value": login, "reason": "left" if who and who["status"] == "left" else "reassign",
+                                **restricted})
+            else:
+                checks.setdefault(k, []).append(login)
+    return intents, checks
+
+
+# ---------------------------------------------------------------- the map
+def build(inp: Inputs) -> dict:
+    cfg = inp.cfg
+    owner_rank = {p["id"]: i for i, p in enumerate(cfg["people"])}
+    keys = selected_keys(inp)
+    owner_of = {k: inp.assignment[k]["person"] for k in keys}
+    features = theme_features(inp)
+    unblocks: dict = {}
+    for e in inp.edges:
+        if e["kind"] in LANE_KINDS and e["to"] in owner_of and e["from"] in owner_of:
+            unblocks[e["to"]] = unblocks.get(e["to"], 0) + 1
+    sorts = {k: sort_tuple(inp, k, unblocks) for k in keys}
+    stories, lanes_out, problems, all_lanes = {}, {}, [], {}
+    for person in sorted({owner_of[k] for k in keys}, key=lambda p: owner_rank[p]):
+        mine = [k for k in keys if owner_of[k] == person]
+        all_lanes[person], bad = lanes_for(inp, person, mine, sorts)
+        problems += bad
+        lanes_out[person] = [{"id": lid, "stories": lane} for lid, lane in all_lanes[person]]
+    # the order every list shows: a prerequisite before its dependent (lane position), lanes by their best story, then the sort key
+    place = {k: (min(sorts[x] for x in lane), pos) for lanes in all_lanes.values() for _lid, lane in lanes for pos, k in enumerate(lane)}
+    rank = {k: i for i, k in enumerate(sorted(keys, key=lambda k: place[k]))}
+    for person, lanes in all_lanes.items():
+        for lid, lane in lanes:
+            for pos, k in enumerate(lane):
+                a = inp.assignment[k]
+                card = inp.sel.cards[k]
+                theme = theme_base(a["theme"])
+                feature, reason, _owner = features.get(theme, (VOCAB["feature_other_id"], "none", ""))
+                start = start_info(inp, k, pos, lane, owner_of, sorts)
+                stories[k] = {"key": k, "title": render.one_line(inp.keys[k]["title"]) if k in inp.keys else "", "owner": person, "rule": a["rule"],
+                              "split_rule": a["split_rule"], "start_check_leaving": a["start_check"], "theme": theme, "feature": feature,
+                              "task": "", "lane": lid, "position": pos + 1, "size": card["size"], "priority": card["priority-proposal"],
+                              "kind": card.get("kind", ""), "gate": card["gate"], "fit": card["iteration-fit"], "rank": rank[k],
+                              "why_in": next((r["reason"] for r in inp.selection_rows if r["key"] == k), ""), "start": start}
+    tasks, proposals, merges = build_tasks(inp, stories, owner_rank)
+    intents, checks = write_intents(inp, stories)
+    for k, logins in checks.items():
+        stories[k]["start"]["assignee_checks"] = sorted(logins)
+    for s in stories.values():
+        s["start"].setdefault("assignee_checks", [])
+        if s["start"]["assignee_checks"]:
+            s["start"]["now"] = False               # the claim stops while another login is assigned
+    theme_rows = []
+    for t in inp.theme_rows:
+        feature, reason, owner = features[t["theme"]]
+        theme_rows.append({"theme": t["theme"], "feature": feature, "reason": reason, "owner": owner,
+                           "stories": [k for k in t["stories"].split(",") if k]})
+    feats = []
+    for fid in feature_order(cfg):
+        ks = sorted((k for k, s in stories.items() if s["feature"] == fid), key=keymod.parse_key)
+        if ks:
+            feats.append({"id": fid, "stories": ks, "tasks": sorted({stories[k]["task"] for k in ks})})
+    counts = {"stories": len(stories), "tasks": len(tasks), "features": len(feats), "lanes": sum(len(v) for v in lanes_out.values()),
+              "lanes_start_now": {p: sum(1 for ln in lanes if stories[ln["stories"][0]]["start"]["now"]) for p, lanes in lanes_out.items()},
+              "by_owner": {p: sum(1 for s in stories.values() if s["owner"] == p) for p in lanes_out},
+              "by_size": {z: sum(1 for s in stories.values() if s["size"] == z) for z in VOCAB["card_sizes"] if any(s["size"] == z for s in stories.values())}}
+    data = {"schema": SCHEMA, "iteration": inp.facts["iteration"]["title"],
+            "stories": {k: stories[k] for k in sorted(stories, key=keymod.parse_key)}, "lanes": lanes_out, "themes": theme_rows,
+            "features": feats, "tasks": tasks, "task_merge_proposals": proposals, "task_merges": merges, "writes": intents, "counts": counts,
+            "problems": problems}
+    return data
+
+
+def dumps(data: dict) -> bytes:
+    return (json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
+
+
+# ---------------------------------------------------------------- loading
+def _read(run: state.Run, *parts: str) -> list:
+    return selection._read(run, *parts)
+
+
+def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
+    sel = selection.load_inputs(run, cfg, facts)
+    selection_rows = tables.read(run.p("plan", "selection.tsv"))
+    assignment = {r["key"]: r for r in tables.read(run.p("plan", "assignment.tsv"))}
+    theme_rows = tables.read(run.p("plan", "themes.tsv"))
+    keys = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
+    assignees = {r["key"]: [a for a in r["assignees"].split(",") if a] for r in _read(run, "issues.tsv")}
+    edges: list = []
+    seen = set()
+
+    def add(frm, to, kind, scope="", condition="", evidence="", resolver=""):
+        if (frm, to, kind) not in seen and frm and (to or kind == "after-state"):
+            seen.add((frm, to, kind))
+            edges.append({"from": frm, "to": to or "", "kind": kind, "scope": scope, "condition": condition, "evidence": evidence, "resolver": resolver})
+
+    for k, c in sel.cards.items():
+        for d in re.split(r"[,\s]+", c.get("hard-depends-on", "none")):
+            if KEY.fullmatch(d):
+                add(k, d, "hard", evidence="card")
+    if run.p("plan", "buckets.md").is_file():
+        sections = themes.split_sections(run.p("plan", "buckets.md").read_text(encoding="utf-8"))
+        found, _bad = themes.parse_dependencies(sections.get("Dependencies", ""))
+        for e in found:
+            add(e["from"], e["to"], e["kind"], e.get("scope", ""), e.get("condition", ""), e["evidence"], e.get("resolver", ""))
+    for r in _read(run, "plan", "link-dependencies.tsv"):
+        add(r["from_key"], r["to_key"], r["kind"], r["scope"], r["condition"], r["evidence"])
+    for r in _read(run, "blocked-by.tsv"):
+        if r["blocker"] and r["blocker_state"] == "open":
+            add(r["key"], r["blocker"], "hard", evidence="live blocked-by link")
+    for r in sel.rulings:
+        if r["kind"] == "dependency" and KEY.fullmatch(r["value"].strip()):
+            add(r["key"], r["value"].strip(), "hard", evidence=f"ruling {r['id']}")
+    merge_scope = [(r["key_a"], r["key_b"]) for r in _read(run, "plan", "overlaps.tsv") if r["kind"] == "merge-scope"]
+    fields: dict = {}
+    for r in _read(run, "fields.tsv"):
+        fields.setdefault(r["key"], {})[r["field"]] = r["value"]
+    return Inputs(cfg=cfg, facts=facts, sel=sel, selection_rows=selection_rows, assignment=assignment, theme_rows=theme_rows, keys=keys,
+                  assignees=assignees, edges=edges, merge_scope=sorted(set(merge_scope)), overlaps=_read(run, "plan", "overlaps.tsv"),
+                  questions=_read(run, "plan", "questions.tsv"), carry={r["key"]: r for r in _read(run, "carryover.tsv")}, fields=fields)
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/overview.md b/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/overview.md
new file mode 100644
index 000000000..77fc312ac
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/overview.md
@@ -0,0 +1,9 @@
+# Overview for {{PERSON}}: {{ITERATION}}
+
+Run: {{RUN_ID}}
+
+{{TABLE}}
+
+## Counts
+
+{{COUNTS}}
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/plan-record.md b/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/plan-record.md
new file mode 100644
index 000000000..fb73b35e4
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/plan-record.md
@@ -0,0 +1,51 @@
+# Plan record: {{ITERATION}}
+
+Run: {{RUN_ID}}
+
+## 1. The plan in one table
+
+{{SECTION_1}}
+
+## 2. Set in this iteration
+
+{{SECTION_2}}
+
+## 3. Questions answered inside the work
+
+{{SECTION_3}}
+
+## 4. Assignment and the rule of each story
+
+{{SECTION_4}}
+
+## 5. Dependencies and lanes
+
+{{SECTION_5}}
+
+## 6. Themes, features and proposed theme owners
+
+{{SECTION_6}}
+
+## 7. Duplicates and overlaps
+
+{{SECTION_7}}
+
+## 8. Left out, by reason
+
+{{SECTION_8}}
+
+## 9. Carried over from the ending iteration
+
+{{SECTION_9}}
+
+## 10. Priority changes (shown, not written)
+
+{{SECTION_10}}
+
+## 11. Every ruling and gate
+
+{{SECTION_11}}
+
+## 12. Not verified, changes since the snapshot, branch roles and what happens after approval
+
+{{SECTION_12}}
diff --git a/tests/skills/iteration_plan/test_map.py b/tests/skills/iteration_plan/test_map.py
new file mode 100644
index 000000000..4ee518c7c
--- /dev/null
+++ b/tests/skills/iteration_plan/test_map.py
@@ -0,0 +1,354 @@
+"""The work map, wave 7 (REQ 5.5, design 7.2): lanes, start lines, tasks and merges, write intents, `PLAN.md` and the overviews."""
+import json
+import re
+
+import iterplan  # noqa: E402
+import pytest
+from lib import keys as keymod  # noqa: E402
+from lib import planrecord, render, state, tables, workmap  # noqa: E402
+
+from .snapworld import World, install_home, issue, item, make_run  # noqa: E402
+from .test_select import build, card_text, ruling  # noqa: E402
+
+CARDX = {"kind": "bug-fix", "priority-change": "same", "priority-evidence": "none", "area": "none"}
+
+
+def person(pid, access="write"):
+    return {"id": pid, "name": f"{pid.title()} Sample", "login": f"{pid}-sample", "status": "active", "access": {"WEB": access},
+            "capabilities": ["billing"], "load": "normal", "share": 1}
+
+
+def mkmap(spec, edges=(), merge_scope=(), rulings=(), min_stories=0, assignees=None, theme_feature=None, people=None, out=(), overlaps=()):
+    """spec: key -> {"owner", "theme", ...card changes}. edges: (from, to, kind): `from` needs `to`."""
+    cfg = {"people": people or [person("lou"), person("max")], "areas": [], "light_profile": None, "tasks": {"min_stories": min_stories},
+           "repositories": [{"key": "WEB", "repo": "sample-org/web", "in_scope": True, "handoff_home": True}],
+           "features": [{"id": "billing", "name": "Billing", "meaning": "money", "themes": []}, {"id": "web", "name": "Web pages", "meaning": "pages", "themes": []}]}
+    cards = {k: {**CARDX, **{c: v for c, v in s.items() if c != "owner"}} for k, s in spec.items()}
+    sel = build(cards, cfg=cfg, rulings=list(rulings))
+    assignment = {k: {"key": k, "person": s["owner"], "rule": "theme-owner", "theme": s.get("theme", "Billing"), "split_rule": "", "start_check": "no", "detail": ""}
+                  for k, s in spec.items()}
+    by_theme: dict = {}
+    for k, s in spec.items():
+        by_theme.setdefault(s.get("theme", "Billing"), []).append(k)
+    tf = theme_feature or {}
+    theme_rows = [{"theme": t, "feature": tf.get(t, ("billing", "listed"))[0], "feature_reason": tf.get(t, ("billing", "listed"))[1],
+                   "owner": spec[ks[0]]["owner"], "basis": "most-held", "stories": ",".join(ks)} for t, ks in sorted(by_theme.items())]
+    keys = {k: {"key": k, "title": f"Title of {k}", "number": str(keymod.parse_key(k)[1])} for k in list(spec) + list(out)}
+    selection_rows = [{"key": k, "in_out": "in", "reason": "ready", "detail": ""} for k in spec] + \
+                     [{"key": k, "in_out": "out", "reason": "stale", "detail": "old"} for k in out]
+    facts = {"writer": {"person": "lou"}, "iteration": {"title": "Iteration 3"}, "repositories": {"WEB": {"roles": {}}}, "people_access": {},
+             "project_write": "unknown"}
+    elist = [{"from": a, "to": b, "kind": kind, "scope": "the form" if kind == "partial" else "", "condition": "", "evidence": "card", "resolver": ""}
+             for a, b, kind in edges]
+    return workmap.Inputs(cfg=cfg, facts=facts, sel=sel, selection_rows=selection_rows, assignment=assignment, theme_rows=theme_rows, keys=keys,
+                          assignees=assignees or {}, edges=elist, merge_scope=list(merge_scope), overlaps=list(overlaps))
+
+
+def story(owner, theme="Billing", **card):
+    return {"owner": owner, "theme": theme, **card}
+
+
+# ---------------------------------------------------------------- lanes
+def test_lanes_are_topological_per_owner_and_never_hold_two_owners():
+    spec = {"WEB-1": story("lou"), "WEB-2": story("lou"), "WEB-3": story("lou"), "WEB-4": story("max")}
+    data = workmap.build(mkmap(spec, edges=[("WEB-1", "WEB-2", "hard"), ("WEB-4", "WEB-1", "hard")]))
+    assert [lane["stories"] for lane in data["lanes"]["lou"]] == [["WEB-2", "WEB-1"], ["WEB-3"]]
+    assert data["lanes"]["max"][0]["stories"] == ["WEB-4"]
+    st = data["stories"]
+    assert st["WEB-2"]["start"]["now"] and st["WEB-1"]["start"]["after"] == ["WEB-2"] and not st["WEB-1"]["start"]["now"]
+    assert {st[k]["owner"] for lane in data["lanes"]["lou"] for k in lane["stories"]} == {"lou"}
+
+
+def test_a_prerequisite_is_never_placed_after_its_dependent():
+    spec = {f"WEB-{i}": story("lou", **{"priority-proposal": "Low" if i % 2 else "Urgent"}) for i in range(1, 7)}
+    edges = [("WEB-1", "WEB-2", "hard"), ("WEB-2", "WEB-3", "partial"), ("WEB-3", "WEB-4", "planned-order"), ("WEB-6", "WEB-5", "hard")]
+    data = workmap.build(mkmap(spec, edges=edges))
+    pos = {k: (s["lane"], s["position"]) for k, s in data["stories"].items()}
+    for a, b, _k in edges:
+        assert pos[b][0] == pos[a][0] and pos[b][1] < pos[a][1]
+
+
+def test_a_cross_owner_edge_is_a_between_people_start_check_not_a_shared_lane():
+    spec = {"WEB-1": story("lou"), "WEB-2": story("max")}
+    data = workmap.build(mkmap(spec, edges=[("WEB-2", "WEB-1", "hard")]))
+    s = data["stories"]["WEB-2"]["start"]
+    assert s["between_people"] == [{"story": "WEB-1", "owner": "lou", "kind": "hard", "scope": ""}] and not s["now"]
+    assert data["stories"]["WEB-1"]["lane"] != data["stories"]["WEB-2"]["lane"]
+
+
+def test_a_partial_edge_keeps_the_story_in_the_lane_after_the_story_before_it_and_notes_only_the_part_that_waits():
+    data = workmap.build(mkmap({"WEB-1": story("lou"), "WEB-2": story("lou")}, edges=[("WEB-2", "WEB-1", "partial")]))
+    s2 = data["stories"]["WEB-2"]
+    assert s2["lane"] == data["stories"]["WEB-1"]["lane"] and s2["position"] == 2
+    assert s2["start"]["after"] == ["WEB-1"] and s2["start"]["notes"] == ["Only the form waits for WEB-1"]   # the lane runs in sequence
+
+
+def test_merge_scope_partners_share_a_lane_ordered_by_the_sort_key_and_a_cycle_is_skipped():
+    spec = {"WEB-1": story("lou", **{"priority-proposal": "Low"}), "WEB-2": story("lou", **{"priority-proposal": "Urgent"})}
+    data = workmap.build(mkmap(spec, merge_scope=[("WEB-1", "WEB-2")]))
+    assert data["lanes"]["lou"][0]["stories"] == ["WEB-2", "WEB-1"]
+    cyc = workmap.build(mkmap(spec, edges=[("WEB-2", "WEB-1", "hard")], merge_scope=[("WEB-1", "WEB-2")]))
+    assert cyc["lanes"]["lou"][0]["stories"] == ["WEB-1", "WEB-2"] and not cyc["problems"]      # the hard edge wins
+
+
+def test_a_prerequisite_comes_before_its_dependent_in_every_list_whatever_their_priority():
+    spec = {"WEB-1": story("lou", **{"priority-proposal": "Urgent"}), "WEB-2": story("lou", **{"priority-proposal": "Low"}),
+            "WEB-3": story("lou", **{"priority-proposal": "High"})}
+    inp = mkmap(spec, edges=[("WEB-1", "WEB-2", "hard")])                      # the Urgent story needs the Low one
+    data = workmap.build(inp)
+    assert data["tasks"][0]["themes"][0]["stories"] == ["WEB-2", "WEB-1", "WEB-3"]   # the lane follows its best story (Urgent), the prerequisite first
+    assert data["stories"]["WEB-2"]["rank"] < data["stories"]["WEB-1"]["rank"]
+    tpl = open(workmap.SKILL_BASE / "templates" / "build" / "overview.md", encoding="utf-8").read()
+    text = planrecord.overview_text(inp, data, "lou", tpl, "run-1")
+    assert text.index("#2 (") < text.index("#1 (")
+    plan = planrecord.sections(inp, data)["SECTION_2"]
+    assert plan.index("#2 (") < plan.index("#1 (")
+
+
+def test_a_cross_owner_merge_scope_pair_makes_only_the_later_story_wait():
+    data = workmap.build(mkmap({"WEB-1": story("lou"), "WEB-2": story("max")}, merge_scope=[("WEB-1", "WEB-2")]))
+    one, two = data["stories"]["WEB-1"]["start"], data["stories"]["WEB-2"]["start"]
+    assert one["now"] and one["between_people"] == [] and not two["now"] and two["between_people"][0]["kind"] == "merge-scope"
+
+
+def test_a_cycle_among_hard_edges_is_reported_as_a_problem():
+    data = workmap.build(mkmap({"WEB-1": story("lou"), "WEB-2": story("lou")}, edges=[("WEB-1", "WEB-2", "hard"), ("WEB-2", "WEB-1", "hard")]))
+    assert data["problems"] and "cycle" in data["problems"][0]
+
+
+def test_a_closed_prerequisite_does_not_hold_the_start_and_an_open_outside_one_does():
+    inp = mkmap({"WEB-1": story("lou")}, edges=[("WEB-1", "WEB-8", "hard")])
+    inp.sel.state_of["WEB-8"] = "closed"
+    assert workmap.build(inp)["stories"]["WEB-1"]["start"]["now"]
+    inp = mkmap({"WEB-1": story("lou")}, edges=[("WEB-1", "WEB-8", "hard")])
+    s = workmap.build(inp)["stories"]["WEB-1"]["start"]
+    assert s["external"] == ["WEB-8"] and not s["now"]
+
+
+def test_the_sort_key_orders_priority_then_kind_then_unblocked_then_size_then_key():
+    spec = {"WEB-1": story("lou", **{"priority-proposal": "Low"}), "WEB-2": story("lou", **{"priority-proposal": "Urgent", "size": "M"}),
+            "WEB-3": story("lou", **{"priority-proposal": "Urgent", "size": "S"}), "WEB-4": story("lou", **{"priority-proposal": "High", "kind": "enhancement"}),
+            "WEB-5": story("lou", **{"priority-proposal": "Urgent", "size": "S", "kind": "gap-closer"})}
+    data = workmap.build(mkmap(spec))
+    assert data["tasks"][0]["themes"][0]["stories"] == ["WEB-5", "WEB-3", "WEB-2", "WEB-4", "WEB-1"]
+    spec = {"WEB-1": story("lou"), "WEB-2": story("lou"), "WEB-3": story("lou")}
+    data = workmap.build(mkmap(spec, edges=[("WEB-1", "WEB-3", "hard"), ("WEB-2", "WEB-3", "hard")]))     # WEB-3 unblocks two stories
+    assert data["tasks"][0]["themes"][0]["stories"][0] == "WEB-3"
+
+
+# ---------------------------------------------------------------- features and tasks
+def test_one_task_per_person_and_feature_with_a_story_and_its_id_is_feature_dash_person():
+    spec = {"WEB-1": story("lou", "A"), "WEB-2": story("lou", "A"), "WEB-3": story("lou", "B"), "WEB-4": story("max", "C")}
+    tf = {"A": ("billing", "listed"), "B": ("web", "meaning"), "C": ("billing", "listed")}
+    data = workmap.build(mkmap(spec, theme_feature=tf))
+    assert [(t["id"], t["stories"]) for t in data["tasks"]] == [("billing-lou", 2), ("web-lou", 1), ("billing-max", 1)]
+    assert {s["task"] for s in data["stories"].values()} == {"billing-lou", "web-lou", "billing-max"}
+    assert [(f["id"], f["tasks"]) for f in data["features"]] == [("billing", ["billing-lou", "billing-max"]), ("web", ["web-lou"])]
+
+
+def test_a_theme_stays_in_one_feature_and_a_feature_ruling_moves_it_with_the_approver_reason():
+    spec = {"WEB-1": story("lou", "A")}
+    data = workmap.build(mkmap(spec, theme_feature={"A": ("billing", "listed")}, rulings=[ruling("feature", "A", "web")]))
+    assert data["themes"][0]["feature"] == "web" and data["themes"][0]["reason"] == "approver-choice" and data["stories"]["WEB-1"]["feature"] == "web"
+
+
+def tiny_spec():
+    spec = {"WEB-1": story("lou", "A"), "WEB-2": story("lou", "A"), "WEB-3": story("lou", "A"), "WEB-4": story("lou", "B"), "WEB-5": story("lou", "C"), "WEB-6": story("max", "D")}
+    tf = {"A": ("billing", "listed"), "B": ("web", "listed"), "C": ("other", "none"), "D": ("web", "listed")}
+    return spec, tf
+
+
+def test_a_merge_is_proposed_only_above_min_stories_and_only_into_the_persons_largest_task():
+    spec, tf = tiny_spec()
+    assert workmap.build(mkmap(spec, theme_feature=tf))["task_merge_proposals"] == {}                      # min_stories 0: nothing happens
+    data = workmap.build(mkmap(spec, theme_feature=tf, min_stories=2))
+    assert data["task_merge_proposals"] == {"other-lou": "billing-lou", "web-lou": "billing-lou"}           # never into another person, never the largest itself
+    assert len(data["tasks"]) == 4 and not data["task_merges"]
+
+
+def test_a_tie_for_the_largest_task_goes_to_the_feature_listed_first_with_other_last():
+    spec = {"WEB-1": story("lou", "A"), "WEB-2": story("lou", "B"), "WEB-3": story("lou", "C")}
+    tf = {"A": ("web", "listed"), "B": ("billing", "listed"), "C": ("other", "none")}
+    assert workmap.build(mkmap(spec, theme_feature=tf, min_stories=2))["task_merge_proposals"] == {"other-lou": "billing-lou", "web-lou": "billing-lou"}
+
+
+def test_a_merge_happens_only_on_the_ruling_and_the_counts_still_add_up():
+    spec, tf = tiny_spec()
+    plain = workmap.build(mkmap(spec, theme_feature=tf, min_stories=2))
+    wrong = workmap.build(mkmap(spec, theme_feature=tf, min_stories=2, rulings=[ruling("task-merge", "web-lou", "other-lou", "small-task")]))
+    assert wrong["task_merges"] == [] and len(wrong["tasks"]) == len(plain["tasks"])                       # not the proposed host: no merge
+    data = workmap.build(mkmap(spec, theme_feature=tf, min_stories=2, rulings=[ruling("task-merge", "web-lou", "billing-lou", "small-task")]))
+    host = next(t for t in data["tasks"] if t["id"] == "billing-lou")
+    assert host["merged_from"] == ["web-lou"] and host["stories"] == 4 and "web-lou" not in {t["id"] for t in data["tasks"]}
+    assert data["stories"]["WEB-4"]["task"] == "billing-lou" and data["stories"]["WEB-4"]["feature"] == "web"   # the story keeps its own feature
+    assert sum(len(f["stories"]) for f in data["features"]) == len(data["stories"]) == sum(t["stories"] for t in data["tasks"]) == 6
+    assert data["task_merges"] == [{"task": "web-lou", "host": "billing-lou"}]
+    assert [th["theme"] for th in host["themes"]] == ["A", "B"]                                              # the merged story keeps its theme heading
+
+
+# ---------------------------------------------------------------- write intents
+def test_write_intents_add_the_owner_remove_only_on_a_ruling_and_flag_every_other_assignee():
+    spec = {"WEB-1": story("lou"), "WEB-2": story("lou"), "WEB-3": story("lou")}
+    assignees = {"WEB-1": ["max-sample"], "WEB-2": ["max-sample", "stranger"], "WEB-3": ["lou-sample"]}
+    rl = [ruling("assignee-remove", "WEB-2", "max-sample")]
+    data = workmap.build(mkmap(spec, assignees=assignees, rulings=rl))
+    assert [(w["story"], w["kind"], w["value"], w["reason"]) for w in data["writes"]] == [
+        ("WEB-1", "assignee-add", "lou-sample", "owner"), ("WEB-2", "assignee-add", "lou-sample", "owner"), ("WEB-2", "assignee-remove", "max-sample", "reassign")]
+    assert data["stories"]["WEB-1"]["start"]["assignee_checks"] == ["max-sample"] and not data["stories"]["WEB-1"]["start"]["now"]
+    assert data["stories"]["WEB-2"]["start"]["assignee_checks"] == ["stranger"]
+    assert data["stories"]["WEB-3"]["start"]["now"]
+
+
+def test_a_write_the_writer_cannot_make_is_restricted_and_names_who_can():
+    people = [person("lou", access="read"), person("max")]
+    data = workmap.build(mkmap({"WEB-1": story("max")}, people=people))
+    assert data["writes"][0]["restricted"] == "yes" and data["writes"][0]["who"] == "max"
+    assert workmap.build(mkmap({"WEB-1": story("max")}))["writes"][0]["restricted"] == "no"
+
+
+# ---------------------------------------------------------------- the text
+def test_plan_md_has_the_twelve_sections_and_never_a_bare_issue_number():
+    spec = {"WEB-1": story("lou", "A", **{"priority-change": "raise", "priority-evidence": "see issue #9 and PR 4"}), "WEB-2": story("max", "B")}
+    inp = mkmap(spec, edges=[("WEB-2", "WEB-1", "hard")], out=["WEB-7"], theme_feature={"A": ("billing", "meaning"), "B": ("other", "none")},
+                overlaps=[{"key_a": "WEB-1", "key_b": "WEB-2", "kind": "merge-scope", "evidence": "same file"}])
+    inp.keys["WEB-1"]["title"] = "Fix #12 total — now"
+    data = workmap.build(inp)
+    text = planrecord.plan_text(inp, data, open(workmap.SKILL_BASE / "templates" / "build" / "plan-record.md", encoding="utf-8").read(), "run-1")
+    assert [m for m in re.findall(r"(?m)^## (\d+)\.", text)] == [str(i) for i in range(1, 13)]
+    assert render.problems(text) == [] and "sample-org/web #1 (Fix number 12 total - now)" in text
+    assert "add the theme A to `features[].themes`" in text and "| sample-org/web #7 (Title of WEB-7) | stale | old |" in text
+    assert "Tasks:" in text and "billing-lou" in text and "other" in text
+    assert "Lou Sample" in text and "after sample-org/web #1" in text
+
+
+def test_free_text_never_shows_a_display_key_alone():
+    spec = {"WEB-1": story("lou", "A"), "WEB-2": story("lou", "A")}
+    rl = [ruling("dependency", "WEB-1", "WEB-2", "needs it, see UTF-8 and WEB-2")]
+    inp = mkmap(spec, out=["WEB-7"], rulings=rl)
+    inp.selection_rows[-1].update(reason="behind-left-out", detail="WEB-2")
+    inp.questions = [{"key": "WEB-1", "question": "Does WEB-2 matter?", "kind": "scope", "answer": "yes, after WEB-2"}]
+    data = workmap.build(inp)
+    text = planrecord.plan_text(inp, data, open(workmap.SKILL_BASE / "templates" / "build" / "plan-record.md", encoding="utf-8").read(), "run-1")
+    bare = re.sub(r"sample-org/web #\d+ \([^)]*\)", "", text)
+    assert not re.search(r"\bWEB-\d", bare) and "UTF-8" in text
+    assert "| sample-org/web #7 (Title of WEB-7) | behind-left-out | sample-org/web #2 (Title of WEB-2) |" in text
+
+
+def test_a_word_that_only_looks_like_a_key_is_left_alone():
+    inp = mkmap({"WEB-1": story("lou")})
+    assert planrecord.keyed(inp, "REQ-5 and UTF-8 and WEB-1x and xWEB-1") == "REQ-5 and UTF-8 and WEB-1x and xWEB-1"
+    assert planrecord.keyed(inp, "see WEB-1.") == "see sample-org/web #1 (Title of WEB-1)."
+
+
+def test_each_overview_lists_its_owners_stories_with_counts_and_no_bare_number():
+    spec = {"WEB-1": story("lou", "A", size="S"), "WEB-2": story("lou", "A", size="M"), "WEB-3": story("max", "B")}
+    inp = mkmap(spec, edges=[("WEB-2", "WEB-1", "hard")])
+    data = workmap.build(inp)
+    tpl = open(workmap.SKILL_BASE / "templates" / "build" / "overview.md", encoding="utf-8").read()
+    text = planrecord.overview_text(inp, data, "lou", tpl, "run-1")
+    assert render.problems(text) == [] and "Stories: 2" in text and "By size: S 1, M 1" in text and "Lanes: 1, of which 1 start now" in text
+    assert "sample-org/web #3" not in text and "sample-org/web #2 (Title of WEB-2)" in text
+
+
+def test_templates_are_class_b_with_only_braced_fields_and_no_status_line():
+    for name in ("plan-record.md", "overview.md"):
+        text = (workmap.SKILL_BASE / "templates" / "build" / name).read_text(encoding="utf-8")
+        assert not text.startswith("Status:") and "@@" not in text and "RF_PLACEHOLDER" not in text and "<!-- fill -->" not in text
+        assert "—" not in text and "–" not in text and "/home/" not in text
+        assert re.findall(r"\{\{[A-Z0-9_]+\}\}", text)
+
+
+def test_an_unfilled_field_is_refused():
+    with pytest.raises(workmap.MapError):
+        planrecord.fill("a {{ONE}} b {{TWO}}", {"ONE": "x"})
+
+
+# ---------------------------------------------------------------- the verb
+@pytest.fixture
+def box(tmp_path, monkeypatch):
+    w = World()
+    w.issues["sample-org/web"] = [issue(12, ["lou-sample"], title="Fix the invoice total")]
+    w.issues["sample-org/docs"] = []
+    w.board = [item(12, "sample-org/web", "Iteration 3")]
+    run = make_run(tmp_path, w, monkeypatch)
+    install_home(tmp_path, monkeypatch)
+    return run
+
+
+def drive(run, capsys):
+    code = iterplan.main(["build", "map", "--run", str(run.path), "--session", "s1"])
+    lines = [ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")]
+    assert len(lines) == 1
+    return code, lines[0]
+
+
+def test_build_map_refuses_before_wave_6_ends(box, capsys):
+    code, line = drive(box, capsys)
+    assert code == 1 and "failed" in line and not box.p("plan", "map.json").exists()
+
+
+def test_a_rebuild_with_unchanged_inputs_leaves_the_map_byte_equal_and_the_generation_unchanged(box, capsys, monkeypatch):
+    monkeypatch.setattr(state, "ends_6", lambda run: True)
+    inp = mkmap({"WEB-1": story("lou"), "WEB-2": story("max")})
+    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: inp)
+    code, line = drive(box, capsys)
+    assert code == 0 and "generation=1" in line and "stories=2" in line
+    first = box.p("plan", "map.json").read_bytes()
+    plan_before = box.p("PLAN.md").read_bytes()
+    code, line = drive(box, capsys)
+    assert code == 0 and "generation=1" in line and box.p("plan", "map.json").read_bytes() == first and box.p("PLAN.md").read_bytes() == plan_before
+    changed = mkmap({"WEB-1": story("lou"), "WEB-2": story("lou")})
+    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: changed)
+    code, line = drive(box, capsys)
+    assert code == 0 and "generation=2" in line and json.loads(box.p("plan", "map.json").read_text())["stories"]["WEB-2"]["owner"] == "lou"
+    assert not box.p("overview", "max.md").exists() and box.p("overview", "lou.md").exists()      # a person with no story has no overview
+
+
+def test_build_map_writes_nothing_when_the_text_breaks_a_rule(box, capsys, monkeypatch):
+    monkeypatch.setattr(state, "ends_6", lambda run: True)
+    inp = mkmap({"WEB-1": story("lou")})
+    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: inp)
+    monkeypatch.setattr(planrecord, "plan_text", lambda *a: (_ for _ in ()).throw(render.RenderError("a bare issue number")))
+    code, line = drive(box, capsys)
+    assert code == 1 and "bare issue number" in line and not box.p("plan", "map.json").exists() and not box.p("PLAN.md").exists()
+
+
+def test_the_plan_hash_with_an_empty_handoff_folder_equals_the_hash_without_it(box):
+    before = state.plan_hash(box)
+    box.p("handoff").mkdir()
+    assert state.plan_hash(box) == before
+
+
+def test_the_proposals_of_the_map_feed_the_task_merge_ruling_check(box, capsys, monkeypatch):
+    monkeypatch.setattr(state, "ends_6", lambda run: True)
+    spec, tf = tiny_spec()
+    inp = mkmap(spec, theme_feature=tf, min_stories=2)
+    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: inp)
+    assert drive(box, capsys)[0] == 0
+    assert iterplan.ruling_context(box)["proposed_merges"] == {"other-lou": "billing-lou", "web-lou": "billing-lou"}
+
+
+def test_the_real_loader_feeds_lanes_from_merge_scope_overlaps_only_never_from_same_owner_pairs(box):
+    box.p("plan").mkdir(exist_ok=True)
+    box.p("cards").mkdir(exist_ok=True)
+    krow = lambda k, n: {"key": k, "repo": "sample-org/web", "repo_node_id": "R1", "number": str(n), "issue_node_id": f"I{n}", "state": "open",  # noqa: E731
+                         "title": f"T {k}", "assignees": "", "board_item_id": "", "iteration": ""}
+    tables.write(box.p("keys.tsv"), [krow("WEB-1", 1), krow("WEB-2", 2), krow("WEB-3", 3)])
+    tables.write(box.p("manifest.tsv"), [{"key": k, "input_file": f"inputs/{k}.md", "batch": "01"} for k in ("WEB-1", "WEB-2", "WEB-3")])
+    box.p("cards", "batch-01.md").write_text("Status: complete\n\n" + "".join(card_text(k, kind="bug-fix", area="none", **{"priority-change": "same", "priority-evidence": "none"})
+                                                                       for k in ("WEB-1", "WEB-2", "WEB-3")), encoding="utf-8")
+    sel = {"key": "", "in_out": "in", "reason": "ready", "detail": "", "fit": "ready", "size": "S", "priority": "Medium", "theme": "Billing", "title": "t"}
+    tables.write(box.p("plan", "selection.tsv"), [{**sel, "key": k} for k in ("WEB-1", "WEB-2", "WEB-3")])
+    tables.write(box.p("plan", "assignment.tsv"), [{"key": k, "person": "lou", "rule": "theme-owner", "theme": "Billing", "split_rule": "", "start_check": "no", "detail": ""}
+                                                    for k in ("WEB-1", "WEB-2", "WEB-3")])
+    tables.write(box.p("plan", "themes.tsv"), [{"theme": "Billing", "feature": "other", "feature_reason": "none", "owner": "lou", "basis": "most-held",
+                                                 "stories": "WEB-1,WEB-2,WEB-3"}])
+    tables.write(box.p("plan", "same-owner.tsv"), [{"key_a": "WEB-1", "key_b": "WEB-2", "evidence": "e"}])
+    tables.write(box.p("plan", "overlaps.tsv"), [{"key_a": "WEB-2", "key_b": "WEB-3", "kind": "merge-scope", "evidence": "e"},
+                                                  {"key_a": "WEB-1", "key_b": "WEB-3", "kind": "link-only", "evidence": "e"}])
+    cfg = iterplan.Ctx(args=None, run=box, session="s1").config()
+    facts = {"iteration": {"title": "Iteration 3"}, "ending_iteration": None, "writer": {"person": cfg["writer"]}, "repositories": {}, "people_access": {}}
+    inp = workmap.load_inputs(box, cfg, facts)
+    assert inp.merge_scope == [("WEB-2", "WEB-3")] and sorted(inp.assignment) == ["WEB-1", "WEB-2", "WEB-3"]
+    data = workmap.build(inp)
+    assert [lane["stories"] for lane in data["lanes"]["lou"]] == [["WEB-1"], ["WEB-2", "WEB-3"]]


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py
index 578511b20..b3640bcb9 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py
@@ -37,17 +37,26 @@ def bullets(items: list) -> str:
     return "\n".join(f"- {i}" for i in items) if items else "None."
 
 
+KEYED = re.compile(r"(?<![A-Za-z0-9-])([A-Z][A-Z0-9]{1,7})-([1-9][0-9]*)(?![A-Za-z0-9])")
+
+
 def keyed(inp: Inputs, text: str) -> str:
-    """Replace every issue key in a line of text by its full reference."""
-    return KEY.sub(lambda m: ref(inp, m.group()), text)
+    """Replace every issue key of a configured repository in a line of text by its full reference; other text (`UTF-8`) stays."""
+    prefixes = {r["key"] for r in inp.cfg["repositories"]}
+    return KEYED.sub(lambda m: ref(inp, m.group()) if m.group(1) in prefixes else m.group(), text)
+
+
+def say(inp: Inputs, text) -> str:
+    """Free text for an owner-facing cell: one line, no wide dash, no `#123`, and no display key left standing alone."""
+    return keyed(inp, safe(text))
 
 
 def subject(inp: Inputs, key: str) -> str:
-    return ref(inp, key) if KEY.fullmatch(key) else safe(key)
+    return ref(inp, key) if KEY.fullmatch(key) else say(inp, key)
 
 
 def name_of(inp: Inputs, pid: str) -> str:
-    return safe(people_by_id(inp.cfg)[pid]["name"])
+    return say(inp, people_by_id(inp.cfg)[pid]["name"])
 
 
 def start_text(inp: Inputs, story: dict) -> str:
@@ -58,23 +67,23 @@ def start_text(inp: Inputs, story: dict) -> str:
     if s["after"]:
         parts.append("after " + " and ".join(ref(inp, k) for k in s["after"]))
     for b in s["between_people"]:
-        scope = f", only {safe(b['scope'])} waits" if b["scope"] else ""
+        scope = f", only {say(inp, b['scope'])} waits" if b["scope"] else ""
         parts.append(f"after {ref(inp, b['story'])} ({name_of(inp, b['owner'])}'s, {b['kind']}{scope})")
     if s["external"]:
         parts.append("after " + " and ".join(ref(inp, k) for k in s["external"]))
     for a in s["after_state"]:
-        parts.append(f"after {safe(a['predicate'])} ({safe(a['resolver'])})")
+        parts.append(f"after {say(inp, a['predicate'])} ({say(inp, a['resolver'])})")
     if s["assignee_checks"]:
         remover = name_of(inp, inp.facts["writer"]["person"])
-        parts.append(f"the claim stops while {', '.join(safe(x) for x in s['assignee_checks'])} is assigned; {remover} removes them first")
-    parts += [keyed(inp, safe(n)) for n in s["notes"]]
+        parts.append(f"the claim stops while {', '.join(say(inp, x) for x in s['assignee_checks'])} is assigned; {remover} removes them first")
+    parts += [say(inp, n) for n in s["notes"]]
     if s["now"]:
         return "now (" + "; ".join(parts) + ")"
     return "; ".join(parts)
 
 
-def gate_text(story: dict) -> str:
-    return "none" if story["gate"].strip() == "none" else safe(story["gate"])
+def gate_text(inp: Inputs, story: dict) -> str:
+    return "none" if story["gate"].strip() == "none" else say(inp, story["gate"])
 
 
 def ordered_keys(data: dict, inp: Inputs) -> list:
@@ -91,13 +100,13 @@ def sections(inp: Inputs, data: dict) -> dict:
     st = data["stories"]
     keys = ordered_keys(data, inp)
     s1 = table(["Issue", "Owner", "Lane", "Starts", "Gate"],
-               [[ref(inp, k), name_of(inp, st[k]["owner"]), st[k]["lane"], start_text(inp, st[k]), gate_text(st[k])] for k in keys])
+               [[ref(inp, k), name_of(inp, st[k]["owner"]), st[k]["lane"], start_text(inp, st[k]), gate_text(inp, st[k])] for k in keys])
     by_rank = sorted(st, key=lambda k: st[k]["rank"])
     s2 = table(["Order", "Issue", "Owner", "Needed first", "Why in"],
-               [[i, ref(inp, k), name_of(inp, st[k]["owner"]), start_text(inp, st[k]), WHY_IN.get(st[k]["why_in"], safe(st[k]["why_in"]))]
+               [[i, ref(inp, k), name_of(inp, st[k]["owner"]), start_text(inp, st[k]), WHY_IN.get(st[k]["why_in"], say(inp, st[k]["why_in"]))]
                 for i, k in enumerate(by_rank, 1)])
     s3 = table(["Issue", "Question", "Kind", "Recommended answer"],
-               [[ref(inp, q["key"]), safe(q["question"]), q["kind"], safe(q["answer"])] for q in inp.questions
+               [[ref(inp, q["key"]), say(inp, q["question"]), q["kind"], say(inp, q["answer"])] for q in inp.questions
                 if q["key"] in st and q["answer"] not in ("not-now", "issue-owner-decides")])
     tasks = table(["Task", "Person", "Feature", "Stories", "Merged from"],
                   [[t["id"], name_of(inp, t["person"]), t["feature"], t["stories"], ", ".join(t["merged_from"]) or "none"] for t in data["tasks"]])
@@ -108,7 +117,7 @@ def sections(inp: Inputs, data: dict) -> dict:
                       "Tasks:", tasks, "Proposed task merges:", props])
     lane_rows = [[lane["id"], name_of(inp, p), " then ".join(ref(inp, k) for k in lane["stories"])]
                  for p in (q["id"] for q in inp.cfg["people"]) for lane in data["lanes"].get(p, [])]
-    edge_rows = [[ref(inp, e["from"]), e["kind"], ref(inp, e["to"]) if e["to"] else safe(e["condition"]), safe(e["evidence"])]
+    edge_rows = [[ref(inp, e["from"]), e["kind"], ref(inp, e["to"]) if e["to"] else say(inp, e["condition"]), say(inp, e["evidence"])]
                  for e in inp.edges if e["from"] in st]
     between = bullets([f"{ref(inp, k)} waits for {ref(inp, b['story'])} ({name_of(inp, b['owner'])}'s, {b['kind']})"
                        for k in keys for b in st[k]["start"]["between_people"]])
@@ -117,35 +126,35 @@ def sections(inp: Inputs, data: dict) -> dict:
                       "Between people:", between])
     trows = [[t["theme"], t["feature"], t["reason"], name_of(inp, t["owner"]) if t["owner"] else "none", len(t["stories"])] for t in data["themes"]]
     other = bullets([t["theme"] for t in data["themes"] if t["feature"] == "other"])
-    additions = bullets([f"feature {t['feature']}: add the theme {safe(t['theme'])} to `features[].themes`" for t in data["themes"] if t["reason"] == "meaning"])
+    additions = bullets([f"feature {t['feature']}: add the theme {say(inp, t['theme'])} to `features[].themes`" for t in data["themes"] if t["reason"] == "meaning"])
     s6 = "\n\n".join([table(["Theme", "Feature", "Reason", "Proposed owner", "Stories"], trows), "Themes in other:", other,
                       "Suggested additions to `features[].themes`:", additions])
-    pairs = [[ref(inp, o["key_a"]), ref(inp, o["key_b"]), o["kind"], safe(o["evidence"])] for o in inp.overlaps]
+    pairs = [[ref(inp, o["key_a"]), ref(inp, o["key_b"]), o["kind"], say(inp, o["evidence"])] for o in inp.overlaps]
     s7 = table(["Issue", "Issue", "Kind", "Evidence"], pairs)
     out_rows = [r for r in inp.selection_rows if r["in_out"] == "out"]
     reasons: dict = {}
     for r in out_rows:
         reasons[r["reason"]] = reasons.get(r["reason"], 0) + 1
     s8 = "\n\n".join([table(["Reason", "Count"], [[k, v] for k, v in sorted(reasons.items())]),
-                      table(["Issue", "Reason", "Detail"], [[ref(inp, r["key"]), r["reason"], safe(r["detail"])] for r in out_rows])])
+                      table(["Issue", "Reason", "Detail"], [[ref(inp, r["key"]), r["reason"], say(inp, r["detail"])] for r in out_rows])])
     carried = [r for r in inp.selection_rows if r["reason"] == "carried-over"]
     s9 = table(["Issue", "Still in the plan", "Remaining", "Why it was not done"],
-               [[ref(inp, r["key"]), "yes" if r["in_out"] == "in" else "no", safe(inp.carry.get(r["key"], {}).get("remaining", "")) or "not recorded",
-                 safe(inp.carry.get(r["key"], {}).get("why", "")) or "not recorded"] for r in carried])
+               [[ref(inp, r["key"]), "yes" if r["in_out"] == "in" else "no", say(inp, inp.carry.get(r["key"], {}).get("remaining", "")) or "not recorded",
+                 say(inp, inp.carry.get(r["key"], {}).get("why", "")) or "not recorded"] for r in carried])
     s10 = table(["Issue", "Priority", "Proposed change", "Evidence"],
-                [[ref(inp, k), c["priority-proposal"], c["priority-change"], safe(c["priority-evidence"])] for k, c in sorted(inp.sel.cards.items(), key=lambda kv: keymod.parse_key(kv[0]))
+                [[ref(inp, k), c["priority-proposal"], c["priority-change"], say(inp, c["priority-evidence"])] for k, c in sorted(inp.sel.cards.items(), key=lambda kv: keymod.parse_key(kv[0]))
                  if k in st and c["priority-change"] != "same"])
     rulings = table(["Ruling", "Kind", "About", "Value", "Reason", "By"],
-                    [[r["id"], r["kind"], subject(inp, r["key"]), safe(r["value"]), safe(r["reason"]), r["by"]] for r in inp.sel.rulings])
-    gates = table(["Issue", "Gate"], [[ref(inp, k), gate_text(st[k])] for k in keys if st[k]["gate"].strip() != "none"])
+                    [[r["id"], r["kind"], subject(inp, r["key"]), say(inp, r["value"]), say(inp, r["reason"]), r["by"]] for r in inp.sel.rulings])
+    gates = table(["Issue", "Gate"], [[ref(inp, k), gate_text(inp, st[k])] for k in keys if st[k]["gate"].strip() != "none"])
     s11 = "\n\n".join([rulings, "Gates:", gates])
     access = sorted((pid, repo) for pid, repos in (inp.facts.get("people_access") or {}).items() for repo, v in repos.items() if v == "unknown")
-    roles = [f"{key}: {role} is {info['name']} (from {safe(info['source'])})" for key, repo in sorted(inp.facts["repositories"].items())
+    roles = [f"{key}: {role} is {info['name']} (from {say(inp, info['source'])})" for key, repo in sorted(inp.facts["repositories"].items())
              for role, info in sorted((repo.get("roles") or {}).items())]
     unset = sum(1 for k in st if inp.sel.cards[k]["priority-proposal"] not in ("Urgent", "High", "Medium", "Low"))
     s12 = "\n\n".join([
         "Not verified:", bullets([f"access of {name_of(inp, pid)} to {repo} could not be read; the config value is used" for pid, repo in access]
-                                 + [f"the writer's Project write capability is {safe(inp.facts.get('project_write', 'unknown'))}"]
+                                 + [f"the writer's Project write capability is {say(inp, inp.facts.get('project_write', 'unknown'))}"]
                                  + ([f"{unset} stories have no Priority"] if unset else [])),
         "Changes since the snapshot:", "None known at this wave; the live read of wave 10 lists them.",
         "Branch roles:", bullets(roles),
@@ -156,7 +165,7 @@ def sections(inp: Inputs, data: dict) -> dict:
 
 def plan_text(inp: Inputs, data: dict, template: str, run_id: str) -> str:
     values = sections(inp, data)
-    values.update({"ITERATION": safe(data["iteration"]), "RUN_ID": run_id})
+    values.update({"ITERATION": say(inp, data["iteration"]), "RUN_ID": run_id})
     return render.check_text(fill(template, values))
 
 
@@ -168,12 +177,12 @@ def overview_text(inp: Inputs, data: dict, person: str, template: str, run_id: s
     for t in (t for t in data["tasks"] if t["person"] == person):
         for th in t["themes"]:
             for k in th["stories"]:
-                rows.append([safe(feature_name.get(st[k]["feature"], st[k]["feature"])), safe(th["theme"]), ref(inp, k),
-                             safe(st[k]["kind"].replace("-", " ")), st[k]["size"], start_text(inp, st[k])])
+                rows.append([say(inp, feature_name.get(st[k]["feature"], st[k]["feature"])), say(inp, th["theme"]), ref(inp, k),
+                             say(inp, st[k]["kind"].replace("-", " ")), st[k]["size"], start_text(inp, st[k])])
     counts = data["counts"]
     sizes = ", ".join(f"{z} {n}" for z, n in ((z, sum(1 for k in st if st[k]["owner"] == person and st[k]["size"] == z)) for z in selection.VOCAB["card_sizes"]) if n)
     lanes = len(data["lanes"].get(person, []))
-    text = fill(template, {"PERSON": name_of(inp, person), "ITERATION": safe(data["iteration"]), "RUN_ID": run_id,
+    text = fill(template, {"PERSON": name_of(inp, person), "ITERATION": say(inp, data["iteration"]), "RUN_ID": run_id,
                            "TABLE": table(["Feature", "Theme", "Issue", "What", "Size", "Starts"], rows),
                            "COUNTS": bullets([f"Stories: {counts['by_owner'].get(person, 0)}", f"By size: {sizes or 'none'}",
                                               f"Lanes: {lanes}, of which {counts['lanes_start_now'].get(person, 0)} start now"])})
diff --git a/tests/skills/iteration_plan/test_map.py b/tests/skills/iteration_plan/test_map.py
index 7bafc63da..4ee518c7c 100644
--- a/tests/skills/iteration_plan/test_map.py
+++ b/tests/skills/iteration_plan/test_map.py
@@ -221,6 +221,25 @@ def test_plan_md_has_the_twelve_sections_and_never_a_bare_issue_number():
     assert "Lou Sample" in text and "after sample-org/web #1" in text
 
 
+def test_free_text_never_shows_a_display_key_alone():
+    spec = {"WEB-1": story("lou", "A"), "WEB-2": story("lou", "A")}
+    rl = [ruling("dependency", "WEB-1", "WEB-2", "needs it, see UTF-8 and WEB-2")]
+    inp = mkmap(spec, out=["WEB-7"], rulings=rl)
+    inp.selection_rows[-1].update(reason="behind-left-out", detail="WEB-2")
+    inp.questions = [{"key": "WEB-1", "question": "Does WEB-2 matter?", "kind": "scope", "answer": "yes, after WEB-2"}]
+    data = workmap.build(inp)
+    text = planrecord.plan_text(inp, data, open(workmap.SKILL_BASE / "templates" / "build" / "plan-record.md", encoding="utf-8").read(), "run-1")
+    bare = re.sub(r"sample-org/web #\d+ \([^)]*\)", "", text)
+    assert not re.search(r"\bWEB-\d", bare) and "UTF-8" in text
+    assert "| sample-org/web #7 (Title of WEB-7) | behind-left-out | sample-org/web #2 (Title of WEB-2) |" in text
+
+
+def test_a_word_that_only_looks_like_a_key_is_left_alone():
+    inp = mkmap({"WEB-1": story("lou")})
+    assert planrecord.keyed(inp, "REQ-5 and UTF-8 and WEB-1x and xWEB-1") == "REQ-5 and UTF-8 and WEB-1x and xWEB-1"
+    assert planrecord.keyed(inp, "see WEB-1.") == "see sample-org/web #1 (Title of WEB-1)."
+
+
 def test_each_overview_lists_its_owners_stories_with_counts_and_no_bare_number():
     spec = {"WEB-1": story("lou", "A", size="S"), "WEB-2": story("lou", "A", size="M"), "WEB-3": story("max", "B")}
     inp = mkmap(spec, edges=[("WEB-2", "WEB-1", "hard")])
Earlier blocking findings of this start (empty on the first review): F3.1 sev=blocking trigger=B1 ac=T18.AC2 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py:130 anchor="no bare issue number" chk=y,n,n,n family=owner-text-bare-key first=A2 origin=new: free text (select detail, ruling values) can carry a display key such as WEB-4, which render.problems cannot see
Saved-probe re-check hit locations (may be empty): F3.1: recheck planrecord: say() and keyed() (configured repository prefixes only) applied to every free-text cell, gate_text(inp, story), and the new tests test_free_text_never_shows_a_display_key_alone and test_a_word_that_only_looks_like_a_key_is_left_alone.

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
