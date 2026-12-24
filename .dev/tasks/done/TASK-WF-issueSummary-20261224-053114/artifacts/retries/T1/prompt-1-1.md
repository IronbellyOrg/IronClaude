2c0393e78c746eb6f3f557b6c7ed5b023ce22c3d
Review one task for spec compliance.

Task brief: ## Task 1: Add the required check to the integration ruleset and pin it in the ruleset tests

Covers: REQ-1736001

In `.github/rulesets/protect-integration.json` append, as the last item of `rules`, a rule of type `required_status_checks` whose `parameters` are `strict_required_status_checks_policy: false`, `do_not_enforce_on_create: false` and `required_status_checks: [{"context": "Evidence guard", "integration_id": 15368}]`. Keep the three existing rules and the admin bypass actor unchanged.

Three tests read this file and must follow it (M1):

- `tests/identity/test_github_files_and_floors.py`: `test_every_role_value_has_its_ruleset_file` compares `render_branch(value)` with each role's file, so it leaves the `required_status_checks` rule out of the development role's file body for that comparison (M1).
- `tests/docs/test_branch_protection_rulesets.py`: `test_branch_rulesets` expects the fourth rule, with its exact parameters, only for the development role's file (`protect-` plus `roles(_REPO)["development"]`), and three rules for the other two. `test_owner_command_body_files_are_the_shipped_rulesets` compares historical copies that predate the rule, so it leaves the `required_status_checks` rule out of the shipped body before comparing and does not edit any historical copy.
- `tests/org_rulesets/test_render.py`: `test_branch_bodies_equal_the_files` compares `render_branch("integration")` (master's rules, used for other repositories) with the file, so it leaves the `required_status_checks` rule out of the file body for that one comparison.

Acceptance criteria:
T1.AC1: `protect-integration.json` holds exactly the four rule types `deletion`, `non_fast_forward`, `pull_request` and `required_status_checks`, the last with the parameters above, and its bypass actor is unchanged.
T1.AC2: `protect-staging.json`, `protect-master.json`, the files under `.github/rulesets/other-repos/` and `scripts/apply_org_rulesets.py` (`render_branch`, called by `plan_bodies`) are unchanged.
T1.AC3: The ruleset test fails if the development file loses the check, turns strict on, names another context or app, or if staging or master gains the rule.
T1.AC4: `uv run pytest tests/docs/test_branch_protection_rulesets.py tests/org_rulesets/ tests/identity/test_github_files_and_floors.py` passes (M1).
Global constraints: - The owner's words (chat, 2026-12-24): "Oversized file check should stop merging".
- Scope set by the coordinator on 2026-12-24, narrower than the Source: only `.github/rulesets/protect-integration.json` changes. `.github/rulesets/protect-staging.json` and `.github/rulesets/protect-master.json` stay as they are, because the `Tests` workflow copies on those two branches have no `Evidence guard` job and requiring it there would hold every pull request into them. `docs/developer-guide/branch-protection.md` says those two follow once a release has carried the job there.
- One required check: context `Evidence guard`, from GitHub Actions (app id 15368), not strict (the head need not be up to date with the base).
- `docs/developer-guide/release-procedure.md` may change only where it lets a merge-back go on with no checks, including the two phrases that depend on that exception (named in Task 4).
- No change to `.github/workflows/`, `scripts/`, `src/` or `.github/rulesets/other-repos/`. No write to a live ruleset: the coordinator applies it after the merge.
Start sha: 2c0393e78c746eb6f3f557b6c7ed5b023ce22c3d
Diff against the start snapshot: 
diff --git a/.github/rulesets/protect-integration.json b/.github/rulesets/protect-integration.json
index 605056bc4..6f33fb5dd 100644
--- a/.github/rulesets/protect-integration.json
+++ b/.github/rulesets/protect-integration.json
@@ -18,6 +18,14 @@
         "require_last_push_approval": false,
         "required_review_thread_resolution": false
       }
+    },
+    {
+      "type": "required_status_checks",
+      "parameters": {
+        "strict_required_status_checks_policy": false,
+        "do_not_enforce_on_create": false,
+        "required_status_checks": [{ "context": "Evidence guard", "integration_id": 15368 }]
+      }
     }
   ]
 }
