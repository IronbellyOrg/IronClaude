e954fc0bd340f2a1d9706f318f74ac703ce4ea4d
Review one task for spec compliance.

Task brief: ## Task 9: Build the snapshot verbs (wave 1)

Depends on: Task 5, Task 7

Register `pull`, `carryover` and `ongoing` in `iterplan.py` ([REQ 3.1] wave 1 and [REQ 7.5]): `pull` takes a paged snapshot that counts as current only when a second live count agrees (`E-ITER-SNAPSHOT-COUNT`) and writes `keys.tsv`; `pull --refresh` is not built. `carryover` lists the open issues of the ending iteration with what each still needs; for an issue carrying `/sc:closeout`'s not-done note (the comment marked `<!-- sc:closeout pr=<n> verdict=not_done -->`, template `src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`) it copies the "What remains" list and the "Why" into `carryover.tsv` and marks "needs status note: no". `ongoing` lists picked-up work (assignees, pull requests, and remote branches matching `branch_issue_pattern` from the config or the repository identity file; with none, no branch names are read). Create `test_pull_and_refresh.py` (snapshot counts and carry-over only) and `test_ongoing_live.py` (exact issue-number matching; any branch string in a fixture is built from the fixture config's pattern, never typed).

Acceptance criteria:
- `test_pull_and_refresh.py` shows a snapshot whose second count differs fails with `E-ITER-SNAPSHOT-COUNT`, `carryover` copies the remaining list and reason of a not-done note and marks "needs status note: no", beside an issue with no note and one whose marker names another verdict.
- `test_ongoing_live.py` shows issue number 12 does not match a branch built for issue number 123 and does match one built for 12 from the configured pattern, and that with no pattern no branch is read.
- `ends_1()` holds only when `keys.tsv`, `carryover.tsv` and `ongoing.tsv` exist and the snapshot count agrees.

AC ids (source order):
T9.AC1: `test_pull_and_refresh.py` shows a snapshot whose second count differs fails with `E-ITER-SNAPSHOT-COUNT`, `carryover` copies the remaining list and reason of a not-done note and marks "needs status note: no", beside an issue with no note and one whose marker names another verdict.
T9.AC2: `test_ongoing_live.py` shows issue number 12 does not match a branch built for issue number 123 and does match one built for 12 from the configured pattern, and that with no pattern no branch is read.
T9.AC3: `ends_1()` holds only when `keys.tsv`, `carryover.tsv` and `ongoing.tsv` exist and the snapshot count agrees.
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
Start sha: e954fc0bd340f2a1d9706f318f74ac703ce4ea4d
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
index 3033a6f9b..63c971cd7 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
@@ -445,5 +445,6 @@
       "ledger",
       "fixcheck"
     ]
-  }
+  },
+  "board_size_field": "Size"
 }
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index ee37dc62e..18e690a72 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -24,14 +24,14 @@ from typing import Callable
 # The library is found from this file, never from the working directory.
 sys.path.insert(0, str(Path(__file__).resolve().parent))
 
-from lib import config, intake, rulings, state, tables  # noqa: E402
+from lib import config, intake, rulings, snapshot, state, tables  # noqa: E402
 from lib import gh as ghmod  # noqa: E402
 from lib.branches import BranchError  # noqa: E402
 from lib.gh import GhError  # noqa: E402
 from lib.keys import KeysError  # noqa: E402
 from lib.tables import TablesError  # noqa: E402
 
-KNOWN_ERRORS = (intake.IntakeError, state.StateError, rulings.RulingError, config.ConfigError, GhError, TablesError, KeysError, BranchError)
+KNOWN_ERRORS = (intake.IntakeError, snapshot.SnapshotError, state.StateError, rulings.RulingError, config.ConfigError, GhError, TablesError, KeysError, BranchError)
 
 # Every verb of REQ 7.5. A verb in this list that no module has registered is "not built in this version".
 ALL_VERBS = [
@@ -393,5 +393,78 @@ def _intake(ctx: Ctx) -> Result:
 register("intake", _intake, 0, _intake_args, needs_run=False)
 
 
+# ---------------------------------------------------------------- snapshot verbs (wave 1)
+def _facts(ctx: Ctx) -> dict:
+    p = ctx.run.p("facts.json")
+    if not p.is_file():
+        raise state.StateError("E-ITER-RUN-NOT-FOUND", "the run has no facts.json (intake has not run)", 2)
+    return json.loads(p.read_text(encoding="utf-8"))
+
+
+def _no_snapshot() -> Result:
+    return Result("failed", 1, {"code": "E-ITER-SNAPSHOT-COUNT", "message": "no complete snapshot: run pull first"},
+                  errors=["E-ITER-SNAPSHOT-COUNT: no complete snapshot"])
+
+
+def _pull_args(p: argparse.ArgumentParser) -> None:
+    p.add_argument("--refresh", action="store_true", help="not built in this version")
+
+
+def _pull(ctx: Ctx) -> Result:
+    if ctx.args.refresh:
+        return Result("not-built", 2, {"message": "pull --refresh is not built in this version"})
+    cfg, facts = ctx.config(), _facts(ctx)
+    stamp = ctx.now.strftime("%Y%m%dT%H%M%SZ")
+    n = 1
+    while ctx.run.p("snapshot", stamp).exists():
+        n += 1
+        stamp = f"{ctx.now.strftime('%Y%m%dT%H%M%SZ')}-{n}"
+    try:
+        out = snapshot.pull(ghmod.Gh(cfg), cfg, facts, stamp)
+    except snapshot.SnapshotError as exc:  # the previous snapshot stays current; nothing was written
+        return Result("failed", 1, {"code": exc.code, "message": exc.message}, errors=[f"{exc.code}: {exc.message}"],
+                      extra={"count_agrees": False})
+    files = snapshot.write_pull(ctx.run, out)
+    return Result("ok", 0, {"stamp": stamp, "issues": len(out["keys"]), "pull_requests": sum(1 for k in out["known"] if k["kind"] == "pull-request"),
+                            "board_items": len(out["board"]), "count_agrees": "yes"}, outputs=files, extra={"count_agrees": True, "stamp": stamp})
+
+
+def _carryover(ctx: Ctx) -> Result:
+    cfg, facts = ctx.config(), _facts(ctx)
+    snap = snapshot.load_current(ctx.run)
+    if snap is None or not ctx.run.p("board.tsv").is_file():
+        return _no_snapshot()
+    if len(snap["board.json"]["items"]) != snap["board.json"]["total"]:
+        return Result("failed", 1, {"code": "E-ITER-SNAPSHOT-COUNT", "message": "the board read is incomplete"},
+                      errors=["E-ITER-SNAPSHOT-COUNT: the board read is incomplete"])
+    rows = snapshot.carryover_rows(ghmod.Gh(cfg), cfg, facts, snap, tables.read(ctx.run.p("board.tsv")))
+    tables.write(ctx.run.p("carryover.tsv"), rows)
+    return Result("ok", 0, {"count": len(rows), "from_closeout_note": sum(r["source"] == "closeout-note" for r in rows),
+                            "needs_status_note": sum(r["needs_status_note"] == "yes" for r in rows)}, outputs=["carryover.tsv"])
+
+
+def _ongoing(ctx: Ctx) -> Result:
+    cfg, facts = ctx.config(), _facts(ctx)
+    snap = snapshot.load_current(ctx.run)
+    if snap is None:
+        return _no_snapshot()
+    rows = snapshot.ongoing_rows(ghmod.Gh(cfg), cfg, facts, snap)
+    open_in_scope = sum(1 for k in snap["issues.json"] if any(r["in_scope"] and r["key"] == keymod_prefix(k) for r in cfg["repositories"]))
+    tables.write(ctx.run.p("ongoing.tsv"), rows)
+    if len(rows) != open_in_scope:
+        return Result("failed", 1, {"code": "E-ITER-SNAPSHOT-COUNT", "message": "ongoing rows differ from the open in-scope issues"},
+                      errors=["ongoing rows differ from the open in-scope issues"], outputs=["ongoing.tsv"])
+    return Result("ok", 0, {"count": len(rows), "picked_up": sum(r["picked_up"] == "picked-up" for r in rows)}, outputs=["ongoing.tsv"])
+
+
+def keymod_prefix(key: str) -> str:
+    return key.rsplit("-", 1)[0]
+
+
+register("pull", _pull, 1, _pull_args)
+register("carryover", _carryover, 1)
+register("ongoing", _ongoing, 1)
+
+
 if __name__ == "__main__":
     sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
index ccdcd4f80..7b3b3f188 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
@@ -130,8 +130,8 @@ class Gh:
         owners = [rest[i + 1] for i, a in enumerate(rest) if a == "--owner" and i + 1 < len(rest)]
         if owners != [self.org]:
             raise GhError("E-ITER-REPO-REFUSED", "a Project call must carry --owner <configured organization>", 4)
-        numbers = [a for a in rest[1:] if re.fullmatch(r"\d+", a)]
-        if numbers != [str(self.project)]:
+        # the Project number is the argument right after the subcommand; other numbers (`--limit 200`) are not it
+        if rest[1:2] != [str(self.project)]:
             raise GhError("E-ITER-REPO-REFUSED", "a Project call must name the configured Project number", 4)
 
     def _validate_api(self, rest: list[str]) -> None:
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py
index fd4ced0d3..12b79b63b 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py
@@ -220,9 +220,13 @@ def read_identity(g: ghmod.Gh, repo: str, default_branch: str) -> dict | None:
         return None
     head = g.api_json_optional(f"repos/{repo}/branches/{ref}") or {}
     commit = (head.get("commit") or {}).get("sha", "unknown")
-    parsed = branches.parse_identity_file(_decode(obj), commit)
+    text = _decode(obj)
+    parsed = branches.parse_identity_file(text, commit)
     parsed["ref"] = default_branch
     parsed["path"] = VOCAB["identity_file_path"]
+    pattern = json.loads(text).get("branch_issue_pattern")  # optional (DV5); the file's format is UNVERIFIED
+    if isinstance(pattern, str) and "{number}" in pattern:
+        parsed["branch_issue_pattern"] = pattern
     return parsed
 
 
@@ -338,7 +342,8 @@ def gather(g: ghmod.Gh, loaded: dict, rulings_rows: list, wanted_iteration: str
                              for m in (g.api_json(f"repos/{r['repo']}/milestones?state=open") or [])] for r in cfg["repositories"] if r["in_scope"]}
     for key, info in repos.items():
         daily = (roles.get(key) or {}).get("daily")
