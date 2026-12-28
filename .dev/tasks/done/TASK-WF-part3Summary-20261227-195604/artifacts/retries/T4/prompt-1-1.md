2e65479ff623ab75f2c0b1da504870a95206d2b6
Review one task for spec compliance.

Task brief: ## Task 4: Match the repository without letter case and keep a failed read apart

In `issue_prepare.py`: the watcher config and the `projects` entry of the defaults file match `repo` with `casefold()` (C-0809). When `read_org_fields` or `read_field_values` returns None, the field items are reported as `lookup failed`, nothing is posted, and the priority check says the field was not checked, as it does for the Project (C-0810) (F4).

Acceptance criteria:
- A config or defaults entry written in another letter case is found and `project_mismatch` still fires.
- A failed read of the field list or of the issue's values (F4) posts nothing and never prints `field unset` or `mismatch (field)`. Both tests in `tests/skills/test_issue_prepare.py` fail without the fix.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:528
- `uv run pytest tests/skills/test_issue_prepare.py -q` passes.


AC ids in order:
T4.AC1: A config or defaults entry written in another letter case is found and `project_mismatch` still fires.
T4.AC2: A failed read of the field list or of the issue's values (F4) posts nothing and never prints `field unset` or `mismatch (field)`. Both tests in `tests/skills/test_issue_prepare.py` fail without the fix.
T4.AC3: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:528
T4.AC4: `uv run pytest tests/skills/test_issue_prepare.py -q` passes.

Coordinator instruction given during the build; it overrides the task text where they differ: "[coordinator] While you build part 3, from my review (not blocking): match the whole origin address as origin_repo.py:66-69 does and test a lookalike name such as IronClaude-x; check repo is text before lower-casing it in issue_prepare.py:528 so a malformed config does not crash; report the estimate helper copy finding as partly fixed."
Global constraints: 

- One pull request for this part; no follow-up issues. Part 4 is not touched.
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Do not run the formatter on `eval_allowed_files.py`; `pyproject.toml` freezes its formatting.
- Do not edit `refs/estimate.md`: the shipped estimate table holds a hash of its text.
- Change no stop code, output key or command line of a script unless its task says so.
- Scripts named below are under `src/superclaude/skills/sc-issue-protocol/scripts/`.


Start sha: 2e65479ff623ab75f2c0b1da504870a95206d2b6
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/labels.md b/src/superclaude/skills/sc-issue-protocol/refs/labels.md
index 76260a2939..b2011fb7e2 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/labels.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/labels.md
@@ -48,6 +48,7 @@ The Priority issue field is the source of an issue's priority; the `## Priority`
 - Labels are checked, never written or removed: the repository has no priority label today, so a label that disagrees is reported as a mismatch and left alone.
 - A missing organization field, option, Project, item, Project field or Project option is a `not set` line and never a STOP; nothing is created. A mismatch makes the helper print `prepare: partial`.
 - A Project result that is not a confirmed absence is never `agree`: a failed read, a Project the helper cannot choose (`project_ambiguous`), a Project other than the watcher's (`project_mismatch`) and more than one live item all show `project unread` and end `unchecked (project not checked)`, and the run is `prepare: partial`. Only no Project at all, an issue that is on no Project after every membership read, and a Project without a Priority field or option stay `n/a` or `not set` as before.
+- A failed read of the organization's fields or of the issue's values is never `unset`: the field items say `lookup failed`, nothing is posted, the check shows `field unread` and ends `unchecked (field not checked)`. A failed read-back after the POST ends the same way.
 
 ## At run time
 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
index b409271970..54ab8bbaf2 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -514,7 +514,9 @@ def load_watcher_settings(config_dir: Path, repo: str) -> Settings:
         if _valid_name(defaults.get("trigger_label")):
             trigger = defaults["trigger_label"]
         projects = defaults.get("projects")
-        mapped = projects.get(repo) if isinstance(projects, dict) else None
+        pairs = projects.items() if isinstance(projects, dict) else ()
+        wanted = repo.casefold()  # GitHub names ignore letter case
+        mapped = next((v for k, v in pairs if k.casefold() == wanted), None)
         if isinstance(mapped, str) and _PROJECT_ID.fullmatch(mapped):
             defaults_project = mapped
     config_project = None