diff --git a/tests/docs/test_branch_protection_rulesets.py b/tests/docs/test_branch_protection_rulesets.py
index eadceb982..0b2b7335a 100644
--- a/tests/docs/test_branch_protection_rulesets.py
+++ b/tests/docs/test_branch_protection_rulesets.py
@@ -28,6 +28,20 @@ def _load(name):
     return json.loads((_RULESETS / f"{name}.json").read_text(encoding="utf-8"))
 
 
+# Only the development branch requires a check (issue 1736). 15368 is the GitHub Actions app.
+_DEVELOPMENT_FILE = f"protect-{roles(_REPO)['development']}"
+_REQUIRED_CHECK = {
+    "type": "required_status_checks",
+    "parameters": {
+        "strict_required_status_checks_policy": False,
+        "do_not_enforce_on_create": False,
+        "required_status_checks": [
+            {"context": "Evidence guard", "integration_id": 15368}
+        ],
+    },
+}
+
+
 # Other IronbellyOrg repos (issue 837): ruleset files derived from protect-master, one table of targets.
 _OTHER = _RULESETS / "other-repos"
 
@@ -91,11 +105,11 @@ def test_branch_rulesets(name, ref):
     # Named explicitly: the default branch moved to integration, so ~DEFAULT_BRANCH would miss master.
     assert data["conditions"]["ref_name"] == {"include": [ref], "exclude": []}
     assert data["bypass_actors"] == [_ADMIN_PR_BYPASS]
-    assert sorted(r["type"] for r in data["rules"]) == [
-        "deletion",
-        "non_fast_forward",
-        "pull_request",
-    ]
+    types = ["deletion", "non_fast_forward", "pull_request"]
+    if name == _DEVELOPMENT_FILE:
+        types.append("required_status_checks")
+        assert _REQUIRED_CHECK in data["rules"]
+    assert sorted(r["type"] for r in data["rules"]) == types
     pr = next(r for r in data["rules"] if r["type"] == "pull_request")
     # Issue 900: one approving review, and it must come from the code owner of a
     # protected path (the issue-watch approvers lists and CODEOWNERS).
@@ -122,7 +136,10 @@ def test_owner_command_body_files_are_the_shipped_rulesets(name):
     copy = _PACKAGE_ARTIFACTS / f"{name}.json"
     if not copy.exists():
         pytest.skip("the plan package is not in this checkout")
-    assert json.loads(copy.read_text(encoding="utf-8")) == _load(name)
+    shipped = _load(name)
+    # The copies predate the required check (issue 1736) and stay as they were sent.
+    shipped["rules"] = [r for r in shipped["rules"] if r != _REQUIRED_CHECK]
+    assert json.loads(copy.read_text(encoding="utf-8")) == shipped
 
 
 def test_tag_ruleset():
diff --git a/tests/identity/test_github_files_and_floors.py b/tests/identity/test_github_files_and_floors.py
index 2999052eb..5c5002e97 100644
--- a/tests/identity/test_github_files_and_floors.py
+++ b/tests/identity/test_github_files_and_floors.py
@@ -50,6 +50,11 @@ def test_every_role_value_has_its_ruleset_file(value):
     assert path.is_file(), f"missing ruleset file {path.relative_to(_REPO)} for {value}"
     body = json.loads(path.read_text(encoding="utf-8"))
     assert body["name"] == f"protect-{value}", f"{path.name}: wrong name for {value}"
+    if value == roles(_REPO)["development"]:
+        # The required check (issue 1736) is this branch's own rule, not a rendered one.
+        body["rules"] = [
+            r for r in body["rules"] if r["type"] != "required_status_checks"
+        ]
     assert body == _applier().render_branch(value), (
         f"{path.name} differs from render_branch({value!r})"
     )
diff --git a/tests/org_rulesets/test_render.py b/tests/org_rulesets/test_render.py
index 59f46060e..5e87c078e 100644
--- a/tests/org_rulesets/test_render.py
+++ b/tests/org_rulesets/test_render.py
@@ -17,7 +17,12 @@ def parsed(name):
 
 def test_branch_bodies_equal_the_files(orr):
     assert orr.render_branch("master") == parsed("protect-master.json")
-    assert orr.render_branch("integration") == parsed("protect-integration.json")
+    # Only this repository's file requires a check (issue 1736); the renderer serves other repos.
+    integration = parsed("protect-integration.json")
+    integration["rules"] = [
+        r for r in integration["rules"] if r["type"] != "required_status_checks"
+    ]
+    assert orr.render_branch("integration") == integration
 
 
 def test_tag_body_equals_the_file_and_has_the_update_rule(orr):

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
