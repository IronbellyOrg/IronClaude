7a947332af3cf15f36dc73b927443043929647cc
Review one task for spec compliance.

Task brief: ## Task 2: Build the config loader and the example team file

Depends on: Task 1

Create `<skill>/scripts/lib/config.py` (pure, standard library only) and `<skill>/templates/team.example.json`, and `tests/skills/iteration_plan/__init__.py` plus `test_config.py`. Implement design section 6 in full: closed keys with the key path in every `E-ITER-CONFIG-INVALID` refusal, the 64 KB regular-file limit, the pointer file of DV8 followed one level only (`{"schema": "iteration-plan-pointer/1", "config_path": ...}`, absolute or `~/`-led path, a pointer chain, an extra key or a relative path refused, a missing target is `E-ITER-CONFIG-MISSING`), no built-in defaults (a missing file is `E-ITER-CONFIG-MISSING`), the `writer` who must be the approver, the `release` object required when any repository has `watched: true`, `release.status_word` limited to its six words, the `features` and `tasks` fields (a feature id `other` refused, a theme in two features refused, two (feature id, person id) pairs with the same joined task id refused, including the fixed `other`), `launch`, `watched`, `branch_issue_pattern`, `clickup_skill` and `publish_skill` (pattern or `none`; defaults held in one constant in this file), `publish_monitor` (integer 0 to 3, default 3), `run_root`, and `writes` with both link kinds defaulting to `false`. Until increment I-3 a config that switches a blocked-by kind on is `E-ITER-CONFIG-INVALID`. The shipped example is a placeholder refused as shipped; the sample in design section 6 becomes a test fixture at `tests/skills/iteration_plan/fixtures/team-sample.json`.

Acceptance criteria:
- `test_config.py` passes with a refusal case beside a passing case for every rule listed above, including the example refused as shipped, a `writer` who is not the approver, a watched repository with no `release` object, `release.status_word` outside its six words, the pointer cases, `other` as a feature id, a theme in two features, the colliding task ids (`a-b` with `c` against `a` with `b-c`), `clickup_skill` and `publish_skill` outside their pattern beside `none` and the default, and `publish_monitor` of 4, -1 and `"3"` beside 0 and 3.
- A config with `writes` switching `blocked-by` or `blocked-by-remove` to `true` is refused with `E-ITER-CONFIG-INVALID`.
- `grep` of the module and of `templates/team.example.json` finds no real login, organization, repository or branch name.