-        info["identity_file"] = ({k: identities[key][k] for k in ("ref", "commit", "path")} if identities.get(key) else None)
+        info["identity_file"] = ({k: identities[key][k] for k in ("ref", "commit", "path", "branch_issue_pattern") if k in identities[key]}
+                                 if identities.get(key) else None)
         info["roles"] = roles.get(key, {})
         info["daily_differs_from_default"] = bool(daily and daily["name"] != info["default_branch"])
         info.update(watch[key])
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py
new file mode 100644
index 000000000..ef5033b9b
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py
@@ -0,0 +1,343 @@
+"""Wave 1: the snapshot of GitHub and the two facts read from it (design section 5; REQ 7.5 `pull`, `carryover`, `ongoing`).
+
+`pull` reads every configured repository (open issues, and the pull requests that are open or merged since the ending iteration
+began) and the Project's items, counts again live, and only when the second count agrees writes `snapshot/<stamp>/` and the
+TSVs and then, last, `snapshot/current`. A failed or partial pull leaves the previous snapshot current. `carryover` and `ongoing`
+read the current snapshot; the comments of a carried-over issue and the branch names of a repository are read live. Every call
+is a read through `lib/gh.py`. No person, repository or branch name is typed here.
+"""
+from __future__ import annotations
+
+import json
+import re
+from datetime import date
+from pathlib import Path
+
+from . import gh as ghmod
+from . import keys as keymod
+from . import tables
+
+SKILL_BASE = Path(__file__).resolve().parents[2]
+with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
+    VOCAB = json.load(_fh)
+
+COUNT_QUERY = "query($owner:String!,$name:String!){repository(owner:$owner,name:$name){issues(states:OPEN){totalCount}}}"
+BOARD_QUERY = (
+    "query($org:String!,$number:Int!,$cursor:String){organization(login:$org){projectV2(number:$number){"
+    "items(first:100,after:$cursor){totalCount pageInfo{hasNextPage endCursor} nodes{id "
+    "content{__typename ... on Issue{number repository{nameWithOwner}} ... on PullRequest{number repository{nameWithOwner}}} "
+    "fieldValues(first:30){nodes{__typename "
+    "... on ProjectV2ItemFieldIterationValue{title field{... on ProjectV2FieldCommon{name}}} "
+    "... on ProjectV2ItemFieldSingleSelectValue{name field{... on ProjectV2FieldCommon{name}}} "
+    "... on ProjectV2ItemFieldTextValue{text field{... on ProjectV2FieldCommon{name}}} "
+    "... on ProjectV2ItemFieldNumberValue{number field{... on ProjectV2FieldCommon{name}}}}}}}}}}"
+)
+CLOSEOUT_MARKER = re.compile(r"<!--\s*sc:closeout\s+pr=(\d+)\s+verdict=([a-z_]+)\s*-->")
+CLOSEOUT_NOTE = re.compile(r"What remains:\n(.*?)\n\s*\nWhy:\s*(.*?)\n\s*\nThe issue stays open\.", re.DOTALL)
+CLOSING_WORDS = r"(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)"
+
+
+class SnapshotError(Exception):
+    def __init__(self, code: str, message: str, exit_code: int):
+        self.code = code
+        self.message = ghmod.scrub(message)
+        self.exit_code = exit_code
+        super().__init__(f"{code}: {self.message}")
+
+
+def cell(text) -> str:
+    """One TSV cell: line breaks and tabs become a single space."""
+    return re.sub(r"\s+", " ", "" if text is None else str(text)).strip()
+
+
+def _names(items, field: str) -> str:
+    return ",".join(sorted(str(i.get(field, "")) for i in items or [] if i.get(field)))
+
+
+# ---------------------------------------------------------------- the reads of a pull
+def read_open_issues(g: ghmod.Gh, repo: str) -> list[dict]:
+    rows = g.api_json(f"repos/{repo}/issues?state=open&per_page=100", paginate=True) or []
+    return sorted((i for i in rows if "pull_request" not in i), key=lambda i: i["number"])
+
+
+def read_pulls(g: ghmod.Gh, repo: str, since: date) -> list[dict]:
+    """Pull requests that are open, or merged on or after `since` (the day the ending iteration began)."""
+    rows = g.api_json(f"repos/{repo}/pulls?state=all&sort=updated&direction=desc&per_page=100", paginate=True) or []
+    keep = [p for p in rows if p.get("state") == "open" or (p.get("merged_at") and str(p["merged_at"])[:10] >= since.isoformat())]
+    return sorted(keep, key=lambda p: p["number"])
+
+
+def live_open_count(g: ghmod.Gh, repo: str) -> int:
+    owner, name = repo.split("/", 1)
+    data = g.graphql(COUNT_QUERY, owner=owner, name=name)
+    return int((((data.get("data") or {}).get("repository") or {}).get("issues") or {}).get("totalCount", -1))
+
+
+def read_board(g: ghmod.Gh, cfg: dict) -> tuple[list[dict], int]:
+    """(items, the Project's own item count). Pages until none is left; there is no limit ceiling."""
+    items: list[dict] = []
+    total = 0
+    cursor = None
+    while True:
+        variables = {"org": cfg["organization"], "number": cfg["project_number"]}
+        if cursor:
+            variables["cursor"] = cursor
+        data = g.graphql(BOARD_QUERY, **variables)
+        block = (((data.get("data") or {}).get("organization") or {}).get("projectV2") or {}).get("items") or {}
+        total = int(block.get("totalCount", 0))
+        items.extend(block.get("nodes") or [])
+        page = block.get("pageInfo") or {}
+        if not page.get("hasNextPage"):
+            return items, total
+        cursor = page.get("endCursor")
+
+
+def read_blocked_by(g: ghmod.Gh, repo: str, number: int) -> list[dict] | None:
+    """The blockers of one issue, or None when GitHub refuses the read: that is `unknown`, never no blocker."""
+    try:
+        got = g.api_json_optional(f"repos/{repo}/issues/{int(number)}/dependencies/blocked_by")
+    except ghmod.GhError:
+        return None
+    return got if isinstance(got, list) else None
+
+
+# ---------------------------------------------------------------- pull
+def parent_key(issue: dict, repo_keys: dict) -> str:
+    """The key of an issue's parent, from the `parent_issue_url` of its payload, when that repository is configured."""
+    m = re.search(r"/repos/([^/]+/[^/]+)/issues/(\d+)$", str(issue.get("parent_issue_url") or ""))
+    if m and m.group(1).lower() in repo_keys:
+        return keymod.format_key(repo_keys[m.group(1).lower()], int(m.group(2)))
+    return ""
+
+
+def board_rows(items: list[dict], cfg: dict, repo_keys: dict) -> tuple[dict, list[dict]]:
+    """({key: board row}, field value rows). Only issues of configured repositories are kept; iteration and status are the
+    Project's own values, size the one single-select field the vocabulary names."""
+    release = cfg.get("release") or {}
+    status_field = release.get("status_field", "")
+    size_field = VOCAB["board_size_field"]
+    by_key: dict = {}
+    fields: list[dict] = []
+    for it in items:
+        content = it.get("content") or {}
+        if content.get("__typename") != "Issue":
+            continue
+        repo = ((content.get("repository") or {}).get("nameWithOwner") or "").lower()
+        if repo not in repo_keys:
+            continue
+        key = keymod.format_key(repo_keys[repo], int(content["number"]))
+        row = {"key": key, "item_id": it.get("id", ""), "iteration": "", "status": "", "size": ""}
+        for fv in (it.get("fieldValues") or {}).get("nodes") or []:
+            name = ((fv or {}).get("field") or {}).get("name")
+            if not name:
+                continue
+            kind = fv.get("__typename", "")
+            if kind.endswith("IterationValue"):
+                row["iteration"] = fv.get("title", "")
+                continue
+            value = fv.get("name") if kind.endswith("SingleSelectValue") else fv.get("text") if kind.endswith("TextValue") else fv.get("number")
+            if value is None:
+                continue
+            if name == status_field:
+                row["status"] = str(value)
+            if name == size_field:
+                row["size"] = str(value)
+            fields.append({"key": key, "field": cell(name), "value": cell(value)})
+        by_key[key] = row
+    return by_key, fields
+
+
+def pull(g: ghmod.Gh, cfg: dict, facts: dict, stamp: str) -> dict:
+    """Everything one pull reads, checked by a second live count. Raises SnapshotError (exit 1) when the count still differs
+    after one re-pull; nothing is written by this function."""
+    since = date.fromisoformat((facts.get("ending_iteration") or facts["iteration"])["start"])
+    repo_keys = {r["repo"].lower(): r["key"] for r in cfg["repositories"]}
+    last: list[str] = []
+    for _attempt in (1, 2):
+        data: dict = {}
+        for r in cfg["repositories"]:
+            data[r["key"]] = {"issues": read_open_issues(g, r["repo"]), "pulls": read_pulls(g, r["repo"], since)}
+        items, board_total = read_board(g, cfg)
+        last = []
+        for r in cfg["repositories"]:
+            live = live_open_count(g, r["repo"])
+            if live != len(data[r["key"]]["issues"]):
+                last.append(f"{r['key']}: snapshot {len(data[r['key']]['issues'])}, live {live}")
+        if len(items) != board_total:
+            last.append(f"board: read {len(items)}, Project says {board_total}")
+        if not last:
+            break
+    else:
+        raise SnapshotError("E-ITER-SNAPSHOT-COUNT", "the second live count differs from the snapshot after one re-pull (" + "; ".join(last) + ")", 1)
+    board, fields = board_rows(items, cfg, repo_keys)
+    blocked, parents, known, issues_json = [], [], [], {}
+    keys_rows, issue_rows = [], []
+    for r in cfg["repositories"]:
+        node_id = facts["repositories"][r["key"]]["node_id"]
+        for issue in data[r["key"]]["issues"]:
+            key = keymod.format_key(r["key"], issue["number"])
+            b = board.get(key, {})
+            assignees = _names(issue.get("assignees"), "login")
+            issues_json[key] = issue
+            keys_rows.append({"key": key, "repo": r["repo"], "repo_node_id": node_id, "number": issue["number"], "issue_node_id": issue.get("node_id", ""),
+                              "state": "open", "title": cell(issue.get("title")), "assignees": assignees, "board_item_id": b.get("item_id", ""),
+                              "iteration": b.get("iteration", "")})
+            parent = parent_key(issue, repo_keys)
+            issue_rows.append({"key": key, "title": cell(issue.get("title")), "state": "open", "labels": _names(issue.get("labels"), "name"),
+                               "assignees": assignees, "issue_type": cell((issue.get("type") or {}).get("name")),
+                               "milestone": cell((issue.get("milestone") or {}).get("title")), "parent": parent,
+                               "created_at": issue.get("created_at", ""), "updated_at": issue.get("updated_at", "")})
+            if parent:
+                parents.append({"child": key, "parent": parent})
+            known.append({"key": key, "kind": "issue", "state": "open"})
+            if r["in_scope"]:
+                got = read_blocked_by(g, r["repo"], issue["number"])
+                if got is None:
+                    blocked.append({"key": key, "blocker": "", "blocker_state": "unknown"})
+                for blk in got or []:
+                    brepo = str((blk.get("repository") or {}).get("full_name") or r["repo"]).lower()
+                    bkey = keymod.format_key(repo_keys[brepo], int(blk["number"])) if brepo in repo_keys else f"{brepo}#{blk['number']}"
+                    blocked.append({"key": key, "blocker": bkey, "blocker_state": "closed" if blk.get("state") == "closed" else "open"})
+        for pr in data[r["key"]]["pulls"]:
+            known.append({"key": keymod.format_key(r["key"], pr["number"]), "kind": "pull-request",
+                          "state": "merged" if pr.get("merged_at") else pr.get("state", "open")})
+    repos_list = [{"key": r["key"], "repo": r["repo"], "node_id": facts["repositories"][r["key"]]["node_id"]} for r in cfg["repositories"]]
+    keymod.KeyTable(repos_list, keys_rows)  # refuses a duplicate or a key that disagrees with its repository
+    return {
+        "stamp": stamp, "keys": keys_rows, "issues": issue_rows, "board": sorted(board.values(), key=lambda b: b["key"]),
+        "fields": fields, "parents": parents, "blocked_by": blocked, "known": known,
+        "json": {"issues.json": issues_json, "pulls.json": {k: v["pulls"] for k, v in data.items()},
+                 "board.json": {"items": items, "total": board_total}, "counts.json": {k: len(v["issues"]) for k, v in data.items()}},
+    }
+
+
+def write_pull(run, out: dict) -> list[str]:
+    """Write the new snapshot folder and the TSVs, then `snapshot/current` last. Returns the run-relative files written."""
+    snap = run.p("snapshot", out["stamp"])
+    snap.mkdir(parents=True)
+    for name, body in out["json"].items():
+        (snap / name).write_text(json.dumps(body, indent=1, sort_keys=True) + "\n", encoding="utf-8")
+    files = {"keys.tsv": out["keys"], "issues.tsv": out["issues"], "board.tsv": out["board"], "fields.tsv": out["fields"],
+             "parents.tsv": out["parents"], "blocked-by.tsv": out["blocked_by"], "known.tsv": out["known"]}
+    for name, rows in files.items():
+        tables.write(run.p(name), rows)
+    run.p("snapshot", "current").write_text(out["stamp"] + "\n", encoding="utf-8")
+    return list(files) + ["snapshot/current"]
+
+
+def load_current(run) -> dict | None:
+    """The current snapshot's JSON files by name, or None when no pull has finished."""
+    cur = run.p("snapshot", "current")
+    if not cur.is_file():
+        return None
+    stamp = cur.read_text(encoding="utf-8").strip()
+    base = run.p("snapshot", stamp)
+    return {"stamp": stamp, **{n: json.loads((base / n).read_text(encoding="utf-8")) for n in ("issues.json", "pulls.json", "board.json")}}
+
+
+# ---------------------------------------------------------------- pull requests that name an issue
+def pr_link(pr: dict, repo: str, number: int, pattern: str | None) -> str | None:
+    """`closes` when the pull request's title or body closes the issue by a closing word, `names` when either text or its head
+    branch names it, else None. The number match is exact: 12 never matches 123."""
+    text = f"{pr.get('title') or ''}\n{pr.get('body') or ''}"
+    refs = rf"(?:#|{re.escape(repo)}#)"
+    if re.search(rf"(?i)\b{CLOSING_WORDS}:?\s+{refs}{number}(?!\d)", text):
+        return "closes"
+    if re.search(rf"(?<![\w/]){refs}{number}(?!\d)", text, re.IGNORECASE):
+        return "names"
+    if pattern and branch_matches((pr.get("head") or {}).get("ref", ""), pattern, number):
+        return "names"
+    return None
+
+
+def branch_matches(name: str, pattern: str, number: int) -> bool:
+    """A branch name that holds the pattern with the issue number put in, followed by `-` or the end of the name."""
+    pre, _, post = pattern.partition("{number}")
+    return re.search(re.escape(pre) + str(int(number)) + re.escape(post) + r"(?:-|$)", name) is not None
+
+
+def branch_pattern(cfg: dict, facts: dict, key: str) -> str | None:
+    """The repository identity file's pattern when it holds one, else the config's, else none (no branch name is read)."""
+    ident = (facts["repositories"].get(key) or {}).get("identity_file") or {}
+    pat = ident.get("branch_issue_pattern") or cfg.get("branch_issue_pattern")
+    return pat if isinstance(pat, str) and "{number}" in pat else None
+
+
+def read_branches(g: ghmod.Gh, repo: str) -> list[str]:
+    rows = g.api_json(f"repos/{repo}/branches?per_page=100", paginate=True) or []
+    return sorted(b["name"] for b in rows if b.get("name"))
+
+
+# ---------------------------------------------------------------- ongoing
+def ongoing_rows(g: ghmod.Gh, cfg: dict, facts: dict, snap: dict) -> list[dict]:
+    """One row per open issue of an in-scope repository: assignees, closing and naming pull requests, matching remote branches,
+    `picked-up` or `none`, and the evidence. Branch names are read only for a repository that has a pattern."""
+    rows = []
+    for r in cfg["repositories"]:
+        if not r["in_scope"]:
+            continue
+        pattern = branch_pattern(cfg, facts, r["key"])
+        branches = read_branches(g, r["repo"]) if pattern else []
+        pulls = snap["pulls.json"].get(r["key"], [])
+        for key, issue in sorted(snap["issues.json"].items(), key=lambda kv: kv[1]["number"]):
+            if keymod.parse_key(key)[0] != r["key"]:
+                continue
+            n = issue["number"]
+            links = [(pr["number"], pr_link(pr, r["repo"], n, pattern)) for pr in pulls]
+            closing = [str(num) for num, kind in links if kind == "closes"]
+            naming = [str(num) for num, kind in links if kind == "names"]
+            hit = [b for b in branches if branch_matches(b, pattern, n)] if pattern else []
+            assignees = _names(issue.get("assignees"), "login")
+            evidence = [w for w, present in (("assignee", assignees), ("pull-request", closing or naming), ("branch", hit)) if present]
+            rows.append({"key": key, "state": "open", "assignees": assignees,
+                         "pull_requests": ",".join([f"closes:{x}" for x in closing] + [f"names:{x}" for x in naming]),
+                         "branches": ",".join(hit), "picked_up": "picked-up" if evidence else "none", "evidence": "+".join(evidence)})
+    return rows
+
+
+# ---------------------------------------------------------------- carryover
+def closeout_note(comments: list[dict]) -> tuple[str, str] | None:
+    """(remaining, why) of the latest `/sc:closeout` not-done note among the comments, or None. A marker that names another
+    verdict is not a not-done note."""
+    hit = None
+    for c in comments:
+        body = str(c.get("body") or "")
+        m = CLOSEOUT_MARKER.search(body)
+        if not m or m.group(2) != "not_done":
+            continue
+        note = CLOSEOUT_NOTE.search(body)
+        if note:
+            hit = (note.group(1), note.group(2))
+    if hit is None:
+        return None
+    items = [re.sub(r"^\s*(?:[-*]|\d+[.)])\s+", "", ln).strip() for ln in hit[0].split("\n")]
+    return " | ".join(i for i in items if i), cell(hit[1])
+
+
+def carryover_rows(g: ghmod.Gh, cfg: dict, facts: dict, snap: dict, board_rows_: list[dict]) -> list[dict]:
+    """The open issues of the ending iteration and what each still needs. An issue with a not-done note gets its remaining list
+    and reason copied and `needs status note: no`; any other needs one. Merged code means a route is needed."""
+    ending = facts.get("ending_iteration")
+    if not ending:
+        return []
+    repo_of = {r["key"]: r for r in cfg["repositories"] if r["in_scope"]}
+    rows = []
+    for b in sorted(board_rows_, key=lambda x: (keymod.parse_key(x["key"])[0], keymod.parse_key(x["key"])[1])):
+        key = b["key"]
+        prefix = keymod.parse_key(key)[0]
+        if b["iteration"] != ending["title"] or key not in snap["issues.json"] or prefix not in repo_of:
+            continue
+        r, issue = repo_of[prefix], snap["issues.json"][key]
+        n = issue["number"]
+        pattern = branch_pattern(cfg, facts, prefix)
+        mine = [pr for pr in snap["pulls.json"].get(prefix, []) if pr_link(pr, r["repo"], n, pattern)]
+        open_pr = [str(p["number"]) for p in mine if p.get("state") == "open"]
+        merged = [p for p in mine if p.get("merged_at")]
+        comments = g.api_json(f"repos/{r['repo']}/issues/{n}/comments?per_page=100", paginate=True) or []
+        note = closeout_note(comments)
+        rows.append({"key": key, "iteration": ending["title"], "assignees": _names(issue.get("assignees"), "login"),
+                     "open_pr": ",".join(open_pr), "merged_pr": ",".join(str(p["number"]) for p in merged),
+                     "merged_branch": ",".join(sorted({cell((p.get("base") or {}).get("ref")) for p in merged} - {""})),
+                     "needs_status_note": "no" if note else "yes", "needs_route": "yes" if merged else "no",
+                     "remaining": note[0] if note else "", "why": note[1] if note else "", "source": "closeout-note" if note else "none"})
+    return rows
diff --git a/tests/skills/iteration_plan/snapworld.py b/tests/skills/iteration_plan/snapworld.py
new file mode 100644
index 000000000..141a9e81c
--- /dev/null
+++ b/tests/skills/iteration_plan/snapworld.py
@@ -0,0 +1,118 @@
+"""A scripted GitHub for the snapshot verbs, and a run folder built straight from fixtures (no intake)."""
+import copy
+import json
+import re
+import sys
+from datetime import datetime, timezone
+from pathlib import Path
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+sys.path.insert(0, str(SKILL / "scripts"))
+from lib import gh, state  # noqa: E402
+
+SAMPLE = json.loads((Path(__file__).parent / "fixtures" / "team-sample.json").read_text())
+NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
+ENDING = {"title": "Iteration 3", "start": "2026-11-30"}
+
+
+def issue(number, assignees=(), title=None, parent=None):
+    return {"number": number, "node_id": f"I_{number}", "title": title or f"Issue {number}", "state": "open",
+            "labels": [{"name": "bug"}], "assignees": [{"login": a} for a in assignees], "body": f"body of {number}",
+            "created_at": "2026-11-01T00:00:00Z", "updated_at": "2026-12-01T00:00:00Z", "milestone": None,
+            "parent_issue_url": f"https://api.github.com/repos/{parent}" if parent else None}
+
+
+BASE = SAMPLE["repositories"][0]["branches"]["daily"]   # a branch value of the fixture config, never typed again
+HEAD = BASE + "-topic"
+
+
+def pr(number, title="", body="", head=HEAD, base=BASE, merged=False, state_="open"):
+    return {"number": number, "title": title, "body": body, "state": "closed" if merged else state_,
+            "merged_at": "2026-12-05T10:00:00Z" if merged else None, "head": {"ref": head}, "base": {"ref": base}}
+
+
+def item(number, repo, iteration, extra=()):
+    nodes = [{"__typename": "ProjectV2ItemFieldIterationValue", "title": iteration, "field": {"name": "Iteration"}}, *extra]
+    return {"id": f"PVTI_{repo}_{number}", "content": {"__typename": "Issue", "number": number, "repository": {"nameWithOwner": repo}},
+            "fieldValues": {"nodes": nodes}}
+
+
+def single(field, value):
+    return {"__typename": "ProjectV2ItemFieldSingleSelectValue", "name": value, "field": {"name": field}}
+
+
+class World:
+    """Answers by what the call is. `issues`, `pulls`, `comments`, `branches` map a repository (or issue) to its payload; `counts`
+    gives the live open-issue count per repository name, a list is consumed one answer per call (the last repeats)."""
+
+    def __init__(self):
+        self.calls = []
+        self.issues = {"sample-org/web": [], "sample-org/docs": []}
+        self.pulls = {"sample-org/web": [], "sample-org/docs": []}
+        self.comments = {}
+        self.branches = {"sample-org/web": [], "sample-org/docs": []}
+        self.blocked = {}       # (repo, number) -> list, or None for a refused read
+        self.board = []
+        self.board_total = None
+        self.counts = {}        # name -> int or [int, ...]
+
+    def _count(self, name):
+        v = self.counts.get(name)
+        if v is None:
+            return len(self.issues[f"sample-org/{name}"])
+        if isinstance(v, list):
+            out = v[0]
+            if len(v) > 1:
+                v.pop(0)
+            return out
+        return v
+
+    def run(self, args):
+        self.calls.append(list(args))
+        text = " ".join(args)
+        if "graphql" in args:
+            if "issues(states:OPEN)" in text:
+                name = re.search(r"name=(\S+)", text).group(1)
+                return gh.Result(0, json.dumps({"data": {"repository": {"issues": {"totalCount": self._count(name)}}}}))
+            total = self.board_total if self.board_total is not None else len(self.board)
+            return gh.Result(0, json.dumps({"data": {"organization": {"projectV2": {"items": {
+                "totalCount": total, "pageInfo": {"hasNextPage": False, "endCursor": None}, "nodes": self.board}}}}}))
+        path = next(a for a in args[1:] if not a.startswith("-"))
+        paged = "--paginate" in args
+        m = re.match(r"repos/([^/]+/[^/?]+)/(issues|pulls|branches)\?", path)
+        if m and paged:
+            repo, kind = m.groups()
+            data = {"issues": self.issues, "pulls": self.pulls, "branches": self.branches}[kind][repo]
+            payload = [{"name": b} for b in data] if kind == "branches" else copy.deepcopy(data)
+            if kind == "issues":  # the issues endpoint also lists pull requests; they must be dropped
+                payload += [{"number": 900, "title": "a pull request listed as an issue", "pull_request": {}}]
+            return gh.Result(0, json.dumps([payload]))
+        m = re.match(r"repos/([^/]+/[^/?]+)/issues/(\d+)/comments\?", path)
+        if m and paged:
+            return gh.Result(0, json.dumps([self.comments.get((m.group(1), int(m.group(2))), [])]))
+        m = re.match(r"repos/([^/]+/[^/?]+)/issues/(\d+)/dependencies/blocked_by$", path)
+        if m:
+            got = self.blocked.get((m.group(1), int(m.group(2))), [])
+            return gh.Result(0, json.dumps(got)) if got is not None else gh.Result(1, "", "gh: Forbidden (HTTP 403)")
+        return gh.Result(1, "", f"fake: no answer for {path}")
+
+    def branch_calls(self):
+        return [c for c in self.calls if any("/branches" in a for a in c)]
+
+
+def make_run(tmp_path, world, monkeypatch, config_edit=None, identity_pattern=None):
+    """A run folder with a config copy and facts.json as intake leaves them, and a gh that reads `world`."""
+    raw = copy.deepcopy(SAMPLE)
+    if config_edit:
+        config_edit(raw)
+    run = state.create_run(tmp_path / "runs", "Iteration 4", NOW, "s1")
+    run.p("config.lock.json").write_text(json.dumps(raw))
+    ident = {"ref": "x", "commit": "c", "path": "p", "branch_issue_pattern": identity_pattern} if identity_pattern else None
+    facts = {"repositories": {"WEB": {"node_id": "R_web", "identity_file": ident}, "DOCS": {"node_id": "R_docs", "identity_file": None}},
+             "iteration": {"title": "Iteration 4", "start": "2026-12-14"}, "ending_iteration": ENDING}
+    run.p("facts.json").write_text(json.dumps(facts))
+    monkeypatch.setattr(gh, "default_transport", lambda: world)
+    real = gh.Gh
+    monkeypatch.setattr("iterplan.ghmod.Gh", lambda cfg: real(cfg, sleep=lambda s: None))
+    monkeypatch.setattr(state, "utc_now", lambda: NOW)
+    return run
diff --git a/tests/skills/iteration_plan/test_gh.py b/tests/skills/iteration_plan/test_gh.py
index 492d06473..d811b338d 100644
--- a/tests/skills/iteration_plan/test_gh.py
+++ b/tests/skills/iteration_plan/test_gh.py
@@ -54,6 +54,9 @@ def test_project_calls_carry_the_configured_organization_and_number(team_config,
     g = make(team_config, fake_gh)
     g.validate(["project", "item-list", "3", "--owner", "sample-org", "--format", "json"])
     g.validate(["project", "field-list", "3", "--owner", "sample-org"])
+    g.validate(["project", "item-list", "3", "--owner", "sample-org", "--limit", "200"])   # another number is not the Project number
+    refused(g, ["project", "item-list", "--owner", "sample-org", "--limit", "3"])           # the number must follow the subcommand
+    refused(g, ["project", "item-list", "200", "--owner", "sample-org", "--limit", "3"])
     refused(g, ["project", "item-list", "3", "--owner", "other-org"])
     refused(g, ["project", "item-list", "4", "--owner", "sample-org"])
     refused(g, ["project", "item-list", "3"])
diff --git a/tests/skills/iteration_plan/test_intake.py b/tests/skills/iteration_plan/test_intake.py
index 294e92309..a9b90148d 100644
--- a/tests/skills/iteration_plan/test_intake.py
+++ b/tests/skills/iteration_plan/test_intake.py
@@ -275,7 +275,7 @@ def test_an_unresolved_branch_role_waits_and_a_ruling_lets_the_same_run_continue
 
 
 def test_an_identity_file_resolves_roles_and_refuses_a_config_map(world, engine, tmp_path, capsys):
-    ident = json.dumps({"branch_roles": {"daily": "develop", "release": "trunk"}})
+    ident = json.dumps({"branch_roles": {"daily": "develop", "release": "trunk"}, "branch_issue_pattern": "wk{number}"})
     world.answers[f"repos/sample-org/web/contents/{IDENT}?ref=main"] = gh.Result(0, b64(ident))
     world.answers["repos/sample-org/web/branches/main"] = gh.Result(0, json.dumps({"commit": {"sha": "c0ffee"}}))
     code, line, _ = intake(capsys, tmp_path)
@@ -284,6 +284,7 @@ def test_an_identity_file_resolves_roles_and_refuses_a_config_map(world, engine,
     assert code == 0
     roles = json.loads(state.open_run(runs(tmp_path)[0]).p("facts.json").read_text())["repositories"]["WEB"]
     assert roles["roles"]["daily"]["source"] == "identity-file@c0ffee" and roles["identity_file"]["ref"] == "main"
+    assert roles["identity_file"]["branch_issue_pattern"] == "wk{number}"      # read for `ongoing`; absent when the file has none
 
 
 # ---------------------------------------------------------------- watcher facts and the approver rule
diff --git a/tests/skills/iteration_plan/test_ongoing_live.py b/tests/skills/iteration_plan/test_ongoing_live.py
new file mode 100644
index 000000000..c9e99916f
--- /dev/null
+++ b/tests/skills/iteration_plan/test_ongoing_live.py
@@ -0,0 +1,88 @@
+"""ongoing (wave 1, and inside `live`): exact issue-number matching of branches and pull requests, and no branch read without a pattern.
+
+Every branch string here is built from the fixture config's pattern (or the fixture identity file's), never typed."""
+import iterplan  # noqa: E402
+import pytest
+from lib import snapshot, state, tables  # noqa: E402
+
+from .snapworld import World, issue, item, make_run, pr  # noqa: E402
+
+PATTERN = "wk{number}"                      # a fixture value in the config, the only place a pattern is written
+OTHER_PATTERN = "task{number}"              # a fixture value in the fixture identity file
+
+
+def with_pattern(raw):
+    raw["branch_issue_pattern"] = PATTERN
+
+
+@pytest.fixture
+def world():
+    w = World()
+    w.issues["sample-org/web"] = [issue(12, ["lou-sample"]), issue(123), issue(13)]
+    w.issues["sample-org/docs"] = [issue(5)]
+    w.board = [item(12, "sample-org/web", "Iteration 3"), item(123, "sample-org/web", "Iteration 3"), item(13, "sample-org/web", "Iteration 3"),
+               item(5, "sample-org/docs", "Iteration 3")]
+    return w
+
+
+def run_ongoing(capsys, run):
+    for verb in ("pull", "ongoing"):
+        code = iterplan.main([verb, "--run", str(run.path), "--session", "s1"])
+        out = capsys.readouterr().out
+        assert code == 0, out
+    return {r["key"]: r for r in tables.read(run.p("ongoing.tsv"))}
+
+
+def test_issue_12_does_not_match_a_branch_built_for_123_and_matches_one_built_for_12(world, tmp_path, monkeypatch, capsys):
+    world.branches["sample-org/web"] = [PATTERN.format(number=123) + "-fix", PATTERN.format(number=12) + "-fix", PATTERN.format(number=13)]
+    run = make_run(tmp_path, world, monkeypatch, with_pattern)
+    rows = run_ongoing(capsys, run)
+    assert rows["WEB-12"]["branches"] == PATTERN.format(number=12) + "-fix" and rows["WEB-12"]["picked_up"] == "picked-up"
+    assert rows["WEB-123"]["branches"] == PATTERN.format(number=123) + "-fix"
+    assert rows["WEB-13"]["branches"] == PATTERN.format(number=13)                      # the end of the name also closes the number
+    assert "branch" in rows["WEB-12"]["evidence"]
+
+
+def test_the_matcher_is_exact_on_the_number_and_needs_a_dash_or_the_end(world):
+    m = snapshot.branch_matches
+    p = PATTERN
+    assert m(p.format(number=12), p, 12) and m(p.format(number=12) + "-x", p, 12) and m("a/" + p.format(number=12) + "-x", p, 12)
+    assert not m(p.format(number=123), p, 12) and not m(p.format(number=123) + "-x", p, 12) and not m(p.format(number=12) + "x", p, 12)
+    assert not m(p.format(number=2), p, 12) and not m(p.format(number=12), p, 2)
+
+
+def test_with_no_pattern_no_branch_is_read(world, tmp_path, monkeypatch, capsys):
+    world.branches["sample-org/web"] = [PATTERN.format(number=12), PATTERN.format(number=12) + "-fix"]
+    run = make_run(tmp_path, world, monkeypatch)
+    rows = run_ongoing(capsys, run)
+    assert world.branch_calls() == [] and all(r["branches"] == "" for r in rows.values())
+    assert rows["WEB-12"]["picked_up"] == "picked-up" and rows["WEB-12"]["evidence"] == "assignee"   # the assignee alone
+    assert rows["WEB-13"]["picked_up"] == "none" and rows["WEB-13"]["evidence"] == ""
+
+
+def test_the_identity_file_pattern_is_used_instead_of_the_config_one(world, tmp_path, monkeypatch, capsys):
+    world.branches["sample-org/web"] = [PATTERN.format(number=12), OTHER_PATTERN.format(number=13) + "-y"]
+    run = make_run(tmp_path, world, monkeypatch, with_pattern, identity_pattern=OTHER_PATTERN)
+    rows = run_ongoing(capsys, run)
+    assert rows["WEB-12"]["branches"] == "" and rows["WEB-13"]["branches"] == OTHER_PATTERN.format(number=13) + "-y"
+
+
+def test_pull_requests_name_or_close_an_issue_by_exact_number_or_head_branch(world, tmp_path, monkeypatch, capsys):
+    world.pulls["sample-org/web"] = [
+        pr(40, "Fix", "Closes #12"), pr(41, "Mentions #123 only", ""), pr(42, "see #13 for context", ""),
+        pr(43, "Topic", "no number at all", head=PATTERN.format(number=13) + "-topic"), pr(44, "Cross", "fixes sample-org/web#123")]
+    world.branches["sample-org/web"] = []
+    run = make_run(tmp_path, world, monkeypatch, with_pattern)
+    rows = run_ongoing(capsys, run)
+    assert rows["WEB-12"]["pull_requests"] == "closes:40"                                 # 41 names 123, never 12
+    assert rows["WEB-123"]["pull_requests"] == "closes:44,names:41"
+    assert rows["WEB-13"]["pull_requests"] == "names:42,names:43"
+    assert "pull-request" in rows["WEB-13"]["evidence"] and rows["WEB-13"]["picked_up"] == "picked-up"
+
+
+def test_rows_equal_the_open_in_scope_issues_with_the_fixed_columns(world, tmp_path, monkeypatch, capsys):
+    run = make_run(tmp_path, world, monkeypatch)
+    rows = run_ongoing(capsys, run)
+    assert set(rows) == {"WEB-12", "WEB-123", "WEB-13"}                                   # DOCS is out of scope
+    assert all(list(r) == tables.schema("ongoing.tsv")["columns"] for r in rows.values())
+    assert state.latest(run, "ongoing", 1)["status"] == "ok"
diff --git a/tests/skills/iteration_plan/test_pull_and_refresh.py b/tests/skills/iteration_plan/test_pull_and_refresh.py
new file mode 100644
index 000000000..5d3398430
--- /dev/null
+++ b/tests/skills/iteration_plan/test_pull_and_refresh.py
@@ -0,0 +1,165 @@
+"""pull and carryover (wave 1): snapshot counts, the current-snapshot rule, and the carry-over read of /sc:closeout's note."""
+import json
+from datetime import timedelta
+from pathlib import Path
+
+import iterplan  # noqa: E402
+import pytest
+from lib import state, tables  # noqa: E402
+
+from .snapworld import BASE, NOW, SAMPLE, World, issue, item, make_run, pr, single  # noqa: E402
+
+NOTE_TEMPLATE = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-closeout-protocol" / "templates" / "not-done-note.md"
+
+
+def closeout_comment(pr_number, verdict, remaining="- first thing\n- second thing", why="the migration is not written"):
+    """A comment built from the real closeout template, with the verdict of the marker replaced when it is not `not_done`."""
+    text = NOTE_TEMPLATE.read_text()
+    text = text.split("-->\n", 1)[1]  # drop the template's own slot comment
+    for slot, value in (("{{REPO}}", "sample-org/web"), ("{{PR}}", str(pr_number)), ("{{DATE}}", "2026-12-05"), ("{{NAME}}", "A Person"),
+                        ("{{COMMIT}}", "abc123"), ("{{REMAINING}}", remaining), ("{{REASON}}", why)):
+        text = text.replace(slot, value)
+    return {"body": text.replace("verdict=not_done", f"verdict={verdict}")}
+
+
+@pytest.fixture
+def world():
+    w = World()
+    w.issues["sample-org/web"] = [issue(12, ["lou-sample"]), issue(13), issue(14, parent="sample-org/web/issues/12")]
+    w.issues["sample-org/docs"] = [issue(5)]
+    w.pulls["sample-org/web"] = [pr(40, "Work on #12", "Closes #12", merged=True, base=BASE)]
+    w.board = [item(12, "sample-org/web", "Iteration 3", [single("Size", "M"), single("Status", "Ready")]),
+               item(13, "sample-org/web", "Iteration 3"), item(14, "sample-org/web", "Iteration 3"),
+               item(5, "sample-org/docs", "Iteration 4"), item(99, "other-org/elsewhere", "Iteration 3")]
+    return w
+
+
+def drive(capsys, run, *argv):
+    code = iterplan.main([*argv, "--run", str(run.path), "--session", "s1"])
+    out = capsys.readouterr().out
+    lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
+    assert len(lines) == 1, out
+    return code, lines[0]
+
+
+# ---------------------------------------------------------------- pull
+def test_a_pull_writes_the_snapshot_and_the_tables_and_current_last(world, tmp_path, monkeypatch, capsys):
+    run = make_run(tmp_path, world, monkeypatch)
+    world.blocked[("sample-org/web", 13)] = None      # a refused read is unknown, never no blocker
+    world.blocked[("sample-org/web", 14)] = [{"number": 12, "state": "open", "repository": {"full_name": "sample-org/web"}}]
+    code, line = drive(capsys, run, "pull")
+    assert code == 0 and "count_agrees=yes" in line
+    stamp = run.p("snapshot", "current").read_text().strip()
+    assert stamp == "20261212T060000Z" and run.p("snapshot", stamp, "issues.json").is_file()
+    keys = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
+    assert set(keys) == {"WEB-12", "WEB-13", "WEB-14", "DOCS-5"}                       # the pull request listed as an issue is dropped
+    assert keys["WEB-12"]["assignees"] == "lou-sample" and keys["WEB-12"]["iteration"] == "Iteration 3" and keys["WEB-12"]["repo_node_id"] == "R_web"
+    board = {r["key"]: r for r in tables.read(run.p("board.tsv"))}
+    assert board["WEB-12"]["size"] == "M" and "WEB-99" not in board and len(board) == 4        # an unconfigured repository's item is ignored
+    assert {(r["field"], r["value"]) for r in tables.read(run.p("fields.tsv")) if r["key"] == "WEB-12"} == {("Size", "M"), ("Status", "Ready")}
+    assert tables.read(run.p("parents.tsv")) == [{"child": "WEB-14", "parent": "WEB-12"}]
+    blocked = {(r["key"], r["blocker"], r["blocker_state"]) for r in tables.read(run.p("blocked-by.tsv"))}
+    assert blocked == {("WEB-13", "", "unknown"), ("WEB-14", "WEB-12", "open")}              # DOCS is out of scope: no blocker read
+    assert not any("sample-org/docs/issues/5/dependencies" in " ".join(c) for c in world.calls)
+    known = {(r["key"], r["kind"], r["state"]) for r in tables.read(run.p("known.tsv"))}
+    assert ("WEB-40", "pull-request", "merged") in known and ("WEB-12", "issue", "open") in known
+    assert state.latest(run, "pull", 1)["extra"]["count_agrees"] is True
+
+
+def test_a_second_count_that_differs_fails_with_snapshot_count_and_keeps_the_old_snapshot(world, tmp_path, monkeypatch, capsys):
+    run = make_run(tmp_path, world, monkeypatch)
+    assert drive(capsys, run, "pull")[0] == 0
+    first = run.p("snapshot", "current").read_text()
+    keys_before = run.p("keys.tsv").read_bytes()
+    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(seconds=5))
+    world.counts["web"] = 7                           # 42 issues appeared in an hour
+    code, line = drive(capsys, run, "pull")
+    assert code == 1 and "E-ITER-SNAPSHOT-COUNT" in line and "WEB: snapshot 3, live 7" in line
+    assert run.p("snapshot", "current").read_text() == first and run.p("keys.tsv").read_bytes() == keys_before
+    assert len(list(run.p("snapshot").iterdir())) == 2   # the first snapshot folder and `current`: the failed pull wrote none
+    rec = state.latest(run, "pull")
+    assert rec["status"] == "failed" and rec["extra"]["count_agrees"] is False
+
+
+def test_one_re_pull_is_allowed_before_the_count_fails(world, tmp_path, monkeypatch, capsys):
+    run = make_run(tmp_path, world, monkeypatch)
+    world.counts["web"] = [9, 3]                      # differs once, then agrees with the 3 open issues
+    code, line = drive(capsys, run, "pull")
+    assert code == 0 and "count_agrees=yes" in line
+
+
+def test_an_incomplete_board_read_fails_the_pull(world, tmp_path, monkeypatch, capsys):
+    run = make_run(tmp_path, world, monkeypatch)
+    world.board_total = len(world.board) + 3
+    code, line = drive(capsys, run, "pull")
+    assert code == 1 and "board" in line and not run.p("snapshot", "current").exists()
+
+
+def test_pull_refresh_is_not_built(world, tmp_path, monkeypatch, capsys):
+    run = make_run(tmp_path, world, monkeypatch)
+    code, line = drive(capsys, run, "pull", "--refresh")
+    assert code == 2 and "not built in this version" in line
+    assert not run.p("snapshot").exists() and not world.calls          # nothing was read or written
+
+
+# ---------------------------------------------------------------- carryover
+def test_carryover_copies_a_not_done_note_and_marks_no_status_note_needed(world, tmp_path, monkeypatch, capsys):
+    run = make_run(tmp_path, world, monkeypatch)
+    world.comments[("sample-org/web", 12)] = [{"body": "just a comment"}, closeout_comment(40, "not_done")]
+    world.comments[("sample-org/web", 14)] = [closeout_comment(41, "done")]            # a marker that names another verdict
+    assert drive(capsys, run, "pull")[0] == 0
+    code, line = drive(capsys, run, "carryover")
+    assert code == 0 and "count=3" in line and "from_closeout_note=1" in line
+    rows = {r["key"]: r for r in tables.read(run.p("carryover.tsv"))}
+    assert set(rows) == {"WEB-12", "WEB-13", "WEB-14"}                       # the ending iteration's open issues; DOCS-5 is Iteration 4
+    noted = rows["WEB-12"]
+    assert noted["source"] == "closeout-note" and noted["needs_status_note"] == "no"
+    assert noted["remaining"] == "first thing | second thing" and noted["why"] == "the migration is not written"
+    for key in ("WEB-13", "WEB-14"):
+        assert rows[key]["source"] == "none" and rows[key]["needs_status_note"] == "yes" and rows[key]["remaining"] == "" and rows[key]["why"] == ""
+    assert noted["merged_pr"] == "40" and noted["merged_branch"] == BASE and noted["needs_route"] == "yes"
+    assert rows["WEB-13"]["needs_route"] == "no" and noted["assignees"] == "lou-sample" and noted["iteration"] == "Iteration 3"
+
+
+def test_the_latest_not_done_note_wins_and_a_later_other_verdict_does_not_replace_it(world, tmp_path, monkeypatch, capsys):
+    run = make_run(tmp_path, world, monkeypatch)
+    world.comments[("sample-org/web", 12)] = [closeout_comment(40, "not_done", "- old item", "old reason"),
+                                              closeout_comment(41, "not_done", "- new item", "new reason"), closeout_comment(42, "done")]
+    drive(capsys, run, "pull")
+    drive(capsys, run, "carryover")
+    row = {r["key"]: r for r in tables.read(run.p("carryover.tsv"))}["WEB-12"]
+    assert row["remaining"] == "new item" and row["why"] == "new reason"
+
+
+def test_carryover_and_ongoing_need_a_complete_snapshot(world, tmp_path, monkeypatch, capsys):
+    run = make_run(tmp_path, world, monkeypatch)
+    for verb in ("carryover", "ongoing"):
+        code, line = drive(capsys, run, verb)
+        assert code == 1 and "E-ITER-SNAPSHOT-COUNT" in line
+
+
+def test_ends_1_holds_only_with_all_three_tables_and_an_agreeing_count(world, tmp_path, monkeypatch, capsys):
+    run = make_run(tmp_path, world, monkeypatch)
+    assert not state.ENDS[1](run)
+    drive(capsys, run, "pull")
+    assert not state.ENDS[1](run)
+    drive(capsys, run, "carryover")
+    assert not state.ENDS[1](run)
+    drive(capsys, run, "ongoing")
+    assert state.ENDS[1](run)
+    run.p("ongoing.tsv").unlink()
+    assert not state.ENDS[1](run)
+    drive(capsys, run, "ongoing")
+    assert state.ENDS[1](run)
+    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(seconds=9))
+    world.counts["web"] = 99
+    assert drive(capsys, run, "pull")[0] == 1
+    assert not state.ENDS[1](run)                                            # the latest pull's count disagreed
+
+
+def test_the_config_copy_is_unchanged_by_the_verbs(world, tmp_path, monkeypatch, capsys):
+    run = make_run(tmp_path, world, monkeypatch)
+    before = run.p("config.lock.json").read_bytes()
+    for verb in ("pull", "carryover", "ongoing"):
+        assert drive(capsys, run, verb)[0] == 0
+    assert run.p("config.lock.json").read_bytes() == before and json.loads(before)["organization"] == SAMPLE["organization"]


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/iteration_plan/snapworld.py b/tests/skills/iteration_plan/snapworld.py
index 84648524b..141a9e81c 100644
--- a/tests/skills/iteration_plan/snapworld.py
+++ b/tests/skills/iteration_plan/snapworld.py
@@ -22,9 +22,13 @@ def issue(number, assignees=(), title=None, parent=None):
             "parent_issue_url": f"https://api.github.com/repos/{parent}" if parent else None}
 
 
