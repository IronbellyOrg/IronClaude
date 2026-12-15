b53803fe798dd974e52e9170226d28e32c7cd3a3
Review one task for spec compliance.

Task brief: ## Task 3: Add --iteration current to the issue settings helper

Depends on: Task 2

Covers D4.5 (Iteration row). In `issue_prepare.py` extend `ITEMS_QUERY` with the Project's `Iteration` field (its iterations with id, title, start date and duration, and the item's current iteration value), add `--iteration current` that picks the iteration whose dates include today (a date argument is injected for tests), writes it with the existing `updateProjectV2ItemFieldValue` mutation shape using `iterationId`, and reads it back. No iteration covering today prints `not set: Iteration current: no iteration covers today`. Keep the drift tests of `tests/skills/test_issue_prepare.py` (near line 782) passing, extending them only where the helper's query now holds more than the watcher's. Mention the flag in `refs/prepare.md` and `SKILL.md`. About 5 tests, including one that today's date falls in the second of two iterations.

Acceptance criteria:
- A test shows the right iteration chosen from two, written and read back.
- A test shows the `no iteration covers today` line and no write.
- The drift tests still pass and `make verify-sync` is clean after `make sync-dev`.

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: b53803fe798dd974e52e9170226d28e32c7cd3a3
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 92e5dad30..ae43188d3 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -36,7 +36,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the te
 | `scripts/estimate_lookup.py` | claim Wave 4, the estimate job: `validate-breakdown --in <run output>` checks the estimate agent's pieces and totals them exactly (JSON `{valid, pieces, total, cause}`); later subcommands are added here |
 | `scripts/estimate_filter.py` | claim Wave 4, the estimate job, before the estimate agent is spawned: writes `<D>/estimate/<run-id>/input.md` (title, body and non-marked comments with the complexity, effort, size and hours lines masked, plus the merged pull requests and commits of `scout.md` without the first guesses) and the active-run pointer `.dev/estimate-active-run.json`; JSON `{status, input, output, kept_lines, masked_lines, dropped_comments, pointer, replaced_pointer}` |
 | `scripts/clickup_claim.py` | claim Wave 3: assigns the matching ClickUp task |
