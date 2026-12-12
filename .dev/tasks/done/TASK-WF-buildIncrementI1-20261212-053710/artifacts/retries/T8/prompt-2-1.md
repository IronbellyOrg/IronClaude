895f5df52fb0205f23c9328c0459560833ca0020
Review one task for spec compliance.

Task brief: ## Task 8: Build the intake verb (wave 0)

Depends on: Task 2, Task 3, Task 7

Register `intake [--config P] [--iteration "T"]` and `intake --amend` in `iterplan.py` and create `<skill>/templates/record.md` (class A, stub-first, first line `Status: incomplete`) and `tests/skills/iteration_plan/test_intake.py`. Implement design section 5 wave 0, section 6 and section 11.2: validate the config, check the `gh` login against the `writer` (`E-ITER-WRITER`), repositories and the Project live (`E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION`), pick the next Iteration by start date when none is given, resolve branch roles through `lib/branches.py`, for each watched repository resolve the `release` names live by name (trigger label exists, Status and Pipeline fields and options, the `Approved` field and option) and record the watcher facts and the approver rule `yes`, `no` or `unknown` per repository, check that the shared review engine runs (`superclaude --version` exits 0 and `superclaude review --help` lists `merge`, `ledger` and `fixcheck`, else `E-ITER-NO-REVIEW-ENGINE`), write `facts.json` (both config paths and the team file hash), copy the team file to `config.lock.json`, create the run folder and exclusive lock, record the models in `record.md`, and write into `record.md` one line `wave <n> not built in this version` for each wave in `unbuilt_waves` of `data/vocabulary.json` (8, 11 and 12). `--amend` records each changed key as a `config-change` ruling and marks stale only the waves that key feeds, as design section 6 lists.

Acceptance criteria:
- `test_intake.py` uses the fake `gh` and a fake `superclaude` command and shows: a clean intake exits 0 and leaves a lock, `facts.json`, `config.lock.json` and a stub `record.md` that carries the three unbuilt-wave lines, so `ends_8()`, `ends_11()` and `ends_12()` hold on a real run; a writer mismatch exits 4 with `E-ITER-WRITER`; a missing review engine exits 2 with `E-ITER-NO-REVIEW-ENGINE`; an unresolved branch role ends in the exit-5 wait; a missing trigger label makes that repository not watcher-ready; the approver rule is `yes`, `no` and `unknown` in the three corresponding fixtures.
- `intake --amend` marks wave 10 onward stale for a `release` change and wave 13 only for a `clickup_skill` change.
- The intake output contains no token and no un-scrubbed real name.

AC ids (source order):
T8.AC1: `test_intake.py` uses the fake `gh` and a fake `superclaude` command and shows: a clean intake exits 0 and leaves a lock, `facts.json`, `config.lock.json` and a stub `record.md` that carries the three unbuilt-wave lines, so `ends_8()`, `ends_11()` and `ends_12()` hold on a real run; a writer mismatch exits 4 with `E-ITER-WRITER`; a missing review engine exits 2 with `E-ITER-NO-REVIEW-ENGINE`; an unresolved branch role ends in the exit-5 wait; a missing trigger label makes that repository not watcher-ready; the approver rule is `yes`, `no` and `unknown` in the three corresponding fixtures.
T8.AC2: `intake --amend` marks wave 10 onward stale for a `release` change and wave 13 only for a `clickup_skill` change.
T8.AC3: The intake output contains no token and no un-scrubbed real name.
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
Start sha: 895f5df52fb0205f23c9328c0459560833ca0020
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json
index df5bbda17..196cd508b 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json
@@ -83,5 +83,7 @@
     "pipeline",
     "status",
     "approved"
-  ]
+  ],
+  "approvers_dir": ".github/issue-watch-approvers",
+  "approvers_suffix": ".txt"
 }
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
index dad9015af..3033a6f9b 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
@@ -390,5 +390,60 @@
     "Full",
     "Full Submit"
   ],
-  "approver_quote_note": "an approver-only ruling carries the approver's own words in double quotes as its source"
+  "approver_quote_note": "an approver-only ruling carries the approver's own words in double quotes as its source",
+  "config_first_wave": {
+    "*": 1,
+    "areas": 2,
+    "capability_tags": 2,
+    "features": 3,
+    "tasks": 7,
+    "people": 6,
+    "people[].launch": 8,
+    "light_profile": 6,
+    "minimum_stories": 7,
+    "repositories": 1,
+    "repositories[].watched": 8,
+    "handoff": 8,
+    "writes": 10,
+    "release": 10,
+    "writer": 10,
+    "time_zone": 10,
+    "publish_skill": 12,
+    "publish_monitor": 12,
+    "clickup_skill": 13
+  },
+  "config_amend_refused": [
+    "schema",
+    "organization",
+    "project_number",
+    "iteration_field",
+    "run_root"
+  ],
+  "config_amend_repository_keys_allowed": [
+    "watched"
+  ],
+  "identity_file_path": ".github/iteration-plan-identity.json",
+  "roles_needed_in_scope": [
+    "daily"
+  ],
+  "approver_rules": [
+    "yes",
+    "no",
+    "unknown"
+  ],
+  "review_engine": {
+    "command": "superclaude",
+    "version_args": [
+      "--version"
+    ],
+    "help_args": [
+      "review",
+      "--help"
+    ],
+    "subcommands": [
+      "merge",
+      "ledger",
+      "fixcheck"
+    ]
+  }
 }
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 83ff13c91..ee37dc62e 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -24,13 +24,14 @@ from typing import Callable
 # The library is found from this file, never from the working directory.
 sys.path.insert(0, str(Path(__file__).resolve().parent))
 
-from lib import config, rulings, state, tables  # noqa: E402
+from lib import config, intake, rulings, state, tables  # noqa: E402
+from lib import gh as ghmod  # noqa: E402
 from lib.branches import BranchError  # noqa: E402
 from lib.gh import GhError  # noqa: E402
 from lib.keys import KeysError  # noqa: E402
 from lib.tables import TablesError  # noqa: E402
 
