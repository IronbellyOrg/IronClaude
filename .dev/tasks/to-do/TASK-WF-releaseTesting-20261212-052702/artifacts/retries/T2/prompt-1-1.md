c5b494c927c9d4b364a5d3199be8c5ad10c2944b
Review one task for spec compliance.

Task brief: ## Task 2: Add --complexity and --priority to the issue settings helper

Depends on: Task 1

Covers D4.5 (Priority and Complexity rows). In `issue_prepare.py` add `--complexity simple|medium|complex` and `--priority urgent|high|medium|low`. Find the organization's field by name with `gh api orgs/<owner of R>/issue-fields` (the one `orgs/` path the issue skill allows, per `src/superclaude/skills/sc-issue-protocol/refs/create.md`), write both values in one POST to `repos/<R>/issues/<N>/issue-field-values` with a body of the shape `{"issue_field_values":[{"field_id":<id>,"value":"<option name>"}]}` (a POST adds; never a PUT), and read them back by option name using the single-select rule of `refs/labels.md` (compare `single_select_option.name`, not the numeric `value`). Print `prepared:`, `already:` or `not set:` lines in the helper's existing format, with the reasons `field not found in org`, `option not found`, `write denied`, `not applied after write`. This is the first code for a rule that exists only as prose today; say so in the module docstring. About 7 tests.

Acceptance criteria:
- Tests cover a successful write with read-back, a missing field, a missing option, a refused write and a write that reads back different.
- The POST body and endpoint are asserted in the fake runner (POST, never PUT; the path starts with `repos/`).
- `uv run pytest tests/skills/test_issue_prepare.py -q` passes and `uv run ruff check src/superclaude/skills/sc-issue-protocol` is clean.

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: c5b494c927c9d4b364a5d3199be8c5ad10c2944b
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 5d032f9d3..92e5dad30 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -36,7 +36,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the te
 | `scripts/estimate_lookup.py` | claim Wave 4, the estimate job: `validate-breakdown --in <run output>` checks the estimate agent's pieces and totals them exactly (JSON `{valid, pieces, total, cause}`); later subcommands are added here |
 | `scripts/estimate_filter.py` | claim Wave 4, the estimate job, before the estimate agent is spawned: writes `<D>/estimate/<run-id>/input.md` (title, body and non-marked comments with the complexity, effort, size and hours lines masked, plus the merged pull requests and commits of `scout.md` without the first guesses) and the active-run pointer `.dev/estimate-active-run.json`; JSON `{status, input, output, kept_lines, masked_lines, dropped_comments, pointer, replaced_pointer}` |
 | `scripts/clickup_claim.py` | claim Wave 3: assigns the matching ClickUp task |
