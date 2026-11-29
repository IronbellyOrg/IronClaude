da0f1dc955f231deb25088a794962e60b300cc51
Review one task for spec compliance.

Task brief: (Task 10 of the plan; AC ids T10.AC1, T10.AC2, ... in order of the Acceptance criteria list)
## Task 10: Key the result comment marker by stage

Depends on: Task 2

Edit `src/superclaude/cli/issue_pipeline/complete.py`: `result_marker(issue, run_id)` (line 130) gains an optional `stage: str | None = None`; with a stage from the closed set `research`, `spec`, `plan`, `implement`, `debug` the marker is the existing marker text with ` stage=<word>` added before its closing tag, without one it is unchanged. `complete(...)` (line 346) gets an optional `stage` argument that it validates against that set (`refused:bad_stage` joins `RESULT_WORDS`) and passes to `result_marker` and `_marker_present` (line 312). Edit `src/superclaude/cli/issue_pipeline/cli.py`: the `complete` command (line 226) gets an optional `--stage` whose value is the last stage of the chain the agent ran. Extend `tests/issue_pipeline/test_complete.py` and `tests/issue_pipeline/test_complete_cli.py`: a second stage under one approval posts its own comment; the same stage twice posts one (the stated limit); the marker never contains the claim marker; a bad stage is refused before any `gh` call; the module still writes only through the two `gh` forms it names (test at line 417).

Acceptance criteria:
- A call without `--stage` behaves exactly as before.
- Two calls for one approval with `--stage plan` and `--stage implement` post two comments; repeating either posts nothing new and returns `completed`.
- `superclaude issue-pipeline complete --help` lists `--stage`; `tests/issue_pipeline/test_complete_cli.py` passes.

Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: da0f1dc955f231deb25088a794962e60b300cc51
Diff against the start snapshot:
diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 6765c3063..14efaf763 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -239,6 +239,11 @@ def _make_runner() -> Runner:
     default=None,
     help="The closed three-line result file (outcome, artifacts, pull_request).",
 )
