f0310a137e31e0370f232c6cac724f0744b1cae3
Review one task for spec compliance.

Task brief: ## Task 4: Create `tests/skills/test_issue_prepare.py` with the flow, repeat and guard cases

Depends on: Task 3

Create `tests/skills/test_issue_prepare.py` (new). Load the script with `importlib.util.spec_from_file_location("issue_prepare", SCRIPT)` as `tests/skills/test_clickup_claim.py:28` does, where `SCRIPT` is `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` found from the test file's parents. Write a scripted fake runner class in the style of `World` in `tests/issue_pipeline/test_complete.py:61-119` that serves the issue (state, assignees, labels), the repository labels, the approval read, the repository Projects, the Project items (with Status and Pipeline fields and options) and records every argument list and every mutation; pass `sleep=lambda s: None` so no test waits. Source section 8 cases 1 to 9.

Write one test per behaviour: first run on a fresh issue (Pipeline mutation before Status mutation, assignee and label added, read-back lines, `prepare: complete`); second run (zero mutations, zero `--add-assignee` and `--add-label` calls, `already:` lines); `--prepare` alone (no Project read, no approval read); not in the Project with 3 membership reads and the item appearing on read 2; archived-only items, two live items and an item on another Project; the six Project-resolution cases; approval yes and approval unreadable (assign and label still written, no Status or Pipeline mutation); the Status guard for current Status Backlog, empty, Research, In review and Implement; a missing field or option.

