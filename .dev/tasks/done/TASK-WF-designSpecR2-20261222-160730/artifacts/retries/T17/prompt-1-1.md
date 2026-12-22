1caf8d63f9ceb77cd635d248acb6f40b2ee843ca
Review one task for spec compliance.

Task brief: ## Task 17: Test the Project Priority write and the check in the helper's test file

Depends on: Task 16

Edit `tests/skills/test_issue_prepare.py`, extending its scripted `World` fake and adding tests. After the `World` extension, the only edit allowed to an existing test is the insertion of the new rows into the expected output of these five tests, with no assertion deleted or loosened (F1): `test_both_fields_go_in_one_post_and_are_read_back_by_option_name`, `test_a_second_run_finds_the_values_in_place_and_posts_nothing` and `test_a_field_the_organization_lacks_is_reported_and_the_other_is_still_set` (each list gains its own `Project Priority` row and `Priority check` row), `test_a_closed_issue_gets_no_field_read_or_write` (its list gains only the `Project Priority` row) and `test_a_run_with_every_item_stays_inside_the_call_budget` (it gains the checks for the two new rows). In `World.node` add a `priorityField` entry (a field id constant `PRIORITY_FIELD`, options `Urgent`, `High`, `Medium`, `Low` with ids built by `option_id("PR_", name)`) and a `priority` value; add `World` attributes `priority_project_field = True`, `priority_project_options` and `project_priority = None`; in `World._graphql` route a mutation whose `fieldId` is `PRIORITY_FIELD` to set `project_priority` (honouring `deny` and `ignore` names `priority_project_mutation`), keeping the existing Status, Pipeline and Iteration branches; in `check_mutations` add `PRIORITY_FIELD` to the allowed set of mutated field ids. Add tests: with `--priority high` the Project Priority is written once through `MOVE_MUTATION` and prints `prepared: Project Priority High`; a second run prints `already: Project Priority High` and writes nothing; an issue not on the Project prints `not set: Project Priority High: issue is not in the Project` after all membership reads and sends no mutation; no Project prints `project not resolved (no_project)`; a missing field prints `field not found` and a missing option `option not found`, and nothing is created; a denied write prints `write denied (...)` and an ignored write `not applied after write`; a closed issue prints `issue is closed` for the field and the Project row; the create-mode call `--no-assign --no-label --priority high` makes no assignee edit, no label edit and no Status, Pipeline or Iteration mutation; the check prints `agree` when field, project and body match with no priority label, prints `mismatch (labels)` when the issue carries the label `priority: low` and the body level is High, prints `mismatch (field)` when the field write is ignored, and the helper then prints `prepare: partial`; the JSON written by `--out` carries the `Priority check` item; a run without `--priority` prints no `Project Priority` or `Priority check` line; and `ip.ITEMS_QUERY` contains `fieldValueByName(name: "Priority")` and `field(name: "Priority")` (one new drift-style test beside the existing three).

Acceptance criteria:
- T17.AC1: `uv run pytest tests/skills/test_issue_prepare.py -q` passes in full after this task, the number of tests only grows, and the existing drift tests `test_the_mutation_text_equals_the_one_project_writer` and `test_the_items_query_reads_status_and_pipeline_as_the_watcher_does` pass unchanged (F1).
- T17.AC2: The autouse scan still passes for every new test: no write method other than the one issue-field POST, no forbidden text, and every mutation uses `MOVE_MUTATION` or `ITERATION_MUTATION` on an allowed field id.
- T17.AC3: `git diff origin/integration -- tests/skills/test_issue_prepare.py` shows no removed assertion line.
Global constraints: ## Constraints