-def pr(number, title="", body="", head="topic", base=None, merged=False, state_="open"):
+BASE = SAMPLE["repositories"][0]["branches"]["daily"]   # a branch value of the fixture config, never typed again
+HEAD = BASE + "-topic"
+
+
+def pr(number, title="", body="", head=HEAD, base=BASE, merged=False, state_="open"):
     return {"number": number, "title": title, "body": body, "state": "closed" if merged else state_,
-            "merged_at": "2026-12-05T10:00:00Z" if merged else None, "head": {"ref": head}, "base": {"ref": base or "base"}}
+            "merged_at": "2026-12-05T10:00:00Z" if merged else None, "head": {"ref": head}, "base": {"ref": base}}
 
 
 def item(number, repo, iteration, extra=()):
diff --git a/tests/skills/iteration_plan/test_ongoing_live.py b/tests/skills/iteration_plan/test_ongoing_live.py
index fd7ba449f..c9e99916f 100644
--- a/tests/skills/iteration_plan/test_ongoing_live.py
+++ b/tests/skills/iteration_plan/test_ongoing_live.py
@@ -52,7 +52,7 @@ def test_the_matcher_is_exact_on_the_number_and_needs_a_dash_or_the_end(world):
 
 
 def test_with_no_pattern_no_branch_is_read(world, tmp_path, monkeypatch, capsys):