-| `scripts/issue_prepare.py` | claim Wave 3b and create step 6b, only with `--prepare`: assigns the running login (or, with `--assignee <login>`, makes that push-permission login the only assignee; `--no-assign` and `--no-label` skip the assignee and the label), applies the watcher's trigger label, sets the Project Status and Pipeline and, with `--complexity` or `--priority`, the organization's Complexity or Priority issue field, reads each back and prints one line per item; never writes `Approved`, a grant row, a label or a Project item |
+| `scripts/issue_prepare.py` | claim Wave 3b and create step 6b, only with `--prepare`: assigns the running login (or, with `--assignee <login>`, makes that push-permission login the only assignee; `--no-assign` and `--no-label` skip the assignee and the label), applies the watcher's trigger label, sets the Project Status and Pipeline and, with `--complexity` or `--priority`, the organization's Complexity or Priority issue field and, with `--iteration current`, the Project's Iteration to the iteration whose dates include today (UTC), reads each back and prints one line per item; never writes `Approved`, a grant row, a label or a Project item |
 | `scripts/issue_criteria.py` | claim Wave 4 (`extract`, then `append`): writes the issue's acceptance criteria into `issue-summary.md` as `REQ-<issue><ddd>` bullets; claim Wave 5 feature chains and the plan gate carry and cite them (bug plans do not yet) |
 | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`) and Wave 7 (`worktree`), and the coordinator's `pending` and `enforce` steps; its `launch` subcommand is a retired manual path, not a claim step: the only file that calls `orca` |
 | `scripts/fetch_candidates.py` | create Wave 1: runs the read-only searches and body GETs for the related-issue check itself, writes `<D>/candidates.json` and prints counts only, never a title or a body |
@@ -89,7 +89,7 @@ Every spawn prompt names each exact path the job must write under `.dev/issues/`
 
 - `<R>` is the `origin` repo, printed by `uv run --no-project python "<skill base>/scripts/origin_repo.py"`. Nothing else is consulted: not `gh repo set-default`, not gh's fork-parent default, not a `--repo` flag (B10). There is no `--repo` option on the command.
 - Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or spells `repos/<R>/...`, never a brace placeholder. The one exception is the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash; no other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule). A second exception is the GraphQL calls of `scripts/issue_prepare.py` (only with `--prepare`): the repository comes only from `<R>`, passed as the `owner` and `name` variables, never as inline names or a brace placeholder.
-- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue edit <N> --repo <R> --add-label "<name>"` (only the watcher's trigger label, only with `--prepare`), the GraphQL reads and the one Project-field mutation of `scripts/issue_prepare.py` (only with `--prepare`), `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>` (create mode, Wave 5 step 6a; `gh issue comment <M> --repo <R>` also reaches an existing issue in create Wave 5 step 0) and `scripts/clickup_claim.py`. Workers never write to either.
+- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue edit <N> --repo <R> --add-label "<name>"` (only the watcher's trigger label, only with `--prepare`), the GraphQL reads and the Project-field mutation of `scripts/issue_prepare.py` (one shape, `updateProjectV2ItemFieldValue`, with an option id or, for `--iteration current`, an `iterationId`; only with `--prepare`), `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>` (create mode, Wave 5 step 6a; `gh issue comment <M> --repo <R>` also reaches an existing issue in create Wave 5 step 0) and `scripts/clickup_claim.py`. Workers never write to either.
 - `git fetch origin` is the only fetch; no other remote is added or fetched.
 - Posts go up directly (B1); the full body or comment is never shown for approval. The only user prompt is one combined question, for a supported contradiction of the user's own description, instruction or flag, for a Duplicate ruling or for an Overlap ruling, never for added material (`refs/create.md`, default D14).
 - `.dev/issues/` is never staged or committed by this skill (default D24).
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/prepare.md b/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
index 62a4d064e..85af9e631 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
@@ -13,12 +13,13 @@ Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model`
 ## The helper call
 
 ```text
-uv run --no-project python "<skill base>/scripts/issue_prepare.py" --repo <R> --issue <N> --out <D>/prepare.json [--status <word>] [--level <word>] [--membership-reads <1..3>] [--assignee <login> | --no-assign] [--no-label] [--complexity <simple|medium|complex>] [--priority <urgent|high|medium|low>]
+uv run --no-project python "<skill base>/scripts/issue_prepare.py" --repo <R> --issue <N> --out <D>/prepare.json [--status <word>] [--level <word>] [--membership-reads <1..3>] [--assignee <login> | --no-assign] [--no-label] [--complexity <simple|medium|complex>] [--priority <urgent|high|medium|low>] [--iteration current]
 ```
 
 - `--prepare-status <word>` becomes `--status <word>`, and `--prepare-level <word>` becomes `--level <word>`; a flag that was not typed is left out of the call. `--prepare` alone passes neither, so the helper assigns and labels only.
 - `--assignee <login>` makes that login the issue's only assignee: after one read of `repos/<R>/collaborators/<login>/permission` that shows `admin`, `maintain` or `write`, it adds the login and removes every other assignee it read. A login without push permission (or a permission that cannot be read) writes nothing for the assignee and prints `not set: assignee: assignee_refused`. `--no-assign` skips every assignee write, `--no-label` skips the trigger label write, and `--assignee` with `--no-assign` is a usage error (exit 2). Without these flags the helper behaves as before: it adds the running login and applies the label.
 - `--complexity <word>` and `--priority <word>` set the organization's issue fields of those names (a word outside its list is a usage error, exit 2). The helper reads the organization's issue fields (the one allowed organization read) and the issue's field values, then writes the values that differ in one POST to `repos/<R>/issues/<N>/issue-field-values` (body and read-back rule in `refs/labels.md`; never a PUT) and reads them back by option name. A value already there prints `already:`. Neither flag writes on a closed issue, and neither needs the Project or the approval check.
+- `--iteration current` sets the Project's Iteration field to the one iteration whose dates include today in UTC (`start <= today < start + duration days`), with the same `updateProjectV2ItemFieldValue` mutation as Status and Pipeline but an `iterationId` value, then reads the item back. It replaces an iteration already set, needs the issue's Project item (the same Project resolution and item read as Status and Pipeline) but not the approval check, and writes nothing on a closed issue. No iteration covering today, or more than one, writes nothing and prints `not set: Iteration current: no iteration covers today` (or `more than one iteration covers today`). Any other word after `--iteration` is a usage error (exit 2).
 - `--membership-reads 1` in claim (the issue is old enough to be on the Project), `--membership-reads 3` in create (a new issue may need a few seconds to reach the Project; the helper waits 3 seconds between reads).
 - The helper uses only the standard library, makes at most 30 GitHub calls and never prints an issue title, body or comment. Only the orchestrator runs it.
 
@@ -32,16 +33,17 @@ Exit 1 or 2 is one warning line, `prepare unchecked: <reason>` (the first line o
 
 ## Output lines
 
-Print the helper's stdout lines in this order: assignee, label, Status, Pipeline, Complexity, Priority, then any `note:` and `fix:` lines.
+Print the helper's stdout lines in this order: assignee, label, Status, Pipeline, Complexity, Priority, Iteration, then any `note:` and `fix:` lines.
 
 ```text
-prepared: assignee @<login> | label <name> | Status <value> | Pipeline <value> | field Complexity <value> | field Priority <value>
-already: assignee @<login> | label <name> | Status <value> | Pipeline <value> | field Complexity <value> | field Priority <value>
+prepared: assignee @<login> | label <name> | Status <value> | Pipeline <value> | field Complexity <value> | field Priority <value> | Iteration current (<title>)
+already: assignee @<login> | label <name> | Status <value> | Pipeline <value> | field Complexity <value> | field Priority <value> | Iteration current (<title>)
 not set: assignee: <assignee_refused | write denied (<error>) | not applied after write | lookup failed | issue is closed>
 not set: label <name>: <label missing in repo | write denied (<error>) | not applied after write | lookup failed | issue is closed>
 not set: Status <value>: <project not resolved (<no_project|project_ambiguous|project_mismatch>) | issue is not in the Project | more than one live item | field or option not found | current Status is <X> | Pipeline not set | issue is already approved | approval unreadable | write denied (<error>) | not applied after write | lookup failed | issue is closed>
 not set: Pipeline <value>: <the same reasons without "current Status is <X>" and "Pipeline not set">
 not set: field <Complexity | Priority> <value>: <field not found in org | option not found | lookup failed | write denied (<error>) | not applied after write | issue is closed>
+not set: Iteration current: <no iteration covers today | more than one iteration covers today | field or option not found | project not resolved (<no_project|project_ambiguous|project_mismatch>) | issue is not in the Project | more than one live item | write denied (<error>) | not applied after write | lookup failed | issue is closed>
 note: Ready with no Pipeline never starts | watcher config: not found
 fix: gh auth refresh -s project
 ```
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
index 2029dc887..df96d6182 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -8,16 +8,21 @@ exists, as::
                      [--status <word>] [--level <word>] [--membership-reads <1..3>]
                      [--assignee <login> | --no-assign] [--no-label]
                      [--complexity simple|medium|complex]
-                     [--priority urgent|high|medium|low]
+                     [--priority urgent|high|medium|low] [--iteration current]
 
-It makes at most four setup writes, each only when the value is not already
+It makes at most six setup writes, each only when the value is not already
 there: assign the running login, apply the watcher's trigger label, set the
-Project Status, set the Project Pipeline. ``--assignee <login>`` makes that login
+Project Status, set the Project Pipeline (the four setup writes), one POST for the
+organization's issue fields (``--complexity``, ``--priority``) and set the Project
+Iteration (``--iteration current``). ``--assignee <login>`` makes that login
 the issue's only assignee (it removes the others) after one read that the login
 has push permission; ``--no-assign`` skips every assignee write and ``--no-label``
 skips the label. ``--complexity`` and ``--priority`` set the organization's issue
 fields of those names (one read of the organization's fields, one read of the
-issue's field values, one POST for the values that differ, one read back). It reads each value back and prints
+issue's field values, one POST for the values that differ, one read back).
+``--iteration current`` sets the Project's Iteration field to the one iteration whose
+dates include today (UTC): ``start <= today < start + duration days``; it needs the
+issue's Project item (read with Status and Pipeline), not the approval check. It reads each value back and prints
 one line per requested item (``prepared:``, ``already:`` or ``not set:``). It
 never writes the approval field or a grant row, it never creates a label, a
 Project item, a Project field, an issue field or a field option (it applies a
@@ -47,6 +52,7 @@ import sys
 import tempfile
 import time
 from collections.abc import Callable
+from datetime import date, datetime, timedelta, timezone
 from pathlib import Path
 from typing import NamedTuple
 
@@ -77,9 +83,20 @@ COMPLEXITY_WORDS = {"simple": "Simple", "medium": "Medium", "complex": "Complex"
 PRIORITY_WORDS = {"urgent": "Urgent", "high": "High", "medium": "Medium", "low": "Low"}
 """Priority words the person may type, mapped to the issue field's option names."""
 
-ITEM_ORDER = ("assignee", "label", "Status", "Pipeline", "Complexity", "Priority")
+ITEM_ORDER = (
+    "assignee",
+    "label",
+    "Status",
+    "Pipeline",
+    "Complexity",
+    "Priority",
+    "Iteration",
+)
 """The setup items, in the order their lines are printed."""
 
+ITERATION_SUBJECT = "Iteration current"
+"""What a ``not set:`` line names for the Iteration item."""
+
 # The repository pattern of cli/issue_pipeline/complete.py and the issue-number
 # range of cli/issue_watch/launch.py (MAX_ISSUE_NUMBER).
 _REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
@@ -146,6 +163,12 @@ ITEMS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: S
             pipelineField: field(name: "Pipeline") {
               ... on ProjectV2SingleSelectField { id options { id name } }
             }
+            iterationField: field(name: "Iteration") {
+              ... on ProjectV2IterationField {
+                id
+                configuration { iterations { id title startDate duration } }
+              }
+            }
           }
           status: fieldValueByName(name: "Status") {
             ... on ProjectV2ItemFieldSingleSelectValue { name }
@@ -153,6 +176,9 @@ ITEMS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: S
           pipeline: fieldValueByName(name: "Pipeline") {
             ... on ProjectV2ItemFieldSingleSelectValue { name }
           }
+          iteration: fieldValueByName(name: "Iteration") {
+            ... on ProjectV2ItemFieldIterationValue { iterationId }
+          }
         }
         pageInfo { hasNextPage endCursor }
       }
@@ -166,6 +192,13 @@ MOVE_MUTATION = """mutation($projectId: ID!, $itemId: ID!, $fieldId: ID!, $optio
   }
 }"""
 
+ITERATION_MUTATION = """mutation($projectId: ID!, $itemId: ID!, $fieldId: ID!, $iterationId: String!) {
+  updateProjectV2ItemFieldValue(input: {projectId: $projectId, itemId: $itemId, fieldId: $fieldId, value: {iterationId: $iterationId}}) {
+    projectV2Item { id }
+  }
+}"""
+"""MOVE_MUTATION with the value key ``iterationId``; the drift test compares the two."""
+
 Runner = Callable[[list[str]], "tuple[int, str, str]"]
 """One ``gh`` call: argument list in, ``(returncode, stdout, stderr)`` out."""
 
@@ -310,6 +343,8 @@ class Context(NamedTuple):
     no_label: bool = False  # --no-label: no label write
     complexity: str | None = None  # Complexity option name, None when not requested
     priority: str | None = None  # Priority option name, None when not requested
+    iteration: bool = False  # --iteration current: set the Project Iteration
+    today: date | None = None  # the date "current" means; None is today in UTC
 
 
 def parse_args(argv: list[str] | None) -> argparse.Namespace:
@@ -329,6 +364,7 @@ def parse_args(argv: list[str] | None) -> argparse.Namespace:
     parser.add_argument("--no-label", action="store_true")
     parser.add_argument("--complexity", default=None)
     parser.add_argument("--priority", default=None)
+    parser.add_argument("--iteration", default=None)
     return parser.parse_args(argv)
 
 
@@ -361,6 +397,8 @@ def validate(args: argparse.Namespace) -> str | None:
         return f"--complexity must be one of {', '.join(COMPLEXITY_WORDS)}"
     if args.priority is not None and args.priority not in PRIORITY_WORDS:
         return f"--priority must be one of {', '.join(PRIORITY_WORDS)}"
+    if args.iteration not in (None, "current"):
+        return "--iteration must be current"
     return None
 
 
@@ -557,6 +595,8 @@ def mark_closed(ctx: Context, report: Report, label: str) -> None:
         subjects["Pipeline"] = f"Pipeline {ctx.level}"
     for name, value in _wanted_fields(ctx):
         subjects[name] = f"field {name} {value}"
+    if ctx.iteration:
+        subjects["Iteration"] = ITERATION_SUBJECT
     for item, subject in subjects.items():
         report.not_set(item, subject, "issue is closed")
 
@@ -779,14 +819,32 @@ class ProjectField(NamedTuple):
     options: dict[str, str]
 
 
+class Iteration(NamedTuple):
+    """One iteration of the Project's Iteration field: it covers ``days`` days from ``start``."""
+
+    iteration_id: str
+    title: str
+    start: date
+    days: int
+
+
+class IterationField(NamedTuple):
+    """The Project's Iteration field: its id and its active iterations."""
+
+    field_id: str
+    iterations: tuple[Iteration, ...]
+
+
 class Item(NamedTuple):
-    """The issue's one live Project item with the two fields setup may set."""
+    """The issue's one live Project item with the fields setup may set."""
 
     item_id: str
     status: str | None
     pipeline: str | None
     status_field: ProjectField | None
     pipeline_field: ProjectField | None
+    iteration_id: str | None = None
+    iteration_field: IterationField | None = None
 
 
 def _graphql(
@@ -885,6 +943,32 @@ def _node_id(value: object) -> bool:
     return isinstance(value, str) and bool(_NODE_ID.fullmatch(value))
 
 
+def _iteration_field(raw: object) -> IterationField | None:
+    """The Iteration field and its iterations; an iteration with a bad id, date or length is left out."""
+    if not isinstance(raw, dict) or not _node_id(raw.get("id")):
+        return None
+    config = raw.get("configuration")
+    rows = config.get("iterations") if isinstance(config, dict) else None
+    found = []
+    for row in rows if isinstance(rows, list) else []:
+        try:
+            start = date.fromisoformat(row["startDate"])
+            days = row["duration"]
+            title = row["title"]
+            ident = row["id"]
+        except (KeyError, TypeError, ValueError):
+            continue
+        if (
+            _node_id(ident)
+            and isinstance(title, str)
+            and isinstance(days, int)
+            and not isinstance(days, bool)
+            and days > 0
+        ):
+            found.append(Iteration(ident, title, start, days))
+    return IterationField(raw["id"], tuple(found))
+
+
 def _value(raw: object) -> str | None:
     name = raw.get("name") if isinstance(raw, dict) else None
     return name if isinstance(name, str) else None
@@ -905,6 +989,8 @@ def select_live(nodes: list[dict], project_id: str) -> tuple[Item | None, str |
     project = node.get("project") or {}
     if not _node_id(node.get("id")):
         return None, "lookup failed"
+    current = node.get("iteration")
+    current = current.get("iterationId") if isinstance(current, dict) else None
     return (
         Item(
             node["id"],
@@ -912,6 +998,8 @@ def select_live(nodes: list[dict], project_id: str) -> tuple[Item | None, str |
             _value(node.get("pipeline")),
             _field(project.get("statusField")),
             _field(project.get("pipelineField")),
+            current if _node_id(current) else None,
+            _iteration_field(project.get("iterationField")),
         ),
         None,
     )
@@ -941,12 +1029,20 @@ def move(
     item_id: str,
     field_id: str,
     option_id: str,
+    iteration: bool = False,
 ) -> str | None:
-    """Send the one Project-field mutation; None when accepted, else the reason."""
+    """Send the one Project-field mutation; None when accepted, else the reason.
+
+    ``iteration`` sends ``option_id`` as an iteration id (``ITERATION_MUTATION``)."""
+    query, key = (
+        (ITERATION_MUTATION, "iterationId")
+        if iteration
+        else (MOVE_MUTATION, "optionId")
+    )
     rc, out, err = ctx.run(
-        ["gh", "api", "graphql", "-f", f"query={MOVE_MUTATION}"]
+        ["gh", "api", "graphql", "-f", f"query={query}"]
         + ["-f", f"projectId={project_id}", "-f", f"itemId={item_id}"]
-        + ["-f", f"fieldId={field_id}", "-f", f"optionId={option_id}"]
+        + ["-f", f"fieldId={field_id}", "-f", f"{key}={option_id}"]
     )
     data = _loads(out) if rc == 0 else None
     if isinstance(data, dict) and not data.get("errors"):
@@ -960,33 +1056,81 @@ def read_live(ctx: Context, project_id: str, max_pages: int = PAGE_CAP) -> Item
     return select_live(nodes, project_id)[0] if nodes is not None else None
 
 
+def sync_iteration(ctx: Context, report: Report, project_id: str, item: Item) -> None:
+    """Set the Project Iteration to the iteration whose dates include today, read it back.
+
+    An iteration covers today when ``start <= today < start + duration days``; today is
+    ``ctx.today`` or the current UTC date. No iteration, or more than one, covering
+    today writes nothing. The current value is replaced: the flag asks for "current".
+    """
+    field = item.iteration_field
+    if field is None:
+        report.not_set("Iteration", ITERATION_SUBJECT, "field or option not found")
+        return
+    today = ctx.today or datetime.now(timezone.utc).date()
+    covering = [
+        i
+        for i in field.iterations
+        if i.start <= today < i.start + timedelta(days=i.days)
+    ]
+    if len(covering) != 1:
+        report.not_set(
+            "Iteration",
+            ITERATION_SUBJECT,
+            "no iteration covers today"
+            if not covering
+            else "more than one iteration covers today",
+        )
+        return
+    chosen = covering[0]
+    shown = _SHOWN.fullmatch(chosen.title)
+    subject = f"{ITERATION_SUBJECT} ({chosen.title})" if shown else ITERATION_SUBJECT
+    if item.iteration_id == chosen.iteration_id:
+        report.already("Iteration", subject)
+        return
+    failure = move(
+        ctx, report, project_id, item.item_id, field.field_id, chosen.iteration_id, True
+    )
+    after = read_live(ctx, project_id) if failure is None else None
+    if failure is not None:
+        report.not_set("Iteration", ITERATION_SUBJECT, failure)
+    elif after is None:
+        report.not_set("Iteration", ITERATION_SUBJECT, "lookup failed")
+    elif after.iteration_id == chosen.iteration_id:
+        report.prepared("Iteration", subject)
+    else:
+        report.not_set("Iteration", ITERATION_SUBJECT, "not applied after write")
+
+
 def sync_project(ctx: Context, report: Report, settings: Settings) -> None:
-    """Set the requested Pipeline, then Status, on the issue's live Project item.
+    """Set the requested Pipeline, then Status, then the Iteration, on the issue's live item.
 
     Pipeline is written first and Status last, so the issue is never left at an acting
     Status with a wrong level: Status is written only when a requested Pipeline is
     already in place or reads back as applied, and a Pipeline that is refused, missing
     or not applied holds Status back (``Pipeline not set``). A refused write does not
-    stop the assignee or the label. Nothing is written for an approved issue or when
-    the approval could not be read.
+    stop the assignee or the label. Nothing is written for Pipeline or Status on an
+    approved issue or when the approval could not be read; the Iteration does not
+    depend on the approval.
     """
-    wanted = [
-        (name, value)
-        for name, value in (("Pipeline", ctx.level), ("Status", ctx.status))
-        if value
-    ]
 
-    def refuse(reason: str) -> None:
-        for name, value in wanted:
-            report.not_set(name, f"{name} {value}", reason)
+    def refuse(reason: str, with_iteration: bool = True) -> None:
+        for name, value in (("Pipeline", ctx.level), ("Status", ctx.status)):
+            if value:
+                report.not_set(name, f"{name} {value}", reason)
+        if ctx.iteration and with_iteration:
+            report.not_set("Iteration", ITERATION_SUBJECT, reason)
 
-    if report.approval != "no":
+    if (ctx.level or ctx.status) and report.approval != "no":
         refuse(
             "issue is already approved"
             if report.approval == "yes"
-            else "approval unreadable"
+            else "approval unreadable",
+            with_iteration=False,
         )
-        return
+        if not ctx.iteration:
+            return
+        ctx = ctx._replace(status=None, level=None)
     project_id, reason = resolve_project(ctx, settings)
     if not settings.config_found:
         report.note("watcher config: not found")
@@ -999,6 +1143,8 @@ def sync_project(ctx: Context, report: Report, settings: Settings) -> None:
         return
     if ctx.status == "Ready" and ctx.level is None and item.pipeline in (None, "None"):
         report.note("Ready with no Pipeline never starts")
+    if ctx.iteration:
+        sync_iteration(ctx, report, project_id, item)
     written: list[tuple[str, str]] = []
     pipeline_ok = True  # False once a requested Pipeline is refused or missing
     pipeline_written = False
@@ -1096,7 +1242,7 @@ def prepare(ctx: Context, report: Report) -> None:
     sync_issue_side(ctx, report, issue, login, settings.trigger_label)
     if ctx.complexity or ctx.priority:
         sync_fields(ctx, report)
-    if ctx.status or ctx.level:
+    if ctx.status or ctx.level or ctx.iteration:
         sync_project(ctx, report, settings)
 
 
@@ -1112,6 +1258,7 @@ def main(
     argv: list[str] | None = None,
     runner: Runner | None = None,
     sleep: Callable[[float], None] = time.sleep,
+    today: date | None = None,
 ) -> int:
     try:
         args = parse_args(argv)
@@ -1136,6 +1283,8 @@ def main(
         no_label=args.no_label,
         complexity=COMPLEXITY_WORDS[args.complexity] if args.complexity else None,
         priority=PRIORITY_WORDS[args.priority] if args.priority else None,
+        iteration=args.iteration == "current",
+        today=today,
     )
     report = Report()
     prepare(ctx, report)
diff --git a/tests/skills/test_issue_prepare.py b/tests/skills/test_issue_prepare.py
index 42dcd6f43..8f79609f7 100644
--- a/tests/skills/test_issue_prepare.py
+++ b/tests/skills/test_issue_prepare.py
@@ -13,6 +13,7 @@ import importlib.util
 import io
 import json
 import subprocess
+from datetime import date
 from pathlib import Path
 
 import pytest
@@ -38,6 +39,13 @@ PROJECT = "PVT_kwDOtest0001"
 STATUS_FIELD = "PVTSSF_status0001"
 PIPELINE_FIELD = "PVTSSF_pipeline001"
 ITEM = "PVTI_item0001"
+ITERATION_FIELD = "PVTIF_iteration01"
+TODAY = date(2026, 12, 16)
+"""The date every test runs on, so no test reads the clock."""
+TWO_ITERATIONS = [  # Dec 1 to Dec 14, then Dec 15 to Dec 28
+    {"id": "it_one", "title": "Sprint 1", "startDate": "2026-12-01", "duration": 14},
+    {"id": "it_two", "title": "Sprint 2", "startDate": "2026-12-15", "duration": 14},
+]
 STATUS_OPTIONS = ["Backlog", "Research", "Spec", "Plan", "Debug", "Ready", "Implement"]
 PIPELINE_OPTIONS = ["None", "Worktree", "Full", "Full Submit"]
 
@@ -103,6 +111,9 @@ class World:
         self.status_options = list(STATUS_OPTIONS)
         self.pipeline_options = list(PIPELINE_OPTIONS)
         self.pipeline_field = True
+        self.iteration_field = True
+        self.iterations = [dict(i) for i in TWO_ITERATIONS]
+        self.iteration_id = None  # the item's current iteration
         self.permissions: dict[str, str] = {}  # collaborator login -> permission
         # any of: assignee, label, mutation (both fields), pipeline_mutation, status_mutation
         self.deny = set()
@@ -148,9 +159,18 @@ class World:
                     ],
                 },
                 "pipelineField": pipeline_field,
+                "iterationField": {
+                    "id": ITERATION_FIELD,
+                    "configuration": {"iterations": self.iterations},
+                }
+                if self.iteration_field
+                else None,
             },
             "status": {"name": self.status} if self.status else {},
             "pipeline": {"name": self.pipeline} if self.pipeline else {},
+            "iteration": {"iterationId": self.iteration_id}
+            if self.iteration_id
+            else {},
         }
 
     def __call__(self, argv):
@@ -270,6 +290,12 @@ class World:
             a.split("=", 1) for a in argv if "=" in a and not a.startswith("query=")
         )
         self.mutations.append((query, variables))
+        if "iterationId" in variables:
+            if "iteration_mutation" in self.deny:
+                return 1, "", "GraphQL: INSUFFICIENT_SCOPES"
+            if "iteration_mutation" not in self.ignore:
+                self.iteration_id = variables["iterationId"]
+            return 0, json.dumps({"data": {"updateProjectV2ItemFieldValue": {}}}), ""
         field = "status" if variables["fieldId"] == STATUS_FIELD else "pipeline"
         if self.deny & {"mutation", f"{field}_mutation"}:
             return 1, "", "GraphQL: INSUFFICIENT_SCOPES"
@@ -292,7 +318,7 @@ class World:
         return [c for c in self.calls if any("/collaborators/" in a for a in c)]
 
 
-def run(world, tmp_path, *extra, config=None, reads=1):
+def run(world, tmp_path, *extra, config=None, reads=1, today=TODAY):
     """Run ``ip.main`` against ``world``; return ``(exit code, stdout lines)``."""
     config = config if config is not None else tmp_path / "config"
     argv = ["--repo", REPO, "--issue", str(NUMBER), "--config-dir", str(config)]
@@ -300,7 +326,7 @@ def run(world, tmp_path, *extra, config=None, reads=1):
     world.runs += 1
     buffer = io.StringIO()
     with contextlib.redirect_stdout(buffer):
-        code = ip.main(argv, runner=world, sleep=lambda seconds: None)
+        code = ip.main(argv, runner=world, sleep=lambda seconds: None, today=today)
     return code, buffer.getvalue().splitlines()
 
 
@@ -347,9 +373,9 @@ def check_argv(argv):
 
 def check_mutations(world):
     for query, _ in world.mutations:
-        assert query == complete.MOVE_MUTATION
+        assert query in (complete.MOVE_MUTATION, ip.ITERATION_MUTATION)
     fields = world.mutated_fields()
-    assert set(fields) <= {STATUS_FIELD, PIPELINE_FIELD}
+    assert set(fields) <= {STATUS_FIELD, PIPELINE_FIELD, ITERATION_FIELD}
     for field in set(fields):
         assert fields.count(field) <= world.runs, fields
 
@@ -667,7 +693,7 @@ def run_with_budget(world, tmp_path, max_calls, *extra):
     buffer = io.StringIO()
     with contextlib.redirect_stdout(buffer):
         runner = ip.make_runner(run=fake_run, max_calls=max_calls)
-        code = ip.main(argv, runner=runner, sleep=lambda seconds: None)
+        code = ip.main(argv, runner=runner, sleep=lambda seconds: None, today=TODAY)
     return code, buffer.getvalue().splitlines()
 
 
@@ -1155,10 +1181,142 @@ def test_a_run_with_every_item_stays_inside_the_call_budget(tmp_path):
     world = World()
     world.permissions[LEAD] = "write"
     every = ("--assignee", LEAD, "--status", "research", "--level", "worktree")
+    every += ("--iteration", "current")
     code, lines = run_with_budget(world, tmp_path, ip.MAX_CALLS, *every, *BOTH[2:])
     assert lines[-1] == "prepare: complete"
     assert len(world.calls) <= ip.MAX_CALLS
     assert "prepared: field Priority High" in lines
+    assert "prepared: Iteration current (Sprint 2)" in lines
+
+
+# --- --iteration current (issue 1267) ----------------------------------------------------
+
+ITER = ("--no-assign", "--no-label", "--iteration", "current")
+NOTE = "note: watcher config: not found"  # printed whenever the Project is resolved
+
+
+def test_today_in_the_second_of_two_iterations_picks_it_writes_and_reads_it_back(
+    tmp_path,
+):
+    world = World()
+    world.iteration_id = "it_one"  # carried over from the earlier iteration
+    code, lines = run(world, tmp_path, *ITER)
+    assert code == 0
+    assert lines == [
+        "prepared: Iteration current (Sprint 2)",
+        NOTE,
+        "prepare: complete",
+    ]
+    ((query, variables),) = world.mutations
+    assert query == ip.ITERATION_MUTATION
+    assert variables == {
+        "projectId": PROJECT,
+        "itemId": ITEM,
+        "fieldId": ITERATION_FIELD,
+        "iterationId": "it_two",
+    }
+    assert world.iteration_id == "it_two"
+    assert world.item_reads == 2  # the read before the write, then the read-back
+    assert not [c for c in world.calls if c[:3] == ["gh", "api", "--method"]]
+    code, lines = run(world, tmp_path, *ITER)
+    assert lines == ["already: Iteration current (Sprint 2)", NOTE, "prepare: complete"]
+    assert len(world.mutations) == 1
+
+
+@pytest.mark.parametrize(
+    ("today", "expected"),
+    [
+        (date(2026, 12, 1), "it_one"),  # the first day is inside
+        (date(2026, 12, 14), "it_one"),  # start + 14 days is outside: the 14th is last
+        (date(2026, 12, 15), "it_two"),
+        (date(2026, 12, 28), "it_two"),
+    ],
+)
+def test_an_iteration_covers_its_first_day_and_not_the_day_its_length_ends(
+    tmp_path, today, expected
+):
+    world = World()
+    code, lines = run(world, tmp_path, *ITER, today=today)
+    assert lines[-1] == "prepare: complete"
+    assert world.iteration_id == expected
+
+
+@pytest.mark.parametrize(
+    ("today", "iterations", "reason"),
+    [
+        (date(2026, 11, 30), TWO_ITERATIONS, "no iteration covers today"),
+        (date(2026, 12, 29), TWO_ITERATIONS, "no iteration covers today"),
+        (date(2026, 12, 16), [], "no iteration covers today"),
+        (
+            date(2026, 12, 16),
+            [*TWO_ITERATIONS, {**TWO_ITERATIONS[0], "id": "it_x", "duration": 30}],
+            "more than one iteration covers today",
+        ),
+    ],
+)
+def test_no_single_iteration_covering_today_prints_the_reason_and_writes_nothing(
+    tmp_path, today, iterations, reason
+):
+    world = World()
+    world.iterations = iterations
+    code, lines = run(world, tmp_path, *ITER, today=today)
+    expected = [f"not set: Iteration current: {reason}", NOTE, "prepare: partial"]
+    assert lines == expected
+    assert world.mutations == []
+    assert world.iteration_id is None
+
+
+def test_the_iteration_is_set_on_an_approved_issue_while_status_is_refused(tmp_path):
+    world = World(approved=True)
+    code, lines = run(world, tmp_path, *ITER, "--status", "research")
+    assert lines == [
+        "not set: Status Research: issue is already approved",
+        "prepared: Iteration current (Sprint 2)",
+        NOTE,
+        "prepare: partial",
+    ]
+    assert world.mutated_fields() == [ITERATION_FIELD]
+
+
+@pytest.mark.parametrize(
+    ("setup", "reason"),
+    [
+        (lambda w: setattr(w, "iteration_field", False), "field or option not found"),
+        (lambda w: setattr(w, "items", lambda read: []), "issue is not in the Project"),
+        (
+            lambda w: setattr(w, "deny", {"iteration_mutation"}),
+            "write denied (GraphQL: INSUFFICIENT_SCOPES)",
+        ),
+        (
+            lambda w: setattr(w, "ignore", {"iteration_mutation"}),
+            "not applied after write",
+        ),
+    ],
+    ids=["no-iteration-field", "not-in-project", "write-denied", "not-applied"],
+)
+def test_an_iteration_that_cannot_be_set_is_reported_with_the_helpers_reasons(
+    tmp_path, setup, reason
+):
+    world = World()
+    setup(world)
+    code, lines = run(world, tmp_path, *ITER)
+    assert lines[0] == f"not set: Iteration current: {reason}"
+    assert lines[-1] == "prepare: partial"
+    assert len(world.mutations) <= 1  # one try, no retry
+
+
+def test_a_closed_issue_gets_no_iteration_write_and_a_bad_word_is_a_usage_error(
+    tmp_path, capsys
+):
+    world = World(state="CLOSED")
+    code, lines = run(world, tmp_path, *ITER)
+    assert lines == ["not set: Iteration current: issue is closed", "prepare: partial"]
+    assert world.mutations == []
+    assert not [c for c in world.calls if c[:3] == ["gh", "api", "graphql"]]
+    world = World()
+    argv = ["--repo", REPO, "--issue", str(NUMBER), "--iteration", "next"]
+    assert ip.main(argv, runner=world, sleep=lambda seconds: None) == 2
+    assert world.calls == []
 
 
 # --- output hygiene --------------------------------------------------------------------
@@ -1188,6 +1346,16 @@ def test_the_items_query_reads_status_and_pipeline_as_the_watcher_does():
         assert phrase in ip.ITEMS_QUERY
 
 
+def test_the_iteration_mutation_is_the_project_writer_with_an_iteration_id():
+    swapped = complete.MOVE_MUTATION.replace(
+        "$optionId: String!", "$iterationId: String!"
+    ).replace("singleSelectOptionId: $optionId", "iterationId: $iterationId")
+    assert ip.ITERATION_MUTATION == swapped
+    # the helper's query holds more than the watcher's: the Iteration reads are its own
+    for text in ('field(name: "Iteration")', 'fieldValueByName(name: "Iteration")'):
+        assert text in ip.ITEMS_QUERY
+
+
 def test_the_approval_projection_uses_the_watchers_field_and_option():
     name = json.dumps(predicates.APPROVAL_FIELD_NAME)
     value = json.dumps(predicates.APPROVAL_FIELD_VALUE)
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 771fcd1c6..0e78bbd86 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4159,7 +4159,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-issue-protocol/SKILL.md",
         "gh api",
-        '- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue edit <N> --repo <R> --add-label "<name>"` (only the watcher\'s trigger label, only with `--prepare`), the GraphQL reads and the one Project-field mutation of `scripts/issue_prepare.py` (only with `--prepare`), `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>` (create mode, Wave 5 step 6a; `gh issue comment <M> --repo <R>` also reaches an existing issue in create Wave 5 step 0) and `scripts/clickup_claim.py`. Workers never write to either.',
+        '- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue edit <N> --repo <R> --add-label "<name>"` (only the watcher\'s trigger label, only with `--prepare`), the GraphQL reads and the Project-field mutation of `scripts/issue_prepare.py` (one shape, `updateProjectV2ItemFieldValue`, with an option id or, for `--iteration current`, an `iterationId`; only with `--prepare`), `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>` (create mode, Wave 5 step 6a; `gh issue comment <M> --repo <R>` also reaches an existing issue in create Wave 5 step 0) and `scripts/clickup_claim.py`. Workers never write to either.',
     ): (
         "never-worker",
         "/sc:issue is on the never-as-worker list; its type, field, comment, dependency and --prepare setup writes run only in the coordinator or person session",

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 771fcd1c6..0e78bbd86 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4159,7 +4159,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-issue-protocol/SKILL.md",
         "gh api",
-        '- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue edit <N> --repo <R> --add-label "<name>"` (only the watcher\'s trigger label, only with `--prepare`), the GraphQL reads and the one Project-field mutation of `scripts/issue_prepare.py` (only with `--prepare`), `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>` (create mode, Wave 5 step 6a; `gh issue comment <M> --repo <R>` also reaches an existing issue in create Wave 5 step 0) and `scripts/clickup_claim.py`. Workers never write to either.',
+        '- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue edit <N> --repo <R> --add-label "<name>"` (only the watcher\'s trigger label, only with `--prepare`), the GraphQL reads and the Project-field mutation of `scripts/issue_prepare.py` (one shape, `updateProjectV2ItemFieldValue`, with an option id or, for `--iteration current`, an `iterationId`; only with `--prepare`), `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>` (create mode, Wave 5 step 6a; `gh issue comment <M> --repo <R>` also reaches an existing issue in create Wave 5 step 0) and `scripts/clickup_claim.py`. Workers never write to either.',
     ): (
         "never-worker",
         "/sc:issue is on the never-as-worker list; its type, field, comment, dependency and --prepare setup writes run only in the coordinator or person session",

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_worker_contract.py:4162 anchor="each runs `uv run pytest -q` and `make verify-sync` on its own tip" chk=n,n,n,y family=worker-contract-classified-line fix=update the pinned entry of the table to the new SKILL.md line text, rerun tests/skills/test_worker_contract.py covers="each runs `uv run pytest -q` and `make verify-sync` on its own tip" first=A1 origin=new: the SKILL.md write-rules line rewritten by this task is pinned by the classification table of tests/skills/test_worker_contract.py; test_every_write_verb_hit_is_classified and test_classification_table_has_no_stale_entries fail (orchestrator confirmed by running the file: 1 failed, 739 passed with -x)

Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-issue-protocol/SKILL.md:92
tests/skills/test_worker_contract.py:4162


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