+@click.option(
+    "--stage",
+    default=None,
+    help="The last stage of the chain the agent ran (research, spec, plan, implement or debug).",
+)
 def complete_command(
     repo: str,
     issue: int,
@@ -246,6 +251,7 @@ def complete_command(
     run_id: int,
     outcome: str,
     summary: str | None,
+    stage: str | None,
 ) -> None:
     """Post the run's result comment and, for `succeeded`, move the Status (coordinator only).
 
@@ -253,7 +259,7 @@ def complete_command(
     launched agent's result file. A failed, blocked or partial outcome never moves the Status.
     """
     word = complete.complete(
-        repo, issue, project_id, run_id, outcome, summary, _make_runner()
+        repo, issue, project_id, run_id, outcome, summary, _make_runner(), stage
     )
     click.echo(word)
     if word.startswith(("refused:", "failed:")):
diff --git a/src/superclaude/cli/issue_pipeline/complete.py b/src/superclaude/cli/issue_pipeline/complete.py
index 09f1bdafb..284caefa1 100644
--- a/src/superclaude/cli/issue_pipeline/complete.py
+++ b/src/superclaude/cli/issue_pipeline/complete.py
@@ -49,6 +49,8 @@ PAGE_SIZE = 100
 PAGE_CAP = 5
 
 OUTCOMES = ("succeeded", "failed", "blocked", "partial")
+# The closed stage words a result comment may be keyed by (the last stage of the chain run).
+STAGES = ("research", "spec", "plan", "implement", "debug")
 
 # The end Status of each allowed Status (owner decision of 2026-11-19: all pipelines end
 # at In review; Implement joined in issue 891). An exception is a one-line change here.
@@ -78,6 +80,7 @@ RESULT_WORDS = frozenset(
         "refused:bad_project_id",
         "refused:bad_repo",
         "refused:bad_run",
+        "refused:bad_stage",
         "refused:bad_summary",
         "refused:project_missing",
         "refused:project_ambiguous",
@@ -128,9 +131,10 @@ MOVE_MUTATION = """mutation($projectId: ID!, $itemId: ID!, $fieldId: ID!, $optio
 }"""
 
 
-def result_marker(issue: int, run_id: int) -> str:
-    """The per-run marker; it never contains the claim marker."""
-    return f"<!-- sc:issue:result issue={issue} run={run_id} -->"
+def result_marker(issue: int, run_id: int, stage: str | None = None) -> str:
+    """The per-run marker, keyed by stage when one is given; it never contains the claim marker."""
+    suffix = f" stage={stage}" if stage in STAGES else ""
+    return f"<!-- sc:issue:result issue={issue} run={run_id}{suffix} -->"
 
 
 @dataclass(frozen=True)
@@ -352,11 +356,14 @@ def complete(
     outcome: object,
     summary_path: object,
     runner: Runner,
+    stage: object = None,
 ) -> str:
     """Post the run's result comment and, for ``succeeded``, move the Status; return a closed word."""
     refused = _validate(repo, issue, project_id, run_id, outcome)
     if refused is not None:
         return refused
+    if stage is not None and stage not in STAGES:
+        return "refused:bad_stage"
     assert isinstance(repo, str) and isinstance(issue, int)
     assert isinstance(project_id, str) and isinstance(run_id, int)
     summary = _read_summary(summary_path)
@@ -366,7 +373,7 @@ def complete(
     if summary.outcome is not None and summary.outcome != outcome:
         return "refused:bad_summary"
     owner, name = repo.split("/")
-    marker = result_marker(issue, run_id)
+    marker = result_marker(issue, run_id, stage if isinstance(stage, str) else None)
     assert CLAIM_MARKER not in marker
 
     target: _Target | None = None
diff --git a/tests/issue_pipeline/test_complete.py b/tests/issue_pipeline/test_complete.py
index 4f7d439f9..082924c0f 100644
--- a/tests/issue_pipeline/test_complete.py
+++ b/tests/issue_pipeline/test_complete.py
@@ -329,6 +329,58 @@ def test_the_marker_never_contains_the_claim_marker() -> None:
     assert world.posts[0].startswith(marker)
 
 
+def test_a_stage_adds_stage_word_to_the_marker_and_no_stage_leaves_it_unchanged() -> (
+    None
+):
+    assert complete.result_marker(ISSUE, RUN) == complete.result_marker(
+        ISSUE, RUN, None
+    )
+    assert (
+        complete.result_marker(ISSUE, RUN, "plan")
+        == "<!-- sc:issue:result issue=9 run=4242 stage=plan -->"
+    )
+    for stage in complete.STAGES:
+        assert predicates.CLAIM_MARKER not in complete.result_marker(ISSUE, RUN, stage)
+
+
+def test_a_second_stage_under_one_approval_posts_its_own_comment() -> None:
+    world = World(node(status="Plan"))
+    assert call(world, "failed", stage="plan") == complete.COMMENTED
+    assert call(world, "failed", stage="implement") == complete.COMMENTED
+    assert len(world.posts) == 2
+    assert world.posts[0].startswith(complete.result_marker(ISSUE, RUN, "plan"))
+    assert world.posts[1].startswith(complete.result_marker(ISSUE, RUN, "implement"))
+    assert predicates.CLAIM_MARKER not in "".join(world.posts)
+
+
+def test_the_same_stage_twice_posts_one_comment_and_still_completes() -> None:
+    world = World(node(status="Plan"))
+    assert call(world, stage="plan") == complete.COMPLETED
+    assert call(world, stage="plan") == complete.COMPLETED
+    assert len(world.posts) == 1  # the fake keeps the Status, so a repeat moves again
+    world.nodes = [node(status="Implement")]
+    assert call(world, stage="implement") == complete.COMPLETED
+    assert call(world, stage="implement") == complete.COMPLETED
+    assert len(world.posts) == 2
+
+
+def test_a_staged_marker_and_the_plain_marker_do_not_suppress_each_other() -> None:
+    world = World()
+    call(world, "failed")
+    call(world, "failed", stage="plan")
+    call(world, "failed")
+    call(world, "failed", stage="plan")
+    assert len(world.posts) == 2
+
+
+@pytest.mark.parametrize("stage", ["Plan", "full", "", "plan ", 5, ["plan"]])
+def test_a_bad_stage_is_refused_before_any_gh_call(stage: object) -> None:
+    world = World()
+    assert call(world, stage=stage) == "refused:bad_stage"
+    assert world.argvs == []
+    assert "refused:bad_stage" in complete.RESULT_WORDS
+
+
 def test_the_comment_holds_only_the_outcome_artifacts_and_pull_request(
     tmp_path: Path,
 ) -> None:
@@ -426,3 +478,15 @@ def test_the_module_writes_only_through_the_two_gh_forms_it_names() -> None:
     post = next(a for a in writes if "POST" in a)
     assert post[:4] == ["gh", "api", "--method", "POST"]
     assert post[4] == f"repos/{REPO}/issues/{ISSUE}/comments"
+    staged = World(node(status="Plan"))
+    call(staged, stage="plan")
+    assert (
+        len(
+            [
+                a
+                for a in staged.argvs
+                if "POST" in a or any(x.startswith("query=mutation") for x in a)
+            ]
+        )
+        == 2
+    )
diff --git a/tests/issue_pipeline/test_complete_cli.py b/tests/issue_pipeline/test_complete_cli.py
index 6d1b43777..c88ee1d83 100644
--- a/tests/issue_pipeline/test_complete_cli.py
+++ b/tests/issue_pipeline/test_complete_cli.py
@@ -116,6 +116,31 @@ def test_the_summary_file_is_read_and_no_issue_text_reaches_the_output(
     assert result.output == "refused:bad_summary\n" and CANARY not in result.output
 
 
+def test_the_stage_option_keys_the_comment_and_two_stages_post_two(monkeypatch) -> None:
+    world = World(node(status="Plan"))
+    first = invoke(world, monkeypatch, "--stage", "plan")
+    second = invoke(world, monkeypatch, "--stage", "implement")
+    again = invoke(world, monkeypatch, "--stage", "plan")
+    assert [first.output, second.output, again.output] == ["completed\n"] * 3
+    assert len(world.posts) == 2
+    assert complete.result_marker(ISSUE, RUN, "plan") in world.posts[0]
+    assert complete.result_marker(ISSUE, RUN, "implement") in world.posts[1]
+
+
+def test_a_bad_stage_prints_its_refused_word_and_exits_one(monkeypatch) -> None:
+    world = World()
+    result = invoke(world, monkeypatch, "--stage", "bogus")
+    assert result.exit_code == 1 and result.output == "refused:bad_stage\n"
+    assert world.argvs == []
+
+
+def test_a_call_without_stage_keeps_the_plain_marker(monkeypatch) -> None:
+    world = World(node(status="Plan"))
+    assert invoke(world, monkeypatch).exit_code == 0
+    assert complete.result_marker(ISSUE, RUN) in world.posts[0]
+    assert "stage=" not in world.posts[0]
+
+
 def test_every_printed_word_is_a_closed_word(monkeypatch) -> None:
     for status in ("Plan", "Done"):
         out = invoke(World(node(status=status)), monkeypatch).output.strip()
@@ -131,3 +156,4 @@ def test_the_verb_is_listed_in_the_group_help() -> None:
     assert "complete" in result.output
     help_text = CliRunner().invoke(issue_pipeline_group, ["complete", "--help"]).output
     assert "coordinator only" in help_text
+    assert "--stage" in help_text

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents listed in the Q2b section below, if any.
Q2b (Grep floor): dependents of complete.complete / result_marker outside the diff: src/superclaude/cli/issue_pipeline/cli.py (in diff), tests/issue_pipeline/test_complete_cli.py (in diff), WORKER-CONTRACT.md text (Task 14). Known: tests/issue_pipeline/test_approval_record.py::test_the_watcher_record_module_is_not_edited asserts git diff HEAD of record.py is empty, so it fails on any uncommitted Task 3 edit and passes once committed; it is not a Task 10 defect.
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
