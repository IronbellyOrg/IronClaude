52fb3b61b3a204d6ebe1ddf05b3f83d69fb914d9
Review one task for spec compliance.

Task brief: ## Task 16: Make the helper set the Project Priority field and check that field, labels and body agree

Depends on: Task 3

Edit `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` (standard library only), following section 8 of `./source.md`. In `ITEMS_QUERY` add, inside `project { ... }` after `iterationField`, `priorityField: field(name: "Priority") { ... on ProjectV2SingleSelectField { id options { id name } } }` and, at item level after `iteration`, `priority: fieldValueByName(name: "Priority") { ... on ProjectV2ItemFieldSingleSelectValue { name } }`, the same single-select shape as the Status and Pipeline reads (the drift test compares only the Status and Pipeline reads, so it keeps passing). Extend the `Item` named tuple with two defaulted fields `priority: str | None = None` and `priority_field: ProjectField | None = None` after `iteration_field`, and fill them in `select_live` from `node.get("priority")` and `project.get("priorityField")` with the existing `_value` and `_field`. Add `"Project Priority"` to `ITEM_ORDER` right after `"Priority"`. Add `sync_project_priority(ctx, report, settings)`: it runs only when `ctx.priority` is set, resolves the Project with the existing `resolve_project`, finds the live item with the existing `locate_item` (so `--membership-reads` is honoured), and reports under the item name `Project Priority` with the subject `Project Priority <value>`: a Project that cannot be resolved gives `not set: Project Priority <value>: project not resolved (<code>)`; no live item gives the reason `locate_item` returns (`issue is not in the Project`, `more than one live item`, `lookup failed`); `priority_field is None` gives `field not found`; a value missing from its options gives `option not found`; an item whose `priority` already equals the value gives `already`; otherwise write with the existing `move` and `MOVE_MUTATION` (no new mutation text), read back with `read_live`, and report `prepared`, `write denied (<error>)` from `move`, `lookup failed` or `not applied after write`. Write nothing else on the Project (Status, Pipeline and Iteration are never touched here). Call it from `prepare` after `sync_fields` when `ctx.priority` is set, independent of `sync_project`, and make `mark_closed` report `Project Priority` as `issue is closed` like the other requested items. Add the consistency check: `Report` gains a `priority_seen` dictionary (keys `field` and `project`) that `sync_fields` fills with the Priority issue field option name it read back or found (None when unset) and `sync_project_priority` fills with the Project value it read back or found; after both ran, a new function `priority_check(ctx, report, issue)` collects the issue's labels whose names match the case-insensitive pattern `priority` followed by one or more of space, colon, slash, underscore or hyphen and then one of `urgent`, `high`, `medium`, `low` (from `issue.labels`, no new call), and records one row `Priority check` printed as `<state>: priority check: field <value|unset> | project <value|unset|n/a> | labels <none|value> | body <value>: <agree|mismatch (<places>)>`, where `body` is the level passed with `--priority`, `n/a` means the issue is not on a Project or the Project has no Priority field, the state is `prepared` when every place that has a value equals the body level and the field is set, and `not set` (which makes the helper print `prepare: partial`) otherwise, with `<places>` listing `field`, `project` or `labels` for each place that differs or, for the field, is unset. Add `Priority check` to `ITEM_ORDER` after `Project Priority`, and make `Report.as_json` carry it through the existing items list. Labels are never written or removed. Update the module docstring (the usage block and the sentence about `--priority`) to say that `--priority` also sets the Project Priority field and prints the check. Check the helper's budget: `MAX_CALLS` stays 30, and the worst case with every flag (assignee, label, Status, Pipeline, Iteration, Complexity, Priority) must still fit; if it does not, report the count instead of raising the constant.