-KNOWN_ERRORS = (state.StateError, rulings.RulingError, config.ConfigError, GhError, TablesError, KeysError, BranchError)
+KNOWN_ERRORS = (intake.IntakeError, state.StateError, rulings.RulingError, config.ConfigError, GhError, TablesError, KeysError, BranchError)
 
 # Every verb of REQ 7.5. A verb in this list that no module has registered is "not built in this version".
 ALL_VERBS = [
@@ -55,6 +56,7 @@ class Result:
     errors: list = field(default_factory=list)
     extra: dict = field(default_factory=dict)
     wait: str = ""                                # exit 5: the one DECISION NEEDED line
+    run: object = None                            # a verb that makes or reopens the run (intake) hands it to the driver
 
 
 @dataclass
@@ -245,6 +247,8 @@ def main(argv: list[str] | None = None) -> int:
         result = Result("error", 2, {"code": "E-ITER-USAGE", "message": exc.message})
     except KNOWN_ERRORS as exc:
         result = _error_result(exc)
+    if result.run is not None:
+        run, held = result.run, True
     kv = dict(result.kv)
     if run:
         kv.setdefault("run", run.id)
@@ -325,5 +329,69 @@ register("ruling list", _ruling_list, None, _ruling_list_args)
 register("quiet", _quiet, None, _quiet_args)
 
 
+
+# ---------------------------------------------------------------- intake (wave 0)
+def _intake_args(p: argparse.ArgumentParser) -> None:
+    p.add_argument("--config", help="the team file (else the one recorded in the run, else the install default)")
+    p.add_argument("--iteration", help="the board title of the target iteration (else the next one by start date)")
+    p.add_argument("--amend", action="store_true", help="take in an edited team file (needs --run)")
+    p.add_argument("--session-model", dest="session_model", help="the session's model, for record.md")
+
+
+def _intake(ctx: Ctx) -> Result:
+    """Wave 0. A new run when `--run` is absent; with `--run` it continues the same run (after a branch-role ruling) or, with
+    `--amend`, takes in an edited team file. Nothing is written until every live read that can stop the run has passed."""
+    a = ctx.args
+    run = None
+    try:
+        if a.amend and not a.run:
+            raise UsageError("--amend needs --run <run dir>")
+        existing = None
+        if a.run:
+            existing = state.open_run(a.run)
+            state.hold(existing, ctx.session)
+        recorded = None
+        if existing is not None and existing.p("facts.json").is_file():
+            recorded = json.loads(existing.p("facts.json").read_text(encoding="utf-8"))
+        path = a.config or (recorded and (recorded["config"]["pointer"] or recorded["config"]["path"])) or None
+        loaded = config.load(path)
+        if existing is not None and not a.amend and state.sha256_file(existing.p("config.lock.json")) != loaded["sha256"]:
+            raise intake.IntakeError("E-ITER-CONFIG-INVALID", "the team file changed since the run was made: use intake --amend", 2)
+        if a.amend:
+            intake.config_diff(json.loads(existing.p("config.lock.json").read_text(encoding="utf-8")),
+                               json.loads(Path(loaded["path"]).read_bytes()))
+        wanted = a.iteration or (recorded["iteration"]["title"] if recorded else None)
+        rows = intake.load_rulings(existing) if existing is not None else []
+        facts, waits = intake.gather(ghmod.Gh(loaded["config"]), loaded, rows, wanted, ctx.now, recorded)
+        changed: list = []
+        if existing is None:
+            model = a.session_model or os.environ.get("ANTHROPIC_MODEL") or "not reported"
+            run = intake.write_new_run(loaded["config"], loaded, facts, ctx.session, model, ctx.now)
+        else:
+            run = existing
+            if a.amend:
+                changed = intake.amend(run, loaded, ctx.now)
+            intake.write_facts(run, facts)
+            intake.ensure_unbuilt_lines(run)
+    except KNOWN_ERRORS as exc:
+        res = _error_result(exc)
+        res.run = run
+        return res
+    watched = [k for k, r in facts["repositories"].items() if r["watcher_ready"]]
+    kv = {"iteration": facts["iteration"]["title"], "repositories": len(facts["repositories"]),
+          "watcher_ready": ",".join(watched) or "none",
+          "approver_rule": ",".join(f"{k}:{r['approver_rule']}" for k, r in facts["repositories"].items() if r["watched"]) or "none",
+          "project_write": facts["project_write"], "review_engine": "ok"}
+    if a.amend:
+        kv["config_changes"] = ",".join(changed) or "none"
+    outputs = ["facts.json", "config.lock.json", "record.md"]
+    if waits:
+        return Result("wait", 5, {**kv, "unresolved_roles": len(waits)}, outputs=outputs, wait=intake.wait_text(waits), run=run)
+    return Result("ok", 0, kv, outputs=outputs, run=run)
+
+
+register("intake", _intake, 0, _intake_args, needs_run=False)
+
+
 if __name__ == "__main__":
     sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
index 239cf826a..ccdcd4f80 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
@@ -20,6 +20,7 @@ TIMEOUT_SECONDS = 60
 _TOKEN = re.compile(r"(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|(?i:bearer)\s+[A-Za-z0-9._-]{20,})")
 _PLACEHOLDER = re.compile(r"\{owner\}|\{repo\}|:owner|:repo")
 _QUERY_WRITE = re.compile(r"\bmutation\b", re.IGNORECASE)
+_NOT_FOUND = re.compile(r"\b404\b|Not Found", re.IGNORECASE)
 _API_OK = [re.compile(p) for p in (r"^user$", r"^graphql$", r"^rate_limit$")]
 
 
@@ -171,8 +172,10 @@ class Gh:
         raise GhError("E-ITER-REPO-REFUSED", f"gh api {bare} is not a path this skill reads", 4)
 
     # ------------------------------------------------------------ reads
-    def read(self, args: list[str]) -> str:
-        """Run one validated read, three tries, then E-ITER-GH-READ (exit 3). Nothing is written."""
+    def read(self, args: list[str], not_found_ok: bool = False) -> str | None:
+        """Run one validated read, three tries, then E-ITER-GH-READ (exit 3). Nothing is written.
+
+        With `not_found_ok`, a 404 answer is an answer, not a failure: it returns None at once (a missing file or label)."""
         self.validate(args)
         last = ""
         for attempt in range(self.tries):
@@ -183,6 +186,8 @@ class Gh:
             else:
                 if res.rc == 0:
                     return res.out
+                if not_found_ok and _NOT_FOUND.search(res.err):
+                    return None
                 last = scrub(res.err.strip().splitlines()[-1] if res.err.strip() else f"exit {res.rc}")
             if attempt + 1 < self.tries:
                 self.sleep(min(2 ** attempt, 4))
@@ -191,6 +196,11 @@ class Gh:
     def api_text(self, path: str, *extra: str) -> str:
         return self.read(["api", path, *extra])
 
+    def api_json_optional(self, path: str):
+        """The JSON at `path`, or None when GitHub answers 404 (no such file, label or branch)."""
+        out = self.read(["api", path], not_found_ok=True)
+        return json.loads(out) if out and out.strip() else None
+
     def api_json(self, path: str, paginate: bool = False):
         out = self.read(["api", *(["--paginate", "--slurp"] if paginate else []), path])
         data = json.loads(out) if out.strip() else None
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py
new file mode 100644
index 000000000..fd4ced0d3
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py
@@ -0,0 +1,448 @@
+"""Wave 0, intake (design sections 5, 6 and 11.2; REQ 7.5 `intake`).
+
+`gather` makes every live read of wave 0 and writes nothing: the config, the GitHub account, the repositories, the Project and
+its Iteration field, the organization issue fields, the watcher names of the `release` object, the identity files and branch
+roles, the approver rule per repository, the people's access and the shared review engine. Anything that must stop the run
+raises before a run folder exists. The two things that wait for a person (an unresolved branch role) are returned, not raised.
+`write_new_run`, `rewrite_run` and `amend` then write the run folder, `facts.json`, `config.lock.json` and the record stub.
+
+Every GitHub call goes through `lib/gh.py` (read only). No branch, repository or person is named here: the identity file path and
+the watcher's approvers folder are data (`data/vocabulary.json`, `data/release-pieces.json`).
+"""
+from __future__ import annotations
+
+import base64
+import hashlib
+import json
+import shutil
+import subprocess
+from datetime import date, datetime, timedelta
+from pathlib import Path
+from urllib.parse import quote
+from zoneinfo import ZoneInfo
+
+from . import branches, config, rulings, state, tables
+from . import gh as ghmod
+
+SKILL_BASE = Path(__file__).resolve().parents[2]
+with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
+    VOCAB = json.load(_fh)
+with open(SKILL_BASE / "data" / "release-pieces.json", encoding="utf-8") as _fh:
+    RELEASE = json.load(_fh)
+
+FACTS_SCHEMA = "iteration-plan-facts/1"
+PROJECT_QUERY = (
+    "query($org:String!,$number:Int!){organization(login:$org){projectV2(number:$number){id title "
+    "fields(first:100){nodes{__typename ... on ProjectV2FieldCommon{id name} "
+    "... on ProjectV2SingleSelectField{options{id name}} "
+    "... on ProjectV2IterationField{configuration{iterations{id title startDate duration} "
+    "completedIterations{id title startDate duration}}}}}}}}"
+)
+
+
+class IntakeError(Exception):
+    def __init__(self, code: str, message: str, exit_code: int):
+        self.code = code
+        self.message = ghmod.scrub(message)
+        self.exit_code = exit_code
+        super().__init__(f"{code}: {self.message}")
+
+
+# ---------------------------------------------------------------- the account and the repositories
+def check_auth(g: ghmod.Gh) -> None:
+    if not g.auth_status():
+        raise IntakeError("E-ITER-GH-AUTH", "gh is not signed in, or lacks a scope this skill needs", 4)
+
+
+def read_writer(g: ghmod.Gh, cfg: dict) -> dict:
+    """The account gh runs as must be the configured writer's login (E-ITER-WRITER, exit 4)."""
+    user = g.api_json("user") or {}
+    login = str(user.get("login", ""))
+    writer = config.person(cfg, cfg["writer"])
+    if login.lower() != writer["login"].lower():
+        raise IntakeError("E-ITER-WRITER", "the gh account is not the configured writer's login", 4)
+    return {"person": writer["id"], "login": login, "id": user.get("id"), "type": user.get("type", ""), "source": "gh api user"}
+
+
+def read_repositories(g: ghmod.Gh, cfg: dict, recorded: dict | None = None) -> dict:
+    """Every configured repository, read live. A live full name that is not the configured one (a rename or transfer GitHub
+    redirects), or a node id that differs from the one a resumed run recorded (a repository deleted and made again under the
+    name), is `E-ITER-REPO-RENAMED` (exit 4, naming both)."""
+    out: dict = {}
+    parents: dict = {}
+    for r in cfg["repositories"]:
+        try:
+            body = g.api_json(f"repos/{r['repo']}") or {}
+        except ghmod.GhError as exc:
+            raise IntakeError("E-ITER-REPO-UNREADABLE", f"repository {r['key']} cannot be read: {exc.message}", 3) from None
+        owner = str((body.get("owner") or {}).get("login", ""))
+        if owner.lower() != cfg["organization"].lower():
+            raise IntakeError("E-ITER-REPO-REFUSED", f"repository {r['key']} is not owned by the configured organization", 4)
+        live_name = str(body.get("full_name") or "")
+        if live_name.lower() != r["repo"].lower():
+            raise IntakeError("E-ITER-REPO-RENAMED", f"repository {r['key']} is configured as {r['repo']} but GitHub says {live_name or 'nothing'}", 4)
+        was = ((recorded or {}).get(r["key"]) or {}).get("node_id")
+        if was and body.get("node_id") != was:
+            raise IntakeError("E-ITER-REPO-RENAMED", f"repository {r['key']} is {r['repo']} but its node id differs from the one this run recorded", 4)
+        parent = (body.get("parent") or {}).get("full_name") if body.get("fork") else None
+        if parent:
+            parents[r["key"]] = parent.lower()
+        out[r["key"]] = {
+            "repo": r["repo"], "node_id": body.get("node_id"), "default_branch": body.get("default_branch"),
+            "private": bool(body.get("private")), "fork": bool(body.get("fork")), "fork_parent": parent,
+            "push": bool((body.get("permissions") or {}).get("push")), "source": f"gh api repos/{r['repo']}",
+        }
+    for key, info in out.items():
+        for other_key, parent in parents.items():
+            if other_key != key and info["repo"].lower() == parent:
+                raise IntakeError("E-ITER-REPO-REFUSED", f"repository {key} is the fork parent of {other_key}", 4)
+    return out
+
+
+# ---------------------------------------------------------------- the Project, its Iteration field and the release names
+def _date(text: str) -> date:
+    return date.fromisoformat(str(text)[:10])
+
+
+def read_project(g: ghmod.Gh, cfg: dict) -> dict:
+    data = g.graphql(PROJECT_QUERY, org=cfg["organization"], number=cfg["project_number"])
+    project = (((data.get("data") or {}).get("organization")) or {}).get("projectV2")
+    if not project:
+        raise IntakeError("E-ITER-PROJECT-FIELD", "the configured Project does not resolve", 2)
+    fields, iterations = {}, []
+    for node in (project.get("fields") or {}).get("nodes") or []:
+        if not node or not node.get("name"):
+            continue
+        entry = {"id": node.get("id"), "type": node.get("__typename"), "options": {o["name"]: o["id"] for o in node.get("options") or []}}
+        fields[node["name"]] = entry
+        conf = node.get("configuration")
+        if node["name"] == cfg["iteration_field"] and conf:
+            for kind, rows in (("active", conf.get("iterations") or []), ("completed", conf.get("completedIterations") or [])):
+                for it in rows:
+                    start = _date(it["startDate"])
+                    iterations.append({"id": it["id"], "title": it["title"], "start": start.isoformat(), "days": int(it["duration"]),
+                                       "end": (start + timedelta(days=int(it["duration"]))).isoformat(), "state": kind})
+    if (fields.get(cfg["iteration_field"]) or {}).get("type") != "ProjectV2IterationField":
+        raise IntakeError("E-ITER-PROJECT-FIELD", "the configured Iteration field does not exist on the Project", 2)
+    return {"id": project.get("id"), "title": project.get("title"), "number": cfg["project_number"], "fields": fields,
+            "iterations": sorted(iterations, key=lambda i: i["start"]), "source": "gh api graphql projectV2"}
+
+
+def pick_iteration(iterations: list, wanted: str | None, today: date) -> tuple[dict, dict | None]:
+    """(target iteration, the ending one). The ending iteration is the one whose dates hold today; without `--iteration` the
+    target is the one with the earliest start after today."""
+    ending = next((i for i in iterations if _date(i["start"]) <= today < _date(i["end"])), None)
+    if wanted:
+        hit = next((i for i in iterations if i["title"] == wanted), None)
+        if hit is None:
+            raise IntakeError("E-ITER-NO-ITERATION", "the --iteration title is not on the board", 2)
+        return hit, ending
+    later = [i for i in iterations if _date(i["start"]) > today]
+    if not later:
+        raise IntakeError("E-ITER-NO-ITERATION", "no iteration on the board starts after today", 2)
+    return later[0], ending
+
+
+def read_org_fields(g: ghmod.Gh, cfg: dict) -> dict:
+    data = g.api_json_optional(f"orgs/{cfg['organization']}/issue-fields")
+    fields = {}
+    for f in data if isinstance(data, list) else []:
+        fields[f.get("name", "")] = {"id": f.get("id"), "type": f.get("data_type"), "options": {o["name"]: o["id"] for o in f.get("options") or []}}
+    return fields
+
+
+def resolve_release(cfg: dict, project: dict, org_fields: dict) -> dict | None:
+    """The watcher names of `release`, resolved by name against the live Project and organization fields. A name that does not
+    resolve is recorded in `problems`; every watched repository is then not watcher-ready for the run (design 11.1)."""
+    rel = cfg.get("release")
+    if not rel:
+        return None
+    problems: list[str] = []
+    out: dict = {"trigger_label": rel["trigger_label"]}
+    status_f = project["fields"].get(rel["status_field"])
+    word = RELEASE["status_words"][rel["status_word"]]
+    if not status_f:
+        problems.append("the Project has no Status field of the configured name")
+    elif word not in status_f["options"]:
+        problems.append("the Status field has no option for the planned Status word")
+    out["status"] = {"field_id": (status_f or {}).get("id"), "word": word, "option_id": ((status_f or {}).get("options") or {}).get(word)}
+    pipe_f = project["fields"].get(rel["pipeline_field"])
+    levels = {lvl: ((pipe_f or {}).get("options") or {}).get(lvl) for lvl in VOCAB["pipeline_levels_rulable"]}
+    if not pipe_f:
+        problems.append("the Project has no Pipeline field of the configured name")
+    elif not all(levels.values()):
+        problems.append("the Pipeline field lacks one of the levels the plan writes")
+    out["pipeline"] = {"field_id": (pipe_f or {}).get("id"), "options": levels}
+    appr_f = org_fields.get(rel["approved_field"])
+    if not appr_f:
+        problems.append("the organization has no issue field of the configured Approved name")
+    elif rel["approved_option"] not in appr_f["options"]:
+        problems.append("the Approved field has no option of the configured approved name")
+    out["approved"] = {"field_id": (appr_f or {}).get("id"), "option": rel["approved_option"],
+                       "option_id": ((appr_f or {}).get("options") or {}).get(rel["approved_option"])}
+    out["problems"] = problems
+    return out
+
+
+# ---------------------------------------------------------------- the review engine
+def check_review_engine() -> dict:
+    spec = VOCAB["review_engine"]
+    exe = shutil.which(spec["command"])
+    if exe is None:
+        raise IntakeError("E-ITER-NO-REVIEW-ENGINE", "the shared review engine command is not on the PATH", 2)
+
+    def call(args):
+        try:
+            return subprocess.run([exe, *args], capture_output=True, text=True, timeout=60, check=False)
+        except (OSError, subprocess.TimeoutExpired):
+            raise IntakeError("E-ITER-NO-REVIEW-ENGINE", "the shared review engine did not run", 2) from None
+
+    ver = call(spec["version_args"])
+    if ver.returncode != 0:
+        raise IntakeError("E-ITER-NO-REVIEW-ENGINE", "the shared review engine does not report a version", 2)
+    helped = call(spec["help_args"])
+    missing = [s for s in spec["subcommands"] if s not in helped.stdout]
+    if helped.returncode != 0 or missing:
+        raise IntakeError("E-ITER-NO-REVIEW-ENGINE", "the shared review engine lacks: " + ", ".join(missing or ["its help"]), 2)
+    return {"version": (ver.stdout.strip().splitlines() or [""])[0], "subcommands": spec["subcommands"]}
+
+
+# ---------------------------------------------------------------- identity files, branch roles, the approver rule
+def _decode(obj: dict) -> str:
+    return base64.b64decode(obj.get("content", "")).decode("utf-8", errors="replace")
+
+
+def read_identity(g: ghmod.Gh, repo: str, default_branch: str) -> dict | None:
+    """The repository's identity file from its live default branch (never a role), with the ref and commit read."""
+    ref = quote(default_branch, safe="")
+    obj = g.api_json_optional(f"repos/{repo}/contents/{VOCAB['identity_file_path']}?ref={ref}")
+    if not obj or "content" not in obj:
+        return None
+    head = g.api_json_optional(f"repos/{repo}/branches/{ref}") or {}
+    commit = (head.get("commit") or {}).get("sha", "unknown")
+    parsed = branches.parse_identity_file(_decode(obj), commit)
+    parsed["ref"] = default_branch
+    parsed["path"] = VOCAB["identity_file_path"]
+    return parsed
+
+
+def needed_roles(cfg: dict, repo: dict) -> list[str]:
+    if not repo["in_scope"]:
+        return []
+    roles = list(VOCAB["roles_needed_in_scope"])
+    if repo["handoff_home"]:
+        for r in (cfg["handoff"]["pr_role"], cfg["handoff"]["read_role"]):
+            if r not in roles:
+                roles.append(r)
+    return roles
+
+
+def approver_rule(g: ghmod.Gh, repo: str, daily: str | None, writer: dict) -> str:
+    """`yes`, `no` or `unknown` (design 11.2). `yes`: the writer is a User whose account id is on a list file read on the daily
+    branch. `no`: not a User, or every list file there was read and the id is on none. `unknown`: no list file could be read."""
+    if writer.get("type") != "User":
+        return "no"
+    if not daily:
+        return "unknown"
+    ref = quote(daily, safe="")
+    listing = g.api_json_optional(f"repos/{repo}/contents/{RELEASE['approvers_dir']}?ref={ref}")
+    files = [e for e in listing if isinstance(e, dict) and str(e.get("name", "")).endswith(RELEASE["approvers_suffix"])] if isinstance(listing, list) else []
+    if not files:
+        return "unknown"
+    read_ok = 0
+    for entry in files:
+        try:
+            obj = g.api_json_optional(f"repos/{repo}/contents/{entry['path']}?ref={ref}")
+        except ghmod.GhError:
+            continue
+        if not obj or "content" not in obj:
+            continue
+        read_ok += 1
+        ids = {ln.strip() for ln in _decode(obj).split("\n") if ln.strip() and not ln.startswith("#")}
+        if str(writer.get("id")) in ids:
+            return "yes"
+    return "no" if read_ok == len(files) else "unknown"
+
+
+def people_access(g: ghmod.Gh, cfg: dict, repos: dict, writer: dict) -> tuple[dict, list]:
+    """Live access per person and in-scope repository, and every disagreement with the config (the stricter binds later)."""
+    live: dict = {}
+    mismatches: list = []
+    for p in cfg["people"]:
+        live[p["id"]] = {}
+        for r in cfg["repositories"]:
+            if not r["in_scope"]:
+                continue
+            if p["id"] == writer["person"]:
+                got = "write" if repos[r["key"]]["push"] else "read"
+            else:
+                try:
+                    obj = g.api_json(f"repos/{r['repo']}/collaborators/{p['login']}/permission") or {}
+                    perm = obj.get("permission") or obj.get("role_name") or "none"
+                    got = "write" if perm in ("admin", "maintain", "write") else ("read" if perm in ("read", "triage") else "none")
+                except ghmod.GhError:
+                    got = "unknown"
+            live[p["id"]][r["key"]] = got
+            want = p["access"].get(r["key"], "none")
+            if got != "unknown" and got != want:
+                mismatches.append({"person": p["id"], "repository": r["key"], "config": want, "live": got})
+    return live, mismatches
+
+
+# ---------------------------------------------------------------- gather
+def gather(g: ghmod.Gh, loaded: dict, rulings_rows: list, wanted_iteration: str | None, now: datetime,
+           recorded: dict | None = None) -> tuple[dict, list]:
+    """Every live read of wave 0. Returns (facts, waits); a stop raises, nothing is written. `recorded` is the facts.json of a
+    resumed run, whose repository node ids must still match."""
+    cfg = loaded["config"]
+    check_auth(g)
+    writer = read_writer(g, cfg)
+    repos = read_repositories(g, cfg, (recorded or {}).get("repositories"))
+    project = read_project(g, cfg)
+    today = now.astimezone(ZoneInfo(cfg["time_zone"])).date()
+    target, ending = pick_iteration(project["iterations"], wanted_iteration, today)
+    org_fields = read_org_fields(g, cfg)
+    release = resolve_release(cfg, project, org_fields)
+    engine = check_review_engine()
+
+    identities, roles, waits = {}, {}, []
+    for r in cfg["repositories"]:
+        key = r["key"]
+        ident = read_identity(g, r["repo"], repos[key]["default_branch"]) if r["in_scope"] and repos[key]["default_branch"] else None
+        identities[key] = ident
+        roles[key] = {}
+        for role in needed_roles(cfg, r):
+            got = branches.resolve(key, role, ident, r.get("branches"), rulings_rows, repos[key]["default_branch"])
+            if isinstance(got, branches.Resolved):
+                roles[key][role] = {"name": got.name, "source": got.source}
+            else:
+                waits.append(got)
+    watch: dict = {}
+    for r in cfg["repositories"]:
+        key = r["key"]
+        reasons, rule, label_ok = [], "not-applicable", None
+        if not r["watched"]:
+            reasons.append("the repository is not watched in the config")
+        else:
+            daily = (roles[key].get("daily") or {}).get("name")
+            rule = approver_rule(g, r["repo"], daily, writer)
+            label = (release or {}).get("trigger_label")
+            label_ok = g.api_json_optional(f"repos/{r['repo']}/labels/{quote(label, safe='')}") is not None
+            if not label_ok:
+                reasons.append("the trigger label does not exist in the repository")
+            reasons.extend((release or {}).get("problems", []))
+        watch[key] = {"watched": r["watched"], "watcher_ready": r["watched"] and not reasons, "reasons": reasons,
+                      "trigger_label_exists": label_ok, "approver_rule": rule}
+    live_access, mismatches = people_access(g, cfg, repos, writer)
+    milestones = {r["key"]: [{"number": m.get("number"), "title": m.get("title"), "due_on": m.get("due_on")}
+                             for m in (g.api_json(f"repos/{r['repo']}/milestones?state=open") or [])] for r in cfg["repositories"] if r["in_scope"]}
+    for key, info in repos.items():
+        daily = (roles.get(key) or {}).get("daily")
+        info["identity_file"] = ({k: identities[key][k] for k in ("ref", "commit", "path")} if identities.get(key) else None)
+        info["roles"] = roles.get(key, {})
+        info["daily_differs_from_default"] = bool(daily and daily["name"] != info["default_branch"])
+        info.update(watch[key])
+        info["milestones"] = milestones.get(key, [])
+    facts = {
+        "schema": FACTS_SCHEMA, "read_at": state.iso(now),
+        "config": {"path": loaded["path"], "pointer": loaded["pointer"], "sha256": loaded["sha256"]},
+        "writer": writer, "repositories": repos,
+        "project": {k: project[k] for k in ("id", "title", "number", "source")},
+        "project_fields": project["fields"], "org_issue_fields": org_fields,
+        "iteration": {**target, "field": cfg["iteration_field"]}, "ending_iteration": ending,
+        "release": release, "people_access": live_access, "access_mismatches": mismatches,
+        # the exact API field for the writer's Project write capability is UNVERIFIED (REQ 7.5): the result is `unknown`
+        # and is never counted as a pass
+        "project_write": "unknown", "review_engine": engine,
+        "unresolved_roles": [{"repository": u.repo_key, "role": u.role, "default_branch": u.default_branch} for u in waits],
+    }
+    return facts, waits
+
+
+def wait_text(waits: list) -> str:
+    lines = [w.wait_text().splitlines()[0] for w in waits]
+    names = ", ".join(f"{w.repo_key}:{w.role}" for w in waits)
+    lines.append(f"DECISION NEEDED: name the branch for {names} with ruling add --kind branch-role --key <repository key>:<role> --value <branch>.")
+    return "\n".join(lines)
+
+
+# ---------------------------------------------------------------- writing the run
+def _fill(text: str, values: dict) -> str:
+    for k, v in values.items():
+        text = text.replace("{{RF_PLACEHOLDER:%s}}" % k, v)
+    return text
+
+
+def record_stub(facts: dict, run_id: str, session_model: str, now: datetime) -> str:
+    template = (SKILL_BASE / "templates" / "record.md").read_text(encoding="utf-8")
+    unbuilt = "\n".join(state.UNBUILT_LINE.format(n=w) for w in state.UNBUILT_WAVES)
+    return _fill(template, {
+        "built_at": state.iso(now), "run_id": run_id, "iteration": facts["iteration"]["title"],
+        "config_path": facts["config"]["path"], "config_sha": facts["config"]["sha256"],
+        "models": f"session={session_model}; workers=none started; reviewers=none started", "unbuilt_lines": unbuilt,
+    })
+
+
+def write_facts(run: state.Run, facts: dict) -> None:
+    run.p("facts.json").write_text(json.dumps(facts, indent=2, sort_keys=True) + "\n", encoding="utf-8")
+
+
+def write_new_run(cfg: dict, loaded: dict, facts: dict, session: str, session_model: str, now: datetime) -> state.Run:
+    run_root = Path(cfg.get("run_root") or config.DEFAULT_RUN_ROOT).expanduser()
+    run = state.create_run(run_root, facts["iteration"]["title"], now, session)
+    run.p("config.lock.json").write_bytes(Path(loaded["path"]).read_bytes())
+    run.p("record.md").write_text(record_stub(facts, run.id, session_model, now), encoding="utf-8")
+    write_facts(run, facts)
+    return run
+
+
+def ensure_unbuilt_lines(run: state.Run) -> None:
+    for w in state.UNBUILT_WAVES:
+        if not state.has_unbuilt_line(run, w):
+            state.append_record(run, state.UNBUILT_LINE.format(n=w))
+
+
+# ---------------------------------------------------------------- amend
+def _digest(value) -> str:
+    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()[:10]
+
+
+def config_diff(old: dict, new: dict) -> list[str]:
+    """Top-level keys whose value changed; a change to a key the run cannot take in is refused (`E-ITER-CONFIG-INVALID`)."""
+    changed = []
+    allowed = VOCAB["config_amend_repository_keys_allowed"]
+    for key in sorted(set(old) | set(new)):
+        if old.get(key) == new.get(key):
+            continue
+        if key in VOCAB["config_amend_refused"]:
+            raise IntakeError("E-ITER-CONFIG-INVALID", f"{key} cannot change in a run: start a new run", 2)
+        if key == "repositories":
+            strip = lambda rows: [{k: v for k, v in r.items() if k not in allowed} for r in rows or []]  # noqa: E731
+            if strip(old.get(key)) != strip(new.get(key)):
+                raise IntakeError("E-ITER-CONFIG-INVALID", "repositories can change only their watched switch in a run: start a new run", 2)
+        changed.append(key)
+    return changed
+
+
+def amend(run: state.Run, new_loaded: dict, now: datetime) -> list[str]:
+    """Take in an edited config: one `config-change` ruling per changed key, the new `config.lock.json`, the config baseline moved.
+    The waves that read a changed key go stale through the config slices of `state.WAVE_INPUTS`."""
+    old = json.loads(run.p("config.lock.json").read_text(encoding="utf-8"))
+    new_bytes = Path(new_loaded["path"]).read_bytes()
+    new = json.loads(new_bytes)
+    changed = config_diff(old, new)
+    if not changed:
+        return []
+    cfg = new_loaded["config"]
+    for key in changed:
+        rulings.add(run, cfg, "config-change", key, f"{_digest(old.get(key))} to {_digest(new.get(key))}", "config amended",
+                    f"diff of {key}: {_digest(old.get(key))} to {_digest(new.get(key))}", now=now)
+    state.backup_before(run, "intake", ["config.lock.json"])
+    run.p("config.lock.json").write_bytes(new_bytes)
+    state.reset_config_baseline(run, new_loaded["sha256"])
+    return changed
+
+
+def load_rulings(run: state.Run) -> list[dict]:
+    p = run.p("rulings.tsv")
+    return tables.read(p) if p.is_file() else []
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
index 1787f22d6..9d0546bf0 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
@@ -201,13 +201,76 @@ def _files_under(run: Run, sub: str) -> list[Path]:
 PLAN_FILES = ["config.lock.json", "rulings.tsv", "keys.tsv", "apply-plan.tsv"]
 
 
-def plan_inputs(run: Run) -> list[tuple[str, bytes]]:
-    """The (path, bytes) pairs the plan hash covers: config.lock.json, rulings.tsv, keys.tsv, every file under cards/ and
-    plan/, apply-plan.tsv, and the fenced bodies of every file under handoff/ (an empty handoff/ adds nothing)."""
+def _config_leaves(obj, path: str = "", rule_path: str = ""):
+    """(full path, rule path, value) for every leaf of the config; a list item is `[i]` in the full path and `[]` in the rule path."""
+    if isinstance(obj, dict) and obj:
+        for k in sorted(obj):
+            yield from _config_leaves(obj[k], f"{path}.{k}" if path else k, f"{rule_path}.{k}" if rule_path else k)
+    elif isinstance(obj, list) and obj:
+        for i, item in enumerate(obj):
+            yield from _config_leaves(item, f"{path}[{i}]", f"{rule_path}[]")
+    else:
+        yield path, rule_path, obj
+
+
+def config_first_wave(rule_path: str) -> int:
+    """The first wave a config leaf feeds: the longest rule of vocabulary.json `config_first_wave` that is a path prefix."""
+    rules = VOCAB["config_first_wave"]
+    best, best_len = rules["*"], -1
+    for rule, wave in rules.items():
+        if rule == "*":
+            continue
+        if (rule_path == rule or rule_path.startswith(rule + ".") or rule_path.startswith(rule + "[")) and len(rule) > best_len:
+            best, best_len = wave, len(rule)
+    return best
+
+
+def config_slice(run: Run, wave: int) -> bytes:
+    """The part of config.lock.json that wave `wave` depends on: every leaf whose first wave is at most `wave`. A change to a
+    key that feeds only a later wave therefore leaves this wave's hash alone. A file that is not a JSON object hashes whole."""
+    p = run.p("config.lock.json")
+    if not p.is_file():
+        return b"absent"
+    raw = p.read_bytes()
+    try:
+        obj = json.loads(raw)
+    except ValueError:
+        return raw
+    if not isinstance(obj, dict):
+        return raw
+    kept = [[full, val] for full, rule, val in _config_leaves(obj) if config_first_wave(rule) <= wave]
+    return json.dumps(kept, sort_keys=True).encode()
+
+
+PLAN_CONFIG_WAVE = 10  # the plan hash covers the config keys that feed waves up to the approval; publish and ClickUp keys come after it
+
+
+def _rulings_bytes(run: Run) -> bytes | None:
+    """rulings.tsv without its `config-change` rows: those record an edit of config.lock.json, which the config slice already covers
+    (and which must not void an approval when the key changed feeds only a later wave). None when only the header is left."""
+    lines = run.p("rulings.tsv").read_text(encoding="utf-8", errors="replace").split("\n")
+    kept = [ln for ln in lines if ln.split("\t")[2:3] != ["config-change"] and ln.strip()]
+    if len(kept) == 1 and kept[0].startswith("id\t"):
+        return None
+    return "\n".join(kept).encode()
+
+
+def plan_inputs(run: Run, config_wave: int | None = None) -> list[tuple[str, bytes]]:
+    """The (path, bytes) pairs the plan hash covers: config.lock.json (the keys that feed waves up to 10, so a change to a
+    publish or ClickUp key leaves an approval standing), rulings.tsv (not its config-change rows), keys.tsv, every file under
+    cards/ and plan/, apply-plan.tsv, and the fenced bodies of every file under handoff/ (an empty handoff/ adds nothing). A
+    wave's own input hash (`config_wave`) uses the config slice of that wave instead."""
     pairs = []
     for name in PLAN_FILES:
         if run.p(name).is_file():
-            pairs.append((name, run.p(name).read_bytes()))
+            if name == "config.lock.json":
+                pairs.append((name, config_slice(run, PLAN_CONFIG_WAVE if config_wave is None else config_wave)))
+            elif name == "rulings.tsv":
+                data = _rulings_bytes(run)
+                if data is not None:
+                    pairs.append((name, data))
+            else:
+                pairs.append((name, run.p(name).read_bytes()))
     for sub in ("cards", "plan"):
         for f in _files_under(run, sub):
             pairs.append((f.relative_to(run.path).as_posix(), f.read_bytes()))
@@ -225,7 +288,7 @@ def plan_code(run: Run) -> str:
 
 
 # ---------------------------------------------------------------- the inputs of each wave
-CONFIG = ["config.lock.json"]
+CONFIG = ["@config"]  # the slice of the config the wave reads (config_slice)
 _CARDS = ["cards/batch-*.md"]
 _PLAN_SET = ["plan/selection.tsv", "plan/assignment.tsv", "plan/themes.tsv", "plan/link-dependencies.tsv", "plan/overlaps.tsv",
              "plan/same-owner.tsv", "plan/questions.tsv", "plan/connected.tsv"]
@@ -240,13 +303,13 @@ WAVE_INPUTS: dict[int, list[str]] = {
     6: CONFIG + _CARDS + ["plan/selection.tsv", "plan/same-owner.tsv", "ongoing.tsv", "@rulings:6"],
     7: CONFIG + ["plan/selection.tsv", "plan/assignment.tsv", "plan/themes.tsv", "plan/link-dependencies.tsv", "plan/overlaps.tsv",
                  "plan/questions.tsv", "plan/connected.tsv", "issues.tsv", "@rulings:7"],
-    8: [],
+    8: CONFIG,
     # waves 9 and 10 read the plan hash inputs, apply-plan.tsv among them, so a later change to that file marks both stale
     9: ["@plan"],
     10: ["@plan", "live/plan-facts.tsv"],
-    11: [],
-    12: [],
-    13: [],
+    11: CONFIG,
+    12: CONFIG,
+    13: CONFIG,
 }
 
 
@@ -254,7 +317,10 @@ def wave_input_hash(run: Run, wave: int) -> str:
     pairs: list[tuple[str, bytes]] = []
     for pat in WAVE_INPUTS[wave]:
         if pat == "@plan":
-            pairs.extend(plan_inputs(run))
+            pairs.extend(plan_inputs(run, config_wave=wave))
+            continue
+        if pat == "@config":
+            pairs.append(("config", config_slice(run, wave)))
             continue
         if pat.startswith("@rulings:"):
             # only the rulings of the kinds that wave reads (vocabulary.json ruling_kinds_by_wave), so a `feature` ruling
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/templates/record.md b/src/superclaude/skills/sc-iteration-plan-protocol/templates/record.md
new file mode 100644
index 000000000..d3a8bfb66
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/templates/record.md
@@ -0,0 +1,13 @@
+Status: incomplete
+# Iteration plan run record
+Built: {{RF_PLACEHOLDER:built_at}}
+Run: {{RF_PLACEHOLDER:run_id}}
+Iteration: {{RF_PLACEHOLDER:iteration}}
+Team file: {{RF_PLACEHOLDER:config_path}}
+Team file hash: {{RF_PLACEHOLDER:config_sha}}
+Models: {{RF_PLACEHOLDER:models}}
+
+## Not built in this version
+{{RF_PLACEHOLDER:unbuilt_lines}}
+
+## Log
diff --git a/tests/skills/iteration_plan/test_intake.py b/tests/skills/iteration_plan/test_intake.py
new file mode 100644
index 000000000..294e92309
--- /dev/null
+++ b/tests/skills/iteration_plan/test_intake.py
@@ -0,0 +1,436 @@
+"""intake (wave 0): the live reads, the stops, the waits, the run folder, the amend. A fake `gh` and a fake `superclaude`."""
+import base64
+import copy
+import json
+import stat
+import sys
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+sys.path.insert(0, str(SKILL / "scripts"))
+import iterplan  # noqa: E402
+from lib import gh, state, tables  # noqa: E402
+
+from .conftest import fail  # noqa: E402
+
+SAMPLE = json.loads((Path(__file__).parent / "fixtures" / "team-sample.json").read_text())
+NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
+TOKEN = "ghp_" + "a" * 36
+IDENT = ".github/iteration-plan-identity.json"
+APPROVERS = ".github/issue-watch-approvers"
+
+
+def b64(text):
+    return json.dumps({"content": base64.b64encode(text.encode()).decode(), "encoding": "base64"})
+
+
+def project(iterations=None, pipeline=("None", "Worktree", "Full", "Full Submit"), with_iteration=True):
+    its = iterations if iterations is not None else [
+        {"id": "it3", "title": "Iteration 3", "startDate": "2026-11-30", "duration": 14},
+        {"id": "it4", "title": "Iteration 4", "startDate": "2026-12-14", "duration": 14}]
+    nodes = [
+        {"__typename": "ProjectV2SingleSelectField", "id": "F-status", "name": "Status",
+         "options": [{"id": f"s-{w}", "name": w} for w in ("Backlog", "Research", "Spec", "Plan", "Debug", "Ready")]},
+        {"__typename": "ProjectV2SingleSelectField", "id": "F-pipe", "name": "Pipeline",
+         "options": [{"id": f"p-{w}", "name": w} for w in pipeline]},
+    ]
+    if with_iteration:
+        nodes.append({"__typename": "ProjectV2IterationField", "id": "F-iter", "name": "Iteration",
+                      "configuration": {"iterations": its, "completedIterations": []}})
+    return json.dumps({"data": {"organization": {"projectV2": {"id": "PVT_1", "title": "Board", "fields": {"nodes": nodes}}}}})
+
+
+class World:
+    """A scripted GitHub: answers by the exact api path; anything unexpected fails, so a test sees a call it did not plan."""
+
+    def __init__(self):
+        self.calls = []
+        self.answers = {
+            "auth status": gh.Result(0, ""),
+            "user": gh.Result(0, json.dumps({"login": "kim-sample", "id": 4242, "type": "User"})),
+            "repos/sample-org/web": gh.Result(0, json.dumps({"node_id": "R_web", "full_name": "sample-org/web", "default_branch": "main", "private": True, "fork": False,
+                                                              "owner": {"login": "sample-org"}, "permissions": {"push": True}})),
+            "repos/sample-org/docs": gh.Result(0, json.dumps({"node_id": "R_docs", "full_name": "sample-org/docs", "default_branch": "main", "private": True, "fork": False,
+                                                               "owner": {"login": "Sample-Org"}, "permissions": {"push": True}})),
+            "graphql": gh.Result(0, project()),
+            "orgs/sample-org/issue-fields": gh.Result(0, json.dumps([{"id": "IF1", "name": "Approved", "data_type": "single_select",
+                                                                       "options": [{"id": "o1", "name": "Yes"}, {"id": "o2", "name": "No"}]}])),
+            f"repos/sample-org/web/contents/{IDENT}?ref=main": fail("gh: Not Found (HTTP 404)"),
+            f"repos/sample-org/web/contents/{APPROVERS}?ref=develop": gh.Result(0, json.dumps(
+                [{"name": "main.txt", "path": f"{APPROVERS}/main.txt", "type": "file"}])),
+            f"repos/sample-org/web/contents/{APPROVERS}/main.txt?ref=develop": gh.Result(0, b64("# approvers\n4242\n")),
+            "repos/sample-org/web/labels/issue-watch%3Atrigger": gh.Result(0, json.dumps({"name": "issue-watch:trigger"})),
+            "repos/sample-org/web/collaborators/lou-sample/permission": gh.Result(0, json.dumps({"permission": "write"})),
+            "repos/sample-org/web/milestones?state=open": gh.Result(0, "[]"),
+        }
+
+    def run(self, args):
+        self.calls.append(list(args))
+        if args[:2] == ["auth", "status"]:
+            key = "auth status"
+        elif args[0] == "api":
+            key = "graphql" if args[1] == "graphql" else args[1]
+        else:
+            key = " ".join(args)
+        return self.answers.get(key) or gh.Result(1, "", f"fake: no answer for {key}")
+
+    def write_calls(self):
+        return [c for c in self.calls if any(f in c for f in ("-X", "--method", "--input")) or "mutation" in " ".join(c).lower()]
+
+
+@pytest.fixture
+def world(monkeypatch):
+    w = World()
+    monkeypatch.setattr(gh, "default_transport", lambda: w)
+    real = gh.Gh
+    monkeypatch.setattr(iterplan.ghmod, "Gh", lambda cfg: real(cfg, sleep=lambda s: None))
+    monkeypatch.setattr(state, "utc_now", lambda: NOW)
+    return w
+
+
+@pytest.fixture
+def engine(tmp_path, monkeypatch):
+    """A fake `superclaude` on the PATH: reports a version and lists the three review subcommands."""
+    bindir = tmp_path / "bin"
+    bindir.mkdir()
+    exe = bindir / "superclaude"
+    exe.write_text('#!/bin/sh\ncase "$1" in\n  --version) echo "superclaude 0.0-test" ;;\n  review) echo "usage: superclaude review {merge,ledger,fixcheck}" ;;\nesac\n')
+    exe.chmod(exe.stat().st_mode | stat.S_IXUSR)
+    monkeypatch.setenv("PATH", str(bindir))
+    return exe
+
+
+def team(tmp_path, edit=None):
+    raw = copy.deepcopy(SAMPLE)
+    raw["run_root"] = str(tmp_path / "runs")
+    if edit:
+        edit(raw)
+    p = tmp_path / "team.json"
+    p.write_text(json.dumps(raw))
+    return p
+
+
+def drive(capsys, *argv):
+    code = iterplan.main(list(argv))
+    out = capsys.readouterr().out
+    lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
+    assert len(lines) == 1, out
+    return code, lines[0], out
+
+
+def runs(tmp_path):
+    root = tmp_path / "runs"
+    return sorted(root.iterdir()) if root.exists() else []
+
+
+def intake(capsys, tmp_path, *extra, edit=None):
+    return drive(capsys, "intake", "--config", str(team(tmp_path, edit)), "--session", "s1", *extra)
+
+
+def no_branches(raw):
+    del raw["repositories"][0]["branches"]
+
+
+# ---------------------------------------------------------------- a clean intake
+def test_a_clean_intake_leaves_a_lock_facts_a_config_copy_and_a_stub_record(world, engine, tmp_path, capsys):
+    code, line, out = intake(capsys, tmp_path)
+    assert code == 0 and " intake ok " in line
+    (run_dir,) = runs(tmp_path)
+    run = state.open_run(run_dir)
+    assert run.p("run.lock").is_file() and state.lock_holder(run)["session"] == "s1"
+    assert run.p("config.lock.json").read_bytes() == (tmp_path / "team.json").read_bytes()
+    record = run.p("record.md").read_text()
+    assert record.splitlines()[0] == "Status: incomplete" and "RF_PLACEHOLDER" not in record and "Models: session=" in record
+    for w in (8, 11, 12):
+        assert f"wave {w} not built in this version" in record.splitlines()
+        assert state.ENDS[w](run), w
+    assert state.ENDS[0](run) and state.latest(run, "intake", 0)["status"] == "ok"
+    facts = json.loads(run.p("facts.json").read_text())
+    web = facts["repositories"]["WEB"]
+    assert facts["iteration"]["title"] == "Iteration 4" and facts["iteration"]["id"] == "it4"
+    assert facts["ending_iteration"]["title"] == "Iteration 3"
+    assert web["approver_rule"] == "yes" and web["watcher_ready"] is True and web["roles"]["daily"]["source"] == "config"
+    assert web["default_branch"] == "main" and web["daily_differs_from_default"] is True
+    assert facts["project_write"] == "unknown" and facts["config"]["sha256"] and facts["writer"]["type"] == "User"
+    assert facts["release"]["status"]["option_id"] == "s-Ready" and facts["release"]["approved"]["option_id"] == "o1"
+    assert "approver_rule=WEB:yes" in line and "project_write=unknown" in line and "watcher_ready=WEB" in line
+    assert world.write_calls() == []
+
+
+def test_the_intake_line_and_files_carry_no_token_and_no_login(world, engine, tmp_path, capsys):
+    world.answers["user"] = fail(f"HTTP 401 bad credentials {TOKEN}")
+    code, line, out = intake(capsys, tmp_path)
+    assert code == 3 and "E-ITER-GH-READ" in line and TOKEN not in out and not runs(tmp_path)
+    world.answers["user"] = gh.Result(0, json.dumps({"login": "kim-sample", "id": 4242, "type": "User"}))
+    code, line, out = intake(capsys, tmp_path)
+    assert code == 0 and "kim-sample" not in out and "lou-sample" not in out and TOKEN not in out
+    assert TOKEN not in state.open_run(runs(tmp_path)[0]).p("facts.json").read_text()
+
+
+# ---------------------------------------------------------------- the stops
+def test_a_writer_mismatch_exits_4_and_makes_no_run(world, engine, tmp_path, capsys):
+    world.answers["user"] = gh.Result(0, json.dumps({"login": "someone-else", "id": 1, "type": "User"}))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 4 and "E-ITER-WRITER" in line and not runs(tmp_path)
+
+
+def test_no_gh_sign_in_exits_4_before_any_other_call(world, engine, tmp_path, capsys):
+    world.answers["auth status"] = fail("not logged in")
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 4 and "E-ITER-GH-AUTH" in line
+    assert all(c[:2] == ["auth", "status"] for c in world.calls)
+
+
+def test_a_missing_or_incomplete_review_engine_exits_2(world, tmp_path, monkeypatch, capsys):
+    monkeypatch.setenv("PATH", str(tmp_path / "nowhere"))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 2 and "E-ITER-NO-REVIEW-ENGINE" in line and not runs(tmp_path)
+    bindir = tmp_path / "bin"
+    bindir.mkdir()
+    exe = bindir / "superclaude"
+    exe.write_text('#!/bin/sh\ncase "$1" in\n  --version) echo v ;;\n  review) echo "merge ledger" ;;\nesac\n')
+    exe.chmod(0o755)
+    monkeypatch.setenv("PATH", str(bindir))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 2 and "E-ITER-NO-REVIEW-ENGINE" in line and "fixcheck" in line and not runs(tmp_path)
+
+
+def test_a_config_that_is_missing_or_invalid_exits_2(world, engine, tmp_path, capsys):
+    code, line, _ = drive(capsys, "intake", "--config", str(tmp_path / "absent.json"), "--session", "s1")
+    assert code == 2 and "E-ITER-CONFIG-MISSING" in line
+    code, line, _ = intake(capsys, tmp_path, edit=lambda raw: raw.update({"surprise": 1}))
+    assert code == 2 and "E-ITER-CONFIG-INVALID" in line and not runs(tmp_path)
+
+
+def test_repositories_are_checked_for_owner_fork_parent_and_readability(world, engine, tmp_path, capsys):
+    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps({"full_name": "sample-org/web", "default_branch": "main", "owner": {"login": "other-org"}, "permissions": {}}))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 4 and "E-ITER-REPO-REFUSED" in line
+    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps({"full_name": "sample-org/web", "node_id": "R_web", "default_branch": "main", "owner": {"login": "sample-org"}, "permissions": {"push": True}}))
+    world.answers["repos/sample-org/docs"] = gh.Result(0, json.dumps({"full_name": "sample-org/docs", "default_branch": "main", "owner": {"login": "sample-org"}, "fork": True,
+                                                                       "parent": {"full_name": "Sample-Org/Web"}}))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 4 and "E-ITER-REPO-REFUSED" in line and "fork parent" in line
+    world.answers["repos/sample-org/docs"] = fail("HTTP 404 Not Found")
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 3 and "E-ITER-REPO-UNREADABLE" in line and not runs(tmp_path)
+
+
+def test_a_renamed_or_recreated_repository_exits_4_naming_both(world, engine, tmp_path, capsys):
+    web = json.loads(world.answers["repos/sample-org/web"].out)
+    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps({**web, "full_name": "sample-org/web-renamed"}))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 4 and "E-ITER-REPO-RENAMED" in line and "sample-org/web" in line and "sample-org/web-renamed" in line and not runs(tmp_path)
+    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps(web))
+    assert intake(capsys, tmp_path)[0] == 0
+    (run_dir,) = runs(tmp_path)
+    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps({**web, "node_id": "R_other"}))
+    code, line, _ = drive(capsys, "intake", "--run", str(run_dir), "--session", "s1")
+    assert code == 4 and "E-ITER-REPO-RENAMED" in line and "node id" in line
+
+
+def test_the_iteration_is_picked_by_start_date_or_named_and_must_exist(world, engine, tmp_path, capsys):
+    code, line, _ = intake(capsys, tmp_path, "--iteration", "Iteration 9")
+    assert code == 2 and "E-ITER-NO-ITERATION" in line and not runs(tmp_path)
+    world.answers["graphql"] = gh.Result(0, project(iterations=[{"id": "it3", "title": "Iteration 3", "startDate": "2026-11-30", "duration": 14}]))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 2 and "E-ITER-NO-ITERATION" in line
+    code, line, _ = intake(capsys, tmp_path, "--iteration", "Iteration 3")
+    assert code == 0
+    facts = json.loads(state.open_run(runs(tmp_path)[0]).p("facts.json").read_text())
+    assert facts["iteration"]["title"] == "Iteration 3" and facts["ending_iteration"]["title"] == "Iteration 3"
+
+
+def test_a_project_that_lacks_the_iteration_field_exits_2(world, engine, tmp_path, capsys):
+    world.answers["graphql"] = gh.Result(0, project(with_iteration=False))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 2 and "E-ITER-PROJECT-FIELD" in line and not runs(tmp_path)
+    world.answers["graphql"] = gh.Result(0, json.dumps({"data": {"organization": {"projectV2": None}}}))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 2 and "E-ITER-PROJECT-FIELD" in line
+
+
+# ---------------------------------------------------------------- the branch-role wait
+def test_an_unresolved_branch_role_waits_and_a_ruling_lets_the_same_run_continue(world, engine, tmp_path, capsys):
+    code, line, out = intake(capsys, tmp_path, edit=no_branches)
+    assert code == 5 and " intake wait " in line
+    assert out.count("DECISION NEEDED:") == 1 and "WEB:daily" in out and "live default branch is main" in out
+    (run_dir,) = runs(tmp_path)
+    run = state.open_run(run_dir)
+    assert not state.ENDS[0](run) and json.loads(run.p("facts.json").read_text())["unresolved_roles"]
+    src = 'Kim: "daily is develop"'
+    for role, name in (("daily", "develop"), ("release", "trunk")):
+        c, _, _ = drive(capsys, "ruling", "add", "--run", str(run_dir), "--session", "s1", "--kind", "branch-role", "--key", f"WEB:{role}",
+                        "--value", name, "--reason", "named by the approver", "--source", src)
+        assert c == 0
+    code, line, _ = drive(capsys, "intake", "--run", str(run_dir), "--session", "s1")
+    assert code == 0 and state.ENDS[0](run)
+    facts = json.loads(run.p("facts.json").read_text())
+    assert facts["repositories"]["WEB"]["roles"]["daily"] == {"name": "develop", "source": "ruling:R1"}
+    assert facts["repositories"]["WEB"]["approver_rule"] == "yes"  # read on the ruled daily branch, never the default
+    assert len(runs(tmp_path)) == 1
+
+
+def test_an_identity_file_resolves_roles_and_refuses_a_config_map(world, engine, tmp_path, capsys):
+    ident = json.dumps({"branch_roles": {"daily": "develop", "release": "trunk"}})
+    world.answers[f"repos/sample-org/web/contents/{IDENT}?ref=main"] = gh.Result(0, b64(ident))
+    world.answers["repos/sample-org/web/branches/main"] = gh.Result(0, json.dumps({"commit": {"sha": "c0ffee"}}))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 2 and "identity file" in line and not runs(tmp_path)
+    code, line, _ = intake(capsys, tmp_path, edit=no_branches)
+    assert code == 0
+    roles = json.loads(state.open_run(runs(tmp_path)[0]).p("facts.json").read_text())["repositories"]["WEB"]
+    assert roles["roles"]["daily"]["source"] == "identity-file@c0ffee" and roles["identity_file"]["ref"] == "main"
+
+
+# ---------------------------------------------------------------- watcher facts and the approver rule
+def test_a_missing_trigger_label_makes_the_repository_not_watcher_ready(world, engine, tmp_path, capsys):
+    world.answers["repos/sample-org/web/labels/issue-watch%3Atrigger"] = fail("gh: Not Found (HTTP 404)")
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 0 and "watcher_ready=none" in line
+    web = json.loads(state.open_run(runs(tmp_path)[0]).p("facts.json").read_text())["repositories"]["WEB"]
+    assert web["watcher_ready"] is False and web["trigger_label_exists"] is False and "trigger label" in web["reasons"][0]
+
+
+def test_a_project_name_that_does_not_resolve_makes_every_repository_not_ready(world, engine, tmp_path, capsys):
+    world.answers["graphql"] = gh.Result(0, project(pipeline=("None", "Worktree", "Full")))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 0 and "watcher_ready=none" in line
+    facts = json.loads(state.open_run(runs(tmp_path)[0]).p("facts.json").read_text())
+    assert facts["release"]["problems"] and facts["repositories"]["WEB"]["watcher_ready"] is False
+
+
+@pytest.mark.parametrize("listing,expected", [
+    ("mine", "yes"), ("other", "no"), ("absent", "unknown"), ("unreadable", "unknown"),
+])
+def test_the_approver_rule_is_yes_no_or_unknown(world, engine, tmp_path, capsys, listing, expected):
+    path = f"repos/sample-org/web/contents/{APPROVERS}/main.txt?ref=develop"
+    if listing == "other":
+        world.answers[path] = gh.Result(0, b64("999\n"))
+    elif listing == "absent":
+        world.answers[f"repos/sample-org/web/contents/{APPROVERS}?ref=develop"] = fail("gh: Not Found (HTTP 404)")
+    elif listing == "unreadable":
+        world.answers[path] = gh.Result(0, json.dumps({"type": "dir"}))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 0 and f"approver_rule=WEB:{expected}" in line
+
+
+def test_a_writer_that_is_not_a_user_account_has_approver_rule_no(world, engine, tmp_path, capsys):
+    world.answers["user"] = gh.Result(0, json.dumps({"login": "kim-sample", "id": 4242, "type": "Bot"}))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 0 and "approver_rule=WEB:no" in line
+
+
+def test_live_access_disagreements_are_recorded(world, engine, tmp_path, capsys):
+    world.answers["repos/sample-org/web/collaborators/lou-sample/permission"] = gh.Result(0, json.dumps({"permission": "read"}))
+    code, _, _ = intake(capsys, tmp_path)
+    facts = json.loads(state.open_run(runs(tmp_path)[0]).p("facts.json").read_text())
+    assert code == 0 and facts["access_mismatches"] == [{"person": "lou", "repository": "WEB", "config": "write", "live": "read"}]
+
+
+# ---------------------------------------------------------------- resume and amend
+def test_a_rerun_with_a_changed_team_file_is_refused_and_amend_takes_it_in(world, engine, tmp_path, capsys):
+    intake(capsys, tmp_path)
+    (run_dir,) = runs(tmp_path)
+    run = state.open_run(run_dir)
+    for w in range(1, 14):
+        state.write_receipt(run, f"v{w}", w, "ok")
+    assert state.stale_waves(run) == []
+    raw = json.loads((tmp_path / "team.json").read_text())
+    raw["release"]["status_word"] = "plan"
+    (tmp_path / "team.json").write_text(json.dumps(raw))
+    code, line, _ = drive(capsys, "intake", "--run", str(run_dir), "--session", "s1")
+    assert code == 2 and "intake --amend" in line
+    code, line, _ = drive(capsys, "intake", "--amend", "--run", str(run_dir), "--session", "s1")
+    assert code == 0 and "config_changes=release" in line
+    assert json.loads(run.p("config.lock.json").read_text())["release"]["status_word"] == "plan"
+    assert state.stale_waves(run) == [10, 11, 12, 13]                      # wave 10 onward, never 9
+    (row,) = [r for r in tables.read(run.p("rulings.tsv")) if r["kind"] == "config-change"]
+    assert row["key"] == "release" and row["by"] == "session"
+    assert any(run.p("backup").glob("before-intake-*"))
+
+
+@pytest.mark.parametrize("key,mutate,first_stale", [
+    ("clickup_skill", lambda raw: raw.update({"clickup_skill": "none"}), 13),
+    ("publish_monitor", lambda raw: raw.update({"publish_monitor": 2}), 12),
+    ("writes", lambda raw: raw["writes"].update({"blocked-by": False, "blocked-by-remove": False, "trigger-label": False}), 10),
+    ("people.launch", lambda raw: raw["people"][1].update({"launch": "watcher"}), 8),
+    ("repositories.watched", lambda raw: raw["repositories"][0].update({"watched": False}), 8),
+    ("tasks", lambda raw: raw.update({"tasks": {"min_stories": 3}}), 7),
+    ("features", lambda raw: raw["features"][0].update({"themes": []}), 3),
+])
+def test_amend_marks_stale_only_the_waves_the_changed_key_feeds(world, engine, tmp_path, capsys, key, mutate, first_stale):
+    intake(capsys, tmp_path)
+    (run_dir,) = runs(tmp_path)
+    run = state.open_run(run_dir)
+    for w in range(1, 14):
+        state.write_receipt(run, f"v{w}", w, "ok")
+    raw = json.loads((tmp_path / "team.json").read_text())
+    mutate(raw)
+    (tmp_path / "team.json").write_text(json.dumps(raw))
+    code, line, _ = drive(capsys, "intake", "--amend", "--run", str(run_dir), "--session", "s1")
+    assert code == 0, line
+    stale = state.stale_waves(run)
+    assert stale == list(range(first_stale, 14)), (key, stale)
+
+
+def test_clickup_skill_change_marks_wave_13_only(world, engine, tmp_path, capsys):
+    intake(capsys, tmp_path)
+    (run_dir,) = runs(tmp_path)
+    run = state.open_run(run_dir)
+    for w in range(1, 14):
+        state.write_receipt(run, f"v{w}", w, "ok")
+    raw = json.loads((tmp_path / "team.json").read_text())
+    raw["clickup_skill"] = "none"
+    (tmp_path / "team.json").write_text(json.dumps(raw))
+    plan_before = state.plan_hash(run)
+    assert drive(capsys, "intake", "--amend", "--run", str(run_dir), "--session", "s1")[0] == 0
+    assert state.stale_waves(run) == [13]
+    assert state.plan_hash(run) == plan_before  # an approval stands: the key feeds only the close of the run
+    raw["release"]["trigger_label"] = "issue-watch:trigger"
+    raw["release"]["status_word"] = "plan"
+    (tmp_path / "team.json").write_text(json.dumps(raw))
+    assert drive(capsys, "intake", "--amend", "--run", str(run_dir), "--session", "s1")[0] == 0
+    assert state.plan_hash(run) != plan_before      # a write-affecting key voids it
+
+
+def test_amend_refuses_a_key_that_needs_a_new_run_and_changes_nothing(world, engine, tmp_path, capsys):
+    intake(capsys, tmp_path)
+    (run_dir,) = runs(tmp_path)
+    run = state.open_run(run_dir)
+    before = run.p("config.lock.json").read_bytes()
+    raw = json.loads((tmp_path / "team.json").read_text())
+    raw["project_number"] = 4
+    (tmp_path / "team.json").write_text(json.dumps(raw))
+    code, line, _ = drive(capsys, "intake", "--amend", "--run", str(run_dir), "--session", "s1")
+    assert code == 2 and "E-ITER-CONFIG-INVALID" in line and "new run" in line
+    raw["project_number"] = 3
+    raw["repositories"][0]["in_scope"] = False
+    raw["repositories"][1]["in_scope"] = True
+    raw["repositories"][1]["handoff_home"] = True
+    raw["repositories"][0]["handoff_home"] = False
+    (tmp_path / "team.json").write_text(json.dumps(raw))
+    code, line, _ = drive(capsys, "intake", "--amend", "--run", str(run_dir), "--session", "s1")
+    assert code == 2 and "E-ITER-CONFIG-INVALID" in line
+    assert run.p("config.lock.json").read_bytes() == before
+    assert not run.p("rulings.tsv").exists() or not tables.read(run.p("rulings.tsv"))
+
+
+def test_amend_needs_a_run_and_a_lock(world, engine, tmp_path, capsys):
+    code, line, _ = intake(capsys, tmp_path, "--amend")
+    assert code == 2 and "--run" in line
+    intake(capsys, tmp_path)
+    (run_dir,) = runs(tmp_path)
+    code, line, _ = drive(capsys, "intake", "--amend", "--run", str(run_dir), "--session", "intruder")
+    assert code == 4 and "E-ITER-RUN-LOCKED" in line
+
+
+# ---------------------------------------------------------------- the first wave each config key feeds
+def test_the_first_wave_a_config_key_feeds():
+    f = state.config_first_wave
+    assert f("release.trigger_label") == 10 and f("writes.blocked-by") == 10 and f("features[].themes[]") == 3
+    assert f("people[].launch") == 8 and f("people[].name") == 6 and f("repositories[].watched") == 8 and f("repositories[].repo") == 1
+    assert f("clickup_skill") == 13 and f("publish_skill") == 12 and f("tasks.min_stories") == 7 and f("some_new_key") == 1


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 86b02590e..ee37dc62e 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -362,7 +362,7 @@ def _intake(ctx: Ctx) -> Result:
                                json.loads(Path(loaded["path"]).read_bytes()))
         wanted = a.iteration or (recorded["iteration"]["title"] if recorded else None)
         rows = intake.load_rulings(existing) if existing is not None else []