-| `scripts/issue_prepare.py` | claim Wave 3b and create step 6b, only with `--prepare`: assigns the running login (or, with `--assignee <login>`, makes that push-permission login the only assignee; `--no-assign` and `--no-label` skip the assignee and the label), applies the watcher's trigger label, sets the Project Status and Pipeline, reads each back and prints one line per item; never writes `Approved`, a grant row, a label or a Project item |
+| `scripts/issue_prepare.py` | claim Wave 3b and create step 6b, only with `--prepare`: assigns the running login (or, with `--assignee <login>`, makes that push-permission login the only assignee; `--no-assign` and `--no-label` skip the assignee and the label), applies the watcher's trigger label, sets the Project Status and Pipeline and, with `--complexity` or `--priority`, the organization's Complexity or Priority issue field, reads each back and prints one line per item; never writes `Approved`, a grant row, a label or a Project item |
 | `scripts/issue_criteria.py` | claim Wave 4 (`extract`, then `append`): writes the issue's acceptance criteria into `issue-summary.md` as `REQ-<issue><ddd>` bullets; claim Wave 5 feature chains and the plan gate carry and cite them (bug plans do not yet) |
 | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`) and Wave 7 (`worktree`), and the coordinator's `pending` and `enforce` steps; its `launch` subcommand is a retired manual path, not a claim step: the only file that calls `orca` |
 | `scripts/fetch_candidates.py` | create Wave 1: runs the read-only searches and body GETs for the related-issue check itself, writes `<D>/candidates.json` and prints counts only, never a title or a body |
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/prepare.md b/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
index 78735cda8..62a4d064e 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
@@ -13,11 +13,12 @@ Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model`
 ## The helper call
 
 ```text
-uv run --no-project python "<skill base>/scripts/issue_prepare.py" --repo <R> --issue <N> --out <D>/prepare.json [--status <word>] [--level <word>] [--membership-reads <1..3>] [--assignee <login> | --no-assign] [--no-label]
+uv run --no-project python "<skill base>/scripts/issue_prepare.py" --repo <R> --issue <N> --out <D>/prepare.json [--status <word>] [--level <word>] [--membership-reads <1..3>] [--assignee <login> | --no-assign] [--no-label] [--complexity <simple|medium|complex>] [--priority <urgent|high|medium|low>]
 ```
 
 - `--prepare-status <word>` becomes `--status <word>`, and `--prepare-level <word>` becomes `--level <word>`; a flag that was not typed is left out of the call. `--prepare` alone passes neither, so the helper assigns and labels only.
 - `--assignee <login>` makes that login the issue's only assignee: after one read of `repos/<R>/collaborators/<login>/permission` that shows `admin`, `maintain` or `write`, it adds the login and removes every other assignee it read. A login without push permission (or a permission that cannot be read) writes nothing for the assignee and prints `not set: assignee: assignee_refused`. `--no-assign` skips every assignee write, `--no-label` skips the trigger label write, and `--assignee` with `--no-assign` is a usage error (exit 2). Without these flags the helper behaves as before: it adds the running login and applies the label.
+- `--complexity <word>` and `--priority <word>` set the organization's issue fields of those names (a word outside its list is a usage error, exit 2). The helper reads the organization's issue fields (the one allowed organization read) and the issue's field values, then writes the values that differ in one POST to `repos/<R>/issues/<N>/issue-field-values` (body and read-back rule in `refs/labels.md`; never a PUT) and reads them back by option name. A value already there prints `already:`. Neither flag writes on a closed issue, and neither needs the Project or the approval check.
 - `--membership-reads 1` in claim (the issue is old enough to be on the Project), `--membership-reads 3` in create (a new issue may need a few seconds to reach the Project; the helper waits 3 seconds between reads).
 - The helper uses only the standard library, makes at most 30 GitHub calls and never prints an issue title, body or comment. Only the orchestrator runs it.
 
