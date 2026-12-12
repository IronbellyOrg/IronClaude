364a482f416df7c6a4d1c18d5cbb5c7696704649
Review one task for spec compliance.

Task brief: ## Task 1: Add --assignee, --no-assign and --no-label to the issue settings helper

Covers the helper part of D4.5 and D12 item 14. In `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` extend `parse_args`, `validate`, `sync_issue_side`, `prepare` and the `Context` tuple so that `--assignee <login>` makes the issue's assignee set exactly that login (it adds the login and removes any other assignee it read; today only `@me` is ever added), refusing a login that is not a collaborator with push permission before any write (reason `assignee_refused`, checked with one read of `repos/<R>/collaborators/<login>/permission`), `--no-assign` skips every assignee write, and `--no-label` skips the watcher's trigger label which is applied by default. `--assignee` together with `--no-assign` is a usage error (exit 2). Raise `MAX_CALLS` from 20 to 30. Add about 9 tests to `tests/skills/test_issue_prepare.py` using that file's fake runner, including a test that a run which would need a 31st call stops at the cap and a test that a closed issue still gets no write with the new flags. Update `src/superclaude/skills/sc-issue-protocol/refs/prepare.md` (lines 58 and 73 say the helper never removes an assignee, which `--assignee` changes; line 9 lists the typed flags) and the files-table row of `src/superclaude/skills/sc-issue-protocol/SKILL.md`.

Acceptance criteria:
- A test shows `--assignee` replacing another assignee and printing the usual `prepared: assignee @<login>` line, and a second run printing `already:` with no write.
- A test shows a login without push permission refused with `assignee_refused` and no write call made.
- A test shows `--no-label` making no label write and `--no-assign` making no assignee write, with the old default behaviour unchanged when neither flag is given.
- A test pins the call cap at 30 and a test pins that a closed issue gets no write under the new flags.
- The existing 46 tests and the drift tests of that file still pass (`uv run pytest tests/skills/test_issue_prepare.py -q`).
- `refs/prepare.md` no longer says the helper never removes an assignee without naming `--assignee` as the one exception.

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: 364a482f416df7c6a4d1c18d5cbb5c7696704649
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 86487921b..5d032f9d3 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -36,7 +36,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the te
 | `scripts/estimate_lookup.py` | claim Wave 4, the estimate job: `validate-breakdown --in <run output>` checks the estimate agent's pieces and totals them exactly (JSON `{valid, pieces, total, cause}`); later subcommands are added here |
 | `scripts/estimate_filter.py` | claim Wave 4, the estimate job, before the estimate agent is spawned: writes `<D>/estimate/<run-id>/input.md` (title, body and non-marked comments with the complexity, effort, size and hours lines masked, plus the merged pull requests and commits of `scout.md` without the first guesses) and the active-run pointer `.dev/estimate-active-run.json`; JSON `{status, input, output, kept_lines, masked_lines, dropped_comments, pointer, replaced_pointer}` |
 | `scripts/clickup_claim.py` | claim Wave 3: assigns the matching ClickUp task |
-| `scripts/issue_prepare.py` | claim Wave 3b and create step 6b, only with `--prepare`: assigns the running login, applies the watcher's trigger label, sets the Project Status and Pipeline, reads each back and prints one line per item; never writes `Approved`, a grant row, a label or a Project item |
+| `scripts/issue_prepare.py` | claim Wave 3b and create step 6b, only with `--prepare`: assigns the running login (or, with `--assignee <login>`, makes that push-permission login the only assignee; `--no-assign` and `--no-label` skip the assignee and the label), applies the watcher's trigger label, sets the Project Status and Pipeline, reads each back and prints one line per item; never writes `Approved`, a grant row, a label or a Project item |
 | `scripts/issue_criteria.py` | claim Wave 4 (`extract`, then `append`): writes the issue's acceptance criteria into `issue-summary.md` as `REQ-<issue><ddd>` bullets; claim Wave 5 feature chains and the plan gate carry and cite them (bug plans do not yet) |
 | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`) and Wave 7 (`worktree`), and the coordinator's `pending` and `enforce` steps; its `launch` subcommand is a retired manual path, not a claim step: the only file that calls `orca` |
 | `scripts/fetch_candidates.py` | create Wave 1: runs the read-only searches and body GETs for the related-issue check itself, writes `<D>/candidates.json` and prints counts only, never a title or a body |
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/prepare.md b/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
index e4df37534..78735cda8 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
@@ -13,12 +13,13 @@ Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model`
 ## The helper call
 
 ```text
-uv run --no-project python "<skill base>/scripts/issue_prepare.py" --repo <R> --issue <N> --out <D>/prepare.json [--status <word>] [--level <word>] [--membership-reads <1..3>]
+uv run --no-project python "<skill base>/scripts/issue_prepare.py" --repo <R> --issue <N> --out <D>/prepare.json [--status <word>] [--level <word>] [--membership-reads <1..3>] [--assignee <login> | --no-assign] [--no-label]
 ```
 
 - `--prepare-status <word>` becomes `--status <word>`, and `--prepare-level <word>` becomes `--level <word>`; a flag that was not typed is left out of the call. `--prepare` alone passes neither, so the helper assigns and labels only.