@@ -525,7 +527,8 @@ def load_watcher_settings(config_dir: Path, repo: str) -> Settings:
         files = []
     for path in files:
         data = _read_json_object(path)
-        if not data or data.get("repo") != repo:
+        named = data.get("repo") if data else None
+        if not isinstance(named, str) or named.casefold() != repo.casefold():
             continue
         found = True
         project_id = data.get("project_id")
@@ -832,16 +835,21 @@ def sync_fields(ctx: Context, report: Report) -> None:
     Reads the organization's fields once and the issue's values once, writes only the
     values that differ in one POST, then reads the values back and compares option
     names. A field or option the organization lacks is reported, never created. The
-    Priority value found or read back goes to ``report.priority_seen["field"]``.
+    Priority value found or read back goes to ``report.priority_seen["field"]``. A
+    failed read is ``lookup failed``, posts nothing and sets
+    ``report.priority_seen["field_unread"]`` for the Priority field.
     """
     fields = read_org_fields(ctx)
     pending: list[tuple[str, str, object, str]] = []  # name, subject, field id, option
     current: dict[str, str] | None = None
+    values_read = False  # the issue's values are read once, and only when needed
     priority_options: list[str] = []
     for name, value in _wanted_fields(ctx):
         subject = f"field {name} {value}"
         if fields is None:
             report.not_set(name, subject, "lookup failed")
+            if name == "Priority":
+                report.priority_seen["field_unread"] = True
             continue
         found = fields.get(name.casefold())
         if found is None:
@@ -849,20 +857,24 @@ def sync_fields(ctx: Context, report: Report) -> None:
             continue
         field_id, options = found
         option = next((o for o in options if o.casefold() == value.casefold()), None)
+        if not values_read and (name == "Priority" or option is not None):
+            current, values_read = read_field_values(ctx), True
         if name == "Priority":
             # the existing value is saved before the requested option is judged, so the
             # check shows what the issue holds even when the option is missing
             priority_options = options
             if current is None:
-                current = read_field_values(ctx) or {}
-            report.priority_seen["field"] = _option_name(
-                options, current.get(str(field_id))
-            )
+                report.priority_seen["field_unread"] = True
+            else:
+                report.priority_seen["field"] = _option_name(
+                    options, current.get(str(field_id))
+                )
         if option is None:
             report.not_set(name, subject, "option not found")
             continue
-        if current is None:  # read once, and only when something may be written
-            current = read_field_values(ctx) or {}
+        if current is None:  # a failed read is not an unset field: post nothing
+            report.not_set(name, subject, "lookup failed")
+            continue
         if current.get(str(field_id)) == option.casefold():
             report.already(name, subject)
         else:
@@ -875,6 +887,8 @@ def sync_fields(ctx: Context, report: Report) -> None:
             report.not_set(name, subject, failure)
         return
     after = read_field_values(ctx)
+    if after is None and any(name == "Priority" for name, _, _, _ in pending):
+        report.priority_seen["field_unread"] = True
     for name, subject, field_id, option in pending:
         if name == "Priority" and after is not None:
             report.priority_seen["field"] = _option_name(
@@ -1264,7 +1278,8 @@ def priority_check(ctx: Context, report: Report, issue: Issue) -> None:
     """
     want = (ctx.priority or "").casefold()
     seen = report.priority_seen
-    field = seen.get("field")
+    field_unread = bool(seen.get("field_unread"))
+    field = "unread" if field_unread else seen.get("field")
     unread = bool(seen.get("project_unread"))
     project = (
         "unread" if unread else seen.get("project") if "project" in seen else "n/a"
@@ -1281,7 +1296,7 @@ def priority_check(ctx: Context, report: Report, issue: Issue) -> None:
         f"labels {','.join(levels) or 'none'} | body {ctx.priority}"
     )
     places = []