-    world.branches["sample-org/web"] = ["anything-12", "wk12"]
+    world.branches["sample-org/web"] = [PATTERN.format(number=12), PATTERN.format(number=12) + "-fix"]
     run = make_run(tmp_path, world, monkeypatch)
     rows = run_ongoing(capsys, run)
     assert world.branch_calls() == [] and all(r["branches"] == "" for r in rows.values())
diff --git a/tests/skills/iteration_plan/test_pull_and_refresh.py b/tests/skills/iteration_plan/test_pull_and_refresh.py
index e055d8ceb..5d3398430 100644
--- a/tests/skills/iteration_plan/test_pull_and_refresh.py
+++ b/tests/skills/iteration_plan/test_pull_and_refresh.py
@@ -7,7 +7,7 @@ import iterplan  # noqa: E402
 import pytest
 from lib import state, tables  # noqa: E402
 
-from .snapworld import NOW, SAMPLE, World, issue, item, make_run, pr, single  # noqa: E402
+from .snapworld import BASE, NOW, SAMPLE, World, issue, item, make_run, pr, single  # noqa: E402
 
 NOTE_TEMPLATE = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-closeout-protocol" / "templates" / "not-done-note.md"
 
@@ -27,7 +27,7 @@ def world():
     w = World()
     w.issues["sample-org/web"] = [issue(12, ["lou-sample"]), issue(13), issue(14, parent="sample-org/web/issues/12")]
     w.issues["sample-org/docs"] = [issue(5)]