AC ids (source order):
T2.AC1: `test_config.py` passes with a refusal case beside a passing case for every rule listed above, including the example refused as shipped, a `writer` who is not the approver, a watched repository with no `release` object, `release.status_word` outside its six words, the pointer cases, `other` as a feature id, a theme in two features, the colliding task ids (`a-b` with `c` against `a` with `b-c`), `clickup_skill` and `publish_skill` outside their pattern beside `none` and the default, and `publish_monitor` of 4, -1 and `"3"` beside 0 and 3.
T2.AC2: A config with `writes` switching `blocked-by` or `blocked-by-remove` to `true` is refused with `E-ITER-CONFIG-INVALID`.
T2.AC3: `grep` of the module and of `templates/team.example.json` finds no real login, organization, repository or branch name.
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
Start sha: 7a947332af3cf15f36dc73b927443043929647cc
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
index f571ef06f..6ecb9f615 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
@@ -313,7 +313,7 @@
     "left"
   ],
   "person_profile": [
-    "standard",
+    "normal",
     "light"
   ],
   "assign_rules": [
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/templates/team.example.json b/src/superclaude/skills/sc-iteration-plan-protocol/templates/team.example.json
new file mode 100644
index 000000000..bd64dcfba
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/templates/team.example.json
@@ -0,0 +1,20 @@
+{
+  "schema": "iteration-plan/1",
+  "organization": "<organization login>",
+  "project_number": 0,
+  "iteration_field": "<Project iteration field name>",
+  "time_zone": "<IANA time zone, for example Europe/Lisbon>",
+  "repositories": [
+    {"key": "<KEY>", "repo": "<organization>/<repository>", "in_scope": true, "handoff_home": true, "watched": false}
+  ],
+  "people": [
+    {"id": "<person id>", "name": "<name>", "login": "<GitHub login>", "role": "approver", "status": "active",
+     "access": {"<KEY>": "write"}, "capabilities": []}
+  ],
+  "writer": "<person id of the approver>",
+  "capability_tags": [],
+  "areas": [],
+  "features": [],
+  "handoff": {"folder": "<folder holding {iteration}>", "pr_role": "daily", "read_role": "release"},
+  "writes": {"blocked-by": false, "blocked-by-remove": false}
+}
diff --git a/tests/skills/iteration_plan/__init__.py b/tests/skills/iteration_plan/__init__.py
new file mode 100644
index 000000000..e69de29bb
diff --git a/tests/skills/iteration_plan/fixtures/team-sample.json b/tests/skills/iteration_plan/fixtures/team-sample.json
new file mode 100644
index 000000000..bb42e6d82
--- /dev/null
+++ b/tests/skills/iteration_plan/fixtures/team-sample.json
@@ -0,0 +1,21 @@
+{"schema": "iteration-plan/1", "organization": "sample-org", "project_number": 3,
+ "iteration_field": "Iteration", "time_zone": "Europe/Lisbon",
+ "repositories": [
+  {"key": "WEB", "repo": "sample-org/web", "in_scope": true, "handoff_home": true,
+   "watched": true, "branches": {"daily": "develop", "release": "main"}},
+  {"key": "DOCS", "repo": "sample-org/docs", "in_scope": false, "handoff_home": false}],
+ "people": [
+  {"id": "kim", "name": "Kim", "login": "kim-sample", "role": "approver", "status": "active",
+   "access": {"WEB": "write", "DOCS": "write"}, "capabilities": ["org-admin"]},
+  {"id": "lou", "name": "Lou", "login": "lou-sample", "role": "member", "status": "active",
+   "load": "light", "launch": "manual", "access": {"WEB": "write", "DOCS": "none"}, "capabilities": []}],
+ "writer": "kim",
+ "capability_tags": [{"tag": "org-admin", "meaning": "organization owner rights"}],
+ "areas": [{"id": "billing", "owner": "kim", "meaning": "billing", "title_words": ["invoice"]}],
+ "features": [{"id": "payments", "name": "Payments", "meaning": "Customers can pay and get correct invoices.",
+  "themes": ["Invoice fixes"]}],
+ "light_profile": {"sizes": ["XS", "S"], "max_share_percent": 15, "max_stories": 4, "exclude": ["dependency"]},
+ "handoff": {"folder": "plans/{iteration}/", "pr_role": "daily", "read_role": "release"},
+ "release": {"trigger_label": "issue-watch:trigger", "status_field": "Status", "status_word": "ready",
+  "pipeline_field": "Pipeline", "approved_field": "Approved", "approved_option": "Yes"},
+ "writes": {"blocked-by": false, "blocked-by-remove": false}}
diff --git a/tests/skills/iteration_plan/test_config.py b/tests/skills/iteration_plan/test_config.py
new file mode 100644
index 000000000..6258fb3c2
--- /dev/null
+++ b/tests/skills/iteration_plan/test_config.py
@@ -0,0 +1,267 @@
+"""Config loader tests (design section 6): one refusal case beside a passing case for every rule."""
+import copy
+import json
+import re
+import sys
+from pathlib import Path
+
+import pytest
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+sys.path.insert(0, str(SKILL / "scripts"))
+from lib import config  # noqa: E402
+
+SAMPLE = json.loads((Path(__file__).parent / "fixtures" / "team-sample.json").read_text())
+
+
+def sample():
+    return copy.deepcopy(SAMPLE)
+
+
+def refused(mut, path_part, code="E-ITER-CONFIG-INVALID"):
+    cfg = sample()
+    mut(cfg)
+    with pytest.raises(config.ConfigError) as ei:
+        config.validate(cfg)
+    assert ei.value.code == code
+    assert path_part in ei.value.key_path, (ei.value.key_path, ei.value.message)
+    return ei.value
+
+
+def passes(mut):
+    cfg = sample()
+    mut(cfg)
+    return config.validate(cfg)
+
+
+def write(tmp_path, obj, name="team.json"):
+    p = tmp_path / name
+    p.write_text(json.dumps(obj))
+    return str(p)
+
+
+# ---------------------------------------------------------------- the sample and the shipped example
+def test_sample_is_valid_and_defaults_are_filled():
+    cfg = config.validate(sample())
+    assert cfg["clickup_skill"] == config.DEFAULT_CLICKUP_SKILL
+    assert cfg["publish_skill"] == config.DEFAULT_PUBLISH_SKILL
+    assert cfg["publish_monitor"] == 3
+    assert cfg["run_root"] == config.DEFAULT_RUN_ROOT
+    assert cfg["writes"]["blocked-by"] is False and cfg["writes"]["board-add"] is True
+    assert cfg["tasks"] == {"min_stories": 0}
+    assert cfg["people"][0]["share"] == 1 and cfg["people"][0]["launch"] == "watcher"
+
+
+def test_example_is_refused_as_shipped():
+    path = SKILL / "templates" / "team.example.json"
+    json.loads(path.read_text())  # valid JSON
+    with pytest.raises(config.ConfigError) as ei:
+        config.load(str(path))
+    assert ei.value.code == "E-ITER-CONFIG-INVALID" and "placeholder" in ei.value.message
+
+
+def test_no_real_names_in_module_or_example():
+    for f in (SKILL / "scripts" / "lib" / "config.py", SKILL / "templates" / "team.example.json"):
+        text = f.read_text().lower()
+        for banned in ("ironbelly", "ironclaude", "superclaude-org", "clayphi", "ryan", "william"):
+            assert banned not in text.replace("superclaude", ""), (f.name, banned)
+
+
+# ---------------------------------------------------------------- file rules
+def test_missing_file_is_config_missing(tmp_path):
+    with pytest.raises(config.ConfigError) as ei:
+        config.load(str(tmp_path / "nope.json"))
+    assert ei.value.code == "E-ITER-CONFIG-MISSING"
+
+
+def test_file_rules(tmp_path):
+    ok = config.load(write(tmp_path, sample()))
+    assert ok["config"]["organization"] == "sample-org" and len(ok["sha256"]) == 64 and ok["pointer"] is None
+    big = sample()
+    big["areas"][0]["meaning"] = "x" * (config.MAX_BYTES + 10)
+    with pytest.raises(config.ConfigError) as ei:
+        config.load(write(tmp_path, big, "big.json"))
+    assert ei.value.code == "E-ITER-CONFIG-INVALID" and "larger" in ei.value.message
+    (tmp_path / "dir.json").mkdir()
+    with pytest.raises(config.ConfigError) as ei:
+        config.load(str(tmp_path / "dir.json"))
+    assert ei.value.code == "E-ITER-CONFIG-INVALID"
+
+
+# ---------------------------------------------------------------- pointer file (DV8)
+def test_pointer_followed_one_level(tmp_path, monkeypatch):
+    target = write(tmp_path, sample(), "team.json")
+    ptr = write(tmp_path, {"schema": config.POINTER_SCHEMA, "config_path": target}, "ptr.json")
+    got = config.load(ptr)
+    assert got["path"] == target and got["pointer"] == ptr
+    monkeypatch.setenv("HOME", str(tmp_path))
+    ptr2 = write(tmp_path, {"schema": config.POINTER_SCHEMA, "config_path": "~/team.json"}, "ptr2.json")
+    assert config.load(ptr2)["path"] == str(tmp_path / "team.json")
+
+
+@pytest.mark.parametrize("body,what", [
+    ({"schema": config.POINTER_SCHEMA, "config_path": "team.json"}, "relative"),
+    ({"schema": config.POINTER_SCHEMA, "config_path": "/x", "extra": 1}, "extra key"),
+])
+def test_pointer_refusals(tmp_path, body, what):
+    with pytest.raises(config.ConfigError) as ei:
+        config.load(write(tmp_path, body, "ptr.json"))
+    assert ei.value.code == "E-ITER-CONFIG-INVALID", what
+
+
+def test_pointer_chain_and_missing_and_not_a_team_file(tmp_path):
+    inner = write(tmp_path, {"schema": config.POINTER_SCHEMA, "config_path": str(tmp_path / "x.json")}, "inner.json")
+    outer = write(tmp_path, {"schema": config.POINTER_SCHEMA, "config_path": inner}, "outer.json")
+    with pytest.raises(config.ConfigError) as ei:
+        config.load(outer)
+    assert ei.value.code == "E-ITER-CONFIG-INVALID" and "pointer" in ei.value.message
+    gone = write(tmp_path, {"schema": config.POINTER_SCHEMA, "config_path": str(tmp_path / "gone.json")}, "ptr.json")
+    with pytest.raises(config.ConfigError) as ei:
+        config.load(gone)
+    assert ei.value.code == "E-ITER-CONFIG-MISSING"
+    other = write(tmp_path, {"schema": "something/1"}, "other.json")
+    notteam = write(tmp_path, {"schema": config.POINTER_SCHEMA, "config_path": other}, "ptr3.json")
+    with pytest.raises(config.ConfigError) as ei:
+        config.load(notteam)
+    assert ei.value.code == "E-ITER-CONFIG-INVALID"
+
+
+# ---------------------------------------------------------------- structural rules, each beside a passing case
+def test_unknown_key_and_wrong_type_name_the_key_path():
+    refused(lambda c: c.update(surprise=1), "surprise")
+    refused(lambda c: c["people"][0].update(extra=1), "people[0].extra")
+    refused(lambda c: c.update(project_number="3"), "project_number")
+    passes(lambda c: c.update(project_number=4))
+
+
+def test_schema_and_required_keys():
+    refused(lambda c: c.update(schema="iteration-plan/2"), "schema")
+    refused(lambda c: c.pop("organization"), "organization")
+
+
+def test_repository_rules():
+    refused(lambda c: c["repositories"][1].update(key="WEB"), "repositories[1].key")
+    refused(lambda c: c["repositories"][0].update(repo="other-org/web"), "repositories[0].repo")
+    refused(lambda c: c["repositories"][1].update(handoff_home=True), "repositories")
+    refused(lambda c: c["repositories"][0].update(in_scope=False), "repositories[0].handoff_home")
+    refused(lambda c: c["repositories"][0]["branches"].update(side="x"), "branches.side")
+    passes(lambda c: c["repositories"][1].update(watched=False))
+
+
+def test_people_rules():
+    refused(lambda c: c["people"][1].update(role="approver"), "people")
+    refused(lambda c: c["people"][1].update(id="kim"), "people[1].id")
+    refused(lambda c: c["people"][1].update(login="KIM-SAMPLE"), "people[1].login")
+    refused(lambda c: c["people"][1].update(status="left"), "people[1].since")
+    refused(lambda c: c["people"][1].update(share=11), "people[1].share")
+    refused(lambda c: c["people"][1]["access"].pop("DOCS"), "people[1].access.DOCS")
+    refused(lambda c: c["people"][1]["access"].update(WEB="admin"), "people[1].access.WEB")
+    refused(lambda c: c["people"][1].update(capabilities=["nope"]), "people[1].capabilities[0]")
+    refused(lambda c: c["people"][1].update(launch="auto"), "people[1].launch")
+    passes(lambda c: c["people"][1].update(status="leaving", since="2026-12-01"))
+
+
+def test_writer_must_be_the_approver():
+    refused(lambda c: c.update(writer="lou"), "writer")
+    refused(lambda c: c.update(writer="nobody"), "writer")
+    passes(lambda c: c.update(writer="kim"))
+
+
+def test_areas_and_capabilities_name_active_people():
+    refused(lambda c: c["areas"][0].update(owner="lou", ) or c["people"][1].update(status="left", since="2026-12-01"), "areas[0].owner")
+    refused(lambda c: c["people"][0].update(capabilities=[]), "capability_tags[0].tag")
+    passes(lambda c: c["areas"][0].update(owner="lou"))
+
+
+def test_token_shaped_value_refused_and_never_echoed():
+    secret = "ghp_" + "a1B2c3D4e5F6g7H8i9J0k1L2"
+    err = refused(lambda c: c["areas"][0].update(meaning=secret), "areas[0].meaning")
+    assert secret not in str(err)
+    passes(lambda c: c["areas"][0].update(meaning="ordinary words"))
+
+
+def test_release_rules():
+    refused(lambda c: c.pop("release"), "release")
+    refused(lambda c: c["release"].update(status_word="implement"), "release.status_word")
+    refused(lambda c: c["release"].update(status_word="done"), "release.status_word")
+    refused(lambda c: c["release"].pop("approved_field"), "release.approved_field")
+    cfg = passes(lambda c: c["release"].update(status_word="backlog"))
+    assert cfg["release"]["status_word"] == "backlog"
+    cfg = passes(lambda c: c["release"].pop("status_word"))
+    assert cfg["release"]["status_word"] == "ready"
+    passes(lambda c: (c.pop("release"), c["repositories"][0].update(watched=False)))
+
+
+def test_features_and_tasks_rules():
+    refused(lambda c: c["features"][0].update(id="other"), "features[0].id")
+    refused(lambda c: c["features"].append({"id": "second", "name": "S", "meaning": "m", "themes": ["Invoice fixes"]}), "features[1].themes[0]")
+    refused(lambda c: c["tasks"].update(min_stories=-1) if "tasks" in c else c.update(tasks={"min_stories": -1}), "tasks.min_stories")
+    passes(lambda c: c["features"].append({"id": "second", "name": "S", "meaning": "m", "themes": ["Other theme"]}))
+    passes(lambda c: c.update(tasks={"min_stories": 2}))
+
+
+def test_colliding_task_ids_are_refused():
+    def collide(c):
+        c["features"] = [
+            {"id": "a-b", "name": "AB", "meaning": "m", "themes": []},
+            {"id": "a", "name": "A", "meaning": "m", "themes": []},
+        ]
+        c["people"][1]["id"] = "b-c"
+        c["people"].append({"id": "c", "name": "C", "login": "c-sample", "role": "member", "status": "active",
+                            "access": {"WEB": "write", "DOCS": "none"}, "capabilities": []})
+    refused(collide, "features")
+
+    def collide_with_fixed_other(c):
+        # the fixed Other feature takes part: feature other-b with person c and Other with person b-c both give other-b-c
+        c["features"] = [{"id": "other-b", "name": "OB", "meaning": "m", "themes": []}]
+        c["people"][1]["id"] = "b-c"
+        c["people"].append({"id": "c", "name": "C", "login": "c-sample", "role": "member", "status": "active",
+                            "access": {"WEB": "write", "DOCS": "none"}, "capabilities": []})
+    err = refused(collide_with_fixed_other, "features")
+    assert "other-b-c" in err.message
+
+    def fine_with_other(c):
+        c["features"] = [{"id": "other-b", "name": "OB", "meaning": "m", "themes": []}]
+        c["people"][1]["id"] = "bb"
+    passes(fine_with_other)
+
+    def fine(c):
+        c["features"] = [{"id": "a-b", "name": "AB", "meaning": "m", "themes": []}, {"id": "a", "name": "A", "meaning": "m", "themes": []}]
+    passes(fine)
+
+
+def test_skill_names_and_publish_monitor():
+    for key in ("clickup_skill", "publish_skill"):
+        refused(lambda c, k=key: c.update({k: "Not A Skill"}), key)
+        refused(lambda c, k=key: c.update({k: "/sc:x"}), key)
+        assert passes(lambda c, k=key: c.update({k: "none"}))[key] == "none"
+        assert passes(lambda c, k=key: c.update({k: "my-skill"}))[key] == "my-skill"
+    for bad in (4, -1, "3", True, 2.5):
+        refused(lambda c, b=bad: c.update(publish_monitor=b), "publish_monitor")
+    for good in (0, 3):
+        assert passes(lambda c, g=good: c.update(publish_monitor=g))["publish_monitor"] == good
+
+
+def test_link_write_kinds_refused_until_increment_i3():
+    refused(lambda c: c["writes"].update({"blocked-by": True}), "writes.blocked-by")
+    refused(lambda c: c["writes"].update({"blocked-by-remove": True}), "writes.blocked-by-remove")
+    refused(lambda c: c["writes"].update({"nonsense": True}), "writes.nonsense")
+    cfg = passes(lambda c: c["writes"].update({"board-add": False}))
+    assert cfg["writes"]["board-add"] is False and cfg["writes"]["blocked-by"] is False
+    assert passes(lambda c: c.pop("writes"))["writes"]["approved"] is True
+
+
+def test_other_fields():
+    refused(lambda c: c.update(time_zone="Mars/Olympus"), "time_zone")
+    refused(lambda c: c.update(branch_issue_pattern="issue-"), "branch_issue_pattern")
+    assert passes(lambda c: c.update(branch_issue_pattern="issue-{number}"))["branch_issue_pattern"] == "issue-{number}"
+    refused(lambda c: c["handoff"].update(folder="plans/"), "handoff.folder")
+    refused(lambda c: c["handoff"].update(pr_role="main"), "handoff.pr_role")
+    refused(lambda c: c.pop("light_profile"), "light_profile")
+    refused(lambda c: c["light_profile"].update(sizes=["HUGE"]), "light_profile.sizes[0]")
+    passes(lambda c: (c.pop("light_profile"), c["people"][1].update(load="normal")))
+
+
+def test_token_regex_does_not_swallow_ordinary_words():
+    assert not config.RE_TOKEN.search("sk-learn is a library")
+    assert re.search(config.RE_PLACEHOLDER, "<name>") and not re.search(config.RE_PLACEHOLDER, "plans/{iteration}/")


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/iteration_plan/test_config.py b/tests/skills/iteration_plan/test_config.py
index 59f127eba..6258fb3c2 100644
--- a/tests/skills/iteration_plan/test_config.py
+++ b/tests/skills/iteration_plan/test_config.py
@@ -211,6 +211,20 @@ def test_colliding_task_ids_are_refused():
                             "access": {"WEB": "write", "DOCS": "none"}, "capabilities": []})
     refused(collide, "features")
 