Acceptance criteria:
T4.AC1: `uv run pytest tests/skills/test_issue_prepare.py -v` passes.
T4.AC2: Each test fails when its behaviour is broken: temporarily swapping the order of the Pipeline and Status writes fails the first-run test, and removing the approval guard fails the approval test.
T4.AC3: No test touches the network, sleeps, or writes outside `tmp_path`.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: f0310a137e31e0370f232c6cac724f0744b1cae3
Diff against the start snapshot: diff --git a/tests/skills/test_issue_prepare.py b/tests/skills/test_issue_prepare.py
new file mode 100644
index 000000000..ac45df6d3
--- /dev/null
+++ b/tests/skills/test_issue_prepare.py
@@ -0,0 +1,462 @@
+"""Behavior tests for the /sc:issue --prepare helper (issue 773, design section 8).
+
+Enforcement type: EXECUTABLE (script behavior). The helper runs against a scripted
+fake ``gh`` (``World``): no network, no sleep (the membership wait goes through an
+injected no-op), no file written outside ``tmp_path``. Every value is made up.
+
+Every test passes ``--config-dir`` pointing into ``tmp_path``, so the real
+``~/.config/superclaude`` is never read.
+"""
+
+import contextlib
+import importlib.util
+import io
+import json
+from pathlib import Path
+
+import pytest
+
+_SCRIPT = (
+    Path(__file__).resolve().parents[2]
+    / "src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py"
+)
+_spec = importlib.util.spec_from_file_location("issue_prepare", _SCRIPT)
+ip = importlib.util.module_from_spec(_spec)
+_spec.loader.exec_module(ip)
+
+REPO = "IronbellyOrg/IronClaude"
+NUMBER = 773
+LOGIN = "octocat"
+TRIGGER = "issue-watch:trigger"
+PROJECT = "PVT_kwDOtest0001"
+STATUS_FIELD = "PVTSSF_status0001"
+PIPELINE_FIELD = "PVTSSF_pipeline001"
+ITEM = "PVTI_item0001"
+STATUS_OPTIONS = ["Backlog", "Research", "Spec", "Plan", "Debug", "Ready", "Implement"]
+PIPELINE_OPTIONS = ["None", "Worktree", "Full", "Full Submit"]
+
+SEEN: list[list[str]] = []
+"""Every argument list any ``World`` received since the last reset (safety scan)."""
+
+
+def option_id(prefix: str, name: str) -> str:
+    return prefix + name.replace(" ", "_")
+
+
+class World:
+    """A scripted GitHub: one issue, its repository labels, Projects and Project items."""
+
+    def __init__(
+        self,
+        state="OPEN",
+        assignees=(),
+        labels=(),
+        repo_labels=(TRIGGER,),
+        approved=False,
+        approval_readable=True,
+        status=None,
+        pipeline=None,
+        projects=(PROJECT,),
+        items=None,
+    ):
+        self.state = state
+        self.assignees = list(assignees)
+        self.labels = list(labels)
+        self.repo_labels = list(repo_labels)
+        self.approved = approved
+        self.approval_readable = approval_readable
+        self.status = status
+        self.pipeline = pipeline
+        self.projects = list(projects)
+        self.items = items  # callable(read_number) -> nodes, or None for one live item
+        self.status_options = list(STATUS_OPTIONS)
+        self.pipeline_options = list(PIPELINE_OPTIONS)
+        self.pipeline_field = True
+        self.deny = set()  # any of: assignee, label, mutation
+        self.ignore = set()  # any of: assignee, label, mutation (accepted, not applied)
+        self.calls: list[list[str]] = []
+        self.mutations: list[tuple[str, dict]] = []
+        self.item_reads = 0
+        self.canary = None
+
+    # --- the fake gh -----------------------------------------------------------
+    def node(self, project=PROJECT, archived=False, item=ITEM):
+        pipeline_field = None
+        if self.pipeline_field:
+            pipeline_field = {
+                "id": PIPELINE_FIELD,
+                "options": [
+                    {"id": option_id("P_", o), "name": o} for o in self.pipeline_options
+                ],
+            }
+        return {
+            "id": item,
+            "isArchived": archived,
+            "project": {
+                "id": project,
+                "statusField": {
+                    "id": STATUS_FIELD,
+                    "options": [
+                        {"id": option_id("S_", o), "name": o}
+                        for o in self.status_options
+                    ],
+                },
+                "pipelineField": pipeline_field,
+            },
+            "status": {"name": self.status} if self.status else {},
+            "pipeline": {"name": self.pipeline} if self.pipeline else {},
+        }
+
+    def __call__(self, argv):
+        self.calls.append(argv)
+        SEEN.append(argv)
+        head = argv[:3]
+        if head == ["gh", "issue", "view"]:
+            return 0, self._issue_json(), ""
+        if head == ["gh", "api", "user"]:
+            return 0, LOGIN + "\n", ""
+        if head == ["gh", "label", "list"]:
+            return 0, json.dumps([{"name": n} for n in self.repo_labels]), ""
+        if head == ["gh", "issue", "edit"]:
+            return self._edit(argv)
+        if head == ["gh", "api", "--method"]:
+            if not self.approval_readable:
+                return 0, "not json", ""
+            return 0, json.dumps({"approved": self.approved}), ""
+        if head == ["gh", "api", "graphql"]:
+            return self._graphql(argv)
+        return 1, "", "unexpected call"
+
+    def _issue_json(self):
+        data = {
+            "state": self.state,
+            "assignees": [{"login": a} for a in self.assignees],
+            "labels": [{"name": n} for n in self.labels],
+        }
+        if self.canary:
+            data.update(title=self.canary, body=self.canary, comments=[self.canary])
+        return json.dumps(data)
+
+    def _edit(self, argv):
+        if "--add-assignee" in argv:
+            if "assignee" in self.deny:
+                return 1, "", "HTTP 403: Must have push access\nsecond line"
+            if "assignee" not in self.ignore:
+                self.assignees.append(LOGIN)
+            return 0, "", ""
+        name = argv[argv.index("--add-label") + 1]
+        if "label" in self.deny:
+            return 1, "", "HTTP 403: Resource not accessible"
+        if "label" not in self.ignore:
+            self.labels.append(name)
+        return 0, "", ""
+
+    def _graphql(self, argv):
+        query = next(a for a in argv if a.startswith("query="))[len("query=") :]
+        if "projectsV2" in query:
+            nodes = [{"id": p, "number": i} for i, p in enumerate(self.projects)]
+            page = {"nodes": nodes, "pageInfo": {"hasNextPage": False}}
+            reply = {"data": {"repository": {"projectsV2": page}}}
+            return 0, json.dumps(reply), ""
+        if "projectItems" in query:
+            self.item_reads += 1
+            nodes = self.items(self.item_reads) if self.items else [self.node()]
+            page = {"nodes": nodes, "pageInfo": {"hasNextPage": False}}
+            reply = {"data": {"repository": {"issue": {"projectItems": page}}}}
+            return 0, json.dumps(reply), ""
+        variables = dict(
+            a.split("=", 1) for a in argv if "=" in a and not a.startswith("query=")
+        )
+        self.mutations.append((query, variables))
+        if "mutation" in self.deny:
+            return 1, "", "GraphQL: INSUFFICIENT_SCOPES"
+        if "mutation" not in self.ignore:
+            value = variables["optionId"][2:].replace("_", " ")
+            if variables["fieldId"] == STATUS_FIELD:
+                self.status = value
+            else:
+                self.pipeline = value
+        return 0, json.dumps({"data": {"updateProjectV2ItemFieldValue": {}}}), ""
+
+    # --- what the tests ask -----------------------------------------------------
+    def issue_edits(self):
+        return [c for c in self.calls if c[:3] == ["gh", "issue", "edit"]]
+
+    def mutated_fields(self):
+        return [variables["fieldId"] for _, variables in self.mutations]
+
+
+def run(world, tmp_path, *extra, config=None, reads=1):
+    """Run ``ip.main`` against ``world``; return ``(exit code, stdout lines)``."""
+    config = config if config is not None else tmp_path / "config"
+    argv = ["--repo", REPO, "--issue", str(NUMBER), "--config-dir", str(config)]
+    argv += ["--membership-reads", str(reads), *extra]
+    buffer = io.StringIO()
+    with contextlib.redirect_stdout(buffer):
+        code = ip.main(argv, runner=world, sleep=lambda seconds: None)
+    return code, buffer.getvalue().splitlines()
+
+
+def write_config(tmp_path, defaults=None, watcher=None):
+    """A config directory with an optional defaults file and watcher config."""
+    config = tmp_path / "config"
+    (config / "issue-watch.d").mkdir(parents=True, exist_ok=True)
+    if defaults is not None:
+        (config / ip.DEFAULTS_FILE).write_text(json.dumps(defaults))
+    if watcher is not None:
+        (config / "issue-watch.d" / "repo.json").write_text(json.dumps(watcher))
+    return config
+
+
+# --- the normal flow and its repeat -------------------------------------------------
+
+
+def test_first_run_writes_pipeline_before_status(tmp_path):
+    world = World()
+    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
+    assert code == 0
+    assert lines == [
+        f"prepared: assignee @{LOGIN}",
+        f"prepared: label {TRIGGER}",
+        "prepared: Status Research",
+        "prepared: Pipeline Worktree",
+        "note: watcher config: not found",
+        "prepare: complete",
+    ]
+    assert world.mutated_fields() == [PIPELINE_FIELD, STATUS_FIELD]
+    assert [v["optionId"] for _, v in world.mutations] == ["P_Worktree", "S_Research"]
+    assert {v["projectId"] for _, v in world.mutations} == {PROJECT}
+    assert {v["itemId"] for _, v in world.mutations} == {ITEM}
+    assert len(world.issue_edits()) == 2
+
+
+def test_second_run_makes_no_writes(tmp_path):
+    world = World()
+    run(world, tmp_path, "--status", "research", "--level", "worktree")
+    writes_before = len(world.mutations)
+    world.calls.clear()
+    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
+    assert code == 0
+    assert lines[:4] == [
+        f"already: assignee @{LOGIN}",
+        f"already: label {TRIGGER}",
+        "already: Status Research",
+        "already: Pipeline Worktree",
+    ]
+    assert lines[-1] == "prepare: complete"
+    assert len(world.mutations) == writes_before
+    assert world.issue_edits() == []
+
+
+def test_prepare_alone_reads_neither_approval_nor_project(tmp_path):
+    world = World()
+    code, lines = run(world, tmp_path)
+    assert code == 0
+    assert lines == [
+        f"prepared: assignee @{LOGIN}",
+        f"prepared: label {TRIGGER}",
+        "prepare: complete",
+    ]
+    assert not [c for c in world.calls if c[:3] == ["gh", "api", "--method"]]
+    assert not [c for c in world.calls if c[:3] == ["gh", "api", "graphql"]]
+
+
+def test_the_json_out_file_holds_the_same_facts(tmp_path):
+    world = World()
+    out = tmp_path / "out" / "prepare.json"
+    run(world, tmp_path, "--status", "research", "--out", str(out))
+    data = json.loads(out.read_text())
+    assert data["repo"] == REPO
+    assert data["issue"] == NUMBER
+    assert data["project_id"] == PROJECT
+    assert data["prepare"] == "complete"
+    assert [row["item"] for row in data["items"]] == ["assignee", "label", "Status"]
+    assert all(row["state"] == "prepared" for row in data["items"])
+
+
+# --- finding the live item -----------------------------------------------------------
+
+
+def test_not_in_the_project_writes_nothing_after_all_membership_reads(tmp_path):
+    world = World(items=lambda read: [])
+    code, lines = run(world, tmp_path, "--status", "research", reads=3)
+    assert code == 0
+    assert world.item_reads == 3
+    assert world.mutations == []
+    assert "not set: Status Research: issue is not in the Project" in lines
+    assert lines[-1] == "prepare: partial"
+
+
+def test_an_item_that_appears_on_the_second_read_is_used(tmp_path):
+    world = World()
+    world.items = lambda read: [] if read < 2 else [world.node()]
+    code, lines = run(world, tmp_path, "--status", "research", reads=3)
+    assert "prepared: Status Research" in lines
+    assert world.item_reads == 3  # two membership reads, then the read-back
+    assert len(world.mutations) == 1
+
+
+@pytest.mark.parametrize(
+    ("make_items", "reason"),
+    [
+        (lambda w: lambda read: [w.node(archived=True)], "issue is not in the Project"),
+        (
+            lambda w: lambda read: [w.node(item="PVTI_a"), w.node(item="PVTI_b")],
+            "more than one live item",
+        ),
+        (
+            lambda w: lambda read: [w.node(project="PVT_kwDOother001")],
+            "issue is not in the Project",
+        ),
+    ],
+    ids=["all-archived", "two-live-items", "item-on-another-project"],
+)
+def test_items_that_are_not_the_one_live_item_are_refused(tmp_path, make_items, reason):
+    world = World()
+    world.items = make_items(world)
+    code, lines = run(world, tmp_path, "--status", "research")
+    assert f"not set: Status Research: {reason}" in lines
+    assert world.mutations == []
+
+
+# --- which Project ------------------------------------------------------------------
+
+
+def test_one_project_is_used_and_the_missing_config_is_noted(tmp_path):
+    world = World()
+    code, lines = run(world, tmp_path, "--status", "research")
+    assert "prepared: Status Research" in lines
+    assert "note: watcher config: not found" in lines
+
+
+def test_several_projects_use_the_defaults_entry(tmp_path):
+    other = "PVT_kwDOother001"
+    world = World(projects=(other, PROJECT))
+    config = write_config(tmp_path, defaults={"projects": {REPO: PROJECT}})
+    code, lines = run(world, tmp_path, "--status", "research", config=config)
+    assert "prepared: Status Research" in lines
+    assert {v["projectId"] for _, v in world.mutations} == {PROJECT}
+
+
+def test_several_projects_without_a_defaults_entry_are_ambiguous(tmp_path):
+    world = World(projects=("PVT_kwDOother001", PROJECT))
+    code, lines = run(world, tmp_path, "--status", "research")
+    reason = "project not resolved (project_ambiguous)"
+    assert f"not set: Status Research: {reason}" in lines
+    assert world.mutations == []
+
+
+def test_no_project_is_refused(tmp_path):
+    world = World(projects=())
+    code, lines = run(world, tmp_path, "--status", "research", "--level", "full")
+    reason = "project not resolved (no_project)"
+    assert f"not set: Status Research: {reason}" in lines
+    assert f"not set: Pipeline Full: {reason}" in lines
+    assert world.mutations == []
+
+
+def test_a_watcher_config_with_another_project_is_a_mismatch(tmp_path):
+    world = World()
+    config = write_config(
+        tmp_path, watcher={"repo": REPO, "project_id": "PVT_kwDOelsewhere"}
+    )
+    code, lines = run(world, tmp_path, "--status", "research", config=config)
+    reason = "project not resolved (project_mismatch)"
+    assert f"not set: Status Research: {reason}" in lines
+    assert "note: watcher config: not found" not in lines
+    assert world.mutations == []
+
+
+# --- the approval guard --------------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    ("kwargs", "reason"),
+    [
+        ({"approved": True}, "issue is already approved"),
+        ({"approval_readable": False}, "approval unreadable"),
+    ],
+    ids=["approved", "unreadable"],
+)
+def test_no_project_write_when_approved_or_approval_unreadable(
+    tmp_path, kwargs, reason
+):
+    world = World(**kwargs)
+    code, lines = run(world, tmp_path, "--status", "research", "--level", "full")
+    assert world.mutations == []
+    assert f"not set: Status Research: {reason}" in lines
+    assert f"not set: Pipeline Full: {reason}" in lines
+    # the assignee and the label are still written
+    assert f"prepared: assignee @{LOGIN}" in lines
+    assert f"prepared: label {TRIGGER}" in lines
+
+
+# --- the Status guard ----------------------------------------------------------------
+
+
+@pytest.mark.parametrize("current", [None, "Backlog"])
+def test_status_moves_from_empty_or_backlog(tmp_path, current):
+    world = World(status=current)
+    code, lines = run(world, tmp_path, "--status", "spec")
+    assert "prepared: Status Spec" in lines
+    assert world.status == "Spec"
+
+
+@pytest.mark.parametrize("current", ["Research", "In review", "Implement"])
+def test_status_is_never_moved_from_a_later_value(tmp_path, current):
+    world = World(status=current)
+    code, lines = run(world, tmp_path, "--status", "spec")
+    assert f"not set: Status Spec: current Status is {current}" in lines
+    assert world.mutations == []
+
+
+def test_a_status_that_already_has_the_wanted_value_is_not_written(tmp_path):
+    world = World(status="Research")
+    code, lines = run(world, tmp_path, "--status", "research")
+    assert "already: Status Research" in lines
+    assert world.mutations == []
+
+
+@pytest.mark.parametrize("word", ["implement", "in-progress", "in-review", "done"])
+def test_statuses_that_belong_to_the_watcher_are_refused_as_arguments(capsys, word):
+    world = World()
+    code = ip.main(
+        ["--repo", REPO, "--issue", str(NUMBER), "--status", word],
+        runner=world,
+        sleep=lambda seconds: None,
+    )
+    assert code == 2
+    assert world.calls == []
+    assert capsys.readouterr().out == ""
+
+
+# --- fields and options ---------------------------------------------------------------
+
+
+def test_a_missing_option_is_reported_and_never_created(tmp_path):
+    world = World()
+    world.status_options.remove("Research")
+    code, lines = run(world, tmp_path, "--status", "research")
+    assert "not set: Status Research: field or option not found" in lines
+    assert world.mutations == []
+
+
+def test_a_missing_pipeline_field_does_not_stop_the_status_write(tmp_path):
+    world = World()
+    world.pipeline_field = False
+    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
+    assert "not set: Pipeline Worktree: field or option not found" in lines
+    assert "prepared: Status Research" in lines
+    assert world.mutated_fields() == [STATUS_FIELD]
+
+
+def test_notes_for_ready_without_a_pipeline_and_for_full_submit(tmp_path):
+    world = World()
+    code, lines = run(world, tmp_path, "--status", "ready")
+    assert "note: Ready with no Pipeline never starts" in lines
+    world = World()
+    code, lines = run(world, tmp_path, "--level", "full-submit")
+    assert (
+        "note: Pipeline set to Full Submit: with Approved this is the push go "
+        "for this issue" in lines
+    )

