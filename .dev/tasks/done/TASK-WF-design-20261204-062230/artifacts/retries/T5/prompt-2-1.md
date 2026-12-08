94c45195b0379d1e549050d6b6b7f62be18b2ec2
Review one task for spec compliance.

Task brief: ## Task 5: Add the failure, safety-scan and output-hygiene cases to `tests/skills/test_issue_prepare.py`

Depends on: Task 4

In `tests/skills/test_issue_prepare.py` add source section 8 cases 10 to 14 and 17: a label missing in the repository (no `label create` call, `label missing in repo`) and a 500-row label list (`lookup failed`); denied writes for the assignee, the label and the Project mutation in turn (the others still written, `write denied (...)`, the scope error adds `fix: gh auth refresh -s project`, `prepare: partial`); a read-back that differs from the write (`not applied after write`); a closed issue (no writes); a safety scan over every argument list the fake saw in every test of the file (use an autouse fixture or a shared collector) asserting none contains `label create`, `addProjectV2ItemById`, `deleteProjectV2Item`, `createProjectV2Field`, a PUT, PATCH or DELETE method, `{owner}` or a repository other than the one passed, that `Approved` appears only in the one read-only approval projection of Task 2 (a `gh api --method GET` call) and in no other argument list and no non-GET call, that every mutation text equals `complete.MOVE_MUTATION` (import `superclaude.cli.issue_pipeline.complete`), and that at most one mutation per field is sent per run; and an output-hygiene test where the fake serves a canary string in the issue title, body and comments and the canary appears in neither stdout nor the `--out` JSON (model it on `CANARY` in `tests/issue_pipeline/test_complete.py:28`).

Acceptance criteria:
T5.AC1: `uv run pytest tests/skills/test_issue_prepare.py -v` passes.
T5.AC2: The safety scan fails when the helper is changed to name `Approved` in any argument list other than that one read, to name it in a non-GET call, or to send a second mutation for one field (checked by a temporary edit, then reverted).
T5.AC3: The hygiene test fails when the helper prints the issue title.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: 94c45195b0379d1e549050d6b6b7f62be18b2ec2
Diff against the start snapshot: --- a/tests/skills/test_issue_prepare.py
+++ b/tests/skills/test_issue_prepare.py
@@ -16,6 +16,8 @@
 
 import pytest
 
+from superclaude.cli.issue_pipeline import complete
+
 _SCRIPT = (
     Path(__file__).resolve().parents[2]
     / "src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py"
@@ -25,6 +27,7 @@
 _spec.loader.exec_module(ip)
 
 REPO = "IronbellyOrg/IronClaude"
+OWNER, NAME = REPO.split("/")
 NUMBER = 773
 LOGIN = "octocat"
 TRIGGER = "issue-watch:trigger"
@@ -38,6 +41,19 @@
 SEEN: list[list[str]] = []
 """Every argument list any ``World`` received since the last reset (safety scan)."""
 
+WORLDS: list["World"] = []
+"""Every ``World`` made since the last reset (safety scan of the mutations)."""
+
+CANARY = "CANARY-issue-text-7f3a9c"
+FORBIDDEN_TEXT = (
+    "label create",
+    "addProjectV2ItemById",
+    "deleteProjectV2Item",
+    "createProjectV2Field",
+    "{owner}",
+)
+WRITE_METHODS = ("PUT", "PATCH", "DELETE", "-X")
+
 
 def option_id(prefix: str, name: str) -> str:
     return prefix + name.replace(" ", "_")
@@ -77,7 +93,10 @@
         self.calls: list[list[str]] = []
         self.mutations: list[tuple[str, dict]] = []
         self.item_reads = 0
+        self.runs = 0
         self.canary = None
+        self.canary_served = False
+        WORLDS.append(self)
 
     # --- the fake gh -----------------------------------------------------------
     def node(self, project=PROJECT, archived=False, item=ITEM):
@@ -135,6 +154,7 @@
         }
         if self.canary:
             data.update(title=self.canary, body=self.canary, comments=[self.canary])
+            self.canary_served = True
         return json.dumps(data)
 
     def _edit(self, argv):