+- `--assignee <login>` makes that login the issue's only assignee: after one read of `repos/<R>/collaborators/<login>/permission` that shows `admin`, `maintain` or `write`, it adds the login and removes every other assignee it read. A login without push permission (or a permission that cannot be read) writes nothing for the assignee and prints `not set: assignee: assignee_refused`. `--no-assign` skips every assignee write, `--no-label` skips the trigger label write, and `--assignee` with `--no-assign` is a usage error (exit 2). Without these flags the helper behaves as before: it adds the running login and applies the label.
 - `--membership-reads 1` in claim (the issue is old enough to be on the Project), `--membership-reads 3` in create (a new issue may need a few seconds to reach the Project; the helper waits 3 seconds between reads).
-- The helper uses only the standard library, makes at most 20 GitHub calls and never prints an issue title, body or comment. Only the orchestrator runs it.
+- The helper uses only the standard library, makes at most 30 GitHub calls and never prints an issue title, body or comment. Only the orchestrator runs it.
 
 Exit codes:
 
@@ -35,7 +36,7 @@ Print the helper's stdout lines in this order: assignee, label, Status, Pipeline
 ```text
 prepared: assignee @<login> | label <name> | Status <value> | Pipeline <value>
 already: assignee @<login> | label <name> | Status <value> | Pipeline <value>
-not set: assignee: <write denied (<error>) | not applied after write | lookup failed | issue is closed>
+not set: assignee: <assignee_refused | write denied (<error>) | not applied after write | lookup failed | issue is closed>
 not set: label <name>: <label missing in repo | write denied (<error>) | not applied after write | lookup failed | issue is closed>
 not set: Status <value>: <project not resolved (<no_project|project_ambiguous|project_mismatch>) | issue is not in the Project | more than one live item | field or option not found | current Status is <X> | Pipeline not set | issue is already approved | approval unreadable | write denied (<error>) | not applied after write | lookup failed | issue is closed>
 not set: Pipeline <value>: <the same reasons without "current Status is <X>" and "Pipeline not set">
@@ -55,7 +56,7 @@ Both modes print two fields after their own (`SKILL.md`, Return contract):
 
 ## Repeat and partial failure
 
-The helper reads first and writes only the difference, so a second run on a prepared issue makes no write and prints `already:` lines. A run that stopped half way is finished by running the same command again. It never removes a label, an assignee or a Project value. In every case the claim or create keeps its other results.
+The helper reads first and writes only the difference, so a second run on a prepared issue makes no write and prints `already:` lines. A run that stopped half way is finished by running the same command again. It never removes a label or a Project value, and it removes an assignee only for `--assignee`, which leaves that login as the only one. In every case the claim or create keeps its other results.
 
 - Trigger label missing in the repository: the label is not created; `not set: label <name>: label missing in repo`, `partial`.
 - Issue not on the Project after the reads, two live items, or a Project that cannot be resolved (none, several without a defaults entry, or a watcher config naming another Project): no Status or Pipeline write, one `not set` line each, `partial`. An issue that is not on the Project is reported, never added.
@@ -70,4 +71,4 @@ The helper reads first and writes only the difference, so a second run on a prep
 
 ## Never
 
-The helper and the orchestrator never write the `Approved` field, never record a grant row or any approval, never create a label, a Project item, a Project field or a field option, never set Status or Pipeline on an approved issue, and never move a Status that is neither empty nor Backlog. The typed flag is the person's yes to the four setup writes and nothing more: the owner's `Approved` stays the owner's.
+The helper and the orchestrator never write the `Approved` field, never record a grant row or any approval, never create a label, a Project item, a Project field or a field option, never set Status or Pipeline on an approved issue, and never move a Status that is neither empty nor Backlog. The typed flag is the person's yes to the four setup writes and nothing more (with `--assignee`, removing the other assignees is part of the assignee write, and the only removal there is): the owner's `Approved` stays the owner's.
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
index 732aa78de..867f163ab 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -6,10 +6,14 @@ exists, as::
 
     issue_prepare.py --repo <owner/repo> --issue <N> --out <dir>/prepare.json
                      [--status <word>] [--level <word>] [--membership-reads <1..3>]
+                     [--assignee <login> | --no-assign] [--no-label]
 
 It makes at most four setup writes, each only when the value is not already
 there: assign the running login, apply the watcher's trigger label, set the
-Project Status, set the Project Pipeline. It reads each value back and prints
+Project Status, set the Project Pipeline. ``--assignee <login>`` makes that login
+the issue's only assignee (it removes the others) after one read that the login
+has push permission; ``--no-assign`` skips every assignee write and ``--no-label``
+skips the label. It reads each value back and prints
 one line per requested item (``prepared:``, ``already:`` or ``not set:``). It
 never writes the approval field or a grant row, it never creates a label, a
 Project item, a Project field or a field option (it applies a label the
@@ -61,7 +65,9 @@ ITEM_ORDER = ("assignee", "label", "Status", "Pipeline")
 # range of cli/issue_watch/launch.py (MAX_ISSUE_NUMBER).
 _REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
 MAX_ISSUE_NUMBER = 999_999_999
-MAX_CALLS = 20
+MAX_CALLS = 30
+PUSH_PERMISSIONS = ("admin", "maintain", "write")
+"""The collaborator permissions that may be assigned an issue (push access)."""
 CALL_TIMEOUT_S = 60
 ERROR_LINE_MAX = 200
 MAX_WAIT_S = 30
@@ -280,6 +286,9 @@ class Context(NamedTuple):
     config_dir: Path
     run: Runner
     sleep: Callable[[float], None]
+    assignee: str | None = None  # --assignee: the one login the issue should have
+    no_assign: bool = False  # --no-assign: no assignee write
+    no_label: bool = False  # --no-label: no label write
 
 
 def parse_args(argv: list[str] | None) -> argparse.Namespace:
@@ -294,6 +303,9 @@ def parse_args(argv: list[str] | None) -> argparse.Namespace:
     parser.add_argument("--membership-reads", type=int, default=1)
     parser.add_argument("--membership-wait-s", type=float, default=3)
     parser.add_argument("--config-dir", default="~/.config/superclaude")
+    parser.add_argument("--assignee", default=None)
+    parser.add_argument("--no-assign", action="store_true")
+    parser.add_argument("--no-label", action="store_true")
     return parser.parse_args(argv)
 
 
@@ -318,6 +330,10 @@ def validate(args: argparse.Namespace) -> str | None:
         return "--membership-reads must be 1, 2 or 3"
     if not 0 <= args.membership_wait_s <= MAX_WAIT_S:
         return f"--membership-wait-s must be from 0 to {MAX_WAIT_S}"
+    if args.assignee is not None and not _LOGIN.fullmatch(args.assignee):
+        return "--assignee must be a GitHub login"
+    if args.assignee is not None and args.no_assign:
+        return "--assignee and --no-assign cannot be used together"
     return None
 
 
@@ -447,6 +463,21 @@ def read_login(ctx: Context) -> str | None:
     return login if rc == 0 and _LOGIN.fullmatch(login) else None
 
 
+def may_push(ctx: Context, login: str) -> bool:
+    """True when ``login`` is a collaborator with push permission: the one read."""
+    rc, out, _ = ctx.run(
+        [
+            "gh",
+            "api",
+            "--method",
+            "GET",
+            f"repos/{ctx.repo}/collaborators/{login}/permission",
+        ]
+        + ["--jq", ".permission"]
+    )
+    return rc == 0 and out.strip() in PUSH_PERMISSIONS
+
+
 def read_approval(ctx: Context) -> str:
     """``yes``, ``no`` or ``unreadable``: the one read of the approval field."""
     rc, out, _ = ctx.run(
@@ -488,7 +519,11 @@ def denied(report: Report, stderr: str) -> str:
 
 def mark_closed(ctx: Context, report: Report, label: str) -> None:
     """A closed issue gets no write: every requested item says so."""
-    subjects = {"assignee": "assignee", "label": _label_subject(label)}
+    subjects = {}
+    if not ctx.no_assign:
+        subjects["assignee"] = "assignee"
+    if not ctx.no_label:
+        subjects["label"] = _label_subject(label)
     if ctx.status:
         subjects["Status"] = f"Status {ctx.status}"
     if ctx.level:
@@ -505,23 +540,34 @@ def _label_subject(name: str) -> str:
 def sync_issue_side(
     ctx: Context, report: Report, issue: Issue, login: str | None, label: str
 ) -> None:
-    """Assign the running login and apply the trigger label; read both back once."""
+    """Assign the running login (or the one ``--assignee`` login) and apply the trigger
+    label; read both back once. ``--no-assign`` and ``--no-label`` skip their item."""
     subject = _label_subject(label)
     added_assignee = added_label = False
-    if login is None:
+    target = ctx.assignee or login
+    have = {a.casefold() for a in issue.assignees}
+    if ctx.no_assign:
+        pass
+    elif target is None:
         report.not_set("assignee", "assignee", "lookup failed")
-    elif login.casefold() in (a.casefold() for a in issue.assignees):
-        report.already("assignee", f"assignee @{login}")
+    elif (have == {target.casefold()}) if ctx.assignee else (target.casefold() in have):
+        report.already("assignee", f"assignee @{target}")
+    elif ctx.assignee and not may_push(ctx, target):
+        report.not_set("assignee", "assignee", "assignee_refused")
     else:
-        rc, _, err = ctx.run(
-            ["gh", "issue", "edit", str(ctx.issue), "--repo", ctx.repo]
-            + ["--add-assignee", "@me"]
-        )
+        argv = ["gh", "issue", "edit", str(ctx.issue), "--repo", ctx.repo]
+        argv += ["--add-assignee", target if ctx.assignee else "@me"]
+        others = [a for a in issue.assignees if a.casefold() != target.casefold()]
+        if ctx.assignee and others:
+            argv += ["--remove-assignee", ",".join(others)]
+        rc, _, err = ctx.run(argv)
         if rc == 0:
             added_assignee = True
         else:
             report.not_set("assignee", "assignee", denied(report, err))
-    if not _LABEL_NAME.fullmatch(label):
+    if ctx.no_label:
+        pass
+    elif not _LABEL_NAME.fullmatch(label):
         report.not_set("label", subject, "label name not allowed")
     elif label.casefold() in (name.casefold() for name in issue.labels):
         report.already("label", subject)
@@ -543,11 +589,14 @@ def sync_issue_side(
     if not (added_assignee or added_label):
         return
     after = read_issue(ctx)
-    if added_assignee and login is not None:
+    if added_assignee and target is not None:
+        now = {a.casefold() for a in after.assignees} if after else set()
         if after is None:
             report.not_set("assignee", "assignee", "lookup failed")
-        elif login.casefold() in (a.casefold() for a in after.assignees):
-            report.prepared("assignee", f"assignee @{login}")
+        elif (
+            (now == {target.casefold()}) if ctx.assignee else (target.casefold() in now)
+        ):
+            report.prepared("assignee", f"assignee @{target}")
         else:
             report.not_set("assignee", "assignee", "not applied after write")
     if added_label:
@@ -877,7 +926,7 @@ def prepare(ctx: Context, report: Report) -> None:
     if issue.state != "OPEN":
         mark_closed(ctx, report, settings.trigger_label)
         return
-    login = read_login(ctx)
+    login = None if ctx.no_assign or ctx.assignee else read_login(ctx)
     if ctx.status or ctx.level:
         report.approval = read_approval(ctx)
     sync_issue_side(ctx, report, issue, login, settings.trigger_label)
@@ -916,6 +965,9 @@ def main(
         config_dir=Path(args.config_dir).expanduser(),
         run=runner or make_runner(),
         sleep=sleep,
+        assignee=args.assignee,
+        no_assign=args.no_assign,
+        no_label=args.no_label,
     )
     report = Report()
     prepare(ctx, report)
diff --git a/tests/skills/test_issue_prepare.py b/tests/skills/test_issue_prepare.py
index 230a19176..d549a5129 100644
--- a/tests/skills/test_issue_prepare.py
+++ b/tests/skills/test_issue_prepare.py
@@ -90,6 +90,7 @@ class World:
         self.status_options = list(STATUS_OPTIONS)
         self.pipeline_options = list(PIPELINE_OPTIONS)
         self.pipeline_field = True
+        self.permissions: dict[str, str] = {}  # collaborator login -> permission
         # any of: assignee, label, mutation (both fields), pipeline_mutation, status_mutation
         self.deny = set()
         # the same names; a write that is accepted but not applied
@@ -144,6 +145,11 @@ class World:
         if head == ["gh", "issue", "edit"]:
             return self._edit(argv)
         if head == ["gh", "api", "--method"]:
+            if "/collaborators/" in argv[4]:
+                permission = self.permissions.get(argv[4].split("/")[-2])
+                if permission is None:
+                    return 1, "", "HTTP 404: Not Found"
+                return 0, permission + "\n", ""
             if not self.approval_readable:
                 return 0, "not json", ""
             return 0, json.dumps({"approved": self.approved}), ""
@@ -167,7 +173,13 @@ class World:
             if "assignee" in self.deny:
                 return 1, "", "HTTP 403: Must have push access\nsecond line"
             if "assignee" not in self.ignore:
-                self.assignees.append(LOGIN)
+                who = argv[argv.index("--add-assignee") + 1]
+                who = LOGIN if who == "@me" else who
+                if who not in self.assignees:  # GitHub keeps one entry per login
+                    self.assignees.append(who)
+                if "--remove-assignee" in argv:
+                    gone = argv[argv.index("--remove-assignee") + 1].split(",")
+                    self.assignees = [a for a in self.assignees if a not in gone]
             return 0, "", ""
         name = argv[argv.index("--add-label") + 1]
         if "label" in self.deny:
@@ -213,6 +225,9 @@ class World:
     def mutated_fields(self):
         return [variables["fieldId"] for _, variables in self.mutations]
 
+    def permission_reads(self):
+        return [c for c in self.calls if any("/collaborators/" in a for a in c)]
+
 
 def run(world, tmp_path, *extra, config=None, reads=1):
     """Run ``ip.main`` against ``world``; return ``(exit code, stdout lines)``."""
@@ -766,6 +781,146 @@ def test_an_unreadable_issue_writes_nothing_and_exits_1(tmp_path):
     assert buffer.getvalue().splitlines() == ["prepare: failed"]
 
 
+# --- --assignee, --no-assign and --no-label (issue 1267) ----------------------------------
+
+LEAD = "newlead"
+
+
+def test_assignee_replaces_the_other_assignee_and_a_second_run_writes_nothing(tmp_path):
+    world = World(assignees=["someone"])
+    world.permissions[LEAD] = "write"
+    code, lines = run(world, tmp_path, "--assignee", LEAD, "--no-label")
+    assert code == 0
+    assert lines == [f"prepared: assignee @{LEAD}", "prepare: complete"]
+    assert world.assignees == [LEAD]
+    (edit,) = world.issue_edits()
+    assert edit[edit.index("--add-assignee") + 1] == LEAD
+    assert edit[edit.index("--remove-assignee") + 1] == "someone"
+    assert len(world.permission_reads()) == 1
+    assert not [c for c in world.calls if c[:3] == ["gh", "api", "user"]]
+    world.calls.clear()
+    code, lines = run(world, tmp_path, "--assignee", LEAD, "--no-label")
+    assert lines == [f"already: assignee @{LEAD}", "prepare: complete"]
+    assert world.issue_edits() == []
+
+
+def test_assignee_keeps_the_login_already_there_and_removes_the_rest(tmp_path):
+    world = World(assignees=[LEAD, "a", "b"])
+    world.permissions[LEAD] = "admin"
+    code, lines = run(world, tmp_path, "--assignee", LEAD, "--no-label")
+    assert lines == [f"prepared: assignee @{LEAD}", "prepare: complete"]
+    assert world.assignees == [LEAD]
+    assert world.issue_edits()[0][-1] == "a,b"
+
+
+@pytest.mark.parametrize("permission", [None, "read", "none"])
+def test_a_login_without_push_permission_is_refused_before_any_write(
+    tmp_path, permission
+):
+    world = World(assignees=["someone"])
+    if permission:
+        world.permissions[LEAD] = permission
+    code, lines = run(world, tmp_path, "--assignee", LEAD, "--no-label")
+    assert code == 0
+    assert lines == ["not set: assignee: assignee_refused", "prepare: partial"]
+    assert world.issue_edits() == []
+    assert world.assignees == ["someone"]
+    assert len(world.permission_reads()) == 1
+
+
+def test_a_refused_assignee_does_not_stop_the_label(tmp_path):
+    world = World()
+    code, lines = run(world, tmp_path, "--assignee", LEAD)
+    assert "not set: assignee: assignee_refused" in lines
+    assert f"prepared: label {TRIGGER}" in lines
+    assert not [c for c in world.issue_edits() if "--add-assignee" in c]
+
+
+def test_no_label_makes_no_label_write_and_no_assign_makes_no_assignee_write(tmp_path):
+    world = World()
+    code, lines = run(world, tmp_path, "--no-label")
+    assert lines == [f"prepared: assignee @{LOGIN}", "prepare: complete"]
+    assert not [c for c in world.calls if c[:3] == ["gh", "label", "list"]]
+    assert not [c for c in world.issue_edits() if "--add-label" in c]
+    world = World()
+    code, lines = run(world, tmp_path, "--no-assign")
+    assert lines == [f"prepared: label {TRIGGER}", "prepare: complete"]
+    assert not [c for c in world.issue_edits() if "--add-assignee" in c]
+    assert not [c for c in world.calls if c[:3] == ["gh", "api", "user"]]
+    world = World()
+    code, lines = run(world, tmp_path, "--no-assign", "--no-label")
+    assert lines == ["prepare: complete"]
+    assert world.issue_edits() == []
+
+
+def test_without_the_new_flags_the_running_login_is_added_and_others_are_kept(tmp_path):
+    world = World(assignees=["someone"])
+    code, lines = run(world, tmp_path)
+    assert lines == [
+        f"prepared: assignee @{LOGIN}",
+        f"prepared: label {TRIGGER}",
+        "prepare: complete",
+    ]
+    assert world.assignees == ["someone", LOGIN]
+    assert world.permission_reads() == []
+    edits = world.issue_edits()
+    assert edits[0][-2:] == ["--add-assignee", "@me"]
+    assert not [c for c in edits if "--remove-assignee" in c]
+
+
+@pytest.mark.parametrize(
+    "extra",
+    [
+        ("--assignee", LEAD, "--no-assign"),
+        ("--assignee", "-bad"),
+        ("--assignee", "a b"),
+    ],
+)
+def test_a_bad_assignee_request_is_a_usage_error_with_no_gh_call(capsys, extra):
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
+def test_the_call_cap_is_30_and_the_31st_call_is_refused():
+    assert ip.MAX_CALLS == 30
+    seen = []
+
+    def fake_run(argv, **kwargs):
+        seen.append(argv)
+        return subprocess.CompletedProcess(argv, 0, "ok", "")
+
+    runner = ip.make_runner(run=fake_run)
+    results = [runner(["gh", "api", "user"]) for _ in range(31)]
+    assert len(seen) == 30
+    assert all(rc == 0 for rc, _, _ in results[:30])
+    assert results[30] == (1, "", "call budget exhausted")
+
+
+def test_a_closed_issue_gets_no_write_under_the_new_flags(tmp_path):
+    world = World(state="CLOSED", assignees=["someone"])
+    world.permissions[LEAD] = "write"
+    code, lines = run(world, tmp_path, "--assignee", LEAD)
+    assert code == 0
+    assert lines == [
+        "not set: assignee: issue is closed",
+        f"not set: label {TRIGGER}: issue is closed",
+        "prepare: partial",
+    ]
+    assert world.issue_edits() == []
+    assert world.permission_reads() == []
+    world = World(state="CLOSED")
+    code, lines = run(world, tmp_path, "--no-assign", "--no-label")
+    assert lines == ["prepare: complete"]
+    assert world.issue_edits() == []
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