Acceptance criteria:
- T16.AC1: `uv run python -I -c "import ast,sys; ast.parse(open('src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py').read())"` exits 0, `uv run ruff check src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` exits 0. The tests of `tests/skills/test_issue_prepare.py` are not a gate of this task, because the new rows change the expected output of five of them; they pass after Task 17 (F1).
- T16.AC2: A run without `--priority` prints exactly the lines it printed before (no `Project Priority` row, no `Priority check` row), and the callers `prepare` and `main` are the only callers of the new functions (`sync_fields` still has the one caller `prepare`).
- T16.AC3: The helper's only writes with `--priority` are the existing issue-field POST and `updateProjectV2ItemFieldValue` for the Priority Project field through `MOVE_MUTATION`; it never writes a label, never creates a field or option, and never writes `Approved`.
- T16.AC4: The call count of the worst case with every flag is recorded in one line in `./artifacts/t16-calls.txt` and does not exceed 30.
- T16.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:350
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
Start sha: 52fb3b61b3a204d6ebe1ddf05b3f83d69fb914d9
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
index 6c3fe3a87..d9f624a23 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -20,6 +20,11 @@ has push permission; ``--no-assign`` skips every assignee write and ``--no-label
 skips the label. ``--complexity`` and ``--priority`` set the organization's issue
 fields of those names (one read of the organization's fields, one read of the
 issue's field values, one POST for the values that differ, one read back).
+``--priority`` also sets the Project's Priority field on the issue's live item, through
+the same single-select mutation as Status and Pipeline, and prints one
+``priority check:`` line that compares the Priority issue field, the Project Priority
+field, the issue's priority labels and the level passed in (labels are read, never
+written); a missing Project, item, field or option is a ``not set:`` line, never a stop.
 ``--iteration current`` sets the Project's Iteration field to the one iteration whose
 dates include today (UTC): ``start <= today < start + duration days``; it needs the
 issue's Project item (read with Status and Pipeline), not the approval check. It reads each value back and prints
@@ -100,6 +105,8 @@ ITEM_ORDER = (
     "Pipeline",
     "Complexity",
     "Priority",
+    "Project Priority",
+    "Priority check",
     "Iteration",
 )
 """The setup items, in the order their lines are printed."""
@@ -133,6 +140,8 @@ NAME_MAX = 50
 _PROJECT_ID = re.compile(r"PVT_[A-Za-z0-9_-]{1,64}")
 _LOGIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}")
 _LABEL_NAME = re.compile(r"[A-Za-z0-9 :._/-]{1,50}")
+_PRIORITY_LABEL = re.compile(r"priority[ :/_-]+(urgent|high|medium|low)", re.IGNORECASE)
+"""A label that names a priority level, for example ``priority: high`` or ``priority/low``."""
 
 APPROVAL_JQ = (
     "{approved: ([.issue_field_values[]? | select(.issue_field_name == "
@@ -179,6 +188,9 @@ ITEMS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: S
                 configuration { iterations { id title startDate duration } }
               }
             }
+            priorityField: field(name: "Priority") {
+              ... on ProjectV2SingleSelectField { id options { id name } }
+            }
           }
           status: fieldValueByName(name: "Status") {
             ... on ProjectV2ItemFieldSingleSelectValue { name }
@@ -189,6 +201,9 @@ ITEMS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: S
           iteration: fieldValueByName(name: "Iteration") {
             ... on ProjectV2ItemFieldIterationValue { iterationId }
           }
+          priority: fieldValueByName(name: "Priority") {
+            ... on ProjectV2ItemFieldSingleSelectValue { name }
+          }
         }
         pageInfo { hasNextPage endCursor }
       }
@@ -284,6 +299,11 @@ class Report:
         self.project_id: str | None = None
         self.issue_read = False
         self.approval: str | None = None  # yes | no | unreadable; None when not read
+        # The Priority values the run read back or found, for the agreement check: the
+        # key "field" (issue field) is set once that part ran, the key "project" only when
+        # the issue's live Project item and its Priority field were found; a value of None
+        # means the place is unset.
+        self.priority_seen: dict[str, str | None] = {}
 
     def prepared(self, item: str, subject: str) -> None:
         self.rows[item] = Row(item, "prepared", subject)
@@ -621,6 +641,8 @@ def mark_closed(ctx: Context, report: Report, label: str) -> None:
         subjects["Pipeline"] = f"Pipeline {ctx.level}"
     for name, value in _wanted_fields(ctx):
         subjects[name] = f"field {name} {value}"