+    def collide_with_fixed_other(c):
+        # the fixed Other feature takes part: feature other-b with person c and Other with person b-c both give other-b-c
+        c["features"] = [{"id": "other-b", "name": "OB", "meaning": "m", "themes": []}]
+        c["people"][1]["id"] = "b-c"
+        c["people"].append({"id": "c", "name": "C", "login": "c-sample", "role": "member", "status": "active",
+                            "access": {"WEB": "write", "DOCS": "none"}, "capabilities": []})
+    err = refused(collide_with_fixed_other, "features")
+    assert "other-b-c" in err.message
+
+    def fine_with_other(c):
+        c["features"] = [{"id": "other-b", "name": "OB", "meaning": "m", "themes": []}]
+        c["people"][1]["id"] = "bb"
+    passes(fine_with_other)
+
     def fine(c):
         c["features"] = [{"id": "a-b", "name": "AB", "meaning": "m", "themes": []}, {"id": "a", "name": "A", "meaning": "m", "themes": []}]
     passes(fine)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T2.AC1 at=tests/skills/iteration_plan/test_config.py:308 anchor="a refusal case beside a passing case for every rule listed above" chk=y,n,n,n family=task-id-collision-other-case first=start origin=new: no refusal case for a task id collision that involves the fixed feature other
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