@@ -191,6 +211,7 @@
     config = config if config is not None else tmp_path / "config"
     argv = ["--repo", REPO, "--issue", str(NUMBER), "--config-dir", str(config)]
     argv += ["--membership-reads", str(reads), *extra]
+    world.runs += 1
     buffer = io.StringIO()
     with contextlib.redirect_stdout(buffer):
         code = ip.main(argv, runner=world, sleep=lambda seconds: None)
@@ -208,6 +229,50 @@
     return config
 
 
+def check_argv(argv):
+    """The helper may never send these, in any test (design section 4.3)."""
+    text = " ".join(argv)  # one space, so a two-word phrase can match an argument list
+    for word in FORBIDDEN_TEXT:
+        assert word not in text, (word, argv)
+    for index, arg in enumerate(argv):
+        assert arg not in WRITE_METHODS, argv
+        if arg == "--method":
+            assert argv[index + 1] == "GET", argv
+        if arg == "--repo":
+            assert argv[index + 1] == REPO, argv
+        if arg.startswith("repos/"):
+            assert arg.startswith(f"repos/{REPO}/"), argv
+        if arg.startswith("owner="):
+            assert arg == f"owner={OWNER}", argv
+        if arg.startswith("name="):
+            assert arg == f"name={NAME}", argv
+    if "Approved" in text:
+        # only the one read-only approval projection may name the field
+        assert argv[:4] == ["gh", "api", "--method", "GET"], argv
+        assert argv[4] == f"repos/{REPO}/issues/{NUMBER}", argv
+
+
+def check_mutations(world):
+    for query, _ in world.mutations:
+        assert query == complete.MOVE_MUTATION
+    fields = world.mutated_fields()
+    assert set(fields) <= {STATUS_FIELD, PIPELINE_FIELD}
+    for field in set(fields):
+        assert fields.count(field) <= world.runs, fields
+
+
+@pytest.fixture(autouse=True)
+def safety_scan():
+    """After every test, scan every argument list and mutation the fake saw."""
+    SEEN.clear()
+    WORLDS.clear()
+    yield
+    for argv in SEEN:
+        check_argv(argv)
+    for world in WORLDS:
+        check_mutations(world)
+
+
 # --- the normal flow and its repeat -------------------------------------------------
 
 
@@ -460,3 +525,123 @@
         "note: Pipeline set to Full Submit: with Approved this is the push go "
         "for this issue" in lines
     )