+    if ctx.priority:
+        subjects["Project Priority"] = f"Project Priority {ctx.priority}"
     if ctx.iteration:
         subjects["Iteration"] = ITERATION_SUBJECT
     for item, subject in subjects.items():
@@ -793,16 +815,25 @@ def post_field_values(
     return None if rc == 0 else denied(report, err)
 
 
+def _option_name(options: list[str], folded: str | None) -> str | None:
+    """The option name whose lowercase form is ``folded``; ``folded`` itself when none matches."""
+    if folded is None:
+        return None
+    return next((o for o in options if o.casefold() == folded), folded)
+
+
 def sync_fields(ctx: Context, report: Report) -> None:
     """Set the requested Complexity and Priority issue fields and read them back.
 
     Reads the organization's fields once and the issue's values once, writes only the
     values that differ in one POST, then reads the values back and compares option
-    names. A field or option the organization lacks is reported, never created.
+    names. A field or option the organization lacks is reported, never created. The
+    Priority value found or read back goes to ``report.priority_seen["field"]``.
     """
     fields = read_org_fields(ctx)
     pending: list[tuple[str, str, object, str]] = []  # name, subject, field id, option
     current: dict[str, str] | None = None
+    priority_options: list[str] = []
     for name, value in _wanted_fields(ctx):
         subject = f"field {name} {value}"
         if fields is None:
@@ -819,6 +850,11 @@ def sync_fields(ctx: Context, report: Report) -> None:
             continue
         if current is None:  # read once, and only when something may be written
             current = read_field_values(ctx) or {}
+        if name == "Priority":
+            priority_options = options
+            report.priority_seen["field"] = _option_name(
+                options, current.get(str(field_id))
+            )
         if current.get(str(field_id)) == option.casefold():
             report.already(name, subject)
         else:
@@ -832,6 +868,10 @@ def sync_fields(ctx: Context, report: Report) -> None:
         return
     after = read_field_values(ctx)
     for name, subject, field_id, option in pending:
+        if name == "Priority" and after is not None:
+            report.priority_seen["field"] = _option_name(
+                priority_options, after.get(str(field_id))
+            )
         if after is not None and after.get(str(field_id)) == option.casefold():
             report.prepared(name, subject)
         else:  # a failed or unreadable read-back does not prove success (refs/labels.md)
@@ -871,6 +911,8 @@ class Item(NamedTuple):
     pipeline_field: ProjectField | None
     iteration_id: str | None = None
     iteration_field: IterationField | None = None
+    priority: str | None = None
+    priority_field: ProjectField | None = None
 
 
 def _graphql(
@@ -1026,6 +1068,8 @@ def select_live(nodes: list[dict], project_id: str) -> tuple[Item | None, str |
             _field(project.get("pipelineField")),
             current if _node_id(current) else None,
             _iteration_field(project.get("iterationField")),
+            _value(node.get("priority")),
+            _field(project.get("priorityField")),
         ),
         None,
     )
@@ -1128,6 +1172,98 @@ def sync_iteration(ctx: Context, report: Report, project_id: str, item: Item) ->
         report.not_set("Iteration", ITERATION_SUBJECT, "not applied after write")
 
 
+def sync_project_priority(ctx: Context, report: Report, settings: Settings) -> None:
+    """Set the Project's Priority field on the issue's live item to ``--priority``; read it back.
+
+    The Project, the item, the field and the option must already exist: a missing one is
+    a ``not set:`` line and nothing is created. Only the Priority field is written (the
+    one single-select mutation); Status, Pipeline and Iteration are never touched here.
+    The value found or read back goes to ``report.priority_seen["project"]``.
+    """
+    value = ctx.priority or ""
+    subject = f"Project Priority {value}"
+    project_id, reason = resolve_project(ctx, settings)
+    if project_id is None:
+        report.not_set("Project Priority", subject, reason or "lookup failed")
+        return
+    report.project_id = project_id
+    item, reason = locate_item(ctx, project_id)
+    if item is None:
+        report.not_set("Project Priority", subject, reason or "lookup failed")
+        return
+    field = item.priority_field
+    if field is None:
+        report.not_set("Project Priority", subject, "field not found")
+        return
+    report.priority_seen["project"] = item.priority
+    option_id = next(
+        (i for name, i in field.options.items() if name.casefold() == value.casefold()),
+        None,
+    )
+    if option_id is None:
+        report.not_set("Project Priority", subject, "option not found")
+        return
+    if item.priority is not None and item.priority.casefold() == value.casefold():
+        report.already("Project Priority", subject)
+        return
+    failure = move(ctx, report, project_id, item.item_id, field.field_id, option_id)
+    if failure is not None:
+        report.not_set("Project Priority", subject, failure)
+        return
+    after = read_live(ctx, project_id)
+    if after is None:
+        report.not_set("Project Priority", subject, "lookup failed")
+        return
+    report.priority_seen["project"] = after.priority
+    if after.priority is not None and after.priority.casefold() == value.casefold():
+        report.prepared("Project Priority", subject)
+    else:
+        report.not_set("Project Priority", subject, "not applied after write")
+
+
+def priority_check(ctx: Context, report: Report, issue: Issue) -> None:
+    """One ``Priority check`` row: do the issue field, the Project field, the labels and
+    the level passed in (the body line) say the same level?
+
+    The labels are those of the issue as read at the start (no new call); a label counts
+    when its name is ``priority`` followed by a separator and a level word. Labels are
+    only compared, never written or removed. ``project n/a`` means the issue is not on a
+    Project or the Project has no Priority field. The row is ``prepared`` (agree) when
+    the field is set and every place that has a value equals the level, else ``not set``
+    with the places that differ (an unset field counts as a place that differs).
+    """
+    want = (ctx.priority or "").casefold()
+    seen = report.priority_seen
+    field = seen.get("field")
+    project = seen.get("project") if "project" in seen else "n/a"
+    levels = sorted(
+        {
+            m.group(1).casefold()
+            for n in issue.labels
+            if (m := _PRIORITY_LABEL.fullmatch(n))
+        }
+    )
+    shown = (
+        f"field {field or 'unset'} | project {project or 'unset'} | "
+        f"labels {','.join(levels) or 'none'} | body {ctx.priority}"
+    )
+    places = []
+    if field is None or field.casefold() != want:
+        places.append("field")
+    if project not in ("n/a", None) and project.casefold() != want:
+        places.append("project")
+    if any(level != want for level in levels):
+        places.append("labels")
+    if places:
+        report.not_set(
+            "Priority check",
+            f"priority check: {shown}",
+            f"mismatch ({', '.join(places)})",
+        )
+    else:
+        report.prepared("Priority check", f"priority check: {shown}: agree")
+
+
 def sync_project(ctx: Context, report: Report, settings: Settings) -> None:
     """Set the requested Pipeline, then Status, then the Iteration, on the issue's live item.
 
@@ -1268,6 +1404,9 @@ def prepare(ctx: Context, report: Report) -> None:
     sync_issue_side(ctx, report, issue, login, settings.trigger_label)
     if ctx.complexity or ctx.priority:
         sync_fields(ctx, report)
+    if ctx.priority:
+        sync_project_priority(ctx, report, settings)
+        priority_check(ctx, report, issue)
     if ctx.status or ctx.level or ctx.iteration:
         sync_project(ctx, report, settings)
 
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/artifacts/t16-calls.txt b/.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/artifacts/t16-calls.txt
new file mode 100644
index 000000000..f831be7a9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/artifacts/t16-calls.txt
@@ -0,0 +1 @@
+Call-budget correction (F16.2): a one-page all-flags path needs up to 27 requests, but pagination raises the conservative all-flags bound to 63 requested calls: issue side 11 + Project Priority 22 (resolve 1 + up to 3 membership reads of 5 pages = 15 + mutation 1 + read-back 5) + Status/Pipeline/Iteration 30 (resolve 1 + membership 15 + Iteration mutation/read-back 6 + Pipeline mutation/verification 2 + Status mutation/read-back 6). Already 33 requests can be needed before the other Project fields run (11 + 22). MAX_CALLS remains 30: the production runner transmits at most 30 and then returns call budget exhausted, producing not-set rows/prepare: partial rather than promising a successful worst-case run. This reports the overflow as Task 16's body instructs instead of raising the limit; the acceptance bullet's requirement that the entire worst case fit within 30 is not met. Task 17 verifies successful bounded paths and the unchanged runner budget, not a claim that paginated worst cases complete.


Codegraph context
index_state: fresh
checked_at: 2026-12-22T17:03:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): `sync_fields` still has one caller, `prepare`; the new functions `sync_project_priority` and `priority_check` are called only from `prepare`; `Item`, `select_live`, `ITEMS_QUERY`, `ITEM_ORDER`, `Report` and `mark_closed` are used by tests/skills/test_issue_prepare.py (its `World` fake and drift guards) and by no other file. Orchestrator run of tests/skills/test_issue_prepare.py after the edit: 5 failed, 119 passed; the five failures are exactly the five tests that Task 17 names (their exact expected output lists gain the new rows): test_both_fields_go_in_one_post_and_are_read_back_by_option_name, test_a_second_run_finds_the_values_in_place_and_posts_nothing, test_a_field_the_organization_lacks_is_reported_and_the_other_is_still_set, test_a_closed_issue_gets_no_field_read_or_write, test_a_run_with_every_item_stays_inside_the_call_budget; the plan says the tests of that file are not a gate of Task 16. The two drift tests of the plan (test_the_mutation_text_equals_the_one_project_writer, test_the_items_query_reads_status_and_pipeline_as_the_watcher_does) pass. ruff check passes. The worst-case call count is in .dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/artifacts/t16-calls.txt (in the touched set).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
index 795545845..d9f624a23 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -1195,6 +1195,7 @@ def sync_project_priority(ctx: Context, report: Report, settings: Settings) -> N
     if field is None:
         report.not_set("Project Priority", subject, "field not found")
         return
+    report.priority_seen["project"] = item.priority
     option_id = next(
         (i for name, i in field.options.items() if name.casefold() == value.casefold()),
         None,
@@ -1202,7 +1203,6 @@ def sync_project_priority(ctx: Context, report: Report, settings: Settings) -> N
     if option_id is None:
         report.not_set("Project Priority", subject, "option not found")
         return
-    report.priority_seen["project"] = item.priority
     if item.priority is not None and item.priority.casefold() == value.casefold():
         report.already("Project Priority", subject)
         return
Earlier blocking findings of this start (empty on the first review): F16.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1202 anchor=src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1230 chk=n,y,n,y family=priority-check-loses-existing-value fix=Record the existing Project Priority immediately after finding its field, before checking the requested option. covers="sync_project_priority fills with the Project value it read back or found" first=A1 origin=new: If the Project Priority is Low but its options lack the requested High option, the function returns before recording Low. The agreement check then prints project n/a and can report agree when the issue field and labels say High. The Project and Priority field exist and disagree, so that result is false.
F16.2 sev=blocking trigger=B1 ac=T16.AC4 at=.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/artifacts/t16-calls.txt:1 anchor="The call count of the worst case with every flag is recorded in one line in ./artifacts/t16-calls.txt and does not exceed 30." chk=y,y,n,n family=call-budget-undercounted fix=Include pagination in the worst-case calculation and report any count above 30 instead of increasing the limit. covers="The call count of the worst case with every flag" first=A1 origin=new: The Project item reader makes one call per page, and the membership finder repeats that entire read. A supported five-page response with membership appearing on the third attempt consumes 15 membership calls. Using the artifact's own 11-call issue-side subtotal, Project resolution, those membership reads, the Priority write and its five-page read-back require 33 calls before the other Project fields run. The runner stops at 30, so 27 is not the worst-case requirement.
Saved-probe re-check hit locations (may be empty): issue_prepare.py:1198,1203,1217 (existing Project value recorded before option early return); issue_prepare.py:153,974,1083,1123,1164,1190,1213,1302,1327,1367 (pagination and membership-read counts); artifacts/t16-calls.txt:1 (updated budget accounting).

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