- Preconditions: the owner has answered decisions 1 to 3 (section 10 of `./source.md`): Priority stays at the top and nothing comes before it; decision 3 is yes, so the four extra files are in scope. The coordinator's approval of this plan is the yes to the readings R-1 to R-6 of that section: R-1, Priority is the first heading, above the TL;DR line; R-2, the four create templates move too; R-3, labels are checked and not written; R-4, the files outside the issue's own list for the field work are accepted; R-5, the size gate with a two-part split; R-6, the `## In plain words` section sits right after `## Priority`. If the approval carries a different answer, stop and revise this plan instead of continuing.
- Source of truth is `src/superclaude/`. Never stage anything under `.claude/`. This change edits skill files, so `make sync-dev` copies real files this time; run it as a gate, never edit `.claude/` by hand. `.dev/tasks` is staged by the submit step, not by a task.
- Layout contract (section 3 of `./source.md`): each of the eight bodies (the file `ISSUE-FULL.md` is cut at the line `<!-- issue-template: full -->`) has exactly one whole-line heading `## Acceptance Criteria` and exactly one whole-line heading `## Priority`; `## Priority` is the first level-2 heading of the body, so only the leading guide comment may precede it (no wrapper heading, no TL;DR line, no route section); `## Acceptance Criteria` comes after it and before the closing headings; the first non-empty line after `## Priority` contains `Exactly one of Urgent, High, Medium or Low`; no line starts with `**Priority.**`; the last non-wrapper level-2 headings equal the template's closing set, in order (create templates `Fix approach`, `Test plan`; `ISSUE-HANDOFF.md` `Who it is for`; `ISSUE-BACKLOG.md`, `ISSUE-STANDARD.md` and `ISSUE-FULL.md` `Pick-up note`; wrapper headings containing `[HUMAN]`, `[/HUMAN]`, `[AGENT]` or `[/AGENT]` are ignored); route sections are free between Priority and the closing set; the two bug create templates may also carry `Expected Behavior` as a criteria source. Counts and positions use whole lines, never substring search, because line 1 of each create template is a comment that quotes `## Priority, ## Fix approach and ## Test plan`.
- Scope is the files named in section 1 of `./source.md` and nothing else: the eight templates; `tests/skills/test_issue_template_consistency.py` (new); `tests/skills/test_issue_criteria.py` (new `SHAPES` rows only); `tests/skills/test_issue_protocol.py`; `tests/skills/test_issue_prepare.py`; `tests/commands/test_issue_command.py`; `tests/skills/test_worker_contract.py` (the classification keys of its write-verb audit only, no assertion deleted or loosened; F3); `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`; `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `refs/labels.md` and `refs/prepare.md`; `src/superclaude/skills/sc-issue-protocol/SKILL.md`; `src/superclaude/commands/issue.md`; and the four extra files `tests/cli/test_issue_body_templates.py`, `src/superclaude/core/ISSUE-TIERS.md`, `src/superclaude/cli/sweep/ask_format.py` (one comment line) and `docs/testing/release/G01-routing-help.md`; plus files under this package's `./artifacts/`. Everything from `issue_prepare.py` to `commands/issue.md` and the four extra files lies outside the issue's own allowed-file list by the owner's direction (decisions 2a and 3). `tests/skills/test_worker_contract.py` lies outside it too, and the coordinator's approval of this plan is the yes for it (F3).
- Byte-identical to `origin/integration`: `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`, `src/superclaude/core/CLAUDE.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, the three worker agent files `src/superclaude/agents/issue-worker-t1.md`, `issue-worker-t2.md` and `issue-worker-t3.md`, `tests/skills/test_issue_worker_agents.py`, and the sentence of `refs/create.md` that starts `At every depth (quick, standard and deep) the worker fills` (pinned by `PLAN_SECTIONS_SENTENCE` in `tests/skills/test_issue_protocol.py` with the comment "it must not change"). No front matter, metadata block or new template field is added (issue 971 owns that). The release-testing templates `sc-release-testing-protocol/templates/parent-body.md` and `test-body.md` are not touched.
- Every template and text edit is located by its quoted whole-line text; line numbers in this plan are hints. If the quoted text is not found exactly once, stop and re-read the file. No existing assertion is deleted or loosened; the only changes to existing tests are the insertion-only edit of expected output lists that Task 17 names (F1) and the pin changes that Tasks 7, 13 and 19 name. All Python commands use `uv run`.
- Red first: the new test is run red before any template edit (Task 3) and is green only after Tasks 5 to 12; between those tasks the template tests that read the moved text fail, and the task bodies say which. Push nothing and open no pull request before every task is done.
- Priority write path rules: the helper `issue_prepare.py` stays standard library only; it never creates a label, a Project field, an issue field or an option; it never writes `Approved`; with `--priority` it writes only the Priority issue field and the Project Priority field; labels are checked and never written or removed; a missing Project, item, field or option is a `not set` line and never stops the run; the helper's budget of 30 GitHub calls and its read-only-by-default safety scan (`check_argv` and `check_mutations` in `tests/skills/test_issue_prepare.py`) stay in force.
- Evidence rule (issue 1591): keep only the summary line and the `FAILED` or `ERROR` lines of a test run as evidence under `./artifacts/`, never a whole verbose log. Run one full test run alone, in the background, and wait on that process or bound the wait; a wait on a marker line must also stop when the test process is gone. If a gate is red, first fix the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts git records as 755). A failure that remains must be shown to fail the same way on a clean copy of `origin/integration` and be named in the notes.
- Size gate: the issue limits the whole diff to 300 changed lines and this scope is expected to exceed it. After Task 3, estimate the remaining diff; if it is likely to exceed 300 lines, stop and report to the coordinator, offering the two-part split (Part A, Tasks 1 to 15, layout and the four extra files; Part B, Tasks 16 to 21, the Priority write path) without assuming it.
Start sha: 1caf8d63f9ceb77cd635d248acb6f40b2ee843ca
Diff against the start snapshot: diff --git a/tests/skills/test_issue_prepare.py b/tests/skills/test_issue_prepare.py
index cfc0b6119..962bff69b 100644
--- a/tests/skills/test_issue_prepare.py
+++ b/tests/skills/test_issue_prepare.py
@@ -40,6 +40,8 @@ STATUS_FIELD = "PVTSSF_status0001"
 PIPELINE_FIELD = "PVTSSF_pipeline001"
 ITEM = "PVTI_item0001"
 ITERATION_FIELD = "PVTIF_iteration01"