-        facts, waits = intake.gather(ghmod.Gh(loaded["config"]), loaded, rows, wanted, ctx.now)
+        facts, waits = intake.gather(ghmod.Gh(loaded["config"]), loaded, rows, wanted, ctx.now, recorded)
         changed: list = []
         if existing is None:
             model = a.session_model or os.environ.get("ANTHROPIC_MODEL") or "not reported"
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py
index a1f4725f5..fd4ced0d3 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py
@@ -64,7 +64,10 @@ def read_writer(g: ghmod.Gh, cfg: dict) -> dict:
     return {"person": writer["id"], "login": login, "id": user.get("id"), "type": user.get("type", ""), "source": "gh api user"}
 
 
-def read_repositories(g: ghmod.Gh, cfg: dict) -> dict:
+def read_repositories(g: ghmod.Gh, cfg: dict, recorded: dict | None = None) -> dict:
+    """Every configured repository, read live. A live full name that is not the configured one (a rename or transfer GitHub
+    redirects), or a node id that differs from the one a resumed run recorded (a repository deleted and made again under the
+    name), is `E-ITER-REPO-RENAMED` (exit 4, naming both)."""
     out: dict = {}
     parents: dict = {}
     for r in cfg["repositories"]:
@@ -75,6 +78,12 @@ def read_repositories(g: ghmod.Gh, cfg: dict) -> dict:
         owner = str((body.get("owner") or {}).get("login", ""))
         if owner.lower() != cfg["organization"].lower():
             raise IntakeError("E-ITER-REPO-REFUSED", f"repository {r['key']} is not owned by the configured organization", 4)
