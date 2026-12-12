869f697f81c64f11e0af5163757ff4c659c81ab7
Review one task for spec compliance.

Task brief: ## Task 17: Build assignment

Depends on: Task 16

Extend `iterplan.py` with `assign` and create `test_assign.py`. Implement design section 7 "Assignment", "Whole themes, shares, light load" and "The leaving person" with `[REQ 6]`: a candidate is `active`, has write access to the story's repository (the stricter of config and live read; a failed read is `unknown` and listed under "Access not verified"), holds the card's `needs`, and passes the light profile when `light`; first match wins over seven rules (owner `person` ruling, work already picked up, area owner, an eligible GitHub assignee, a `same-owner` pair follows its higher member, the theme's approved owner, the light rule); rule 6 gives a whole theme to one person with the split rule named per split; proposed theme owners by most stories through rules 1 to 4, else lowest ratio of stories held to `share`; the light rule moves only fitting rule-6 stories up to the lower of `max_share_percent` and `max_stories`; a leaving or left person is never a candidate and the skill removes nobody (D27): the old assignee stays until an `assignee-remove` ruling. Writes `assignment.tsv`, ends wave 6 (G7). No time or capacity figure is used.

Acceptance criteria:
- `test_assign.py` shows one passing and one failing case per rule, a whole theme staying with one person unless a split rule fires and the split naming its rule, the light profile limits holding, a story with no candidate yielding `E-ITER-NO-OWNER` (not a stop), a leaving person receiving no story and their assignment ignored by the rules, and an unreadable access read listed as `unknown`.
- A story whose issue still has a leaving person's login assigned is recorded with its start-check flag and a note that ruling `assignee-remove` would clear it.

AC ids (source order):
T17.AC1: `test_assign.py` shows one passing and one failing case per rule, a whole theme staying with one person unless a split rule fires and the split naming its rule, the light profile limits holding, a story with no candidate yielding `E-ITER-NO-OWNER` (not a stop), a leaving person receiving no story and their assignment ignored by the rules, and an unreadable access read listed as `unknown`.
T17.AC2: A story whose issue still has a leaving person's login assigned is recorded with its start-check flag and a note that ruling `assignee-remove` would clear it.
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
Start sha: 869f697f81c64f11e0af5163757ff4c659c81ab7
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
index 367914476..d94f2edd6 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
@@ -134,6 +134,17 @@
     "chore",
     "decision"
   ],
