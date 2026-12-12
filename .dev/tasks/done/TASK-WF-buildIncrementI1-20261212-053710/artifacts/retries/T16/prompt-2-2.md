4d5c2642de3fa9addaa68b825ac77e5a214ffe07
Review one task for spec compliance.

Task brief: ## Task 16: Build selection

Depends on: Task 6, Task 9, Task 15

Extend `iterplan.py` with `select` and create `test_select.py`. Implement design section 7 "Selection" and `[REQ 5.4]`: 16 rules, first match wins (`closed`; owner rulings and carry-over `owner-excluded`, `moved`, `owner-added`, `carried-over`, reading `carryover.tsv` and `ongoing.tsv` from Task 9; then `other-iteration`, `release-milestone`, `held-outside-team`, `umbrella`, `close-candidate` or `stale` as proposals only, `hold`, `too-large`, `not-now`, `question-too-large`; else a tier `ready`, `after-dependency` or `answered-in-work`), then `no-writer` and `behind-left-out` repeated to a fixpoint; hard-dependency closure; an empty selection is valid and an owner minimum is only reported; each result carries one closed reason; the `select` output writes `select.tsv` and ends wave 5 (G6). A time or capacity figure is never a reason (rule 12).

Acceptance criteria:
- `test_select.py` shows in plus out equals every open in-scope issue, no closed issue in, one case per rule and per closed reason, the fixpoint, an umbrella never selected without an `umbrella-real-work` ruling, an empty selection passing, and `behind-left-out` for a story whose `hard` prerequisite is out.
- An `include` ruling gives reason `owner-added` before rule 4 applies, and a recorded `move` ruling gives reason `moved` (the story leaves this plan; nothing is written to the board).

AC ids (source order):
T16.AC1: `test_select.py` shows in plus out equals every open in-scope issue, no closed issue in, one case per rule and per closed reason, the fixpoint, an umbrella never selected without an `umbrella-real-work` ruling, an empty selection passing, and `behind-left-out` for a story whose `hard` prerequisite is out.
T16.AC2: An `include` ruling gives reason `owner-added` before rule 4 applies, and a recorded `move` ruling gives reason `moved` (the story leaves this plan; nothing is written to the board).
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
Start sha: 4d5c2642de3fa9addaa68b825ac77e5a214ffe07
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
index 89b8ce8c0..367914476 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
@@ -134,6 +134,17 @@
     "chore",
     "decision"
   ],
