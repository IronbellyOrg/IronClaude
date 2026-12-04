c2b5674d84ab471798ba908a7416ea3cacad24b9
Review one task for spec compliance.

Task brief: ## Task 3: Add the Project steps (resolution, live item, guarded writes, read-back)

Depends on: Task 2

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` add the Project half of `prepare()`, run only when `--status` or `--level` was given. Source section 2 decisions 3, 4 and 5, section 4.2 steps 6 to 8, section 4.3, section 6.

Project id: read the repository Projects with the query text of `src/superclaude/cli/issue_watch/generate.py:49-56` (`projectsV2(first: 100)`, ids only; `hasNextPage` true or a malformed reply is a failed read; ids must match `PVT_[A-Za-z0-9_-]{1,64}`), sent as `gh api graphql` with `owner` and `name` variables. One Project: use it. Several: use the defaults map entry for the repository when it is one of them, else `project_ambiguous`. None: `no_project`. When a watcher config for the repository exists and its `project_id` differs from the resolved one: `project_mismatch`. Each failure reads `not set: Status <value>: project not resolved (<code>)` (and the same for Pipeline) and writes nothing.

Live item: read the issue's Project items with a GraphQL query of the shape of `complete.ITEMS_QUERY` (`src/superclaude/cli/issue_pipeline/complete.py:139-160`) that asks per item for `id`, `isArchived`, `project { id }`, the Status field and the Pipeline field each with `id` and `options { id name }` (use aliases because both are `field(...)`), and the current values through `fieldValueByName(name: "Status")` and `fieldValueByName(name: "Pipeline")` (as `PROJECT_ITEMS_QUERY` at `src/superclaude/cli/issue_watch/github.py:111-129`). Page up to 5 pages of 100 with a cursor matching `[A-Za-z0-9+/=_.:-]{1,256}` (`complete.py:271-304`); more pages than the cap is a failed read. Select the one non-archived item whose project id is the resolved one (`complete.py:307-350`, `live_item` at `src/superclaude/cli/issue_watch/predicates.py:547-550`): none is `issue is not in the Project` after `--membership-reads` reads separated by `--membership-wait-s` (the wait goes through the injected `sleep`), more than one is `more than one live item`. Field and option ids must match `[A-Za-z0-9_=-]{1,200}` (`complete.py:133`).

Guards and writes: write the Pipeline value first and the Status value last. Skip a write when the current value already equals the wanted option name (`already`). Refuse both writes when the approval state is yes (`issue is already approved`) or `approval unreadable`. Refuse the Status write unless the current Status is empty or Backlog (`current Status is <X>`). Refuse a write whose option name is not in the field's options (`field or option not found`). Send each write with the mutation text of `complete.MOVE_MUTATION` (`complete.py:162-166`) byte for byte and the variables `projectId`, `itemId`, `fieldId`, `optionId` (the call shape of `complete._move`, `complete.py:487-508`). After the writes read the items again with the same query; a value that is not the wanted one is `not applied after write`. A refused mutation is `write denied (...)`. When `--status ready` is given with no `--level` and the current Pipeline is empty or None print `note: Ready with no Pipeline never starts`. When `--level full-submit` was written print `Pipeline set to Full Submit: with Approved this is the push go for this issue`.

Acceptance criteria:
T3.AC1: On a fake Project with one live item at Backlog and no Pipeline, `--status research --level worktree` sends the Pipeline mutation before the Status mutation, each with the field and option ids read from the fake, and prints `prepared: Pipeline Worktree` and `prepared: Status Research`; the same command again sends no mutation and prints `already:` for both.
T3.AC2: Every mutation text equals `complete.MOVE_MUTATION`, at most one mutation is sent per field per run, and no mutation field id is other than the ids read for the names Status and Pipeline.
T3.AC3: No live item gives `issue is not in the Project` after exactly `--membership-reads` reads and no mutation; an item that appears on the second of 3 reads is used.
T3.AC4: All items archived, two live items, and an item on another Project each give their own reason and no mutation.
T3.AC5: Project resolution gives the right result for: one Project; several with a defaults entry; several without one (`project_ambiguous`); none (`no_project`); a watcher config with another id (`project_mismatch`).
T3.AC6: `Approved` yes or an unreadable approval gives no Status and no Pipeline mutation; the Status write is refused for current Status Research, In review or Implement and allowed for empty or Backlog.
T3.AC7: A missing field or option gives `field or option not found` and no mutation; a refused mutation gives `write denied (...)` and, for a scope error, `fix: gh auth refresh -s project`; a read-back that differs gives `not applied after write`.
T3.AC8: No `gh` argument list contains `label create`, `addProjectV2ItemById`, `deleteProjectV2Item`, `createProjectV2Field` or a PUT, PATCH or DELETE method. `Approved` is never written: it appears only in the one read-only approval projection of Task 2 (a `gh api --method GET` call), never in any other argument list and never in a non-GET call. The file still contains no literal `gh api` or `gh pr` text.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: c2b5674d84ab471798ba908a7416ea3cacad24b9
Diff against the start snapshot: --- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -88,6 +88,58 @@
 )
 """The one read-only approval projection: ``{"approved": true|false}``."""
 
+PAGE_CAP = 5
+_CURSOR = re.compile(r"[A-Za-z0-9+/=_.:-]{1,256}")
+_NODE_ID = re.compile(r"[A-Za-z0-9_=-]{1,200}")
+_SHOWN = re.compile(r"[A-Za-z0-9 ._/-]{1,50}")
+
+# GraphQL texts copied from the watcher so that setup and the watcher agree:
+# generate.PROJECTS_QUERY, complete.MOVE_MUTATION and the Status and Pipeline reads of
+# github.PROJECT_ITEMS_QUERY. The drift tests compare them.
+PROJECTS_QUERY = """query($owner: String!, $name: String!) {
+  repository(owner: $owner, name: $name) {
+    projectsV2(first: 100) {
+      nodes { id number }
+      pageInfo { hasNextPage }
+    }
+  }
+}"""
+
+ITEMS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
+  repository(owner: $owner, name: $name) {
+    issue(number: $number) {
+      projectItems(first: 100, after: $after) {
+        nodes {
+          id
+          isArchived
+          project {
+            id
+            statusField: field(name: "Status") {
+              ... on ProjectV2SingleSelectField { id options { id name } }
+            }
+            pipelineField: field(name: "Pipeline") {
+              ... on ProjectV2SingleSelectField { id options { id name } }
+            }
+          }
+          status: fieldValueByName(name: "Status") {
+            ... on ProjectV2ItemFieldSingleSelectValue { name }
+          }
+          pipeline: fieldValueByName(name: "Pipeline") {
+            ... on ProjectV2ItemFieldSingleSelectValue { name }
+          }
+        }
+        pageInfo { hasNextPage endCursor }
+      }
+    }
+  }
+}"""
+
+MOVE_MUTATION = """mutation($projectId: ID!, $itemId: ID!, $fieldId: ID!, $optionId: String!) {
+  updateProjectV2ItemFieldValue(input: {projectId: $projectId, itemId: $itemId, fieldId: $fieldId, value: {singleSelectOptionId: $optionId}}) {
+    projectV2Item { id }
+  }
+}"""
+
 Runner = Callable[[list[str]], "tuple[int, str, str]"]
 """One ``gh`` call: argument list in, ``(returncode, stdout, stderr)`` out."""
 
@@ -506,12 +558,278 @@
             report.not_set("label", subject, "not applied after write")
 
 
+class ProjectField(NamedTuple):
+    """A single-select Project field: its id and its option ids by option name."""
+
+    field_id: str
+    options: dict[str, str]
+
+
+class Item(NamedTuple):
+    """The issue's one live Project item with the two fields setup may set."""
+
+    item_id: str
+    status: str | None
+    pipeline: str | None
+    status_field: ProjectField | None
+    pipeline_field: ProjectField | None
+
+
+def _graphql(
+    ctx: Context,
+    query: str,
+    number: int | None = None,
+    after: str | None = None,
+) -> tuple[int, str, str]:
+    """One read-only GraphQL call as an argument list.
+
+    The repository comes only from ``ctx``. The issue number goes as a typed ``-F``
+    variable, as the watcher's own query does.
+    """
+    owner, name = ctx.repo.split("/")
+    argv = ["gh", "api", "graphql", "-f", f"query={query}"]
+    argv += ["-f", f"owner={owner}", "-f", f"name={name}"]
+    if number is not None:
+        argv += ["-F", f"number={number}"]
+    if after is not None:
+        argv += ["-f", f"after={after}"]
+    return ctx.run(argv)
+
+
+def resolve_project(ctx: Context, settings: Settings) -> tuple[str | None, str | None]:
+    """The Project id the watcher would use, or ``(None, reason)``.
+
+    One Project: use it. Several: the defaults file's entry when it is one of them.
+    A watcher config naming another Project is a mismatch: the watcher would never
+    see an item on this one.
+    """
+    rc, out, _ = _graphql(ctx, PROJECTS_QUERY)
+    data = _loads(out) if rc == 0 else None
+    try:
+        if data.get("errors"):
+            return None, "lookup failed"
+        connection = data["data"]["repository"]["projectsV2"]
+        ids = [n["id"] for n in connection["nodes"]]
+        more = connection.get("pageInfo", {}).get("hasNextPage")
+    except (KeyError, TypeError, AttributeError):
+        return None, "lookup failed"
+    if more or not all(isinstance(i, str) and _PROJECT_ID.fullmatch(i) for i in ids):
+        return None, "lookup failed"  # more than 100 Projects is a failed read
+    project = None
+    if not ids:
+        code = "no_project"
+    elif len(ids) == 1:
+        project, code = ids[0], ""
+    elif settings.defaults_project in ids:
+        project, code = settings.defaults_project, ""
+    else:
+        code = "project_ambiguous"
+    if project and settings.config_project and settings.config_project != project:
+        project, code = None, "project_mismatch"
+    if project is None:
+        return None, f"project not resolved ({code})"
+    return project, None
+
+
+def read_project_items(ctx: Context) -> list[dict] | None:
+    """The issue's Project items, up to 5 pages of 100; None when unreadable."""
+    nodes: list[dict] = []
+    after: str | None = None
+    for _ in range(PAGE_CAP):
+        rc, out, _ = _graphql(ctx, ITEMS_QUERY, ctx.issue, after)
+        data = _loads(out) if rc == 0 else None
+        try:
+            if data.get("errors"):
+                return None
+            page = data["data"]["repository"]["issue"]["projectItems"]
+            nodes += [n for n in page["nodes"] if isinstance(n, dict)]
+            info = page["pageInfo"]
+            if not info["hasNextPage"]:
+                return nodes
+            after = info["endCursor"]
+        except (KeyError, TypeError, AttributeError):
+            return None
+        if not isinstance(after, str) or not _CURSOR.fullmatch(after):
+            return None
+    return None  # more pages than the cap: unknown, so no write
+
+
+def _field(raw: object) -> ProjectField | None:
+    if not isinstance(raw, dict) or not _node_id(raw.get("id")):
+        return None
+    options = {
+        o["name"]: o["id"]
+        for o in raw.get("options") or []
+        if isinstance(o, dict)
+        and isinstance(o.get("name"), str)
+        and _node_id(o.get("id"))
+    }
+    return ProjectField(raw["id"], options)
+
+
+def _node_id(value: object) -> bool:
+    return isinstance(value, str) and bool(_NODE_ID.fullmatch(value))
+
+
+def _value(raw: object) -> str | None:
+    name = raw.get("name") if isinstance(raw, dict) else None
+    return name if isinstance(name, str) else None
+
+
+def select_live(nodes: list[dict], project_id: str) -> tuple[Item | None, str | None]:
+    """The one non-archived item on ``project_id``, or ``(None, reason)``."""
+    live = [
+        n
+        for n in nodes
+        if not n.get("isArchived") and (n.get("project") or {}).get("id") == project_id
+    ]
+    if not live:
+        return None, "issue is not in the Project"
+    if len(live) > 1:
+        return None, "more than one live item"
+    node = live[0]
+    project = node.get("project") or {}
+    if not _node_id(node.get("id")):
+        return None, "lookup failed"
+    return (
+        Item(
+            node["id"],
+            _value(node.get("status")),
+            _value(node.get("pipeline")),
+            _field(project.get("statusField")),
+            _field(project.get("pipelineField")),
+        ),
+        None,
+    )
+
+
+def locate_item(ctx: Context, project_id: str) -> tuple[Item | None, str | None]:
+    """Find the live item, re-reading up to ``--membership-reads`` times.
+
+    A new issue may not be on the Project yet; only that case waits and reads again.
+    """
+    for attempt in range(ctx.membership_reads):
+        nodes = read_project_items(ctx)
+        if nodes is None:
+            return None, "lookup failed"
+        item, reason = select_live(nodes, project_id)
+        if reason != "issue is not in the Project":
+            return item, reason
+        if attempt + 1 < ctx.membership_reads:
+            ctx.sleep(ctx.membership_wait_s)
+    return None, "issue is not in the Project"
+
+
+def move(
+    ctx: Context,
+    report: Report,
+    project_id: str,
+    item_id: str,
+    field_id: str,
+    option_id: str,
+) -> str | None:
+    """Send the one Project-field mutation; None when accepted, else the reason."""
+    rc, out, err = ctx.run(
+        ["gh", "api", "graphql", "-f", f"query={MOVE_MUTATION}"]
+        + ["-f", f"projectId={project_id}", "-f", f"itemId={item_id}"]
+        + ["-f", f"fieldId={field_id}", "-f", f"optionId={option_id}"]
+    )
+    data = _loads(out) if rc == 0 else None
+    if isinstance(data, dict) and not data.get("errors"):
+        return None
+    return denied(report, err)
+
+
+def sync_project(ctx: Context, report: Report, settings: Settings) -> None:
+    """Set the requested Pipeline, then Status, on the issue's live Project item.
+
+    Pipeline is written first and Status last, so a failure between the two leaves
+    the issue inert at Backlog and never at an acting Status with a wrong level. A
+    refused write does not stop the other item. Nothing is written for an approved
+    issue or when the approval could not be read.
+    """
+    wanted = [
+        (name, value)
+        for name, value in (("Pipeline", ctx.level), ("Status", ctx.status))
+        if value
+    ]
+
+    def refuse(reason: str) -> None:
+        for name, value in wanted:
+            report.not_set(name, f"{name} {value}", reason)
+
+    if report.approval != "no":
+        refuse(
+            "issue is already approved"
+            if report.approval == "yes"
+            else "approval unreadable"
+        )
+        return
+    project_id, reason = resolve_project(ctx, settings)
+    if not settings.config_found:
+        report.note("watcher config: not found")
+    item = None
+    if project_id is not None:
+        report.project_id = project_id
+        item, reason = locate_item(ctx, project_id)
+    if project_id is None or item is None:
+        refuse(reason or "lookup failed")
+        return
+    if ctx.status == "Ready" and ctx.level is None and item.pipeline in (None, "None"):
+        report.note("Ready with no Pipeline never starts")
+    written: list[tuple[str, str]] = []
+    for name, value, field, current in (
+        ("Pipeline", ctx.level, item.pipeline_field, item.pipeline),
+        ("Status", ctx.status, item.status_field, item.status),
+    ):
+        if not value:
+            continue
+        subject = f"{name} {value}"
+        if field is None or value not in field.options:
+            report.not_set(name, subject, "field or option not found")
+        elif current == value:
+            report.already(name, subject)
+        elif name == "Status" and current not in (None, "Backlog"):
+            shown = current if _SHOWN.fullmatch(current or "") else "set"
+            report.not_set(name, subject, f"current Status is {shown}")
+        else:
+            failure = move(
+                ctx,
+                report,
+                project_id,
+                item.item_id,
+                field.field_id,
+                field.options[value],
+            )
+            if failure is None:
+                written.append((name, value))
+            else:
+                report.not_set(name, subject, failure)
+    if not written:
+        return
+    nodes = read_project_items(ctx)
+    after, _ = select_live(nodes, project_id) if nodes is not None else (None, None)
+    for name, value in written:
+        subject = f"{name} {value}"
+        if after is None:
+            report.not_set(name, subject, "lookup failed")
+        elif (after.pipeline if name == "Pipeline" else after.status) == value:
+            report.prepared(name, subject)
+            if value == LEVEL_WORDS["full-submit"]:
+                report.note(
+                    "Pipeline set to Full Submit: with Approved this is the push go "
+                    "for this issue"
+                )
+        else:
+            report.not_set(name, subject, "not applied after write")
+
+
 def prepare(ctx: Context, report: Report) -> None:
-    """Read the issue, then assign and label it (steps 2 to 5 of the design).
+    """Read the issue, assign and label it, then set Pipeline and Status.
 
     ``report.issue_read`` stays False when the issue cannot be read, and nothing is
-    written then. A closed issue is read but gets no write. The approval is read only
-    when a Status or Pipeline was requested.
+    written then. A closed issue is read but gets no write. The approval and the
+    Project are read only when a Status or Pipeline was requested.
     """
     settings = load_watcher_settings(ctx.config_dir, ctx.repo)
     issue = read_issue(ctx)
@@ -525,6 +843,8 @@
     if ctx.status or ctx.level:
         report.approval = read_approval(ctx)
     sync_issue_side(ctx, report, issue, login, settings.trigger_label)
+    if ctx.status or ctx.level:
+        sync_project(ctx, report, settings)
 
 
 def write_out(path: str, report: Report, repo: str, issue: int) -> None:

Delta diff from the previous reviewed tree (empty on the first review): --- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -744,9 +744,9 @@
     """Set the requested Pipeline, then Status, on the issue's live Project item.
 
     Pipeline is written first and Status last, so a failure between the two leaves
-    the issue inert at Backlog and never at an acting Status with a wrong level; a
-    Pipeline that could not be set also withholds the Status write. Nothing is
-    written for an approved issue or when the approval could not be read.
+    the issue inert at Backlog and never at an acting Status with a wrong level. A
+    refused write does not stop the other item. Nothing is written for an approved
+    issue or when the approval could not be read.
     """
     wanted = [
         (name, value)
@@ -792,12 +792,6 @@
         elif name == "Status" and current not in (None, "Backlog"):
             shown = current if _SHOWN.fullmatch(current or "") else "set"
             report.not_set(name, subject, f"current Status is {shown}")
-        elif (
-            name == "Status"
-            and (pipeline := report.rows.get("Pipeline"))
-            and pipeline.state == "not set"
-        ):
-            report.not_set(name, subject, "Pipeline was not set")
         else:
             failure = move(
                 ctx,

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:795-800 anchor="Scope is the design in `./source.md` (sections 1 to 10)" chk=n,n,n,y family=status-extra-refusal-reason fix=remove the `Pipeline was not set` branch so the Status write depends only on the field and option lookup, the already check and the empty-or-Backlog guard covers="Refuse the Status write unless the current Status is empty or Backlog" first=A1 origin=new: A branch refuses the Status write with `Pipeline was not set` when the Pipeline row is not set; that reason is not in the closed reason list of source.md:108 and the failure matrix (source.md:193) says other items are still tried after a refused write.
Saved-probe re-check hit locations (may be empty): (no hits expected)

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