+
+
+# --- failures, read-back and the closed issue ------------------------------------------
+
+
+def test_a_trigger_label_missing_in_the_repository_is_never_created(tmp_path):
+    world = World(repo_labels=())
+    code, lines = run(world, tmp_path)
+    assert f"not set: label {TRIGGER}: label missing in repo" in lines
+    assert lines[-1] == "prepare: partial"
+    assert not [c for c in world.calls if "create" in c]
+    assert world.labels == []
+
+
+def test_a_full_label_list_is_a_failed_lookup(tmp_path):
+    world = World(repo_labels=[f"label-{i}" for i in range(500)])
+    code, lines = run(world, tmp_path)
+    assert f"not set: label {TRIGGER}: lookup failed" in lines
+    assert world.labels == []
+
+
+def test_a_denied_assignee_write_does_not_stop_the_others(tmp_path):
+    world = World()
+    world.deny = {"assignee"}
+    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
+    assert "not set: assignee: write denied (HTTP 403: Must have push access)" in lines
+    assert f"prepared: label {TRIGGER}" in lines
+    assert "prepared: Status Research" in lines
+    assert "prepared: Pipeline Worktree" in lines
+    assert lines[-1] == "prepare: partial"
+    assert not [line for line in lines if line.startswith("fix:")]
+
+
+def test_a_denied_label_write_does_not_stop_the_others(tmp_path):
+    world = World()
+    world.deny = {"label"}
+    code, lines = run(world, tmp_path, "--status", "research")
+    want = f"not set: label {TRIGGER}: write denied (HTTP 403: Resource not accessible)"
+    assert want in lines
+    assert f"prepared: assignee @{LOGIN}" in lines
+    assert "prepared: Status Research" in lines
+    assert lines[-1] == "prepare: partial"
+
+
+def test_a_denied_project_write_names_the_missing_scope(tmp_path):
+    world = World()
+    world.deny = {"mutation"}
+    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
+    denied = "write denied (GraphQL: INSUFFICIENT_SCOPES)"
+    assert f"not set: Pipeline Worktree: {denied}" in lines
+    assert f"not set: Status Research: {denied}" in lines
+    assert "fix: gh auth refresh -s project" in lines
+    assert f"prepared: assignee @{LOGIN}" in lines
+    assert f"prepared: label {TRIGGER}" in lines
+    assert lines[-1] == "prepare: partial"
+    assert len(world.mutations) == 2  # one try per field, no retry
+
+
+@pytest.mark.parametrize(
+    "item",
+    [
+        "assignee",
+        "label",
+        "mutation",
+    ],
+)
+def test_a_write_that_is_not_applied_is_reported_after_the_read_back(tmp_path, item):
+    world = World()
+    world.ignore = {item}
+    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
+    joined = "\n".join(lines)
+    assert "not applied after write" in joined
+    assert lines[-1] == "prepare: partial"
+    if item == "mutation":
+        assert "not set: Pipeline Worktree: not applied after write" in lines
+        assert "not set: Status Research: not applied after write" in lines
+
+
+def test_a_closed_issue_gets_no_write(tmp_path):
+    world = World(state="CLOSED")
+    code, lines = run(world, tmp_path, "--status", "research", "--level", "worktree")
+    assert code == 0
+    assert lines == [
+        "not set: assignee: issue is closed",
+        f"not set: label {TRIGGER}: issue is closed",
+        "not set: Status Research: issue is closed",
+        "not set: Pipeline Worktree: issue is closed",
+        "prepare: partial",
+    ]
+    assert world.issue_edits() == []
+    assert world.mutations == []
+    assert not [c for c in world.calls if c[:3] == ["gh", "api", "graphql"]]
+
+
+def test_an_unreadable_issue_writes_nothing_and_exits_1(tmp_path):
+    def broken(argv):
+        return 1, "", "HTTP 404"
+
+    buffer = io.StringIO()
+    with contextlib.redirect_stdout(buffer):
+        code = ip.main(
+            ["--repo", REPO, "--issue", str(NUMBER), "--config-dir", str(tmp_path)],
+            runner=broken,
+            sleep=lambda seconds: None,
+        )
+    assert code == 1
+    assert buffer.getvalue().splitlines() == ["prepare: failed"]
+
+
+# --- output hygiene --------------------------------------------------------------------
+
+
+def test_no_issue_text_reaches_stdout_or_the_out_file(tmp_path):
+    world = World()
+    world.canary = CANARY
+    out = tmp_path / "prepare.json"
+    code, lines = run(world, tmp_path, "--status", "research", "--out", str(out))
+    assert world.canary_served  # the fake did hand the text over
+    assert CANARY not in "\n".join(lines)
+    assert CANARY not in out.read_text()

Delta diff from the previous reviewed tree (empty on the first review): --- a/tests/skills/test_issue_prepare.py
+++ b/tests/skills/test_issue_prepare.py
@@ -231,7 +231,7 @@
 
 def check_argv(argv):
     """The helper may never send these, in any test (design section 4.3)."""
-    text = "\n".join(argv)
+    text = " ".join(argv)  # one space, so a two-word phrase can match an argument list
     for word in FORBIDDEN_TEXT:
         assert word not in text, (word, argv)
     for index, arg in enumerate(argv):

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_issue_prepare.py:234 anchor="asserting none contains `label create`" chk=n,n,n,y family=safety-scan-join fix=join the arguments with a space instead of a newline at line 234 so a real argument list for the label-create call matches the phrase, then check it with a temporary edit first=A1 origin=new: check_argv builds its text with a newline join, so the multi-word forbidden phrase can never match a real argument list.
Saved-probe re-check hit locations (may be empty): 48:FORBIDDEN_TEXT = (
234:    text = " ".join(argv)  # one space, so a two-word phrase can match an argument list
235:    for word in FORBIDDEN_TEXT:
598:    joined = "\n".join(lines)
646:    assert CANARY not in "\n".join(lines)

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