+        live_name = str(body.get("full_name") or "")
+        if live_name.lower() != r["repo"].lower():
+            raise IntakeError("E-ITER-REPO-RENAMED", f"repository {r['key']} is configured as {r['repo']} but GitHub says {live_name or 'nothing'}", 4)
+        was = ((recorded or {}).get(r["key"]) or {}).get("node_id")
+        if was and body.get("node_id") != was:
+            raise IntakeError("E-ITER-REPO-RENAMED", f"repository {r['key']} is {r['repo']} but its node id differs from the one this run recorded", 4)
         parent = (body.get("parent") or {}).get("full_name") if body.get("fork") else None
         if parent:
             parents[r["key"]] = parent.lower()
@@ -281,12 +290,14 @@ def people_access(g: ghmod.Gh, cfg: dict, repos: dict, writer: dict) -> tuple[di
 
 
 # ---------------------------------------------------------------- gather
-def gather(g: ghmod.Gh, loaded: dict, rulings_rows: list, wanted_iteration: str | None, now: datetime) -> tuple[dict, list]:
-    """Every live read of wave 0. Returns (facts, waits); a stop raises, nothing is written."""
+def gather(g: ghmod.Gh, loaded: dict, rulings_rows: list, wanted_iteration: str | None, now: datetime,
+           recorded: dict | None = None) -> tuple[dict, list]:
+    """Every live read of wave 0. Returns (facts, waits); a stop raises, nothing is written. `recorded` is the facts.json of a
+    resumed run, whose repository node ids must still match."""
     cfg = loaded["config"]
     check_auth(g)
     writer = read_writer(g, cfg)
-    repos = read_repositories(g, cfg)
+    repos = read_repositories(g, cfg, (recorded or {}).get("repositories"))
     project = read_project(g, cfg)
     today = now.astimezone(ZoneInfo(cfg["time_zone"])).date()
     target, ending = pick_iteration(project["iterations"], wanted_iteration, today)
diff --git a/tests/skills/iteration_plan/test_intake.py b/tests/skills/iteration_plan/test_intake.py
index 18b22d5ec..294e92309 100644
--- a/tests/skills/iteration_plan/test_intake.py
+++ b/tests/skills/iteration_plan/test_intake.py
@@ -51,9 +51,9 @@ class World:
         self.answers = {
             "auth status": gh.Result(0, ""),
             "user": gh.Result(0, json.dumps({"login": "kim-sample", "id": 4242, "type": "User"})),
-            "repos/sample-org/web": gh.Result(0, json.dumps({"node_id": "R_web", "default_branch": "main", "private": True, "fork": False,
+            "repos/sample-org/web": gh.Result(0, json.dumps({"node_id": "R_web", "full_name": "sample-org/web", "default_branch": "main", "private": True, "fork": False,
                                                               "owner": {"login": "sample-org"}, "permissions": {"push": True}})),
-            "repos/sample-org/docs": gh.Result(0, json.dumps({"node_id": "R_docs", "default_branch": "main", "private": True, "fork": False,
+            "repos/sample-org/docs": gh.Result(0, json.dumps({"node_id": "R_docs", "full_name": "sample-org/docs", "default_branch": "main", "private": True, "fork": False,
                                                                "owner": {"login": "Sample-Org"}, "permissions": {"push": True}})),
             "graphql": gh.Result(0, project()),
             "orgs/sample-org/issue-fields": gh.Result(0, json.dumps([{"id": "IF1", "name": "Approved", "data_type": "single_select",
@@ -206,11 +206,11 @@ def test_a_config_that_is_missing_or_invalid_exits_2(world, engine, tmp_path, ca
 
 
 def test_repositories_are_checked_for_owner_fork_parent_and_readability(world, engine, tmp_path, capsys):
-    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps({"default_branch": "main", "owner": {"login": "other-org"}, "permissions": {}}))
+    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps({"full_name": "sample-org/web", "default_branch": "main", "owner": {"login": "other-org"}, "permissions": {}}))
     code, line, _ = intake(capsys, tmp_path)
     assert code == 4 and "E-ITER-REPO-REFUSED" in line
-    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps({"default_branch": "main", "owner": {"login": "sample-org"}, "permissions": {"push": True}}))
-    world.answers["repos/sample-org/docs"] = gh.Result(0, json.dumps({"default_branch": "main", "owner": {"login": "sample-org"}, "fork": True,
+    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps({"full_name": "sample-org/web", "node_id": "R_web", "default_branch": "main", "owner": {"login": "sample-org"}, "permissions": {"push": True}}))
+    world.answers["repos/sample-org/docs"] = gh.Result(0, json.dumps({"full_name": "sample-org/docs", "default_branch": "main", "owner": {"login": "sample-org"}, "fork": True,
                                                                        "parent": {"full_name": "Sample-Org/Web"}}))
     code, line, _ = intake(capsys, tmp_path)
     assert code == 4 and "E-ITER-REPO-REFUSED" in line and "fork parent" in line
@@ -219,6 +219,19 @@ def test_repositories_are_checked_for_owner_fork_parent_and_readability(world, e
     assert code == 3 and "E-ITER-REPO-UNREADABLE" in line and not runs(tmp_path)
 
 
+def test_a_renamed_or_recreated_repository_exits_4_naming_both(world, engine, tmp_path, capsys):
+    web = json.loads(world.answers["repos/sample-org/web"].out)
+    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps({**web, "full_name": "sample-org/web-renamed"}))
+    code, line, _ = intake(capsys, tmp_path)
+    assert code == 4 and "E-ITER-REPO-RENAMED" in line and "sample-org/web" in line and "sample-org/web-renamed" in line and not runs(tmp_path)
+    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps(web))
+    assert intake(capsys, tmp_path)[0] == 0
+    (run_dir,) = runs(tmp_path)
+    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps({**web, "node_id": "R_other"}))
+    code, line, _ = drive(capsys, "intake", "--run", str(run_dir), "--session", "s1")
+    assert code == 4 and "E-ITER-REPO-RENAMED" in line and "node id" in line
+
+
 def test_the_iteration_is_picked_by_start_date_or_named_and_must_exist(world, engine, tmp_path, capsys):
     code, line, _ = intake(capsys, tmp_path, "--iteration", "Iteration 9")
     assert code == 2 and "E-ITER-NO-ITERATION" in line and not runs(tmp_path)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:67 anchor="`E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION`)" chk=n,n,n,y family=named-stop-code-without-raise first=start origin=new: nothing raises E-ITER-REPO-RENAMED; the live full name and node id are never compared
Saved-probe re-check hit locations (may be empty): 70:    name), is `E-ITER-REPO-RENAMED` (exit 4, naming both)."""
83:            raise IntakeError("E-ITER-REPO-RENAMED", f"repository {r['key']} is configured as {r['repo']} but GitHub says {live_name or 'nothing'}", 4)
86:            raise IntakeError("E-ITER-REPO-RENAMED", f"repository {r['key']} is {r['repo']} but its node id differs from the one this run recorded", 4)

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