-    if field is None or field.casefold() != want:
+    if not field_unread and (field is None or field.casefold() != want):
         places.append("field")
     if (
         not unread
@@ -1291,8 +1306,10 @@ def priority_check(ctx: Context, report: Report, issue: Issue) -> None:
         places.append("project")
     if any(level != want for level in levels):
         places.append("labels")
-    if places or unread:
+    if places or unread or field_unread:
         reasons = [f"mismatch ({', '.join(places)})"] if places else []
+        if field_unread:
+            reasons.append("unchecked (field not checked)")
         if unread:
             reasons.append("unchecked (project not checked)")
         report.not_set("Priority check", f"priority check: {shown}", "; ".join(reasons))
diff --git a/tests/skills/test_issue_prepare.py b/tests/skills/test_issue_prepare.py
index 758d85ba05..4f9d9d25ac 100644
--- a/tests/skills/test_issue_prepare.py
+++ b/tests/skills/test_issue_prepare.py
@@ -139,6 +139,7 @@ class World:
             org_field(102, "Priority", ["Urgent", "High", "Medium", "Low"]),
         ]
         self.org_lookup_ok = True
+        self.values_reads_ok = 99  # reads of the issue's values that succeed
         self.field_values: dict[int, str] = {}  # field id -> selected option name
         self.field_posts: list[tuple[list[str], dict]] = []  # argv, body of each POST
         WORLDS.append(self)
@@ -213,6 +214,9 @@ class World:
                     return 1, "", "HTTP 404: Not Found"
                 return 0, json.dumps(self.org_fields), ""
             if argv[4].endswith("/issue-field-values"):
+                if self.values_reads_ok <= 0:
+                    return 1, "", "HTTP 502: Bad Gateway"
+                self.values_reads_ok -= 1
                 return 0, json.dumps(self._field_rows()), ""
             if "/collaborators/" in argv[4]:
                 permission = self.permissions.get(argv[4].split("/")[-2])
@@ -1892,3 +1896,47 @@ def test_every_watcher_prompt_stops_matching_once_the_flags_are_appended():
 def test_a_prepare_flag_on_a_stage_prompt_is_not_allowed():
     prompt = "/sc:issue --claim 9 --pipeline none --stage research --prepare"
     assert not launch.prompt_allowed(prompt)
+
+
+@pytest.mark.parametrize("watcher_repo", [REPO.upper(), REPO.lower()])
+def test_a_watcher_config_in_another_letter_case_still_applies(tmp_path, watcher_repo):
+    world = World()
+    config = write_config(
+        tmp_path, watcher={"repo": watcher_repo, "project_id": "PVT_kwDOelsewhere"}
+    )
+    _, lines = run(world, tmp_path, "--status", "research", config=config)
+    reason = "project not resolved (project_mismatch)"
+    assert f"not set: Status Research: {reason}" in lines
+    assert world.mutations == []
+
+
+def test_a_defaults_entry_in_another_letter_case_is_used(tmp_path):
+    world = World(projects=("PVT_kwDOother001", PROJECT))
+    config = write_config(tmp_path, defaults={"projects": {REPO.upper(): PROJECT}})
+    _, lines = run(world, tmp_path, "--status", "research", config=config)
+    assert "prepared: Status Research" in lines
+
+
+@pytest.mark.parametrize("repo", [None, 7, ["x"]])
+def test_a_watcher_config_whose_repo_is_not_text_is_ignored(tmp_path, repo):
+    world = World()
+    config = write_config(tmp_path, watcher={"repo": repo, "project_id": PROJECT})
+    code, lines = run(world, tmp_path, "--status", "research", config=config)
+    assert "note: watcher config: not found" in lines
+
+
+@pytest.mark.parametrize("broken", ["fields", "values", "read-back"])
+def test_a_failed_field_read_is_never_reported_as_unset(tmp_path, broken):
+    world = World()
+    if broken == "fields":
+        world.org_lookup_ok = False
+    else:
+        world.values_reads_ok = 0 if broken == "values" else 1
+    _, lines = run(world, tmp_path, *BOTH)
+    if broken != "read-back":
+        assert "not set: field Priority High: lookup failed" in lines
+        assert world.field_posts == []
+    check = next(line for line in lines if "priority check:" in line)
+    assert "field unread" in check
+    assert check.endswith("unchecked (field not checked)")
+    assert "field unset" not in check and "mismatch (field)" not in check

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