-    w.pulls["sample-org/web"] = [pr(40, "Work on #12", "Closes #12", merged=True, base="the-base")]
+    w.pulls["sample-org/web"] = [pr(40, "Work on #12", "Closes #12", merged=True, base=BASE)]
     w.board = [item(12, "sample-org/web", "Iteration 3", [single("Size", "M"), single("Status", "Ready")]),
                item(13, "sample-org/web", "Iteration 3"), item(14, "sample-org/web", "Iteration 3"),
                item(5, "sample-org/docs", "Iteration 4"), item(99, "other-org/elsewhere", "Iteration 3")]
@@ -117,7 +117,7 @@ def test_carryover_copies_a_not_done_note_and_marks_no_status_note_needed(world,
     assert noted["remaining"] == "first thing | second thing" and noted["why"] == "the migration is not written"
     for key in ("WEB-13", "WEB-14"):
         assert rows[key]["source"] == "none" and rows[key]["needs_status_note"] == "yes" and rows[key]["remaining"] == "" and rows[key]["why"] == ""
-    assert noted["merged_pr"] == "40" and noted["merged_branch"] == "the-base" and noted["needs_route"] == "yes"
+    assert noted["merged_pr"] == "40" and noted["merged_branch"] == BASE and noted["needs_route"] == "yes"
     assert rows["WEB-13"]["needs_route"] == "no" and noted["assignees"] == "lou-sample" and noted["iteration"] == "Iteration 3"
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T9.AC2 at=tests/skills/iteration_plan/test_ongoing_live.py:55 anchor="any branch string in a fixture is built from the fixture config's pattern, never typed" chk=n,n,n,y family=typed-branch-strings first=start origin=new: the no-pattern test types the branch names anything-12 and wk12
Saved-probe re-check hit locations (may be empty): tests/skills/iteration_plan/snapworld.py:31:            "merged_at": "2026-12-05T10:00:00Z" if merged else None, "head": {"ref": head}, "base": {"ref": base}}
tests/skills/iteration_plan/snapworld.py BASE HEAD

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