+  "light_exclude_tags": [
+    "architecture-change",
+    "dependency",
+    "shared-scope",
+    "permission",
+    "owned-by-other",
+    "design-shaping",
+    "security",
+    "ruleset",
+    "worker-contract"
+  ],
   "branch_kind_prefixes": [
     "feature",
     "fix",
@@ -411,7 +422,7 @@
     "capability_tags": 2,
     "features": 3,
     "tasks": 7,
-    "people": 6,
+    "people": 5,
     "people[].launch": 8,
     "light_profile": 6,
     "minimum_stories": 7,
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 9ab848eab..2a59af89b 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -25,6 +25,7 @@ from typing import Callable
 sys.path.insert(0, str(Path(__file__).resolve().parent))
 
 from lib import (  # noqa: E402
+    assignment,
     cards,
     config,
     intake,
@@ -842,5 +843,27 @@ def _select(ctx: Ctx) -> Result:
 register("select", _select, 5)
 
 
+def _assign(ctx: Ctx) -> Result:
+    """Wave 6: one owner per selected story, the theme owners and the split rules (REQ 6). A story with no candidate is E-ITER-NO-OWNER."""
+    cfg, facts = ctx.config(), _facts(ctx)
+    if not state.ends_5(ctx.run):
+        return Result("failed", 1, {"message": "the selection is not complete: run select first"}, errors=["wave 5 has not ended"])
+    inp = assignment.load_inputs(ctx.run, cfg, facts)
+    out = assignment.assign(inp)
+    if out.no_owner:
+        return Result("failed", 1, {"code": "E-ITER-NO-OWNER", "stories": len(out.no_owner), "first": out.no_owner[0],
+                                    "message": "a selected story has no candidate: fix the input and rerun from wave 5"},
+                      errors=[f"E-ITER-NO-OWNER: {k}" for k in out.no_owner])
+    tables.write(ctx.run.p("plan", "assignment.tsv"), out.rows)
+    tables.write(ctx.run.p("plan", "themes.tsv"), out.themes)
+    splits = sum(1 for r in out.rows if r["split_rule"])
+    return Result("ok", 0, {"stories": len(out.rows), "themes": len(out.themes), "split": splits, "access_not_verified": len(out.unverified),
+                            "start_checks": sum(r["start_check"] == "yes" for r in out.rows)},
+                  outputs=["plan/assignment.tsv", "plan/themes.tsv"], extra={"access_not_verified": [list(p) for p in out.unverified]})
+
+
+register("assign", _assign, 6)
+
+
 if __name__ == "__main__":
     sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py
new file mode 100644
index 000000000..9838cb64b
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py
@@ -0,0 +1,286 @@
+"""Wave 6, assignment (REQ 6): every selected story gets exactly one owner.
+
+A candidate is active, has write access to the story's repository (the stricter of config and live read; an unreadable live read is
+`unknown` and counts from the config), holds the card's `needs` and, for a light person, passes the light profile. Seven rules, first match
+wins: 1 a `person` ruling, 2 work already picked up, 3 the area owner, 4 an eligible GitHub assignee, 5 a `same-owner` pair, 6 the theme's
+owner, 7 the light rule. A leaving or left person is never a candidate and nothing is removed from any issue here. No time or capacity
+figure is read: `share` only orders owners by the ratio of stories held to share. Nothing here reaches GitHub.
+"""
+from __future__ import annotations
+
+from dataclasses import dataclass, field
+from fractions import Fraction
+
+from . import keys as keymod
+from . import selection, state, tables, themes
+
+VOCAB = selection.VOCAB
+SIZE_RANK = {s: i for i, s in enumerate(VOCAB["card_sizes"])}
+LIGHT_TAGS = VOCAB["light_exclude_tags"]      # the tags the light profile can exclude; a team may also name a capability tag
+PART = themes.PART
+
+
+@dataclass
+class Inputs:
+    sel: selection.Inputs
+    selected: list                                     # selection rows that are in
+    same_owner: list = field(default_factory=list)     # (key_a, key_b)
+    shared_scope: set = field(default_factory=set)     # keys in a merge-scope or same-owner pair
+    assignees: dict = field(default_factory=dict)      # key -> logins assigned on GitHub (issues.tsv)
+    feature_of: dict = field(default_factory=dict)     # theme base name -> (feature, reason)
+
+
+@dataclass
+class Outcome:
+    rows: list
+    themes: list
+    no_owner: list
+    unverified: list                                   # (person id, repository key)
+
+
+def base_theme(name: str) -> str:
+    m = PART.match(name)
+    return m.group(1) if m else name
+
+
+def people_by_id(inp: Inputs) -> dict:
+    return {p["id"]: p for p in inp.sel.cfg["people"]}
+
+
+def area_owner(inp: Inputs, key: str) -> str | None:
+    area = inp.sel.cards[key].get("area", "none").strip()
+    for a in inp.sel.cfg["areas"]:
+        if a["id"] == area:
+            return a["owner"]
+    return None
+
+
+def has_unmet_dependency(inp: Inputs, key: str) -> bool:
+    return any(story == key and inp.sel.state_of.get(prereq) != "closed" for story, prereq in inp.sel.hard_edges)
+
+
+def excluded_by(inp: Inputs, person: dict, key: str, tag: str) -> bool:
+    card = inp.sel.cards[key]
+    needs = [t.strip() for t in card.get("needs", "none").split(",")]
+    if tag == "architecture-change":
+        return card.get("architecture-change", "none") != "none"
+    if tag == "dependency":
+        return has_unmet_dependency(inp, key)
+    if tag == "shared-scope":
+        return key in inp.shared_scope
+    if tag == "permission":
+        return selection.gate_kind(card) == "permission"
+    if tag == "owned-by-other":
+        owner = area_owner(inp, key)
+        return owner is not None and owner != person["id"]
+    return tag in needs                                # design-shaping, security, ruleset, worker-contract and any tag a team declares
+
+
+def fits_light(inp: Inputs, person: dict, key: str) -> bool:
+    lp = inp.sel.cfg["light_profile"]
+    card = inp.sel.cards[key]
+    if card["size"] not in lp["sizes"] or selection.gate_kind(card) != "none":    # a gate of any kind is never given to a light person
+        return False
+    return not any(excluded_by(inp, person, key, t) for t in lp["exclude"])
+
+
+def is_candidate(inp: Inputs, person: dict, key: str) -> bool:
+    if person["status"] != "active":
+        return False
+    repo_key = keymod.parse_key(key)[0]
+    if selection.effective_access(inp.sel, person, repo_key) != "write":
+        return False
+    needs_raw = inp.sel.cards[key].get("needs", "none")
+    needs = [] if needs_raw.strip() == "none" else [t.strip() for t in needs_raw.split(",") if t.strip()]
+    if any(t not in person["capabilities"] for t in needs):
+        return False
+    return person["load"] != "light" or fits_light(inp, person, key)
+
+
+def ratio(held: dict, person: dict) -> Fraction:
+    return Fraction(held.get(person["id"], 0), person.get("share", 1))
+
+
+def light_ceiling(inp: Inputs) -> int:
+    """The lower of `max_share_percent` of the selected set, rounded down, and `max_stories` when it is not null."""
+    lp = inp.sel.cfg["light_profile"]
+    ceiling = len(inp.selected) * lp["max_share_percent"] // 100
+    return ceiling if lp.get("max_stories") is None else min(ceiling, lp["max_stories"])
+
+
+def over_ceiling(inp: Inputs, person: dict, held: dict, extra: int) -> bool:
+    """Would `extra` more stories take a light person past the ceiling? Rules 6 and 7 both stop there; a ruling is the approver's own act."""
+    return person["load"] == "light" and held.get(person["id"], 0) + extra > light_ceiling(inp)
+
+
+def lowest_ratio(held: dict, people: list) -> dict:
+    return min(people, key=lambda p: ratio(held, p))        # min keeps the first of equals: the config order
+
+
+def rules_1_to_4(inp: Inputs, key: str, cands: list) -> tuple | None:
+    ids = {p["id"] for p in cands}
+    ruling = selection.latest(inp.sel.rulings, ("person",), key)
+    if ruling and ruling["value"] in ids:
+        return ruling["value"], "person-ruling"
+    og = inp.sel.ongoing.get(key)
+    if og and og["picked_up"] == "picked-up":
+        evidence = [a.lower() for a in selection.evidence_logins(inp.sel, key, og)]
+        for login in evidence:
+            for p in cands:
+                if p["login"].lower() == login:
+                    return p["id"], "picked-up"
+    owner = area_owner(inp, key)
+    if owner in ids:
+        return owner, "area-owner"
+    for login in inp.assignees.get(key, []):
+        for p in cands:
+            if p["login"].lower() == login.lower():
+                return p["id"], "github-assignee"
+    return None
+
+
+def propose_owner(inp: Inputs, theme_keys: list, cands: dict, placed: dict, held: dict) -> tuple:
+    """(person id or None, basis): the eligible person holding most of the theme through rules 1 to 4, else the lowest ratio."""
+    eligible = []
+    for p in inp.sel.cfg["people"]:
+        if p["status"] != "active" or not any(p in cands[k] for k in theme_keys):
+            continue
+        if p["load"] == "light" and not all(fits_light(inp, p, k) for k in theme_keys):
+            continue
+        if over_ceiling(inp, p, held, sum(1 for k in theme_keys if k not in placed)):
+            continue
+        eligible.append(p)
+    if not eligible:
+        return None, "none"
+    count = {p["id"]: sum(1 for k in theme_keys if placed.get(k, ("", ""))[0] == p["id"] and placed[k][1] != "same-owner") for p in eligible}
+    top = max(count.values())
+    if top > 0:
+        holders = [p for p in eligible if count[p["id"]] == top]
+        if len(holders) == 1:
+            return holders[0]["id"], "most-held"
+        return lowest_ratio(held, holders)["id"], "lowest-ratio"
+    return lowest_ratio(held, eligible)["id"], "lowest-ratio"
+
+
+def assign(inp: Inputs) -> Outcome:
+    people = people_by_id(inp)
+    keys = sorted((r["key"] for r in inp.selected), key=keymod.parse_key)
+    theme_of = {r["key"]: base_theme(r["theme"]) for r in inp.selected}
+    cands = {k: [p for p in inp.sel.cfg["people"] if is_candidate(inp, p, k)] for k in keys}
+    no_owner = [k for k in keys if not cands[k]]
+    if no_owner:
+        return Outcome([], [], no_owner, [])
+    placed: dict = {}                                  # key -> (person id, rule)
+    split: dict = {}                                   # key -> split rule name
+    held: dict = {}
+    for k in keys:                                     # rules 1 to 4
+        hit = rules_1_to_4(inp, k, cands[k])
+        if hit:
+            placed[k] = hit
+            held[hit[0]] = held.get(hit[0], 0) + 1
+    changed = True
+    while changed:                                     # rule 5: an unplaced member follows its placed partner
+        changed = False
+        for a, b in inp.same_owner:
+            for x, y in ((a, b), (b, a)):
+                if x in placed and y in keys and y not in placed and x in keys:
+                    owner = placed[x][0]
+                    if any(p["id"] == owner for p in cands[y]):
+                        placed[y] = (owner, "same-owner")
+                        held[owner] = held.get(owner, 0) + 1
+                        changed = True
+    placed14 = dict(placed)
+    by_theme: dict = {}
+    for k in keys:
+        by_theme.setdefault(theme_of[k], []).append(k)
+    theme_rows = []
+    owner_of: dict = {}
+    for name in sorted(by_theme, key=lambda n: (-len(by_theme[n]), n)):                 # rule 6, the largest themes first
+        tkeys = by_theme[name]
+        ruling = selection.latest(inp.sel.rulings, ("theme-owner",), name)
+        if ruling and ruling["value"] in people and people[ruling["value"]]["status"] == "active":
+            owner, basis = ruling["value"], "theme-owner-ruling"
+        else:
+            owner, basis = propose_owner(inp, tkeys, cands, placed14, held)
+        owner_of[name] = owner
+        feature, reason = inp.feature_of.get(name, (VOCAB["feature_other_id"], "none"))
+        theme_rows.append({"theme": name, "feature": feature, "feature_reason": reason, "owner": owner or "", "basis": basis, "stories": ""})
+        for k in tkeys:
+            if k in placed:
+                continue
+            if owner and any(p["id"] == owner for p in cands[k]):
+                placed[k] = (owner, "theme-owner")
+            else:
+                room = [p for p in cands[k] if not over_ceiling(inp, p, held, 1)]
+                pick = lowest_ratio(held, room or cands[k])          # a story whose only candidates are at the ceiling still needs an owner
+                placed[k] = (pick["id"], "theme-owner")
+                missing_access = owner is None or selection.effective_access(inp.sel, people[owner], keymod.parse_key(k)[0]) != "write"
+                split[k] = "no-access" if missing_access else "no-capability"
+            held[placed[k][0]] = held.get(placed[k][0], 0) + 1
+    _light_rule(inp, keys, theme_of, by_theme, cands, placed, split, held)
+    rows, unverified = [], set()
+    leaving = {p["login"].lower(): p for p in inp.sel.cfg["people"] if p["status"] in ("leaving", "left")}
+    for k in keys:
+        pid, rule = placed[k]
+        name = theme_of[k]
+        if rule in ("person-ruling", "picked-up", "area-owner", "github-assignee", "same-owner", "light-rule") and pid != owner_of.get(name):
+            split.setdefault(k, rule)
+        notes = []
+        if selection_access_unknown(inp, people[pid], k):
+            notes.append("access not verified")
+            unverified.add((pid, keymod.parse_key(k)[0]))
+        gone = [a for a in inp.assignees.get(k, []) if a.lower() in leaving]
+        for login in gone:
+            notes.append(f"{login} is still assigned and is not a candidate; ruling assignee-remove would clear it")
+        rows.append({"key": k, "person": pid, "rule": rule, "theme": name, "split_rule": split.get(k, ""),
+                     "start_check": "yes" if gone else "no", "detail": "; ".join(notes)})
+    for row in theme_rows:
+        row["stories"] = ",".join(k for k in keys if theme_of[k] == row["theme"])
+    return Outcome(rows, sorted(theme_rows, key=lambda r: r["theme"]), [], sorted(unverified))
+
+
+def selection_access_unknown(inp: Inputs, person: dict, key: str) -> bool:
+    return (inp.sel.live_access.get(person["id"]) or {}).get(keymod.parse_key(key)[0]) == "unknown"
+
+
+def _light_rule(inp, keys, theme_of, by_theme, cands, placed, split, held) -> None:
+    """Rule 7: move only rule-6 stories that fit the light profile to a light person, whole themes first, smallest first, up to the ceiling."""
+    lp = inp.sel.cfg.get("light_profile")
+    if not lp:
+        return
+    for person in [p for p in inp.sel.cfg["people"] if p["load"] == "light" and p["status"] == "active"]:
+        ceiling = light_ceiling(inp)
+        movable = {k for k in keys if placed[k][1] == "theme-owner" and placed[k][0] != person["id"]
+                   and any(p["id"] == person["id"] for p in cands[k])}
+        units = []
+        for name, tkeys in by_theme.items():
+            fit = sorted(k for k in tkeys if k in movable)
+            if fit:
+                whole = len(fit) == len(tkeys)
+                units.append((0 if whole else 1, max(SIZE_RANK[inp.sel.cards[k]["size"]] for k in fit), len(fit), name, fit))
+        for _w, _s, _n, _name, fit in sorted(units, key=lambda u: u[:4]):
+            if held.get(person["id"], 0) + len(fit) > ceiling:
+                continue                                                # never padded: a unit that does not fit stays where it is
+            for k in fit:
+                held[placed[k][0]] -= 1
+                placed[k] = (person["id"], "light-rule")
+                split[k] = "light-rule"
+                held[person["id"]] = held.get(person["id"], 0) + 1
+
+
+# ---------------------------------------------------------------- loading
+def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
+    sel = selection.load_inputs(run, cfg, facts)
+    rows = [r for r in tables.read(run.p("plan", "selection.tsv")) if r["in_out"] == "in"]
+    same = [(r["key_a"], r["key_b"]) for r in selection._read(run, "plan", "same-owner.tsv")]
+    shared = {k for pair in same for k in pair}
+    for r in selection._read(run, "plan", "overlaps.tsv"):
+        if r["kind"] == "merge-scope":
+            shared.update((r["key_a"], r["key_b"]))
+    assignees = {r["key"]: [a for a in r["assignees"].split(",") if a] for r in selection._read(run, "issues.tsv")}
+    feature_of: dict = {}
+    if run.p("plan", "buckets.md").is_file():
+        sections = themes.split_sections(run.p("plan", "buckets.md").read_text(encoding="utf-8"))
+        for t in themes.parse_themes(sections.get("Themes", "")):
+            feature_of.setdefault(base_theme(t["name"]), (t["feature"] or VOCAB["feature_other_id"], t["reason"] or "none"))
+    return Inputs(sel=sel, selected=rows, same_owner=same, shared_scope=shared, assignees=assignees, feature_of=feature_of)
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
index fe8f93a86..2aa3d6fe3 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
@@ -299,8 +299,10 @@ WAVE_INPUTS: dict[int, list[str]] = {
     3: CONFIG + _CARDS,
     4: _CARDS + ["plan/buckets.md", "plan/theme-additions/*"],
     5: CONFIG + _CARDS + ["plan/buckets.md", "plan/link-dependencies.tsv", "plan/overlaps.tsv", "plan/same-owner.tsv",
-                          "plan/questions.tsv", "plan/connected.tsv", "carryover.tsv", "ongoing.tsv", "live/plan-facts.tsv", "@rulings:5"],
-    6: CONFIG + _CARDS + ["plan/selection.tsv", "plan/same-owner.tsv", "ongoing.tsv", "@rulings:6"],
+                          "plan/questions.tsv", "plan/connected.tsv", "carryover.tsv", "ongoing.tsv", "live/plan-facts.tsv", "@rulings:5",
+                          "keys.tsv", "manifest.tsv", "parents.tsv", "blocked-by.tsv", "board.tsv", "issues.tsv"],
+    6: CONFIG + _CARDS + ["plan/selection.tsv", "plan/same-owner.tsv", "plan/overlaps.tsv", "plan/link-dependencies.tsv", "plan/buckets.md",
+                          "keys.tsv", "issues.tsv", "blocked-by.tsv", "ongoing.tsv", "@rulings:6"],
     7: CONFIG + ["plan/selection.tsv", "plan/assignment.tsv", "plan/themes.tsv", "plan/link-dependencies.tsv", "plan/overlaps.tsv",
                  "plan/questions.tsv", "plan/connected.tsv", "issues.tsv", "@rulings:7"],
     8: CONFIG,
diff --git a/tests/skills/iteration_plan/test_assign.py b/tests/skills/iteration_plan/test_assign.py
new file mode 100644
index 000000000..44f537445
--- /dev/null
+++ b/tests/skills/iteration_plan/test_assign.py
@@ -0,0 +1,334 @@
+"""Assignment, wave 6 (REQ 6): the candidate filter, the seven rules, whole themes, the light profile and the leaving person."""
+import iterplan  # noqa: E402
+import pytest
+from lib import assignment, state, tables  # noqa: E402
+
+from .snapworld import World, install_home, issue, item, make_run  # noqa: E402
+from .test_select import build, ruling  # noqa: E402
+
+
+def person(pid, status="active", access="write", caps=("billing",), load="normal", share=1):
+    return {"id": pid, "login": f"{pid}-sample", "status": status, "access": {"WEB": access}, "capabilities": list(caps), "load": load, "share": share}
+
+
+PLAIN = [person("lou", caps=("billing", "ops")), person("max"), person("gone", status="leaving")]
+PEOPLE = [*PLAIN[:2], person("sam", load="light"), PLAIN[2]]
+AREAS = [{"id": "billing", "owner": "max", "meaning": "money", "title_words": ["invoice"]}]
+LIGHT = {"sizes": ["XS", "S"], "max_share_percent": 50, "max_stories": 2, "exclude": ["architecture-change", "dependency"]}
+
+
+def mk(spec, people=None, same_owner=(), assignees=None, light=None, **sel_extra):
+    """spec: key -> card changes (theme, size, needs, area, gate ...). Every key is selected."""
+    cfg = {"people": people or PLAIN, "areas": AREAS, "light_profile": light or LIGHT}
+    sel = build(spec, cfg=cfg, **sel_extra)
+    selected = [{"key": k, "theme": sel.cards[k]["theme"]} for k in spec]
+    shared = {k for pair in same_owner for k in pair}
+    return assignment.Inputs(sel=sel, selected=selected, same_owner=list(same_owner), shared_scope=shared, assignees=assignees or {})
+
+
+def got(inp):
+    out = assignment.assign(inp)
+    assert not out.no_owner
+    return {r["key"]: (r["person"], r["rule"]) for r in out.rows}
+
+
+def row(inp, key):
+    return {r["key"]: r for r in assignment.assign(inp).rows}[key]
+
+
+# ---------------------------------------------------------------- the candidate filter
+def test_candidate_needs_active_write_and_capabilities():
+    inp = mk({"WEB-1": {"needs": "ops"}})
+    assert [p["id"] for p in (q for q in PEOPLE if assignment.is_candidate(inp, q, "WEB-1"))] == ["lou"]   # max lacks ops, gone is leaving, sam lacks ops
+    read_only = [person("lou", access="read", caps=("ops",)), person("max")]
+    assert got(mk({"WEB-1": {}}, people=read_only)) == {"WEB-1": ("max", "theme-owner")}
+
+
+def test_live_read_binds_when_stricter_and_unknown_counts_from_config():
+    inp = mk({"WEB-1": {}}, people=[person("lou")], live_access={"lou": {"WEB": "unknown"}})
+    out = assignment.assign(inp)
+    assert [(r["person"], r["detail"]) for r in out.rows] == [("lou", "access not verified")]
+    assert out.unverified == [("lou", "WEB")]
+    out = assignment.assign(mk({"WEB-1": {}}, people=[person("lou")], live_access={"lou": {"WEB": "read"}}))
+    assert out.no_owner == ["WEB-1"]
+
+
+def test_a_story_with_no_candidate_is_reported_not_assigned():
+    out = assignment.assign(mk({"WEB-1": {"needs": "security"}}))
+    assert out.no_owner == ["WEB-1"] and out.rows == []
+
+
+# ---------------------------------------------------------------- rule 1
+def test_rule_1_person_ruling():
+    assert got(mk({"WEB-1": {}}, rulings=[ruling("person", "WEB-1", "max")])) == {"WEB-1": ("max", "person-ruling")}
+
+
+def test_rule_1_a_ruling_for_a_non_candidate_falls_through():
+    for who in ("gone", "sam"):                                    # a leaving person, and a light person for a story outside the profile
+        inp = mk({"WEB-1": {"size": "L"}}, people=PEOPLE, rulings=[ruling("person", "WEB-1", who)])
+        assert got(inp)["WEB-1"][1] == "theme-owner"
+
+
+# ---------------------------------------------------------------- rule 2
+def test_rule_2_picked_up_work_stays():
+    og = {"WEB-1": {"picked_up": "picked-up", "assignees": "max-sample", "branches": "", "pull_requests": ""}}
+    assert got(mk({"WEB-1": {}}, ongoing=og)) == {"WEB-1": ("max", "picked-up")}
+
+
+@pytest.mark.parametrize("who", ["gone-sample", "stranger", ""])
+def test_rule_2_not_for_a_leaving_or_outside_person(who):
+    og = {"WEB-1": {"picked_up": "picked-up", "assignees": who, "branches": "", "pull_requests": ""}}
+    assert got(mk({"WEB-1": {}}, ongoing=og))["WEB-1"][1] == "theme-owner"
+
+
+# ---------------------------------------------------------------- rule 3
+def test_rule_3_area_owner():
+    assert got(mk({"WEB-1": {"area": "billing"}})) == {"WEB-1": ("max", "area-owner")}
+
+
+def test_rule_3_ineligible_area_owner_falls_to_the_next_rule():
+    assert got(mk({"WEB-1": {"area": "billing", "needs": "ops"}})) == {"WEB-1": ("lou", "theme-owner")}
+
+
+# ---------------------------------------------------------------- rule 4
+def test_rule_4_eligible_github_assignee():
+    assert got(mk({"WEB-1": {}}, assignees={"WEB-1": ["lou-sample"]})) == {"WEB-1": ("lou", "github-assignee")}
+
+
+@pytest.mark.parametrize("login", ["gone-sample", "stranger"])
+def test_rule_4_ignores_a_leaving_or_outside_assignee(login):
+    assert got(mk({"WEB-1": {}}, assignees={"WEB-1": [login]}))["WEB-1"][1] == "theme-owner"
+
+
+# ---------------------------------------------------------------- rule 5
+def test_rule_5_same_owner_pair_follows_the_placed_member():
+    inp = mk({"WEB-1": {"theme": "A"}, "WEB-2": {"theme": "B"}}, same_owner=[("WEB-1", "WEB-2")], rulings=[ruling("person", "WEB-1", "max")])
+    assert got(inp) == {"WEB-1": ("max", "person-ruling"), "WEB-2": ("max", "same-owner")}
+    assert row(inp, "WEB-2")["split_rule"] == "same-owner"          # it left its theme's owner for a rule between 1 and 5
+
+
+def test_rule_5_does_not_move_two_members_placed_by_rules_1_to_4():
+    inp = mk({"WEB-1": {}, "WEB-2": {}}, same_owner=[("WEB-1", "WEB-2")],
+             rulings=[ruling("person", "WEB-1", "max"), ruling("person", "WEB-2", "lou")])
+    assert got(inp) == {"WEB-1": ("max", "person-ruling"), "WEB-2": ("lou", "person-ruling")}
+
+
+# ---------------------------------------------------------------- rule 6, whole themes and splits
+def test_rule_6_a_theme_goes_whole_to_the_person_holding_most_of_it():
+    inp = mk({"WEB-1": {"theme": "A"}, "WEB-2": {"theme": "A"}, "WEB-3": {"theme": "A"}}, assignees={"WEB-2": ["max-sample"], "WEB-3": ["max-sample"]})
+    out = assignment.assign(inp)
+    assert {(r["person"], r["rule"]) for r in out.rows} == {("max", "theme-owner"), ("max", "github-assignee")}
+    assert {r["person"] for r in out.rows} == {"max"} and not any(r["split_rule"] for r in out.rows)
+    assert (out.themes[0]["owner"], out.themes[0]["basis"], out.themes[0]["stories"]) == ("max", "most-held", "WEB-1,WEB-2,WEB-3")
+
+
+def test_rule_6_without_holders_the_lowest_ratio_decides_and_share_weights_it():
+    people = [person("lou", share=1), person("max", share=2)]
+    spec = {"WEB-1": {"theme": "A"}, "WEB-2": {"theme": "A"}, "WEB-3": {"theme": "B"}, "WEB-4": {"theme": "B"}, "WEB-5": {"theme": "C"}}
+    out = assignment.assign(mk(spec, people=people))
+    owners = {t["theme"]: (t["owner"], t["basis"]) for t in out.themes}
+    # A (2 stories) -> lou (tie, config order); B -> max (0 of 2 against lou's 2 of 1); C -> max (2 of 2 against lou's 2 of 1)
+    assert owners == {"A": ("lou", "lowest-ratio"), "B": ("max", "lowest-ratio"), "C": ("max", "lowest-ratio")}
+    assert not any(r["split_rule"] for r in out.rows)
+
+
+def test_rule_6_theme_owner_ruling_wins_the_proposal():
+    inp = mk({"WEB-1": {"theme": "A"}}, rulings=[ruling("theme-owner", "A", "max")])
+    out = assignment.assign(inp)
+    assert (out.themes[0]["owner"], out.themes[0]["basis"]) == ("max", "theme-owner-ruling") and out.rows[0]["person"] == "max"
+
+
+def test_a_theme_part_is_one_theme_for_assignment():
+    inp = mk({"WEB-1": {"theme": "A/1"}, "WEB-2": {"theme": "A/2"}})
+    out = assignment.assign(inp)
+    assert len(out.themes) == 1 and {r["person"] for r in out.rows} == {"lou"} and {r["theme"] for r in out.rows} == {"A"}
+
+
+def test_a_split_names_its_rule_when_the_owner_lacks_capability_or_access():
+    inp = mk({"WEB-1": {"theme": "A"}, "WEB-2": {"theme": "A", "needs": "ops"}}, rulings=[ruling("theme-owner", "A", "max")])
+    assert (row(inp, "WEB-2")["person"], row(inp, "WEB-2")["split_rule"]) == ("lou", "no-capability") and row(inp, "WEB-1")["split_rule"] == ""
+    people = [person("lou"), person("max", access="read")]
+    inp = mk({"WEB-1": {"theme": "A"}}, people=people, rulings=[ruling("theme-owner", "A", "max")])
+    assert (row(inp, "WEB-1")["person"], row(inp, "WEB-1")["split_rule"]) == ("lou", "no-access")
+
+
+def test_a_theme_stays_with_one_person_unless_a_split_rule_fires():
+    spec = {f"WEB-{i}": {"theme": "A"} for i in range(1, 5)}
+    out = assignment.assign(mk(spec))
+    assert len({r["person"] for r in out.rows}) == 1 and not any(r["split_rule"] for r in out.rows)
+    out = assignment.assign(mk(spec, rulings=[ruling("person", "WEB-1", "max")]))
+    assert {r["person"] for r in out.rows} == {"max"} and not any(r["split_rule"] for r in out.rows)     # the ruling made max the theme owner
+    out = assignment.assign(mk(spec, rulings=[ruling("person", "WEB-1", "max"), ruling("theme-owner", "A", "lou")]))
+    assert {r["key"]: r["split_rule"] for r in out.rows if r["split_rule"]} == {"WEB-1": "person-ruling"}
+
+
+# ---------------------------------------------------------------- rule 7 and the light profile
+LIGHT_PEOPLE = [person("lou"), person("max"), person("sam", load="light")]
+
+
+def light_spec(**changes):
+    spec = {"WEB-1": {"theme": "A", "size": "S"}, "WEB-2": {"theme": "A", "size": "S"}, "WEB-3": {"theme": "B", "size": "XS"},
+            "WEB-4": {"theme": "B", "size": "XS"}, "WEB-5": {"theme": "B", "size": "S"}, "WEB-6": {"theme": "C", "size": "L"}}
+    for k, v in changes.items():
+        spec[k.replace("_", "-")] = {**spec[k.replace("_", "-")], **v}
+    return spec
+
+
+def test_rule_7_light_person_takes_the_smallest_whole_theme_within_the_ceiling():
+    out = assignment.assign(mk(light_spec(), people=LIGHT_PEOPLE))
+    moved = {r["key"] for r in out.rows if r["rule"] == "light-rule"}
+    assert moved == {"WEB-1", "WEB-2"}                           # ceiling min(50% of 6 = 3, max_stories 2) = 2; theme A has 2 stories, theme B 3
+    assert all(r["person"] == "sam" and r["split_rule"] == "light-rule" for r in out.rows if r["key"] in moved)
+
+
+def test_rule_7_never_pads_and_never_splits_a_unit_to_reach_the_ceiling():
+    light = {**LIGHT, "max_stories": 2}
+    spec = {"WEB-1": {"theme": "B", "size": "S"}, "WEB-2": {"theme": "B", "size": "S"}, "WEB-3": {"theme": "B", "size": "S"}}
+    out = assignment.assign(mk(spec, people=LIGHT_PEOPLE, light=light))
+    assert not [r for r in out.rows if r["rule"] == "light-rule"]
+
+
+def test_rule_7_ceiling_is_the_lower_of_percent_and_max_stories_and_zero_gives_nothing():
+    wide = {**LIGHT, "max_share_percent": 100, "max_stories": 10}
+    assert {r["key"] for r in assignment.assign(mk(light_spec(), people=LIGHT_PEOPLE, light=wide)).rows if r["rule"] == "light-rule"} \
+        == {"WEB-1", "WEB-2", "WEB-3", "WEB-4", "WEB-5"}          # the large story is outside the profile
+    tiny = {**LIGHT, "max_share_percent": 10, "max_stories": 10}   # 10% of 6, rounded down, is 0
+    assert not [r for r in assignment.assign(mk(light_spec(), people=LIGHT_PEOPLE, light=tiny)).rows if r["rule"] == "light-rule"]
+
+
+def test_rule_7_only_moves_stories_rule_6_placed():
+    inp = mk(light_spec(), people=LIGHT_PEOPLE, assignees={"WEB-1": ["lou-sample"], "WEB-2": ["lou-sample"]})
+    out = {r["key"]: (r["person"], r["rule"]) for r in assignment.assign(inp).rows}
+    assert out["WEB-1"] == ("lou", "github-assignee") and out["WEB-2"] == ("lou", "github-assignee")
+
+
+@pytest.mark.parametrize("changes", [{"architecture-change": "moderate"}, {"gate": "permission: ask the owner"}, {"hard-depends-on": "WEB-9"},
+                                     {"needs": "security"}, {"area": "billing"}])
+def test_the_light_profile_keeps_excluded_stories_from_a_light_person(changes):
+    light = {**LIGHT, "max_stories": 10, "max_share_percent": 100, "exclude": [*LIGHT["exclude"], "permission", "owned-by-other", "security"]}
+    people = [person("lou", caps=("billing", "security")), person("max"), person("sam", load="light")]
+    inp = mk({"WEB-1": {"theme": "A", "size": "S", **changes}}, people=people, light=light, state_of={"WEB-9": "open"})
+    assert not assignment.is_candidate(inp, people[2], "WEB-1")
+
+
+def test_a_gate_of_any_kind_is_never_given_to_a_light_person_whatever_exclude_holds():
+    light = {**LIGHT, "exclude": []}
+    for gate in ("hold: x", "spend: y", "removal: z", "permission: w"):
+        inp = mk({"WEB-1": {"size": "S", "gate": gate}}, people=LIGHT_PEOPLE, light=light)
+        assert not assignment.is_candidate(inp, LIGHT_PEOPLE[2], "WEB-1")
+    assert assignment.is_candidate(mk({"WEB-1": {"size": "S"}}, people=LIGHT_PEOPLE, light=light), LIGHT_PEOPLE[2], "WEB-1")
+
+
+def test_shared_scope_excludes_a_story_from_a_light_person():
+    light = {**LIGHT, "exclude": ["shared-scope"]}
+    inp = mk({"WEB-1": {"size": "S"}, "WEB-2": {"size": "S"}}, people=LIGHT_PEOPLE, light=light, same_owner=[("WEB-1", "WEB-2")])
+    assert not assignment.is_candidate(inp, LIGHT_PEOPLE[2], "WEB-1")
+
+
+def test_every_light_exclude_tag_of_the_vocabulary_is_handled():
+    inp = mk({"WEB-1": {"size": "S"}}, people=LIGHT_PEOPLE)
+    for tag in assignment.LIGHT_TAGS:
+        assert assignment.excluded_by(inp, LIGHT_PEOPLE[2], "WEB-1", tag) is False
+
+
+def test_a_light_person_is_proposed_for_a_theme_only_when_every_story_fits():
+    wide = {**LIGHT, "max_share_percent": 100}
+    people = [person("sam", load="light"), person("lou")]
+    ok = mk({"WEB-1": {"theme": "A", "size": "S"}}, people=people, light=wide)
+    assert assignment.assign(ok).themes[0]["owner"] == "sam"
+    mixed = mk({"WEB-1": {"theme": "A", "size": "S"}, "WEB-2": {"theme": "A", "size": "L"}}, people=people, light=wide)
+    assert assignment.assign(mixed).themes[0]["owner"] == "lou"
+
+
+def test_rule_6_never_gives_a_light_person_more_than_the_ceiling():
+    people = [person("sam", load="light"), person("lou")]
+    big = {f"WEB-{i}": {"theme": "A", "size": "S"} for i in range(1, 5)}        # 4 stories; ceiling min(50% of 4, 2) = 2
+    out = assignment.assign(mk(big, people=people))
+    assert {r["person"] for r in out.rows} == {"lou"} and out.themes[0]["owner"] == "lou"
+    small = {"WEB-1": {"theme": "A", "size": "S"}, "WEB-2": {"theme": "A", "size": "S"}, "WEB-3": {"theme": "B", "size": "L"},
+             "WEB-4": {"theme": "B", "size": "L"}}
+    out = assignment.assign(mk(small, people=people))                            # theme A has 2 stories = the ceiling, so sam may own it
+    assert {t["theme"]: t["owner"] for t in out.themes}["A"] == "sam"
+    assert sum(1 for r in out.rows if r["person"] == "sam") <= assignment.light_ceiling(mk(small, people=people))
+
+
+def test_a_zero_ceiling_gives_the_light_person_nothing_through_rules_6_and_7():
+    people = [person("sam", load="light"), person("lou")]
+    tiny = {**LIGHT, "max_share_percent": 10}
+    out = assignment.assign(mk({"WEB-1": {"theme": "A", "size": "S"}}, people=people, light=tiny))
+    assert [r["person"] for r in out.rows] == ["lou"]
+
+
+def test_the_overflow_pick_skips_a_light_person_at_the_ceiling_but_never_leaves_a_story_ownerless():
+    people = [person("sam", load="light"), person("lou", caps=("billing", "ops")), person("max", access="read")]
+    wide = {**LIGHT, "max_share_percent": 100, "max_stories": 1}
+    spec = {"WEB-1": {"theme": "A", "size": "S"}, "WEB-2": {"theme": "A", "size": "S"}}
+    out = assignment.assign(mk(spec, people=people, light=wide, rulings=[ruling("theme-owner", "A", "max")]))   # max has no write access
+    assert sorted(r["person"] for r in out.rows) == ["lou", "sam"] and all(r["split_rule"] == "no-access" for r in out.rows)
+    only_light = [person("sam", load="light")]
+    out = assignment.assign(mk(spec, people=only_light, light=wide))
+    assert not out.no_owner and {r["person"] for r in out.rows} == {"sam"}
+
+
+# ---------------------------------------------------------------- the leaving person
+def test_a_leaving_person_receives_no_story_and_their_assignment_is_ignored():
+    inp = mk({"WEB-1": {"theme": "A"}, "WEB-2": {"theme": "A"}}, assignees={"WEB-1": ["gone-sample"], "WEB-2": ["gone-sample"]})
+    out = assignment.assign(inp)
+    assert "gone" not in {r["person"] for r in out.rows} and all(r["rule"] != "github-assignee" for r in out.rows)
+
+
+def test_a_story_that_still_has_a_leaving_login_gets_the_start_check_and_the_ruling_note():
+    inp = mk({"WEB-1": {}, "WEB-2": {}}, assignees={"WEB-1": ["gone-sample", "stranger"]})
+    r1, r2 = row(inp, "WEB-1"), row(inp, "WEB-2")
+    assert r1["start_check"] == "yes" and "gone-sample" in r1["detail"] and "ruling assignee-remove would clear it" in r1["detail"]
+    assert r2["start_check"] == "no" and r2["detail"] == ""
+
+
+def test_a_left_person_login_is_flagged_the_same_way():
+    people = [person("lou"), person("old", status="left")]
+    assert row(mk({"WEB-1": {}}, people=people, assignees={"WEB-1": ["old-sample"]}), "WEB-1")["start_check"] == "yes"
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
+    code = iterplan.main(["assign", "--run", str(run.path), "--session", "s1"])
+    lines = [ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")]
+    assert len(lines) == 1
+    return code, lines[0]
+
+
+def test_assign_refuses_before_wave_5_ends(box, capsys):
+    code, line = drive(box, capsys)
+    assert code == 1 and "failed" in line and not box.p("plan", "assignment.tsv").exists()
+
+
+def test_assign_writes_both_tables_and_ends_wave_6(box, capsys, monkeypatch):
+    monkeypatch.setattr(state, "ends_5", lambda run: True)
+    inp = mk({"WEB-1": {"theme": "A"}, "WEB-2": {"theme": "A"}}, assignees={"WEB-1": ["gone-sample"]})
+    monkeypatch.setattr(assignment, "load_inputs", lambda run, cfg, facts: inp)
+    code, line = drive(box, capsys)
+    assert code == 0 and "stories=2" in line and "themes=1" in line and "start_checks=1" in line
+    rows = tables.read(box.p("plan", "assignment.tsv"))
+    assert [(r["key"], r["person"], r["start_check"]) for r in rows] == [("WEB-1", "lou", "yes"), ("WEB-2", "lou", "no")]
+    assert tables.read(box.p("plan", "themes.tsv"))[0]["stories"] == "WEB-1,WEB-2"
+    assert state.ends_6(box)
+
+
+def test_assign_with_a_story_without_candidate_is_exit_1_with_the_code_and_writes_nothing(box, capsys, monkeypatch):
+    monkeypatch.setattr(state, "ends_5", lambda run: True)
+    inp = mk({"WEB-1": {"needs": "security"}})
+    monkeypatch.setattr(assignment, "load_inputs", lambda run, cfg, facts: inp)
+    code, line = drive(box, capsys)
+    assert code == 1 and "E-ITER-NO-OWNER" in line and "first=WEB-1" in line
+    assert not box.p("plan", "assignment.tsv").exists() and not box.p("plan", "themes.tsv").exists()
diff --git a/tests/skills/iteration_plan/test_intake.py b/tests/skills/iteration_plan/test_intake.py
index a9b90148d..413a61f09 100644
--- a/tests/skills/iteration_plan/test_intake.py
+++ b/tests/skills/iteration_plan/test_intake.py
@@ -433,5 +433,5 @@ def test_amend_needs_a_run_and_a_lock(world, engine, tmp_path, capsys):
 def test_the_first_wave_a_config_key_feeds():
     f = state.config_first_wave
     assert f("release.trigger_label") == 10 and f("writes.blocked-by") == 10 and f("features[].themes[]") == 3
-    assert f("people[].launch") == 8 and f("people[].name") == 6 and f("repositories[].watched") == 8 and f("repositories[].repo") == 1
+    assert f("people[].launch") == 8 and f("people[].name") == 5 and f("repositories[].watched") == 8 and f("repositories[].repo") == 1
     assert f("clickup_skill") == 13 and f("publish_skill") == 12 and f("tasks.min_stories") == 7 and f("some_new_key") == 1


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py
index 3a16c8a81..9838cb64b 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py
@@ -101,6 +101,18 @@ def ratio(held: dict, person: dict) -> Fraction:
     return Fraction(held.get(person["id"], 0), person.get("share", 1))
 
 
+def light_ceiling(inp: Inputs) -> int:
+    """The lower of `max_share_percent` of the selected set, rounded down, and `max_stories` when it is not null."""
+    lp = inp.sel.cfg["light_profile"]
+    ceiling = len(inp.selected) * lp["max_share_percent"] // 100
+    return ceiling if lp.get("max_stories") is None else min(ceiling, lp["max_stories"])
+
+
+def over_ceiling(inp: Inputs, person: dict, held: dict, extra: int) -> bool:
+    """Would `extra` more stories take a light person past the ceiling? Rules 6 and 7 both stop there; a ruling is the approver's own act."""
+    return person["load"] == "light" and held.get(person["id"], 0) + extra > light_ceiling(inp)
+
+
 def lowest_ratio(held: dict, people: list) -> dict:
     return min(people, key=lambda p: ratio(held, p))        # min keeps the first of equals: the config order
 
@@ -135,6 +147,8 @@ def propose_owner(inp: Inputs, theme_keys: list, cands: dict, placed: dict, held
             continue
         if p["load"] == "light" and not all(fits_light(inp, p, k) for k in theme_keys):
             continue
+        if over_ceiling(inp, p, held, sum(1 for k in theme_keys if k not in placed)):
+            continue
         eligible.append(p)
     if not eligible:
         return None, "none"
@@ -197,7 +211,8 @@ def assign(inp: Inputs) -> Outcome:
             if owner and any(p["id"] == owner for p in cands[k]):
                 placed[k] = (owner, "theme-owner")
             else:
-                pick = lowest_ratio(held, cands[k])
+                room = [p for p in cands[k] if not over_ceiling(inp, p, held, 1)]
+                pick = lowest_ratio(held, room or cands[k])          # a story whose only candidates are at the ceiling still needs an owner
                 placed[k] = (pick["id"], "theme-owner")
                 missing_access = owner is None or selection.effective_access(inp.sel, people[owner], keymod.parse_key(k)[0]) != "write"
                 split[k] = "no-access" if missing_access else "no-capability"
@@ -234,9 +249,7 @@ def _light_rule(inp, keys, theme_of, by_theme, cands, placed, split, held) -> No
     if not lp:
         return
     for person in [p for p in inp.sel.cfg["people"] if p["load"] == "light" and p["status"] == "active"]:
-        ceiling = len(keys) * lp["max_share_percent"] // 100
-        if lp.get("max_stories") is not None:
-            ceiling = min(ceiling, lp["max_stories"])
+        ceiling = light_ceiling(inp)
         movable = {k for k in keys if placed[k][1] == "theme-owner" and placed[k][0] != person["id"]
                    and any(p["id"] == person["id"] for p in cands[k])}
         units = []
diff --git a/tests/skills/iteration_plan/test_assign.py b/tests/skills/iteration_plan/test_assign.py
index e4c632248..44f537445 100644
--- a/tests/skills/iteration_plan/test_assign.py
+++ b/tests/skills/iteration_plan/test_assign.py
@@ -232,12 +232,44 @@ def test_every_light_exclude_tag_of_the_vocabulary_is_handled():
 
 
 def test_a_light_person_is_proposed_for_a_theme_only_when_every_story_fits():
-    ok = mk({"WEB-1": {"theme": "A", "size": "S"}}, people=[person("sam", load="light"), person("lou")])
+    wide = {**LIGHT, "max_share_percent": 100}
+    people = [person("sam", load="light"), person("lou")]
+    ok = mk({"WEB-1": {"theme": "A", "size": "S"}}, people=people, light=wide)
     assert assignment.assign(ok).themes[0]["owner"] == "sam"
-    mixed = mk({"WEB-1": {"theme": "A", "size": "S"}, "WEB-2": {"theme": "A", "size": "L"}}, people=[person("sam", load="light"), person("lou")])
+    mixed = mk({"WEB-1": {"theme": "A", "size": "S"}, "WEB-2": {"theme": "A", "size": "L"}}, people=people, light=wide)
     assert assignment.assign(mixed).themes[0]["owner"] == "lou"
 
 
+def test_rule_6_never_gives_a_light_person_more_than_the_ceiling():
+    people = [person("sam", load="light"), person("lou")]
+    big = {f"WEB-{i}": {"theme": "A", "size": "S"} for i in range(1, 5)}        # 4 stories; ceiling min(50% of 4, 2) = 2
+    out = assignment.assign(mk(big, people=people))
+    assert {r["person"] for r in out.rows} == {"lou"} and out.themes[0]["owner"] == "lou"
+    small = {"WEB-1": {"theme": "A", "size": "S"}, "WEB-2": {"theme": "A", "size": "S"}, "WEB-3": {"theme": "B", "size": "L"},
+             "WEB-4": {"theme": "B", "size": "L"}}
+    out = assignment.assign(mk(small, people=people))                            # theme A has 2 stories = the ceiling, so sam may own it
+    assert {t["theme"]: t["owner"] for t in out.themes}["A"] == "sam"
+    assert sum(1 for r in out.rows if r["person"] == "sam") <= assignment.light_ceiling(mk(small, people=people))
+
+
+def test_a_zero_ceiling_gives_the_light_person_nothing_through_rules_6_and_7():
+    people = [person("sam", load="light"), person("lou")]
+    tiny = {**LIGHT, "max_share_percent": 10}
+    out = assignment.assign(mk({"WEB-1": {"theme": "A", "size": "S"}}, people=people, light=tiny))
+    assert [r["person"] for r in out.rows] == ["lou"]
+
+
+def test_the_overflow_pick_skips_a_light_person_at_the_ceiling_but_never_leaves_a_story_ownerless():
+    people = [person("sam", load="light"), person("lou", caps=("billing", "ops")), person("max", access="read")]
+    wide = {**LIGHT, "max_share_percent": 100, "max_stories": 1}
+    spec = {"WEB-1": {"theme": "A", "size": "S"}, "WEB-2": {"theme": "A", "size": "S"}}
+    out = assignment.assign(mk(spec, people=people, light=wide, rulings=[ruling("theme-owner", "A", "max")]))   # max has no write access
+    assert sorted(r["person"] for r in out.rows) == ["lou", "sam"] and all(r["split_rule"] == "no-access" for r in out.rows)
+    only_light = [person("sam", load="light")]
+    out = assignment.assign(mk(spec, people=only_light, light=wide))
+    assert not out.no_owner and {r["person"] for r in out.rows} == {"sam"}
+
+
 # ---------------------------------------------------------------- the leaving person
 def test_a_leaving_person_receives_no_story_and_their_assignment_is_ignored():
     inp = mk({"WEB-1": {"theme": "A"}, "WEB-2": {"theme": "A"}}, assignees={"WEB-1": ["gone-sample"], "WEB-2": ["gone-sample"]})
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T17.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py:130-148 anchor="the light profile limits holding" chk=y,n,n,n family=light-ceiling first=start origin=new: rule 6 can give a light person a whole theme with no ceiling check
Saved-probe re-check hit locations (may be empty): F1.1: recheck that rule 6 (propose_owner and the overflow pick in assign) and rule 7 (_light_rule) all stop at the light ceiling through light_ceiling/over_ceiling, and the new tests in test_assign.py (test_rule_6_never_gives..., test_a_zero_ceiling..., test_the_overflow_pick...).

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