@@ -31,15 +32,16 @@ Exit 1 or 2 is one warning line, `prepare unchecked: <reason>` (the first line o
 
 ## Output lines
 
-Print the helper's stdout lines in this order: assignee, label, Status, Pipeline, then any `note:` and `fix:` lines.
+Print the helper's stdout lines in this order: assignee, label, Status, Pipeline, Complexity, Priority, then any `note:` and `fix:` lines.
 
 ```text
-prepared: assignee @<login> | label <name> | Status <value> | Pipeline <value>
-already: assignee @<login> | label <name> | Status <value> | Pipeline <value>
+prepared: assignee @<login> | label <name> | Status <value> | Pipeline <value> | field Complexity <value> | field Priority <value>
+already: assignee @<login> | label <name> | Status <value> | Pipeline <value> | field Complexity <value> | field Priority <value>
 not set: assignee: <assignee_refused | write denied (<error>) | not applied after write | lookup failed | issue is closed>
 not set: label <name>: <label missing in repo | write denied (<error>) | not applied after write | lookup failed | issue is closed>
 not set: Status <value>: <project not resolved (<no_project|project_ambiguous|project_mismatch>) | issue is not in the Project | more than one live item | field or option not found | current Status is <X> | Pipeline not set | issue is already approved | approval unreadable | write denied (<error>) | not applied after write | lookup failed | issue is closed>
 not set: Pipeline <value>: <the same reasons without "current Status is <X>" and "Pipeline not set">
+not set: field <Complexity | Priority> <value>: <field not found in org | option not found | lookup failed | write denied (<error>) | not applied after write | issue is closed>
 note: Ready with no Pipeline never starts | watcher config: not found
 fix: gh auth refresh -s project
 ```
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
index 867f163ab..2029dc887 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -7,17 +7,29 @@ exists, as::
     issue_prepare.py --repo <owner/repo> --issue <N> --out <dir>/prepare.json
                      [--status <word>] [--level <word>] [--membership-reads <1..3>]
                      [--assignee <login> | --no-assign] [--no-label]
+                     [--complexity simple|medium|complex]
+                     [--priority urgent|high|medium|low]
 
 It makes at most four setup writes, each only when the value is not already
 there: assign the running login, apply the watcher's trigger label, set the
 Project Status, set the Project Pipeline. ``--assignee <login>`` makes that login
 the issue's only assignee (it removes the others) after one read that the login
 has push permission; ``--no-assign`` skips every assignee write and ``--no-label``
-skips the label. It reads each value back and prints
+skips the label. ``--complexity`` and ``--priority`` set the organization's issue
+fields of those names (one read of the organization's fields, one read of the
+issue's field values, one POST for the values that differ, one read back). It reads each value back and prints
 one line per requested item (``prepared:``, ``already:`` or ``not set:``). It
 never writes the approval field or a grant row, it never creates a label, a
-Project item, a Project field or a field option (it applies a label the
-repository already has), and it never prints an issue title, body or comment.
+Project item, a Project field, an issue field or a field option (it applies a
+label the repository already has), and it never prints an issue title, body or
+comment.
+
+The Complexity and Priority writes are the first code for a rule that existed only
+as prose: ``refs/labels.md`` (the POST body, the single-select read-back that
+compares ``single_select_option.name`` and never the numeric ``value``) and
+``refs/create.md`` (the one allowed ``orgs/`` path). The reply shapes of the two
+issue-field endpoints are not pinned by those files; the assumptions are in
+``read_org_fields`` and ``read_field_values``.
 
 Output: the item lines, then ``note:`` and ``fix:`` lines, then
 ``prepare: complete|partial|failed``. ``--out`` receives the same facts as JSON.
@@ -32,6 +44,7 @@ import json
 import re
 import subprocess
 import sys
+import tempfile
 import time
 from collections.abc import Callable
 from pathlib import Path
@@ -58,8 +71,14 @@ LEVEL_WORDS = {
 }
 """Level words the person may type, mapped to the Project Pipeline option names."""
 
-ITEM_ORDER = ("assignee", "label", "Status", "Pipeline")
-"""The four setup items, in the order their lines are printed."""
+COMPLEXITY_WORDS = {"simple": "Simple", "medium": "Medium", "complex": "Complex"}
+"""Complexity words the person may type, mapped to the issue field's option names."""
+
+PRIORITY_WORDS = {"urgent": "Urgent", "high": "High", "medium": "Medium", "low": "Low"}
+"""Priority words the person may type, mapped to the issue field's option names."""
+
+ITEM_ORDER = ("assignee", "label", "Status", "Pipeline", "Complexity", "Priority")
+"""The setup items, in the order their lines are printed."""
 
 # The repository pattern of cli/issue_pipeline/complete.py and the issue-number
 # range of cli/issue_watch/launch.py (MAX_ISSUE_NUMBER).
@@ -289,6 +308,8 @@ class Context(NamedTuple):
     assignee: str | None = None  # --assignee: the one login the issue should have
     no_assign: bool = False  # --no-assign: no assignee write
     no_label: bool = False  # --no-label: no label write
+    complexity: str | None = None  # Complexity option name, None when not requested
+    priority: str | None = None  # Priority option name, None when not requested
 
 
 def parse_args(argv: list[str] | None) -> argparse.Namespace:
@@ -306,6 +327,8 @@ def parse_args(argv: list[str] | None) -> argparse.Namespace:
     parser.add_argument("--assignee", default=None)
     parser.add_argument("--no-assign", action="store_true")
     parser.add_argument("--no-label", action="store_true")
+    parser.add_argument("--complexity", default=None)
+    parser.add_argument("--priority", default=None)
     return parser.parse_args(argv)
 
 
@@ -334,6 +357,10 @@ def validate(args: argparse.Namespace) -> str | None:
         return "--assignee must be a GitHub login"
     if args.assignee is not None and args.no_assign:
         return "--assignee and --no-assign cannot be used together"
+    if args.complexity is not None and args.complexity not in COMPLEXITY_WORDS:
+        return f"--complexity must be one of {', '.join(COMPLEXITY_WORDS)}"
+    if args.priority is not None and args.priority not in PRIORITY_WORDS:
+        return f"--priority must be one of {', '.join(PRIORITY_WORDS)}"
     return None
 
 
@@ -528,6 +555,8 @@ def mark_closed(ctx: Context, report: Report, label: str) -> None:
         subjects["Status"] = f"Status {ctx.status}"
     if ctx.level:
         subjects["Pipeline"] = f"Pipeline {ctx.level}"
+    for name, value in _wanted_fields(ctx):
+        subjects[name] = f"field {name} {value}"
     for item, subject in subjects.items():
         report.not_set(item, subject, "issue is closed")
 
@@ -608,6 +637,141 @@ def sync_issue_side(
             report.not_set("label", subject, "not applied after write")
 
 
+def _wanted_fields(ctx: Context) -> list[tuple[str, str]]:
+    """The requested issue fields as ``(field name, option name)``, Complexity first."""
+    pairs = (("Complexity", ctx.complexity), ("Priority", ctx.priority))
+    return [(name, value) for name, value in pairs if value]
+
+
+def _get_list(ctx: Context, path: str, wrapper: str) -> list | None:
+    """GET ``path``: a JSON list, or an object holding the list under ``wrapper``; else None."""
+    rc, out, _ = ctx.run(["gh", "api", "--method", "GET", path])
+    data = _loads(out) if rc == 0 else None
+    if isinstance(data, dict):
+        data = data.get(wrapper)
+    return data if isinstance(data, list) else None
+
+
+def read_org_fields(ctx: Context) -> dict[str, tuple[object, list[str]]] | None:
+    """The organization's issue fields as ``{lowercase name: (id, option names)}``, or None.
+
+    The one allowed ``orgs/`` read (``refs/create.md``). Assumed shape, not pinned by
+    ``refs/create.md`` or ``refs/labels.md``: a list of fields (or an object holding one
+    under ``fields``), each with an ``id``, a ``name`` and ``options`` that each have a
+    ``name``; the watcher's ``repo_init.py`` reads the same endpoint the same way.
+    """
+    owner = ctx.repo.split("/")[0]
+    rows = _get_list(ctx, f"orgs/{owner}/issue-fields", "fields")
+    if rows is None:
+        return None
+    fields: dict[str, tuple[object, list[str]]] = {}
+    for row in rows:
+        if not isinstance(row, dict) or not isinstance(row.get("name"), str):
+            continue
+        field_id = row.get("id")
+        if isinstance(field_id, bool) or not isinstance(field_id, (int, str)):
+            continue
+        options = [
+            o["name"]
+            for o in row.get("options") or []
+            if isinstance(o, dict) and isinstance(o.get("name"), str)
+        ]
+        fields.setdefault(row["name"].casefold(), (field_id, options))
+    return fields
+
+
+def read_field_values(ctx: Context) -> dict[str, str] | None:
+    """The issue's single-select values as ``{field id: lowercase option name}``, or None.
+
+    Assumed shape, from the read-back rule of ``refs/labels.md``: a list of rows (or an
+    object holding one under ``issue_field_values``), each with an ``issue_field_id``
+    and a ``single_select_option`` that has a ``name``. The row's numeric ``value`` is an
+    option id and is never compared with an option name.
+    """
+    rows = _get_list(
+        ctx,
+        f"repos/{ctx.repo}/issues/{ctx.issue}/issue-field-values",
+        "issue_field_values",
+    )
+    if rows is None:
+        return None
+    seen: dict[str, str] = {}
+    for row in rows:
+        option = row.get("single_select_option") if isinstance(row, dict) else None
+        name = option.get("name") if isinstance(option, dict) else None
+        if isinstance(name, str) and row.get("issue_field_id") is not None:
+            seen[str(row["issue_field_id"])] = name.casefold()
+    return seen
+
+
+def post_field_values(
+    ctx: Context, report: Report, pending: list[tuple[object, str]]
+) -> str | None:
+    """One POST for all ``(field id, option name)`` pairs; None when accepted, else the reason.
+
+    A POST adds values; a PUT would replace every value on the issue, so it is never used.
+    The body goes in a private temporary file (``--input``) because the runner has no stdin.
+    """
+    body = {"issue_field_values": [{"field_id": i, "value": v} for i, v in pending]}
+    try:
+        with tempfile.TemporaryDirectory(prefix="issue-prepare-") as folder:
+            path = Path(folder) / "issue-field-values.json"
+            path.write_text(json.dumps(body), encoding="utf-8")
+            rc, _, err = ctx.run(
+                ["gh", "api", "--method", "POST"]
+                + [f"repos/{ctx.repo}/issues/{ctx.issue}/issue-field-values"]
+                + ["--input", str(path)]
+            )
+    except OSError:
+        return "write denied (request file not written)"
+    return None if rc == 0 else denied(report, err)
+
+
+def sync_fields(ctx: Context, report: Report) -> None:
+    """Set the requested Complexity and Priority issue fields and read them back.
+
+    Reads the organization's fields once and the issue's values once, writes only the
+    values that differ in one POST, then reads the values back and compares option
+    names. A field or option the organization lacks is reported, never created.
+    """
+    fields = read_org_fields(ctx)
+    pending: list[tuple[str, str, object, str]] = []  # name, subject, field id, option
+    current: dict[str, str] | None = None
+    for name, value in _wanted_fields(ctx):
+        subject = f"field {name} {value}"
+        if fields is None:
+            report.not_set(name, subject, "lookup failed")
+            continue
+        found = fields.get(name.casefold())
+        if found is None:
+            report.not_set(name, subject, "field not found in org")
+            continue
+        field_id, options = found
+        option = next((o for o in options if o.casefold() == value.casefold()), None)
+        if option is None:
+            report.not_set(name, subject, "option not found")
+            continue
+        if current is None:  # read once, and only when something may be written
+            current = read_field_values(ctx) or {}
+        if current.get(str(field_id)) == option.casefold():
+            report.already(name, subject)
+        else:
+            pending.append((name, subject, field_id, option))
+    if not pending:
+        return
+    failure = post_field_values(ctx, report, [(i, o) for _, _, i, o in pending])
+    if failure is not None:
+        for name, subject, _, _ in pending:
+            report.not_set(name, subject, failure)
+        return
+    after = read_field_values(ctx)
+    for name, subject, field_id, option in pending:
+        if after is not None and after.get(str(field_id)) == option.casefold():
+            report.prepared(name, subject)
+        else:  # a failed or unreadable read-back does not prove success (refs/labels.md)
+            report.not_set(name, subject, "not applied after write")
+
+
 class ProjectField(NamedTuple):
     """A single-select Project field: its id and its option ids by option name."""
 
@@ -930,6 +1094,8 @@ def prepare(ctx: Context, report: Report) -> None:
     if ctx.status or ctx.level:
         report.approval = read_approval(ctx)
     sync_issue_side(ctx, report, issue, login, settings.trigger_label)
+    if ctx.complexity or ctx.priority:
+        sync_fields(ctx, report)
     if ctx.status or ctx.level:
         sync_project(ctx, report, settings)
 
@@ -968,6 +1134,8 @@ def main(
         assignee=args.assignee,
         no_assign=args.no_assign,
         no_label=args.no_label,
+        complexity=COMPLEXITY_WORDS[args.complexity] if args.complexity else None,
+        priority=PRIORITY_WORDS[args.priority] if args.priority else None,
     )
     report = Report()
     prepare(ctx, report)
diff --git a/tests/skills/test_issue_prepare.py b/tests/skills/test_issue_prepare.py
index d549a5129..42dcd6f43 100644
--- a/tests/skills/test_issue_prepare.py
+++ b/tests/skills/test_issue_prepare.py
@@ -31,6 +31,7 @@ _spec.loader.exec_module(ip)
 REPO = "IronbellyOrg/IronClaude"
 OWNER, NAME = REPO.split("/")
 NUMBER = 773
+FIELD_VALUES_PATH = f"repos/{REPO}/issues/{NUMBER}/issue-field-values"
 LOGIN = "octocat"
 TRIGGER = "issue-watch:trigger"
 PROJECT = "PVT_kwDOtest0001"
@@ -61,6 +62,18 @@ def option_id(prefix: str, name: str) -> str:
     return prefix + name.replace(" ", "_")
 
 
+def org_field(field_id: int, name: str, options: list[str]) -> dict:
+    """One organization issue field; option ids are numbers, as the read-back's ``value``."""
+    return {
+        "id": field_id,
+        "name": name,
+        "data_type": "single_select",
+        "options": [
+            {"id": field_id * 10 + i, "name": o} for i, o in enumerate(options, 1)
+        ],
+    }
+
+
 class World:
     """A scripted GitHub: one issue, its repository labels, Projects and Project items."""
 
@@ -102,6 +115,14 @@ class World:
         self.runs = 0
         self.canary = None
         self.canary_served = False
+        # the organization's issue fields (shape assumed, see issue_prepare.read_org_fields)
+        self.org_fields = [
+            org_field(101, "Complexity", ["Simple", "Medium", "Complex"]),
+            org_field(102, "Priority", ["Urgent", "High", "Medium", "Low"]),
+        ]
+        self.org_lookup_ok = True
+        self.field_values: dict[int, str] = {}  # field id -> selected option name
+        self.field_posts: list[tuple[list[str], dict]] = []  # argv, body of each POST
         WORLDS.append(self)
 
     # --- the fake gh -----------------------------------------------------------
@@ -145,6 +166,14 @@ class World:
         if head == ["gh", "issue", "edit"]:
             return self._edit(argv)
         if head == ["gh", "api", "--method"]:
+            if argv[3] == "POST":
+                return self._post_field_values(argv)
+            if argv[4].startswith("orgs/"):
+                if not self.org_lookup_ok:
+                    return 1, "", "HTTP 404: Not Found"
+                return 0, json.dumps(self.org_fields), ""
+            if argv[4].endswith("/issue-field-values"):
+                return 0, json.dumps(self._field_rows()), ""
             if "/collaborators/" in argv[4]:
                 permission = self.permissions.get(argv[4].split("/")[-2])
                 if permission is None:
@@ -188,6 +217,40 @@ class World:
             self.labels.append(name)
         return 0, "", ""
 
+    def _field_rows(self):
+        """The issue's values as GitHub lists them: ``value`` is the option id."""
+        rows = []
+        for field in self.org_fields:
+            chosen = self.field_values.get(field["id"])
+            for option in field["options"]:
+                if option["name"] == chosen:
+                    rows.append(
+                        {
+                            "issue_field_id": field["id"],
+                            "issue_field_name": field["name"],
+                            "value": option["id"],
+                            "single_select_option": {
+                                "id": option["id"],
+                                "name": chosen,
+                            },
+                        }
+                    )
+        return rows
+
+    def _post_field_values(self, argv):
+        # the body is in the file named after --input; it is read while the call runs
+        body = json.loads(Path(argv[argv.index("--input") + 1]).read_text())
+        self.field_posts.append((argv, body))
+        if "field_write" in self.deny:
+            return 1, "", "HTTP 403: Resource not accessible\nsecond line"
+        if "field_write" not in self.ignore:
+            for row in body["issue_field_values"]:
+                self.field_values[row["field_id"]] = row["value"]
+        return 0, "[]", ""
+
+    def field_calls(self):
+        return [c for c in self.calls if any("issue-field" in a for a in c)]
+
     def _graphql(self, argv):
         query = next(a for a in argv if a.startswith("query="))[len("query=") :]
         if "projectsV2" in query:
@@ -260,11 +323,18 @@ def check_argv(argv):
     for index, arg in enumerate(argv):
         assert arg not in WRITE_METHODS, argv
         if arg == "--method":
-            assert argv[index + 1] == "GET", argv
+            if argv[index + 1] == "POST":
+                # the one allowed write over the REST API: the issue-field values POST
+                assert argv[index + 2] == FIELD_VALUES_PATH, argv
+                assert argv[index + 3] == "--input", argv
+            else:
+                assert argv[index + 1] == "GET", argv
         if arg == "--repo":
             assert argv[index + 1] == REPO, argv
         if arg.startswith("repos/"):
             assert arg.startswith(f"repos/{REPO}/"), argv
+        if arg.startswith("orgs/"):  # the one allowed organization read
+            assert arg == f"orgs/{OWNER}/issue-fields", argv
         if arg.startswith("owner="):
             assert arg == f"owner={OWNER}", argv
         if arg.startswith("name="):
@@ -921,6 +991,176 @@ def test_a_closed_issue_gets_no_write_under_the_new_flags(tmp_path):
     assert world.issue_edits() == []
 
 
+# --- --complexity and --priority (issue 1267) ----------------------------------------------
+
+BOTH = ("--no-assign", "--no-label", "--complexity", "medium", "--priority", "high")
+
+
+def test_both_fields_go_in_one_post_and_are_read_back_by_option_name(tmp_path):
+    world = World()
+    code, lines = run(world, tmp_path, *BOTH)
+    assert code == 0
+    assert lines == [
+        "prepared: field Complexity Medium",
+        "prepared: field Priority High",
+        "prepare: complete",
+    ]
+    (argv, body) = world.field_posts[0]
+    assert len(world.field_posts) == 1
+    assert argv[:5] == ["gh", "api", "--method", "POST", FIELD_VALUES_PATH]
+    assert argv[5] == "--input"
+    assert argv[4].startswith("repos/")
+    assert "PUT" not in argv and "-X" not in argv
+    assert body == {
+        "issue_field_values": [
+            {"field_id": 101, "value": "Medium"},
+            {"field_id": 102, "value": "High"},
+        ]
+    }
+    assert world.field_values == {101: "Medium", 102: "High"}
+    # org read, issue read, one POST, one read back; nothing else for the fields
+    assert len(world.field_calls()) == 4
+    assert [c for c in world.calls if c[4:5] == ["orgs/IronbellyOrg/issue-fields"]]
+
+
+def test_a_second_run_finds_the_values_in_place_and_posts_nothing(tmp_path):
+    world = World()
+    run(world, tmp_path, *BOTH)
+    world.calls.clear()
+    world.field_posts.clear()
+    code, lines = run(world, tmp_path, *BOTH)
+    assert lines == [
+        "already: field Complexity Medium",
+        "already: field Priority High",
+        "prepare: complete",
+    ]
+    assert world.field_posts == []
+
+
+def test_only_the_value_that_differs_is_posted(tmp_path):
+    world = World()
+    world.field_values = {101: "Medium"}
+    code, lines = run(world, tmp_path, *BOTH)
+    assert lines[:2] == [
+        "already: field Complexity Medium",
+        "prepared: field Priority High",
+    ]
+    assert world.field_posts[0][1] == {
+        "issue_field_values": [{"field_id": 102, "value": "High"}]
+    }
+
+
+def test_a_field_the_organization_lacks_is_reported_and_the_other_is_still_set(
+    tmp_path,
+):
+    world = World()
+    world.org_fields = [f for f in world.org_fields if f["name"] != "Priority"]
+    code, lines = run(world, tmp_path, *BOTH)
+    assert lines == [
+        "prepared: field Complexity Medium",
+        "not set: field Priority High: field not found in org",
+        "prepare: partial",
+    ]
+    assert world.field_posts[0][1]["issue_field_values"] == [
+        {"field_id": 101, "value": "Medium"}
+    ]
+
+
+def test_a_missing_option_is_reported_and_nothing_is_posted(tmp_path):
+    world = World()
+    world.org_fields = [org_field(101, "Complexity", ["Simple", "Complex"])]
+    code, lines = run(
+        world, tmp_path, "--no-assign", "--no-label", "--complexity", "medium"
+    )
+    assert lines == [
+        "not set: field Complexity Medium: option not found",
+        "prepare: partial",
+    ]
+    assert world.field_posts == []
+
+
+def test_a_failed_organization_lookup_writes_nothing(tmp_path):
+    world = World()
+    world.org_lookup_ok = False
+    code, lines = run(world, tmp_path, *BOTH)
+    assert "not set: field Complexity Medium: lookup failed" in lines
+    assert "not set: field Priority High: lookup failed" in lines
+    assert world.field_posts == []
+
+
+def test_a_refused_write_is_reported_and_does_not_stop_the_other_items(tmp_path):
+    world = World()
+    world.deny = {"field_write"}
+    code, lines = run(world, tmp_path, "--complexity", "simple", "--status", "research")
+    denied = "write denied (HTTP 403: Resource not accessible)"
+    assert f"not set: field Complexity Simple: {denied}" in lines
+    assert f"prepared: assignee @{LOGIN}" in lines
+    assert "prepared: Status Research" in lines
+    assert lines[-1] == "prepare: partial"
+    assert len(world.field_posts) == 1  # one try, no retry
+    assert world.field_values == {}
+
+
+def test_a_write_that_reads_back_different_is_not_applied(tmp_path):
+    world = World()
+    world.ignore = {"field_write"}
+    code, lines = run(world, tmp_path, *BOTH)
+    assert "not set: field Complexity Medium: not applied after write" in lines
+    assert "not set: field Priority High: not applied after write" in lines
+    assert lines[-1] == "prepare: partial"
+    assert len(world.field_posts) == 1
+
+
+def test_the_read_back_compares_the_option_name_not_the_numeric_value(tmp_path):
+    world = World()
+    world.field_values = {
+        101: "Simple"
+    }  # the row's numeric value is 1011, not "Simple"
+    code, lines = run(
+        world, tmp_path, "--no-assign", "--no-label", "--complexity", "simple"
+    )
+    assert lines == ["already: field Complexity Simple", "prepare: complete"]
+    assert world.field_posts == []
+
+
+def test_a_closed_issue_gets_no_field_read_or_write(tmp_path):
+    world = World(state="CLOSED")
+    code, lines = run(world, tmp_path, *BOTH)
+    assert lines == [
+        "not set: field Complexity Medium: issue is closed",
+        "not set: field Priority High: issue is closed",
+        "prepare: partial",
+    ]
+    assert world.field_calls() == []
+    assert not [c for c in world.calls if c[4:5] == ["orgs/IronbellyOrg/issue-fields"]]
+
+
+@pytest.mark.parametrize(
+    "extra",
+    [("--complexity", "huge"), ("--complexity", "Simple"), ("--priority", "critical")],
+)
+def test_a_bad_field_word_is_a_usage_error_with_no_gh_call(capsys, extra):
+    world = World()
+    code = ip.main(
+        ["--repo", REPO, "--issue", str(NUMBER), *extra],
+        runner=world,
+        sleep=lambda seconds: None,
+    )
+    assert code == 2
+    assert world.calls == []
+    assert capsys.readouterr().out == ""
+
+
+def test_a_run_with_every_item_stays_inside_the_call_budget(tmp_path):
+    world = World()
+    world.permissions[LEAD] = "write"
+    every = ("--assignee", LEAD, "--status", "research", "--level", "worktree")
+    code, lines = run_with_budget(world, tmp_path, ip.MAX_CALLS, *every, *BOTH[2:])
+    assert lines[-1] == "prepare: complete"
+    assert len(world.calls) <= ip.MAX_CALLS
+    assert "prepared: field Priority High" in lines
+
+
 # --- output hygiene --------------------------------------------------------------------
 
 

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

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