+  "branch_kind_prefixes": [
+    "feature",
+    "fix",
+    "bugfix",
+    "hotfix",
+    "docs",
+    "chore",
+    "test",
+    "refactor",
+    "release"
+  ],
   "card_sizes": [
     "XS",
     "S",
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 905146a11..9ab848eab 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -30,6 +30,7 @@ from lib import (  # noqa: E402
     intake,
     links,
     rulings,
+    selection,
     snapshot,
     state,
     tables,
@@ -819,5 +820,27 @@ register("check links", _check_links, 4)
 register("apply links", _apply_links, 4, _apply_links_args)
 
 
+def _select(ctx: Ctx) -> Result:
+    """Wave 5: every open in-scope issue goes in or out with one closed reason (REQ 5.4). Refuses unless in plus out is the whole set."""
+    cfg, facts = ctx.config(), _facts(ctx)
+    if not state.ends_4(ctx.run):
+        return Result("failed", 1, {"message": "the cross-issue analysis is not complete: finish wave 4 first"}, errors=["wave 4 has not ended"])
+    inp = selection.load_inputs(ctx.run, cfg, facts)
+    missing = [r["key"] for r in inp.rows if r["key"] not in inp.cards]
+    if missing:
+        return Result("failed", 1, {"message": f"no card for {missing[0]}"}, errors=[f"no card for {k}" for k in missing])
+    rows = selection.decide(inp)
+    problems = selection.check(inp, rows)
+    if problems:
+        return Result("failed", 1, {"problems": len(problems), "first": problems[0]}, errors=problems)
+    ctx.run.p("plan").mkdir(exist_ok=True)
+    tables.write(ctx.run.p("plan", "selection.tsv"), rows)
+    kept = sum(r["in_out"] == "in" for r in rows)
+    return Result("ok", 0, {"total": len(rows), "in": kept, "out": len(rows) - kept}, outputs=["plan/selection.tsv"])
+
+
+register("select", _select, 5)
+
+
 if __name__ == "__main__":
     sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
new file mode 100644
index 000000000..e4c4dfce8
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
@@ -0,0 +1,282 @@
+"""Wave 5, selection (REQ 5.4): every open in-scope issue goes in or out with one closed reason.
+
+Sixteen rules, first match wins; rules 15 and 16 repeat to a fixpoint. The facts come from the run's files: the cards, the themes, the link
+tables, `ongoing.tsv`, the rulings, the config and `facts.json`. A time or capacity figure is never a reason (REQ 5.4 rule 12):
+no rule here reads one. The reasons are the closed lists of `data/vocabulary.json`. Nothing here reaches GitHub.
+"""
+from __future__ import annotations
+
+import json
+import re
+from dataclasses import dataclass, field
+from pathlib import Path
+
+from . import cards, rulings, snapshot, state, tables, themes
+from . import keys as keymod
+
+SKILL_BASE = Path(__file__).resolve().parents[2]
+with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
+    VOCAB = json.load(_fh)
+
+OUT = set(VOCAB["select_reasons_out"])
+IN = set(VOCAB["select_reasons_in"])
+FIT_TIER = {"ready": "ready", "needs-dependency": "after-dependency", "needs-decision": "answered-in-work"}
+ACCESS_RANK = {"none": 0, "read": 1, "write": 2}
+LARGE = {"L", "XL"}
+KEY = re.compile(r"[A-Z][A-Z0-9]{1,7}-[1-9][0-9]*")
+
+
+@dataclass
+class Inputs:
+    cfg: dict
+    rows: list                                         # one row per open in-scope issue: key, title, state (keys.tsv)
+    board: dict                                        # key -> iteration title on the board
+    issues: dict                                       # key -> issues.tsv row
+    children: dict                                     # parent key -> [open child keys]
+    cards: dict                                        # key -> card (rulings of kind card and gate applied)
+    ongoing: dict = field(default_factory=dict)
+    rulings: list = field(default_factory=list)
+    ending: str | None = None
+    target: str | None = None
+    hard_edges: list = field(default_factory=list)     # (story, prerequisite)
+    theme_of: dict = field(default_factory=dict)       # key -> theme name
+    live_access: dict = field(default_factory=dict)    # person id -> repository key -> write/read/none/unknown
+    state_of: dict = field(default_factory=dict)       # key -> open/closed, for prerequisites too
+    authors: dict = field(default_factory=dict)        # key -> logins of the authors of the pull requests that close or name it
+
+
+def evidence_logins(inp: Inputs, key: str, og: dict) -> list:
+    """Every login in the evidence that marks an issue picked up: its assignees, the authors of its pull requests and the text before
+    the first `/` of each matching branch (a conventional prefix such as `fix` is not a login)."""
+    logins = [a for a in og["assignees"].split(",") if a] + list(inp.authors.get(key, []))
+    for branch in og.get("branches", "").split(","):
+        head, slash, _ = branch.partition("/")
+        if slash and head and head.lower() not in VOCAB["branch_kind_prefixes"]:
+            logins.append(head)
+    return logins
+
+
+def latest(rows: list, kinds: tuple, key: str):
+    hit = None
+    for r in rows:
+        if r["kind"] in kinds and r["key"] == key:
+            hit = r
+    return hit
+
+
+def cell(text) -> str:
+    return re.sub(r"\s+", " ", "" if text is None else str(text)).strip()
+
+
+def gate_kind(card: dict) -> str:
+    return card.get("gate", "none").partition(":")[0].strip()
+
+
+def questions(card: dict) -> list:
+    """(question, kind, answer) lines of a card's open-questions."""
+    raw = card.get("open-questions", "none")
+    if raw.strip() == "none":
+        return []
+    out = []
+    for line in raw.split("\n"):
+        parts = [p.strip() for p in re.sub(r"^-\s*", "", line.strip()).split("|")]
+        if len(parts) == 3:
+            out.append(tuple(parts))
+    return out
+
+
+def effective_access(inp: Inputs, person: dict, repo_key: str) -> str:
+    """The stricter of the config value and the live read; an unknown live read leaves the config value."""
+    cfg_value = person["access"].get(repo_key, "none")
+    live = (inp.live_access.get(person["id"]) or {}).get(repo_key)
+    if live in ACCESS_RANK:
+        return min(cfg_value, live, key=lambda v: ACCESS_RANK[v])
+    return cfg_value
+
+
+def writers(inp: Inputs, key: str) -> tuple:
+    """(person ids that pass the candidate filter, one detail line per person who does not). A `person` ruling leaves its one person."""
+    repo_key = keymod.parse_key(key)[0]
+    needs_raw = inp.cards[key].get("needs", "none")
+    needs = [] if needs_raw.strip() == "none" else [t.strip() for t in needs_raw.split(",") if t.strip()]
+    forced = latest(inp.rulings, ("person",), key)
+    ok, why = [], []
+    for p in inp.cfg["people"]:
+        if forced and p["id"] != forced["value"]:
+            continue
+        miss = []
+        if p["status"] != "active":
+            miss.append(f"not active ({p['status']})")
+        if effective_access(inp, p, repo_key) != "write":
+            miss.append(f"no write access on {repo_key}")
+        lacking = [t for t in needs if t not in p["capabilities"]]
+        if lacking:
+            miss.append("lacks " + ", ".join(lacking))
+        if miss:
+            why.append(f"{p['id']}: {'; '.join(miss)}")
+        else:
+            ok.append(p["id"])
+    return ok, why
+
+
+def first_rules(inp: Inputs, row: dict) -> tuple:
+    """(in_out, reason, detail) by rules 1 to 14 for one issue."""
+    key = row["key"]
+    card = inp.cards[key]
+    if row["state"] == "closed":                                                    # 1
+        return "out", "closed", ""
+    own = latest(inp.rulings, ("exclude", "move", "include"), key)
+    if own and own["kind"] in ("exclude", "move"):                                  # 2
+        return "out", "owner-excluded" if own["kind"] == "exclude" else "moved", own["value"] or own["reason"]
+    if own and own["kind"] == "include":                                            # 3, before rule 4
+        return "in", "owner-added", own["reason"]
+    board = inp.board.get(key, "")
+    if board and board not in (inp.ending, inp.target):                             # 4
+        return "out", "other-iteration", board
+    if inp.ending and board == inp.ending:                                          # 5
+        return "in", "carried-over", f"carried over from {inp.ending}"
+    if inp.issues.get(key, {}).get("milestone") and not board:                      # 6
+        return "out", "release-milestone", inp.issues[key]["milestone"]
+    og = inp.ongoing.get(key)
+    if og and og["picked_up"] == "picked-up":                                       # 7
+        logins = evidence_logins(inp, key, og)
+        team = {p["login"].lower() for p in inp.cfg["people"]}
+        active = {p["login"].lower() for p in inp.cfg["people"] if p["status"] == "active"}
+        if any(a.lower() not in team for a in logins) and not any(a.lower() in active for a in logins):   # no active login, one outsider
+            return "out", "held-outside-team", ",".join(logins)
+    if inp.children.get(key) and not latest(inp.rulings, ("umbrella-real-work",), key):   # 8
+        return "out", "umbrella", "has open sub-issues"
+    fit, relevant = card["iteration-fit"], card["still-relevant"]
+    if fit == "close-candidate" or relevant == "already-done":                      # 9
+        return "out", "close-candidate", "a proposal only: nothing is closed"
+    if fit == "stale" or relevant == "stale":
+        return "out", "stale", "a proposal only: nothing is closed"
+    if gate_kind(card) == "hold" or fit == "hold":                                  # 10
+        return "out", "hold", cell(card["gate"])
+    if card["architecture-change"] == "large" or fit == "too-large":                # 11
+        return "out", "too-large", ""
+    qs = questions(card)
+    if any(a == "not-now" for _q, _k, a in qs):                                     # 12
+        return "out", "not-now", cell(next(q for q, _k, a in qs if a == "not-now"))
+    if card["size"] in LARGE and any(a == "issue-owner-decides" for _q, _k, a in qs):   # 13
+        return "out", "question-too-large", f"size {card['size']} with a question left to the issue owner"
+    return "in", FIT_TIER[fit], ""                                                  # 14
+
+
+def decide(inp: Inputs) -> list:
+    """The selection rows, sorted by key. Rules 15 and 16 repeat until a pass changes nothing."""
+    result: dict = {}
+    for row in inp.rows:
+        key = row["key"]
+        io, reason, detail = first_rules(inp, row)
+        card = inp.cards[key]
+        result[key] = {"key": key, "in_out": io, "reason": reason, "detail": cell(detail), "fit": card["iteration-fit"], "size": card["size"],
+                       "priority": card["priority-proposal"], "theme": cell(inp.theme_of.get(key) or card["theme"]), "title": cell(row["title"])}
+    edges: dict = {}
+    for story, prereq in inp.hard_edges:
+        edges.setdefault(story, set()).add(prereq)
+    changed = True
+    while changed:
+        changed = False
+        for key in sorted(result):
+            r = result[key]
+            if r["in_out"] != "in":
+                continue
+            ok, why = writers(inp, key)
+            if not ok:                                                              # 15
+                r.update(in_out="out", reason="no-writer", detail=cell("; ".join(why)))
+                changed = True
+                continue
+            for prereq in sorted(edges.get(key, ())):                               # 16
+                if prereq not in result or result[prereq]["in_out"] != "out" or inp.state_of.get(prereq) == "closed":
+                    continue
+                if r["reason"] in ("carried-over", "owner-added"):                  # the owner's choice stays: it starts after the prerequisite
+                    r["detail"] = cell(f"after {prereq}")
+                    continue
+                r.update(in_out="out", reason="behind-left-out", detail=prereq)
+                changed = True
+                break
+    return [result[k] for k in sorted(result, key=keymod.parse_key)]
+
+
+def check(inp: Inputs, rows: list) -> list:
+    """The refusals of `select`: in plus out must be every open in-scope issue, no closed issue in, a second pass changing nothing."""
+    problems = []
+    universe = {r["key"] for r in inp.rows}
+    if {r["key"] for r in rows} != universe or len(rows) != len(universe):
+        problems.append("in plus out is not every open in-scope issue")
+    state_by = {r["key"]: r["state"] for r in inp.rows}
+    for r in rows:
+        if r["reason"] not in (IN if r["in_out"] == "in" else OUT):
+            problems.append(f"{r['key']}: {r['reason']!r} is not a closed {r['in_out']} reason")
+        if r["in_out"] == "in" and state_by.get(r["key"]) == "closed":
+            problems.append(f"{r['key']}: a closed issue is in")
+    if not problems and decide(inp) != rows:
+        problems.append("a second pass of rules 15 and 16 changes the selection")
+    return problems
+
+
+# ---------------------------------------------------------------- loading
+def _read(run: state.Run, *parts: str) -> list:
+    p = run.p(*parts)
+    return tables.read(p) if p.is_file() else []
+
+
+def apply_card_rulings(card_map: dict, rows: list) -> None:
+    """An owner's `card` ruling (key `<story>:<field>`) and `gate` ruling replace that card field."""
+    for r in rows:
+        if r["kind"] == "card":
+            story, _, fld = r["key"].partition(":")
+            if story in card_map:
+                card_map[story][fld] = r["value"]
+        elif r["kind"] == "gate" and r["key"] in card_map:
+            card_map[r["key"]]["gate"] = r["value"]
+
+
+def pull_authors(run: state.Run, ongoing: dict) -> dict:
+    """key -> logins of the authors of the pull requests named in `ongoing.tsv`, read from the current snapshot (none without one)."""
+    snap = snapshot.load_current(run)
+    out: dict = {}
+    for key, og in ongoing.items():
+        numbers = {int(m) for m in re.findall(r"(?:closes|names):(\d+)", og.get("pull_requests", ""))}
+        pulls = (snap["pulls.json"].get(keymod.parse_key(key)[0], []) if snap else [])
+        authors = sorted({(pr.get("user") or {}).get("login") for pr in pulls if pr.get("number") in numbers} - {None, ""})
+        if authors:
+            out[key] = authors
+    return out
+
+
+def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
+    manifest = {m["key"] for m in tables.read(run.p("manifest.tsv"))}
+    keys_rows = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
+    rows = [keys_rows[k] for k in sorted(manifest, key=keymod.parse_key) if k in keys_rows]
+    card_map: dict = {}
+    for f in sorted(run.p("cards").glob("batch-*.md")):
+        card_map.update(cards.parse_cards(f.read_text(encoding="utf-8")))
+    all_rulings = rulings.read_all(run)
+    apply_card_rulings(card_map, all_rulings)
+    board = {k: r["iteration"] for k, r in keys_rows.items() if r["iteration"]}
+    board.update({r["key"]: r["iteration"] for r in _read(run, "board.tsv") if r["iteration"]})
+    state_of = {k: r["state"] for k, r in keys_rows.items()}
+    children: dict = {}
+    for p in _read(run, "parents.tsv"):
+        if state_of.get(p["child"]) == "open":
+            children.setdefault(p["parent"], []).append(p["child"])
+    hard = [(k, d) for k, c in card_map.items() for d in re.split(r"[,\s]+", c.get("hard-depends-on", "none")) if KEY.fullmatch(d)]
+    theme_of: dict = {}
+    if run.p("plan", "buckets.md").is_file():
+        sections = themes.split_sections(run.p("plan", "buckets.md").read_text(encoding="utf-8"))
+        for t in themes.parse_themes(sections.get("Themes", "")):
+            for k in t["rows"]:
+                theme_of[k] = t["name"]
+        edges, _bad = themes.parse_dependencies(sections.get("Dependencies", ""))
+        hard += [(e["from"], e["to"]) for e in edges if e["kind"] == "hard" and e["to"]]
+    hard += [(r["from_key"], r["to_key"]) for r in _read(run, "plan", "link-dependencies.tsv") if r["kind"] == "hard"]
+    hard += [(r["key"], r["blocker"]) for r in _read(run, "blocked-by.tsv") if r["blocker"] and r["blocker_state"] == "open"]
+    hard += [(r["key"], r["value"].strip()) for r in all_rulings if r["kind"] == "dependency" and KEY.fullmatch(r["value"].strip())]
+    ongoing = {r["key"]: r for r in _read(run, "ongoing.tsv")}
+    return Inputs(
+        cfg=cfg, rows=rows, board=board, issues={r["key"]: r for r in _read(run, "issues.tsv")}, children=children, cards=card_map,
+        ongoing=ongoing, authors=pull_authors(run, ongoing), rulings=all_rulings,
+        ending=(facts.get("ending_iteration") or {}).get("title"), target=(facts.get("iteration") or {}).get("title"),
+        hard_edges=sorted(set(hard)), theme_of=theme_of, live_access=facts.get("people_access") or {}, state_of=state_of)
diff --git a/tests/skills/iteration_plan/test_select.py b/tests/skills/iteration_plan/test_select.py
new file mode 100644
index 000000000..e3b961433
--- /dev/null
+++ b/tests/skills/iteration_plan/test_select.py
@@ -0,0 +1,336 @@
+"""Selection, wave 5 (REQ 5.4): the sixteen rules, the accounting and the refusals of `select`."""
+import iterplan  # noqa: E402
+import pytest
+from lib import selection, state, tables  # noqa: E402
+
+from .snapworld import World, install_home, issue, item, make_run  # noqa: E402
+
+CARD = {
+    "theme": "Billing", "still-relevant": "yes", "size": "S", "architecture-change": "none", "hard-depends-on": "none", "gate": "none",
+    "priority-proposal": "Medium", "iteration-fit": "ready", "needs": "none", "open-questions": "none",
+}
+PEOPLE = [
+    {"id": "lou", "login": "lou-sample", "status": "active", "access": {"WEB": "write"}, "capabilities": ["billing"]},
+    {"id": "max", "login": "max-sample", "status": "left", "access": {"WEB": "write"}, "capabilities": ["billing", "ops"]},
+]
+
+
+def build(spec: dict, **extra) -> selection.Inputs:
+    """spec: key -> card changes (or {"state": "closed"}); every key is WEB-<n>."""
+    rows, cards = [], {}
+    for key, changes in spec.items():
+        changes = dict(changes)
+        rows.append({"key": key, "title": f"Title of {key}", "state": changes.pop("state", "open")})
+        cards[key] = {**CARD, **changes}
+    base = dict(cfg={"people": PEOPLE}, rows=rows, board={}, issues={}, children={}, cards=cards, state_of={r["key"]: r["state"] for r in rows})
+    base["hard_edges"] = sorted((k, d) for k, c in cards.items() for d in c["hard-depends-on"].split(",") if d.strip() and d != "none")
+    base.update(extra)
+    return selection.Inputs(**base)
+
+
+def ruling(kind, key, value="", reason="because"):
+    return {"id": "r1", "time": "", "kind": kind, "key": key, "before": "", "value": value, "reason": reason, "source": "", "by": "", "supersedes": ""}
+
+
+def one(inp, key="WEB-1"):
+    return {r["key"]: r for r in selection.decide(inp)}[key]
+
+
+def verdict(inp, key="WEB-1"):
+    r = one(inp, key)
+    return r["in_out"], r["reason"]
+
+
+def test_rule_1_closed():
+    assert verdict(build({"WEB-1": {"state": "closed"}})) == ("out", "closed")
+
+
+def test_rule_2_exclude_and_move():
+    assert verdict(build({"WEB-1": {}}, rulings=[ruling("exclude", "WEB-1")])) == ("out", "owner-excluded")
+    r = one(build({"WEB-1": {}}, rulings=[ruling("move", "WEB-1", "Iteration 9")]))
+    assert (r["in_out"], r["reason"], r["detail"]) == ("out", "moved", "Iteration 9")
+
+
+def test_rule_3_include_comes_before_rule_4():
+    inp = build({"WEB-1": {}}, rulings=[ruling("include", "WEB-1")], board={"WEB-1": "Iteration 9"}, ending="Iteration 2", target="Iteration 3")
+    assert verdict(inp) == ("in", "owner-added")
+
+
+def test_rule_4_other_iteration():
+    inp = build({"WEB-1": {}}, board={"WEB-1": "Iteration 9"}, ending="Iteration 2", target="Iteration 3")
+    assert verdict(inp) == ("out", "other-iteration")
+
+
+def test_rule_5_carried_over():
+    inp = build({"WEB-1": {"iteration-fit": "stale"}}, board={"WEB-1": "Iteration 2"}, ending="Iteration 2", target="Iteration 3")
+    assert verdict(inp) == ("in", "carried-over")
+
+
+def test_rule_6_release_milestone():
+    assert verdict(build({"WEB-1": {}}, issues={"WEB-1": {"milestone": "v2"}})) == ("out", "release-milestone")
+    inp = build({"WEB-1": {}}, issues={"WEB-1": {"milestone": "v2"}}, board={"WEB-1": "Iteration 3"}, target="Iteration 3")
+    assert verdict(inp) == ("in", "ready")
+
+
+def test_rule_7_held_outside_team():
+    out = {"WEB-1": {"picked_up": "picked-up", "assignees": "stranger"}}
+    assert verdict(build({"WEB-1": {}}, ongoing=out)) == ("out", "held-outside-team")
+    mine = {"WEB-1": {"picked_up": "picked-up", "assignees": "lou-sample"}}
+    assert verdict(build({"WEB-1": {}}, ongoing=mine)) == ("in", "ready")
+    with_active = {"WEB-1": {"picked_up": "picked-up", "assignees": "lou-sample,stranger"}}
+    assert verdict(build({"WEB-1": {}}, ongoing=with_active)) == ("in", "ready")
+    left_and_outsider = {"WEB-1": {"picked_up": "picked-up", "assignees": "max-sample,stranger"}}
+    assert verdict(build({"WEB-1": {}}, ongoing=left_and_outsider)) == ("out", "held-outside-team")
+    left_only = {"WEB-1": {"picked_up": "picked-up", "assignees": "max-sample"}}      # no outsider: the rule does not fire
+    assert verdict(build({"WEB-1": {}}, ongoing=left_only)) == ("in", "ready")
+    assert verdict(build({"WEB-1": {}}, ongoing={"WEB-1": {"picked_up": "none", "assignees": "stranger"}})) == ("in", "ready")
+
+
+def test_rule_7_reads_pull_request_authors_and_branch_prefixes():
+    no_assignee = {"WEB-1": {"picked_up": "picked-up", "assignees": "", "branches": "", "pull_requests": "names:7"}}
+    assert verdict(build({"WEB-1": {}}, ongoing=no_assignee, authors={"WEB-1": ["stranger"]})) == ("out", "held-outside-team")
+    assert verdict(build({"WEB-1": {}}, ongoing=no_assignee, authors={"WEB-1": ["lou-sample"]})) == ("in", "ready")
+    branch = {"WEB-1": {"picked_up": "picked-up", "assignees": "", "branches": "stranger/issue-1-x", "pull_requests": ""}}
+    assert verdict(build({"WEB-1": {}}, ongoing=branch)) == ("out", "held-outside-team")
+    mine = {"WEB-1": {"picked_up": "picked-up", "assignees": "", "branches": "lou-sample/issue-1-x", "pull_requests": ""}}
+    assert verdict(build({"WEB-1": {}}, ongoing=mine)) == ("in", "ready")
+    kind = {"WEB-1": {"picked_up": "picked-up", "assignees": "", "branches": "fix/issue-1-x", "pull_requests": ""}}
+    assert verdict(build({"WEB-1": {}}, ongoing=kind)) == ("in", "ready")          # `fix` is a branch kind, not a login
+    mixed = {"WEB-1": {"picked_up": "picked-up", "assignees": "lou-sample", "branches": "stranger/issue-1-x", "pull_requests": ""}}
+    assert verdict(build({"WEB-1": {}}, ongoing=mixed)) == ("in", "ready")         # an active team login is in the evidence
+
+
+def test_pull_authors_come_from_the_current_snapshot(box, monkeypatch):
+    pulls = {"WEB": [{"number": 7, "user": {"login": "stranger"}}, {"number": 8, "user": {"login": "lou-sample"}}]}
+    monkeypatch.setattr(selection.snapshot, "load_current", lambda run: {"pulls.json": pulls})
+    ongoing = {"WEB-1": {"pull_requests": "closes:7,names:9"}, "WEB-2": {"pull_requests": ""}, "WEB-3": {"pull_requests": "names:8"}}
+    assert selection.pull_authors(box, ongoing) == {"WEB-1": ["stranger"], "WEB-3": ["lou-sample"]}
+    monkeypatch.setattr(selection.snapshot, "load_current", lambda run: None)
+    assert selection.pull_authors(box, ongoing) == {}
+
+
+def test_rule_8_umbrella_unless_ruled_real_work():
+    assert verdict(build({"WEB-1": {}}, children={"WEB-1": ["WEB-2"]})) == ("out", "umbrella")
+    inp = build({"WEB-1": {}}, children={"WEB-1": ["WEB-2"]}, rulings=[ruling("umbrella-real-work", "WEB-1")])
+    assert verdict(inp) == ("in", "ready")
+
+
+@pytest.mark.parametrize("changes,reason", [
+    ({"iteration-fit": "close-candidate"}, "close-candidate"), ({"still-relevant": "already-done"}, "close-candidate"),
+    ({"iteration-fit": "stale"}, "stale"), ({"still-relevant": "stale"}, "stale")])
+def test_rule_9_close_and_stale_are_proposals(changes, reason):
+    assert verdict(build({"WEB-1": changes})) == ("out", reason)
+
+
+def test_rule_10_hold():
+    assert verdict(build({"WEB-1": {"gate": "hold: owner waits for legal"}})) == ("out", "hold")
+    assert verdict(build({"WEB-1": {"gate": "spend: a paid plan"}})) == ("in", "ready")
+
+
+def test_rule_11_too_large():
+    assert verdict(build({"WEB-1": {"architecture-change": "large"}})) == ("out", "too-large")
+    assert verdict(build({"WEB-1": {"iteration-fit": "too-large"}})) == ("out", "too-large")
+
+
+def test_rule_12_not_now():
+    q = "- Ship the export too? | scope | not-now"
+    assert verdict(build({"WEB-1": {"open-questions": q}})) == ("out", "not-now")
+
+
+def test_rule_13_question_too_large():
+    q = "- Which format? | design | issue-owner-decides"
+    assert verdict(build({"WEB-1": {"open-questions": q, "size": "XL"}})) == ("out", "question-too-large")
+    assert verdict(build({"WEB-1": {"open-questions": q, "size": "M"}})) == ("in", "ready")
+    recommended = "- Which format? | design | use csv"
+    assert verdict(build({"WEB-1": {"open-questions": recommended, "size": "XL"}})) == ("in", "ready")
+
+
+@pytest.mark.parametrize("fit,reason", [("ready", "ready"), ("needs-dependency", "after-dependency"), ("needs-decision", "answered-in-work")])
+def test_rule_14_in_by_fit(fit, reason):
+    assert verdict(build({"WEB-1": {"iteration-fit": fit}})) == ("in", reason)
+
+
+def test_rule_15_no_writer_names_why():
+    r = one(build({"WEB-1": {"needs": "ops"}}))
+    assert (r["in_out"], r["reason"]) == ("out", "no-writer")
+    assert "lou: lacks ops" in r["detail"] and "max: not active (left)" in r["detail"]
+
+
+def test_rule_15_read_only_access_is_no_writer():
+    cfg = {"people": [{**PEOPLE[0], "access": {"WEB": "read"}}]}
+    assert verdict(build({"WEB-1": {}}, cfg=cfg)) == ("out", "no-writer")
+
+
+def test_rule_15_live_access_binds_when_stricter():
+    inp = build({"WEB-1": {}}, live_access={"lou": {"WEB": "read"}})
+    assert verdict(inp) == ("out", "no-writer")
+    assert verdict(build({"WEB-1": {}}, live_access={"lou": {"WEB": "unknown"}})) == ("in", "ready")
+
+
+def test_rule_15_person_ruling_leaves_one_candidate():
+    assert verdict(build({"WEB-1": {"needs": "ops"}}, rulings=[ruling("person", "WEB-1", "lou")])) == ("out", "no-writer")
+
+
+def test_rule_16_behind_left_out_names_the_prerequisite():
+    inp = build({"WEB-1": {"hard-depends-on": "WEB-2"}, "WEB-2": {"iteration-fit": "hold", "gate": "hold: wait"}})
+    r = one(inp)
+    assert (r["in_out"], r["reason"], r["detail"]) == ("out", "behind-left-out", "WEB-2")
+
+
+def test_rule_16_cascades_to_a_fixpoint():
+    inp = build({"WEB-1": {"hard-depends-on": "WEB-2"}, "WEB-2": {"hard-depends-on": "WEB-3"}, "WEB-3": {"architecture-change": "large"}})
+    got = {r["key"]: (r["reason"], r["detail"]) for r in selection.decide(inp)}
+    assert got["WEB-2"] == ("behind-left-out", "WEB-3") and got["WEB-1"] == ("behind-left-out", "WEB-2")
+
+
+def test_rule_16_closed_prerequisite_is_not_a_reason():
+    inp = build({"WEB-1": {"hard-depends-on": "WEB-2"}, "WEB-2": {"state": "closed"}})
+    assert verdict(inp) == ("in", "ready")
+
+
+def test_rule_16_carried_over_story_gets_an_after_line_not_removal():
+    inp = build({"WEB-1": {"hard-depends-on": "WEB-2"}, "WEB-2": {"architecture-change": "large"}},
+                board={"WEB-1": "Iteration 2"}, ending="Iteration 2", target="Iteration 3")
+    r = one(inp)
+    assert (r["in_out"], r["reason"], r["detail"]) == ("in", "carried-over", "after WEB-2")
+
+
+def test_rule_16_owner_added_story_gets_an_after_line():
+    inp = build({"WEB-1": {"hard-depends-on": "WEB-2"}, "WEB-2": {"architecture-change": "large"}}, rulings=[ruling("include", "WEB-1")])
+    assert (one(inp)["reason"], one(inp)["detail"]) == ("owner-added", "after WEB-2")
+
+
+def test_umbrella_is_never_selected_without_a_ruling():
+    inp = build({"WEB-1": {}, "WEB-2": {}}, children={"WEB-1": ["WEB-2"]})
+    assert {r["key"]: r["in_out"] for r in selection.decide(inp)} == {"WEB-1": "out", "WEB-2": "in"}
+
+
+def test_every_issue_is_in_or_out_and_a_second_pass_changes_nothing():
+    inp = build({"WEB-1": {}, "WEB-2": {"iteration-fit": "stale"}, "WEB-3": {"hard-depends-on": "WEB-2"}, "WEB-4": {"state": "closed"}})
+    rows = selection.decide(inp)
+    assert sorted(r["key"] for r in rows) == ["WEB-1", "WEB-2", "WEB-3", "WEB-4"]
+    assert selection.check(inp, rows) == []
+    assert not [r for r in rows if r["key"] == "WEB-4" and r["in_out"] == "in"]
+
+
+def test_check_refuses_a_missing_row_a_closed_issue_in_and_a_bad_reason():
+    inp = build({"WEB-1": {}, "WEB-2": {"state": "closed"}})
+    rows = selection.decide(inp)
+    assert any("every open" in p for p in selection.check(inp, rows[:1]))
+    bad = [dict(r) for r in rows]
+    bad[1].update(in_out="in", reason="ready")
+    assert any("closed issue is in" in p for p in selection.check(inp, bad))
+    worse = [dict(rows[0], reason="because")] + rows[1:]
+    assert any("not a closed in reason" in p for p in selection.check(inp, worse))
+
+
+def test_check_refuses_when_a_second_pass_would_change_the_selection():
+    inp = build({"WEB-1": {"hard-depends-on": "WEB-2"}, "WEB-2": {"architecture-change": "large"}})
+    rows = selection.decide(inp)
+    rows[0].update(in_out="in", reason="ready", detail="")      # the fixpoint was not applied
+    assert any("second pass" in p for p in selection.check(inp, rows))
+
+
+def test_empty_selection_is_valid():
+    inp = build({"WEB-1": {"iteration-fit": "stale"}})
+    rows = selection.decide(inp)
+    assert [r["in_out"] for r in rows] == ["out"] and selection.check(inp, rows) == []
+    assert selection.check(build({}), []) == []
+
+
+def test_card_and_gate_rulings_replace_card_fields():
+    cards = {"WEB-1": dict(CARD, gate="hold: wait"), "WEB-2": dict(CARD)}
+    selection.apply_card_rulings(cards, [ruling("gate", "WEB-1", "none"), ruling("card", "WEB-2:size", "XL")])
+    assert cards["WEB-1"]["gate"] == "none" and cards["WEB-2"]["size"] == "XL"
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
+    code = iterplan.main(["select", "--run", str(run.path), "--session", "s1"])
+    lines = [ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")]
+    assert len(lines) == 1
+    return code, lines[0]
+
+
+def test_select_refuses_before_wave_4_ends(box, capsys):
+    code, line = drive(box, capsys)
+    assert code == 1 and "failed" in line and not box.p("plan", "selection.tsv").exists()
+
+
+def test_select_writes_the_table_and_ends_wave_5(box, capsys, monkeypatch):
+    monkeypatch.setattr(state, "ends_4", lambda run: True)
+    inp = build({"WEB-1": {}, "WEB-2": {"iteration-fit": "stale"}})
+    monkeypatch.setattr(selection, "load_inputs", lambda run, cfg, facts: inp)
+    code, line = drive(box, capsys)
+    assert code == 0 and "total=2" in line and "in=1" in line
+    rows = tables.read(box.p("plan", "selection.tsv"))
+    assert [(r["key"], r["in_out"], r["reason"]) for r in rows] == [("WEB-1", "in", "ready"), ("WEB-2", "out", "stale")]
+    assert state.ends_5(box)
+
+
+def test_select_refuses_and_writes_nothing_when_accounting_fails(box, capsys, monkeypatch):
+    monkeypatch.setattr(state, "ends_4", lambda run: True)
+    inp = build({"WEB-1": {}, "WEB-2": {}})
+    monkeypatch.setattr(selection, "load_inputs", lambda run, cfg, facts: inp)
+    monkeypatch.setattr(selection, "decide", lambda i: [])
+    code, line = drive(box, capsys)
+    assert code == 1 and "problems=" in line and not box.p("plan", "selection.tsv").exists()
+
+
+def test_select_refuses_an_issue_without_a_card(box, capsys, monkeypatch):
+    monkeypatch.setattr(state, "ends_4", lambda run: True)
+    inp = build({"WEB-1": {}})
+    inp.cards.clear()
+    monkeypatch.setattr(selection, "load_inputs", lambda run, cfg, facts: inp)
+    code, line = drive(box, capsys)
+    assert code == 1 and "no card for WEB-1" in line
+
+
+def card_text(key, **changes):
+    fields = {**CARD, **changes}
+    return f"## {key}\n" + "".join(f"{k}: {v}\n" for k, v in fields.items())
+
+
+def test_load_inputs_reads_the_run_files(box):
+    box.p("plan").mkdir(exist_ok=True)
+    krow = lambda k, n, st="open", it="": {  # noqa: E731
+        "key": k, "repo": "sample-org/web", "repo_node_id": "R1", "number": str(n), "issue_node_id": f"I{n}", "state": st,
+        "title": f"T {k}", "assignees": "", "board_item_id": "", "iteration": it}
+    tables.write(box.p("keys.tsv"), [krow("WEB-1", 1), krow("WEB-2", 2), krow("WEB-3", 3), krow("WEB-4", 4, it="Iteration 9")])
+    tables.write(box.p("manifest.tsv"), [{"key": k, "input_file": f"inputs/{k}.md", "batch": "01"} for k in ("WEB-1", "WEB-2", "WEB-3", "WEB-4")])
+    (box.p("cards")).mkdir(exist_ok=True)
+    box.p("cards", "batch-01.md").write_text(
+        "Status: complete\n\n" + card_text("WEB-1", **{"hard-depends-on": "WEB-2"}) + card_text("WEB-2") + card_text("WEB-3") + card_text("WEB-4"),
+        encoding="utf-8")
+    tables.write(box.p("parents.tsv"), [{"child": "WEB-3", "parent": "WEB-2"}])
+    tables.write(box.p("plan", "link-dependencies.tsv"),
+                 [{"from_key": "WEB-3", "to_key": "WEB-1", "kind": "hard", "scope": "", "condition": "", "evidence": "e"},
+                  {"from_key": "WEB-4", "to_key": "WEB-1", "kind": "partial", "scope": "part", "condition": "", "evidence": "e"}])
+    box.p("plan", "buckets.md").write_text(
+        "## Features\n\n## Themes\n\n### Theme: Money\nfeature: other\nfeature_reason: none\nevidence: x\n- WEB-1 | 1 | first\n- WEB-2 | 2 | next\n\n"
+        "## Dependencies\n- WEB-2 -> WEB-1 | hard | - | - | the card says so\n", encoding="utf-8")
+    inp = selection.load_inputs(box, iterplan_config(box), {"iteration": {"title": "Iteration 3"}, "ending_iteration": {"title": "Iteration 2"}})
+    assert [r["key"] for r in inp.rows] == ["WEB-1", "WEB-2", "WEB-3", "WEB-4"]
+    assert inp.children == {"WEB-2": ["WEB-3"]}
+    assert inp.theme_of == {"WEB-1": "Money", "WEB-2": "Money"}
+    assert inp.hard_edges == [("WEB-1", "WEB-2"), ("WEB-2", "WEB-1"), ("WEB-3", "WEB-1")]       # partial edges are not selection edges
+    assert inp.board["WEB-4"] == "Iteration 9" and inp.ending == "Iteration 2" and inp.target == "Iteration 3"
+    rows = {r["key"]: (r["in_out"], r["reason"]) for r in selection.decide(inp)}
+    assert rows["WEB-2"] == ("out", "umbrella") and rows["WEB-4"] == ("out", "other-iteration")
+    assert rows["WEB-1"] == ("out", "behind-left-out")      # WEB-1 needs WEB-2, which is an umbrella left out
+    assert rows["WEB-3"] == ("out", "behind-left-out")      # WEB-3 needs WEB-1, which went out in the same fixpoint
+
+
+def iterplan_config(box):
+    return iterplan.Ctx(args=None, run=box, session="s1").config()


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
index 89b8ce8c0..367914476 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
@@ -134,6 +134,17 @@
     "chore",
     "decision"
   ],
+  "branch_kind_prefixes": [
+    "feature",
+    "fix",
+    "bugfix",
+    "hotfix",
+    "docs",
+    "chore",
+    "test",
+    "refactor",
+    "release"
+  ],
   "card_sizes": [
     "XS",
     "S",
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
index 4d5a27219..e4c4dfce8 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
@@ -11,7 +11,7 @@ import re
 from dataclasses import dataclass, field
 from pathlib import Path
 
-from . import cards, rulings, state, tables, themes
+from . import cards, rulings, snapshot, state, tables, themes
 from . import keys as keymod
 
 SKILL_BASE = Path(__file__).resolve().parents[2]
@@ -42,6 +42,18 @@ class Inputs:
     theme_of: dict = field(default_factory=dict)       # key -> theme name
     live_access: dict = field(default_factory=dict)    # person id -> repository key -> write/read/none/unknown
     state_of: dict = field(default_factory=dict)       # key -> open/closed, for prerequisites too
+    authors: dict = field(default_factory=dict)        # key -> logins of the authors of the pull requests that close or name it
+
+
+def evidence_logins(inp: Inputs, key: str, og: dict) -> list:
+    """Every login in the evidence that marks an issue picked up: its assignees, the authors of its pull requests and the text before
+    the first `/` of each matching branch (a conventional prefix such as `fix` is not a login)."""
+    logins = [a for a in og["assignees"].split(",") if a] + list(inp.authors.get(key, []))
+    for branch in og.get("branches", "").split(","):
+        head, slash, _ = branch.partition("/")
+        if slash and head and head.lower() not in VOCAB["branch_kind_prefixes"]:
+            logins.append(head)
+    return logins
 
 
 def latest(rows: list, kinds: tuple, key: str):
@@ -127,7 +139,7 @@ def first_rules(inp: Inputs, row: dict) -> tuple:
         return "out", "release-milestone", inp.issues[key]["milestone"]
     og = inp.ongoing.get(key)
     if og and og["picked_up"] == "picked-up":                                       # 7
-        logins = [a for a in og["assignees"].split(",") if a]
+        logins = evidence_logins(inp, key, og)
         team = {p["login"].lower() for p in inp.cfg["people"]}
         active = {p["login"].lower() for p in inp.cfg["people"] if p["status"] == "active"}
         if any(a.lower() not in team for a in logins) and not any(a.lower() in active for a in logins):   # no active login, one outsider
@@ -221,6 +233,19 @@ def apply_card_rulings(card_map: dict, rows: list) -> None:
             card_map[r["key"]]["gate"] = r["value"]
 
 
+def pull_authors(run: state.Run, ongoing: dict) -> dict:
+    """key -> logins of the authors of the pull requests named in `ongoing.tsv`, read from the current snapshot (none without one)."""
+    snap = snapshot.load_current(run)
+    out: dict = {}
+    for key, og in ongoing.items():
+        numbers = {int(m) for m in re.findall(r"(?:closes|names):(\d+)", og.get("pull_requests", ""))}
+        pulls = (snap["pulls.json"].get(keymod.parse_key(key)[0], []) if snap else [])
+        authors = sorted({(pr.get("user") or {}).get("login") for pr in pulls if pr.get("number") in numbers} - {None, ""})
+        if authors:
+            out[key] = authors
+    return out
+
+
 def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
     manifest = {m["key"] for m in tables.read(run.p("manifest.tsv"))}
     keys_rows = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
@@ -249,8 +274,9 @@ def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
     hard += [(r["from_key"], r["to_key"]) for r in _read(run, "plan", "link-dependencies.tsv") if r["kind"] == "hard"]
     hard += [(r["key"], r["blocker"]) for r in _read(run, "blocked-by.tsv") if r["blocker"] and r["blocker_state"] == "open"]
     hard += [(r["key"], r["value"].strip()) for r in all_rulings if r["kind"] == "dependency" and KEY.fullmatch(r["value"].strip())]
+    ongoing = {r["key"]: r for r in _read(run, "ongoing.tsv")}
     return Inputs(
         cfg=cfg, rows=rows, board=board, issues={r["key"]: r for r in _read(run, "issues.tsv")}, children=children, cards=card_map,
-        ongoing={r["key"]: r for r in _read(run, "ongoing.tsv")}, rulings=all_rulings,
+        ongoing=ongoing, authors=pull_authors(run, ongoing), rulings=all_rulings,
         ending=(facts.get("ending_iteration") or {}).get("title"), target=(facts.get("iteration") or {}).get("title"),
         hard_edges=sorted(set(hard)), theme_of=theme_of, live_access=facts.get("people_access") or {}, state_of=state_of)
diff --git a/tests/skills/iteration_plan/test_select.py b/tests/skills/iteration_plan/test_select.py
index 1f34cb915..e3b961433 100644
--- a/tests/skills/iteration_plan/test_select.py
+++ b/tests/skills/iteration_plan/test_select.py
@@ -86,6 +86,29 @@ def test_rule_7_held_outside_team():
     assert verdict(build({"WEB-1": {}}, ongoing={"WEB-1": {"picked_up": "none", "assignees": "stranger"}})) == ("in", "ready")
 
 
+def test_rule_7_reads_pull_request_authors_and_branch_prefixes():
+    no_assignee = {"WEB-1": {"picked_up": "picked-up", "assignees": "", "branches": "", "pull_requests": "names:7"}}
+    assert verdict(build({"WEB-1": {}}, ongoing=no_assignee, authors={"WEB-1": ["stranger"]})) == ("out", "held-outside-team")
+    assert verdict(build({"WEB-1": {}}, ongoing=no_assignee, authors={"WEB-1": ["lou-sample"]})) == ("in", "ready")
+    branch = {"WEB-1": {"picked_up": "picked-up", "assignees": "", "branches": "stranger/issue-1-x", "pull_requests": ""}}
+    assert verdict(build({"WEB-1": {}}, ongoing=branch)) == ("out", "held-outside-team")
+    mine = {"WEB-1": {"picked_up": "picked-up", "assignees": "", "branches": "lou-sample/issue-1-x", "pull_requests": ""}}
+    assert verdict(build({"WEB-1": {}}, ongoing=mine)) == ("in", "ready")
+    kind = {"WEB-1": {"picked_up": "picked-up", "assignees": "", "branches": "fix/issue-1-x", "pull_requests": ""}}
+    assert verdict(build({"WEB-1": {}}, ongoing=kind)) == ("in", "ready")          # `fix` is a branch kind, not a login
+    mixed = {"WEB-1": {"picked_up": "picked-up", "assignees": "lou-sample", "branches": "stranger/issue-1-x", "pull_requests": ""}}
+    assert verdict(build({"WEB-1": {}}, ongoing=mixed)) == ("in", "ready")         # an active team login is in the evidence
+
+
+def test_pull_authors_come_from_the_current_snapshot(box, monkeypatch):
+    pulls = {"WEB": [{"number": 7, "user": {"login": "stranger"}}, {"number": 8, "user": {"login": "lou-sample"}}]}
+    monkeypatch.setattr(selection.snapshot, "load_current", lambda run: {"pulls.json": pulls})
+    ongoing = {"WEB-1": {"pull_requests": "closes:7,names:9"}, "WEB-2": {"pull_requests": ""}, "WEB-3": {"pull_requests": "names:8"}}
+    assert selection.pull_authors(box, ongoing) == {"WEB-1": ["stranger"], "WEB-3": ["lou-sample"]}
+    monkeypatch.setattr(selection.snapshot, "load_current", lambda run: None)
+    assert selection.pull_authors(box, ongoing) == {}
+
+
 def test_rule_8_umbrella_unless_ruled_real_work():
     assert verdict(build({"WEB-1": {}}, children={"WEB-1": ["WEB-2"]})) == ("out", "umbrella")
     inp = build({"WEB-1": {}}, children={"WEB-1": ["WEB-2"]}, rulings=[ruling("umbrella-real-work", "WEB-1")])
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:128-134 family=held-outside-team-evidence first=A2 origin=new: rule 7 reads only the assignee column; REQ 5.4 rule 7 also names the pull request author and the branch login prefix as evidence
(F1.1 was resolved at the A2 review.)
Saved-probe re-check hit locations (may be empty): F2.1: recheck rule 7 evidence in selection.py (evidence_logins, pull_authors, load_inputs) and the new tests test_rule_7_reads_pull_request_authors_and_branch_prefixes and test_pull_authors_come_from_the_current_snapshot; branch_kind_prefixes in vocabulary.json is a new data list.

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