+PRIORITY_FIELD = "PVTSSF_priority001"
+PRIORITY_OPTIONS = ["Urgent", "High", "Medium", "Low"]
 TODAY = date(2026, 12, 16)
 """The date every test runs on, so no test reads the clock."""
 TWO_ITERATIONS = [  # Dec 1 to Dec 14, then Dec 15 to Dec 28
@@ -114,6 +116,9 @@ class World:
         self.iteration_field = True
         self.iterations = [dict(i) for i in TWO_ITERATIONS]
         self.iteration_id = None  # the item's current iteration
+        self.priority_project_field = True  # the Project has a Priority field
+        self.priority_project_options = list(PRIORITY_OPTIONS)
+        self.project_priority = None  # the item's current Project Priority
         self.permissions: dict[str, str] = {}  # collaborator login -> permission
         # any of: assignee, label, mutation (both fields), pipeline_mutation, status_mutation
         self.deny = set()
@@ -146,11 +151,24 @@ class World:
                     {"id": option_id("P_", o), "name": o} for o in self.pipeline_options
                 ],
             }
+        priority_field = None
+        if self.priority_project_field:
+            priority_field = {
+                "id": PRIORITY_FIELD,
+                "options": [
+                    {"id": option_id("PR_", o), "name": o}
+                    for o in self.priority_project_options
+                ],
+            }
         return {
             "id": item,
             "isArchived": archived,
+            "priority": {"name": self.project_priority}
+            if self.project_priority
+            else {},
             "project": {
                 "id": project,
+                "priorityField": priority_field,
                 "statusField": {
                     "id": STATUS_FIELD,
                     "options": [
@@ -296,6 +314,12 @@ class World:
             if "iteration_mutation" not in self.ignore:
                 self.iteration_id = variables["iterationId"]
             return 0, json.dumps({"data": {"updateProjectV2ItemFieldValue": {}}}), ""
+        if variables["fieldId"] == PRIORITY_FIELD:
+            if "priority_project_mutation" in self.deny:
+                return 1, "", "GraphQL: INSUFFICIENT_SCOPES"
+            if "priority_project_mutation" not in self.ignore:
+                self.project_priority = variables["optionId"][3:].replace("_", " ")
+            return 0, json.dumps({"data": {"updateProjectV2ItemFieldValue": {}}}), ""
         field = "status" if variables["fieldId"] == STATUS_FIELD else "pipeline"
         if self.deny & {"mutation", f"{field}_mutation"}:
             return 1, "", "GraphQL: INSUFFICIENT_SCOPES"
@@ -375,7 +399,12 @@ def check_mutations(world):
     for query, _ in world.mutations:
         assert query in (complete.MOVE_MUTATION, ip.ITERATION_MUTATION)
     fields = world.mutated_fields()
-    assert set(fields) <= {STATUS_FIELD, PIPELINE_FIELD, ITERATION_FIELD}
+    assert set(fields) <= {
+        STATUS_FIELD,
+        PIPELINE_FIELD,
+        ITERATION_FIELD,
+        PRIORITY_FIELD,
+    }
     for field in set(fields):
         assert fields.count(field) <= world.runs, fields
 
@@ -1148,6 +1177,11 @@ def test_a_closed_issue_gets_no_write_under_the_new_flags(tmp_path):
 # --- --complexity and --priority (issue 1267) ----------------------------------------------
 
 BOTH = ("--no-assign", "--no-label", "--complexity", "medium", "--priority", "high")
+CHECK_AGREE = (
+    "prepared: priority check: field High | project High | labels none"
+    " | body High: agree"
+)
+CREATE_MODE = ("--no-assign", "--no-label", "--priority", "high")
 
 
 def test_both_fields_go_in_one_post_and_are_read_back_by_option_name(tmp_path):
@@ -1157,6 +1191,8 @@ def test_both_fields_go_in_one_post_and_are_read_back_by_option_name(tmp_path):
     assert lines == [
         "prepared: field Complexity Medium",
         "prepared: field Priority High",
+        "prepared: Project Priority High",
+        CHECK_AGREE,
         "prepare: complete",
     ]
     (argv, body) = world.field_posts[0]
@@ -1186,6 +1222,8 @@ def test_a_second_run_finds_the_values_in_place_and_posts_nothing(tmp_path):
     assert lines == [
         "already: field Complexity Medium",
         "already: field Priority High",
+        "already: Project Priority High",
+        CHECK_AGREE,
         "prepare: complete",
     ]
     assert world.field_posts == []
@@ -1213,6 +1251,9 @@ def test_a_field_the_organization_lacks_is_reported_and_the_other_is_still_set(
     assert lines == [
         "prepared: field Complexity Medium",
         "not set: field Priority High: field not found in org",
+        "prepared: Project Priority High",
+        "not set: priority check: field unset | project High | labels none"
+        " | body High: mismatch (field)",
         "prepare: partial",
     ]
     assert world.field_posts[0][1]["issue_field_values"] == [
@@ -1283,6 +1324,7 @@ def test_a_closed_issue_gets_no_field_read_or_write(tmp_path):
     assert lines == [
         "not set: field Complexity Medium: issue is closed",
         "not set: field Priority High: issue is closed",
+        "not set: Project Priority High: issue is closed",
         "prepare: partial",
     ]
     assert world.field_calls() == []
@@ -1314,9 +1356,181 @@ def test_a_run_with_every_item_stays_inside_the_call_budget(tmp_path):
     assert lines[-1] == "prepare: complete"
     assert len(world.calls) <= ip.MAX_CALLS
     assert "prepared: field Priority High" in lines
+    assert "prepared: Project Priority High" in lines
+    assert CHECK_AGREE in lines
     assert "prepared: Iteration current (Sprint 2)" in lines
 
 
+# --- the Project Priority field and the priority check (issue 1301) ------------------------
+
+
+def priority_mutations(world):
+    return [v for _, v in world.mutations if v["fieldId"] == PRIORITY_FIELD]
+
+
+def test_project_priority_is_written_once_with_the_one_project_writer(tmp_path):
+    world = World()
+    code, lines = run(world, tmp_path, *CREATE_MODE)
+    assert code == 0
+    assert lines == [
+        "prepared: field Priority High",
+        "prepared: Project Priority High",
+        CHECK_AGREE,
+        "prepare: complete",
+    ]
+    ((query, variables),) = world.mutations
+    assert query == complete.MOVE_MUTATION
+    assert variables == {
+        "projectId": PROJECT,
+        "itemId": ITEM,
+        "fieldId": PRIORITY_FIELD,
+        "optionId": "PR_High",
+    }
+    assert world.project_priority == "High"
+
+
+def test_a_second_run_finds_the_project_priority_in_place_and_writes_nothing(tmp_path):
+    world = World()
+    run(world, tmp_path, *CREATE_MODE)
+    before = len(world.mutations)
+    code, lines = run(world, tmp_path, *CREATE_MODE)
+    assert lines == [
+        "already: field Priority High",
+        "already: Project Priority High",
+        CHECK_AGREE,
+        "prepare: complete",
+    ]
+    assert len(world.mutations) == before
+
+
+def test_the_create_mode_call_writes_no_assignee_label_status_pipeline_or_iteration(
+    tmp_path,
+):
+    world = World()
+    run(world, tmp_path, *CREATE_MODE)
+    assert world.issue_edits() == []
+    assert world.permission_reads() == []
+    assert world.mutated_fields() == [PRIORITY_FIELD]
+    assert [c for c in world.calls if c[:3] == ["gh", "label", "list"]] == []
+
+
+def test_an_issue_not_on_the_project_is_not_set_after_every_membership_read(tmp_path):
+    world = World(items=lambda read: [])
+    code, lines = run(world, tmp_path, *CREATE_MODE, reads=3)
+    assert "not set: Project Priority High: issue is not in the Project" in lines
+    assert world.item_reads == 3
+    assert priority_mutations(world) == []
+    assert (
+        "prepared: priority check: field High | project n/a | labels none"
+        " | body High: agree"
+    ) in lines
+    assert lines[-1] == "prepare: partial"
+
+
+def test_no_project_is_not_set_with_its_code(tmp_path):
+    world = World(projects=())
+    code, lines = run(world, tmp_path, *CREATE_MODE)
+    assert "not set: Project Priority High: project not resolved (no_project)" in lines
+    assert world.mutations == []
+
+
+def test_a_missing_project_field_or_option_is_reported_and_nothing_is_created(tmp_path):
+    world = World()
+    world.priority_project_field = False
+    code, lines = run(world, tmp_path, *CREATE_MODE)
+    assert "not set: Project Priority High: field not found" in lines
+    assert world.mutations == []
+    world = World()
+    world.priority_project_options = ["Urgent", "Low"]
+    code, lines = run(world, tmp_path, *CREATE_MODE)
+    assert "not set: Project Priority High: option not found" in lines
+    assert world.mutations == []
+
+
+def test_an_existing_project_value_is_kept_in_the_check_when_the_option_is_missing(
+    tmp_path,
+):
+    world = World()
+    world.priority_project_options = ["Urgent", "Low"]
+    world.project_priority = "Low"
+    code, lines = run(world, tmp_path, *CREATE_MODE)
+    assert (
+        "not set: priority check: field High | project Low | labels none"
+        " | body High: mismatch (project)"
+    ) in lines
+    assert lines[-1] == "prepare: partial"
+
+
+def test_a_denied_project_write_and_an_ignored_one_are_reported(tmp_path):
+    world = World()
+    world.deny = {"priority_project_mutation"}
+    code, lines = run(world, tmp_path, *CREATE_MODE)
+    assert (
+        "not set: Project Priority High: write denied (GraphQL: INSUFFICIENT_SCOPES)"
+        in lines
+    )
+    assert world.project_priority is None
+    world = World()
+    world.ignore = {"priority_project_mutation"}
+    code, lines = run(world, tmp_path, *CREATE_MODE)
+    assert "not set: Project Priority High: not applied after write" in lines
+    assert lines[-1] == "prepare: partial"
+
+
+def test_a_priority_label_that_differs_is_a_mismatch_and_is_never_written(tmp_path):
+    world = World(labels=["priority: low"])
+    code, lines = run(world, tmp_path, *CREATE_MODE)
+    assert (
+        "not set: priority check: field High | project High | labels low"
+        " | body High: mismatch (labels)"
+    ) in lines
+    assert lines[-1] == "prepare: partial"
+    assert world.labels == ["priority: low"]
+    assert world.issue_edits() == []
+
+
+def test_a_priority_label_that_agrees_is_part_of_an_agreeing_check(tmp_path):
+    world = World(labels=["Priority/High", "bug"])
+    code, lines = run(world, tmp_path, *CREATE_MODE)
+    assert (
+        "prepared: priority check: field High | project High | labels high"
+        " | body High: agree"
+    ) in lines
+    assert lines[-1] == "prepare: complete"
+
+
+def test_an_ignored_field_write_is_a_field_mismatch_and_the_run_is_partial(tmp_path):
+    world = World()
+    world.ignore = {"field_write"}
+    code, lines = run(world, tmp_path, *CREATE_MODE)
+    assert "not set: field Priority High: not applied after write" in lines
+    assert (
+        "not set: priority check: field unset | project High | labels none"
+        " | body High: mismatch (field)"
+    ) in lines
+    assert lines[-1] == "prepare: partial"
+
+
+def test_the_json_out_carries_the_priority_rows(tmp_path):
+    world = World()
+    out = tmp_path / "priority.json"
+    run(world, tmp_path, *CREATE_MODE, "--out", str(out))
+    items = {row["item"]: row for row in json.loads(out.read_text())["items"]}
+    assert items["Project Priority"]["state"] == "prepared"
+    assert items["Priority check"]["state"] == "prepared"
+    assert items["Priority check"]["detail"].endswith("body High: agree")
+
+
+def test_a_run_without_priority_prints_no_project_priority_or_check_line(tmp_path):
+    world = World()
+    code, lines = run(
+        world, tmp_path, "--no-assign", "--no-label", "--complexity", "medium"
+    )
+    assert lines == ["prepared: field Complexity Medium", "prepare: complete"]
+    assert not [line for line in lines if "Project Priority" in line or "check" in line]
+    assert priority_mutations(world) == []
+
+
 # --- --iteration current (issue 1267) ----------------------------------------------------
 
 ITER = ("--no-assign", "--no-label", "--iteration", "current")
@@ -1474,6 +1688,11 @@ def test_the_items_query_reads_status_and_pipeline_as_the_watcher_does():
         assert phrase in ip.ITEMS_QUERY
 
 
+def test_the_items_query_reads_the_project_priority_field_and_value():
+    for text in ('fieldValueByName(name: "Priority")', 'field(name: "Priority")'):
+        assert text in ip.ITEMS_QUERY
+
+
 def test_the_iteration_mutation_is_the_project_writer_with_an_iteration_id():
     swapped = complete.MOVE_MUTATION.replace(
         "$optionId: String!", "$iterationId: String!"


Codegraph context
index_state: fresh
checked_at: 2026-12-22T17:03:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the task edits only tests/skills/test_issue_prepare.py; its names (World, check_mutations, CHECK_AGREE, CREATE_MODE) are not imported elsewhere (Grep). Orchestrator run: tests/skills/test_issue_prepare.py 138 passed (was 124 before Part B; 14 new tests). Removed lines of the diff against origin/integration: only the lines shown replaced in place (expected lists, the allowed-set line); no line containing assert is removed except the list literals that gained rows. The two existing drift tests pass unchanged.

 1 file changed, 220 insertions(+), 1 deletion(-)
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