Delta diff from the previous reviewed tree (empty on the first review): --- a/tests/skills/test_issue_prepare.py
+++ b/tests/skills/test_issue_prepare.py
@@ -417,6 +417,19 @@
     assert world.mutations == []
 
 
+@pytest.mark.parametrize("word", ["implement", "in-progress", "in-review", "done"])
+def test_statuses_that_belong_to_the_watcher_are_refused_as_arguments(capsys, word):
+    world = World()
+    code = ip.main(
+        ["--repo", REPO, "--issue", str(NUMBER), "--status", word],
+        runner=world,
+        sleep=lambda seconds: None,
+    )
+    assert code == 2
+    assert world.calls == []
+    assert capsys.readouterr().out == ""
+
+
 # --- fields and options ---------------------------------------------------------------
 
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_issue_prepare.py:425-438 anchor="Source section 8 cases 1 to 9." chk=n,n,n,y family=case8-arg-refusal fix=add one parametrized test that calls ip.main with --status implement, in-progress, in-review and done, and asserts exit 2 and no gh call covers="Implement, In progress, In review and Done are refused as arguments (exit 2)" first=A1 origin=new: Case 8 of source.md section 8 also requires these four status words to be refused as arguments with exit 2; no test in the file does this.
Saved-probe re-check hit locations (may be empty): 420:@pytest.mark.parametrize("word", ["implement", "in-progress", "in-review", "done"])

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
