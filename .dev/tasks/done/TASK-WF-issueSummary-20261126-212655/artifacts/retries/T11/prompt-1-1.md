37f956714d33f61d16f58b34bd37cd954bd39e8c
Review one task for spec compliance.

Task brief: (Task 11 of the plan; AC ids T11.AC1, T11.AC2, ... in order of the Acceptance criteria list)
## Task 11: Add the coordinator's advance verb with the advance marker

Depends on: Task 5, Task 10

Edit `src/superclaude/cli/issue_pipeline/complete.py`: add `STAGE_MOVES`, the closed set of adjacent `(from, to)` pairs: Research to Spec, Spec to Plan, Plan to Implement, and In review to each of Research, Spec, Plan, Implement and Debug; and `advance(repo, issue, project_id, from_status, to_status, runner)`. It validates its inputs like `_validate`, refuses a pair outside `STAGE_MOVES` with `refused:bad_transition`, reads the one live Project item with the existing `_items` and `_select` and moves the Status with `MOVE_MUTATION` only when the current Status equals `from_status`; any other current Status returns `status_moved_by_person` and writes nothing. For `to_status == "Implement"` it first posts one own-login comment with the advance marker (prefix `ADVANCE_MARKER_PREFIX` from `predicates.py`, with the UTC time) through the same `gh` comment form `complete` uses, and refuses with `failed:advance_marker` and no move when that post fails. Add the closed words to `RESULT_WORDS`. Edit `src/superclaude/cli/issue_pipeline/cli.py`: a new `advance` command beside `complete` (line 226) with `--repo`, `--issue`, `--project-id`, `--from`, `--to`, printing one closed word and exiting `_EXIT_REFUSED` for `refused:` and `failed:` words. Extend `tests/issue_pipeline/test_complete.py` and `tests/issue_pipeline/test_complete_cli.py`: every allowed pair moves; Plan to Spec, Implement to Research and Debug to anything are refused; the marker is posted before the mutation and only for Implement; a failed marker post means no mutation; a person's move leaves the Status alone; zero or two live items and a missing option are refused with no write; a failed mutation returns `failed:status_move`; `test_the_module_writes_only_through_the_two_gh_forms_it_names` still passes.

Acceptance criteria:
- `superclaude issue-pipeline advance --repo IronbellyOrg/IronClaude --issue 9 --project-id PVT_x --from Plan --to Implement` against the fake runner issues one comment write, then one GraphQL mutation, and prints `advanced`; `--from Spec --to Plan` issues no comment.
- No issue text is echoed, only closed words; `tests/issue_pipeline/test_complete.py`, `test_complete_cli.py` and `tests/issue_watch/test_security_invariants.py` pass.
- `complete()` and `advance()` share the item selection code, so a change to `_select` reaches both.

Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: 37f956714d33f61d16f58b34bd37cd954bd39e8c
Diff against the start snapshot:
diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 14efaf763..d442c7722 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -266,6 +266,34 @@ def complete_command(
         raise SystemExit(_EXIT_REFUSED)
 
 
+@issue_pipeline_group.command("advance")
+@click.option("--repo", required=True, help="owner/name of the issue's repository.")
+@click.option("--issue", type=int, required=True)
+@click.option(
+    "--project-id",
+    required=True,
+    help="The Project node id (PVT_...), copied from the repo's watcher config.",
+)
+@click.option(
+    "--from", "from_status", required=True, help="The Status it must have now."
+)
+@click.option("--to", "to_status", required=True, help="The Status to move it to.")
+def advance_command(
+    repo: str, issue: int, project_id: str, from_status: str, to_status: str
+) -> None:
+    """Move the Status one allowed step, only from the expected Status (coordinator only).
+
+    Run it only under the issue's grant row. A move to Implement first posts the advance
+    marker comment; any other current Status leaves the Status alone.
+    """
+    word = complete.advance(
+        repo, issue, project_id, from_status, to_status, _make_runner()
+    )
+    click.echo(word)
+    if word.startswith(("refused:", "failed:")):
+        raise SystemExit(_EXIT_REFUSED)
+
+
 # --- stage-status: read-only -------------------------------------------------
 
 
diff --git a/src/superclaude/cli/issue_pipeline/complete.py b/src/superclaude/cli/issue_pipeline/complete.py
index 284caefa1..cb62cfe31 100644
--- a/src/superclaude/cli/issue_pipeline/complete.py
+++ b/src/superclaude/cli/issue_pipeline/complete.py
@@ -33,9 +33,11 @@ from __future__ import annotations
 import json
 import re
 from dataclasses import dataclass
+from datetime import datetime, timezone
 from pathlib import Path
 
 from superclaude.cli.issue_watch.predicates import (
+    ADVANCE_MARKER_PREFIX,
     ALLOWED_STATUSES,
     CLAIM_MARKER,
     ProjectItem,
@@ -70,11 +72,29 @@ COMMENTED = (
     "commented"  # failed, blocked or partial: comment in place, Status untouched
 )
 STATUS_MOVED_BY_PERSON = "status_moved_by_person"
+ADVANCED = "advanced"  # advance: the Status moved from the expected value to the target
+
+# The adjacent moves `advance` may make (design note section 14, Moves).
+STAGE_MOVES: frozenset[tuple[str, str]] = frozenset(
+    {
+        ("Research", "Spec"),
+        ("Spec", "Plan"),
+        ("Plan", "Implement"),
+        ("In review", "Research"),
+        ("In review", "Spec"),
+        ("In review", "Plan"),
+        ("In review", "Implement"),
+        ("In review", "Debug"),
+    }
+)
 RESULT_WORDS = frozenset(
     {
         COMPLETED,
         COMMENTED,
         STATUS_MOVED_BY_PERSON,
+        ADVANCED,
+        "refused:bad_transition",
+        "failed:advance_marker",
         "refused:bad_outcome",
         "refused:bad_issue",
         "refused:bad_project_id",
@@ -188,14 +208,21 @@ def _validate(
 ) -> str | None:
     if outcome not in OUTCOMES:
         return "refused:bad_outcome"
+    refused = _validate_target(repo, issue, project_id)
+    if refused is not None:
+        return refused
+    if type(run_id) is not int or not 0 < run_id < 10**18:
+        return "refused:bad_run"
+    return None
+
+
+def _validate_target(repo: object, issue: object, project_id: object) -> str | None:
     if not valid_issue_number(issue):
         return "refused:bad_issue"
     if not isinstance(project_id, str) or not _PROJECT_ID.fullmatch(project_id):
         return "refused:bad_project_id"
     if not isinstance(repo, str) or not _REPO.fullmatch(repo):
         return "refused:bad_repo"
-    if type(run_id) is not int or not 0 < run_id < 10**18:
-        return "refused:bad_run"
     return None
 
 
@@ -378,10 +405,9 @@ def complete(
 
     target: _Target | None = None
     if outcome == "succeeded":
-        nodes = _items(runner, owner, name, issue)
-        if nodes is None:
-            return "failed:project_read"
-        picked = _select(nodes, project_id, set(END_STATUS.values()))
+        picked = _live_target(
+            runner, owner, name, issue, project_id, set(END_STATUS.values())
+        )
         if isinstance(picked, str):
             return picked
         target = picked
@@ -416,6 +442,26 @@ def complete(
         return COMPLETED  # an earlier call already moved it
     if current not in ALLOWED_STATUSES:
         return STATUS_MOVED_BY_PERSON
+    moved = _move(runner, project_id, target, END_STATUS[current])
+    return COMPLETED if moved else "failed:status_move"
+
+
+def _live_target(
+    runner: Runner,
+    owner: str,
+    name: str,
+    issue: int,
+    project_id: str,
+    end_statuses: set[str],
+) -> _Target | str:
+    """Read the issue's Project items and pick the one live item; shared by both verbs."""
+    nodes = _items(runner, owner, name, issue)
+    if nodes is None:
+        return "failed:project_read"
+    return _select(nodes, project_id, end_statuses)
+
+
+def _move(runner: Runner, project_id: str, target: _Target, to_status: str) -> bool:
     move = _json(
         _run(
             runner,
@@ -432,8 +478,63 @@ def complete(
                 "-f",
                 f"fieldId={target.field_id}",
                 "-f",
-                f"optionId={target.options[END_STATUS[current]]}",
+                f"optionId={target.options[to_status]}",
+            ],
+        )
+    )
+    return move is not None
+
+
+def advance_marker(issue: int, to_status: str, at: datetime) -> str:
+    """The coordinator's advance comment: prefix, issue, target Status and UTC time."""
+    stamp = at.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
+    return f"{ADVANCE_MARKER_PREFIX} issue={issue} to={to_status} at={stamp} -->"
+
+
+def advance(
+    repo: object,
+    issue: object,
+    project_id: object,
+    from_status: object,
+    to_status: object,
+    runner: Runner,
+) -> str:
+    """Move the Status one allowed step, only when it still equals ``from_status``.
+
+    For a move to Implement the advance marker is posted first (the watcher reads it to
+    refuse treating the coordinator's own move as a person's); a failed post moves nothing.
+    """
+    refused = _validate_target(repo, issue, project_id)
+    if refused is not None:
+        return refused
+    if (from_status, to_status) not in STAGE_MOVES:
+        return "refused:bad_transition"
+    assert isinstance(repo, str) and isinstance(issue, int)
+    assert isinstance(project_id, str) and isinstance(to_status, str)
+    owner, name = repo.split("/")
+    picked = _live_target(runner, owner, name, issue, project_id, {to_status})
+    if isinstance(picked, str):
+        return picked
+    if picked.current != from_status:
+        return STATUS_MOVED_BY_PERSON
+    if to_status == "Implement":
+        body = advance_marker(issue, to_status, datetime.now(timezone.utc))
+        posted = _run(
+            runner,
+            [
+                "gh",
+                "api",
+                "--method",
+                "POST",
+                f"repos/{owner}/{name}/issues/{issue}/comments",
+                "-f",
+                f"body={body}",
             ],
         )
+        if posted is None:
+            return "failed:advance_marker"
+    return (
+        ADVANCED
+        if _move(runner, project_id, picked, to_status)
+        else "failed:status_move"
     )
-    return COMPLETED if move is not None else "failed:status_move"
diff --git a/tests/issue_pipeline/test_complete.py b/tests/issue_pipeline/test_complete.py
index 082924c0f..7005f5d43 100644
--- a/tests/issue_pipeline/test_complete.py
+++ b/tests/issue_pipeline/test_complete.py
@@ -490,3 +490,183 @@ def test_the_module_writes_only_through_the_two_gh_forms_it_names() -> None:
         )
         == 2
     )
+
+
+# --- advance (Task 11) ---------------------------------------------------------
+
+STATUS_NAMES = ("Research", "Spec", "Plan", "Implement", "Debug", "In review", "Done")
+ALL_OPTIONS = [{"id": f"opt-{s}", "name": s} for s in STATUS_NAMES]
+
+
+def adv(world: World, from_status: str, to_status: str, **over) -> str:
+    args = {
+        "repo": REPO,
+        "issue": ISSUE,
+        "project_id": PROJECT,
+        "from_status": from_status,
+        "to_status": to_status,
+    }
+    args.update(over)
+    return complete.advance(runner=world, **args)
+
+
+def adv_world(status: str) -> World:
+    return World(node(status=status, options=ALL_OPTIONS))
+
+
+def writes(world: World) -> list[str]:
+    """The write calls in order: `post` for a comment, `mutation` for a Status move."""
+    out = []
+    for a in world.argvs:
+        if "POST" in a:
+            out.append("post")
+        elif any(x.startswith("query=mutation") for x in a):
+            out.append("mutation")
+    return out
+
+
+ALLOWED_PAIRS = [
+    ("Research", "Spec"),
+    ("Spec", "Plan"),
+    ("Plan", "Implement"),
+    ("In review", "Research"),
+    ("In review", "Spec"),
+    ("In review", "Plan"),
+    ("In review", "Implement"),
+    ("In review", "Debug"),
+]
+
+
+def test_the_stage_moves_are_exactly_the_adjacent_pairs() -> None:
+    assert complete.STAGE_MOVES == frozenset(ALLOWED_PAIRS)
+
+
+@pytest.mark.parametrize("pair", ALLOWED_PAIRS)
+def test_every_allowed_pair_moves_the_status(pair: tuple[str, str]) -> None:
+    world = adv_world(pair[0])
+    assert adv(world, *pair) == "advanced"
+    assert len(world.mutations) == 1
+    assert f"optionId=opt-{pair[1]}" in world.mutations[0]
+
+
+@pytest.mark.parametrize(
+    "pair",
+    [
+        ("Plan", "Spec"),
+        ("Implement", "Research"),
+        ("Debug", "Research"),
+        ("Debug", "In review"),
+        ("Research", "Plan"),
+        ("Spec", "Implement"),
+        ("Done", "Research"),
+    ],
+)
+def test_a_pair_outside_the_set_is_refused_with_no_call(pair: tuple[str, str]) -> None:
+    world = adv_world(pair[0])
+    assert adv(world, *pair) == "refused:bad_transition"
+    assert world.argvs == []
+
+
+def test_the_marker_is_posted_before_the_mutation_and_only_for_implement() -> None:
+    world = adv_world("Plan")
+    assert adv(world, "Plan", "Implement") == "advanced"
+    assert writes(world) == ["post", "mutation"]
+    assert world.posts[0].startswith(
+        f"{predicates.ADVANCE_MARKER_PREFIX} issue={ISSUE} to=Implement at="
+    )
+    assert re.fullmatch(
+        r"<!-- sc:issue:advance issue=9 to=Implement at=\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ -->",
+        world.posts[0],
+    )
+    assert predicates.CLAIM_MARKER not in world.posts[0]
+    for pair in [("Spec", "Plan"), ("In review", "Debug")]:
+        other = adv_world(pair[0])
+        adv(other, *pair)
+        assert writes(other) == ["mutation"]
+
+
+def test_a_failed_marker_post_means_no_mutation() -> None:
+    world = adv_world("Plan")
+    world.fail_post = True
+    assert adv(world, "Plan", "Implement") == "failed:advance_marker"
+    assert world.mutations == []
+
+
+@pytest.mark.parametrize("current", ["Done", "Spec", "In review", None])
+def test_a_status_a_person_moved_is_left_alone_and_writes_nothing(current) -> None:
+    world = World(node(status=current, options=ALL_OPTIONS))
+    assert adv(world, "Plan", "Implement") == "status_moved_by_person"
+    assert writes(world) == []
+
+
+def test_zero_two_and_missing_option_are_refused_with_no_write() -> None:
+    zero = World(node("PVTI_o", OTHER_PROJECT, "Plan", options=ALL_OPTIONS))
+    assert adv(zero, "Plan", "Implement") == "refused:project_missing"
+    two = World(
+        node("PVTI_a", status="Plan", options=ALL_OPTIONS),
+        node("PVTI_b", status="Plan", options=ALL_OPTIONS),
+    )
+    assert adv(two, "Plan", "Implement") == "refused:project_ambiguous"
+    missing = World(node(status="Plan", options=OPTIONS))  # no Implement option
+    assert adv(missing, "Plan", "Implement") == "refused:status_option_missing"
+    for w in (zero, two, missing):
+        assert writes(w) == []
+
+
+def test_a_failed_mutation_returns_failed_status_move() -> None:
+    world = adv_world("Spec")
+    world.fail_move = True
+    assert adv(world, "Spec", "Plan") == "failed:status_move"
+
+
+def test_an_unreadable_project_is_refused_with_no_write() -> None:
+    world = adv_world("Spec")
+    world.run = lambda argv, timeout, *, cwd=None: bad()  # type: ignore[method-assign]
+    assert adv(world, "Spec", "Plan") == "failed:project_read"
+
+
+@pytest.mark.parametrize(
+    "over,word",
+    [
+        ({"issue": 0}, "refused:bad_issue"),
+        ({"project_id": "PVT_x y"}, "refused:bad_project_id"),
+        ({"repo": "SuperClaude-Org"}, "refused:bad_repo"),
+    ],
+)
+def test_advance_bad_inputs_are_refused_before_any_call(over: dict, word: str) -> None:
+    world = adv_world("Plan")
+    assert adv(world, "Plan", "Implement", **over) == word
+    assert world.argvs == []
+
+
+def test_a_non_string_status_is_a_bad_transition_before_any_call() -> None:
+    world = adv_world("Plan")
+    assert (
+        complete.advance(REPO, ISSUE, PROJECT, 5, "Implement", world)
+        == "refused:bad_transition"
+    )
+    assert world.argvs == []
+
+
+def test_advance_and_complete_share_the_item_selection(monkeypatch) -> None:
+    seen: list[str] = []
+    real = complete._select
+
+    def spy(*a, **k):
+        seen.append("select")
+        return real(*a, **k)
+
+    monkeypatch.setattr(complete, "_select", spy)
+    adv(adv_world("Spec"), "Spec", "Plan")
+    call(World(node(status="Plan")))
+    assert seen == ["select", "select"]
+
+
+def test_every_advance_word_is_a_closed_word() -> None:
+    words = {
+        adv(adv_world("Spec"), "Spec", "Plan"),
+        adv(adv_world("Done"), "Spec", "Plan"),
+        adv(adv_world("Spec"), "Plan", "Spec"),
+    }
+    assert words <= complete.RESULT_WORDS
+    assert "advanced" in complete.RESULT_WORDS
diff --git a/tests/issue_pipeline/test_complete_cli.py b/tests/issue_pipeline/test_complete_cli.py
index c88ee1d83..7e4ea0fbf 100644
--- a/tests/issue_pipeline/test_complete_cli.py
+++ b/tests/issue_pipeline/test_complete_cli.py
@@ -17,7 +17,9 @@ from tests.issue_pipeline.test_complete import (
     REPO,
     RUN,
     World,
+    adv_world,
     node,
+    writes,
 )
 
 
@@ -157,3 +159,61 @@ def test_the_verb_is_listed_in_the_group_help() -> None:
     help_text = CliRunner().invoke(issue_pipeline_group, ["complete", "--help"]).output
     assert "coordinator only" in help_text
     assert "--stage" in help_text
+
+
+# --- advance (Task 11) ---------------------------------------------------------
+
+
+def invoke_advance(world: World, monkeypatch, **over: str):
+    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world)
+    args = {
+        "--repo": REPO,
+        "--issue": str(ISSUE),
+        "--project-id": PROJECT,
+        "--from": "Plan",
+        "--to": "Implement",
+    }
+    args.update(over)
+    argv = ["advance", *(x for kv in args.items() for x in kv)]
+    return CliRunner().invoke(issue_pipeline_group, argv)
+
+
+def test_advance_to_implement_posts_one_comment_then_one_mutation(monkeypatch) -> None:
+    world = adv_world("Plan")
+    result = invoke_advance(world, monkeypatch)
+    assert result.exit_code == 0 and result.output == "advanced\n"
+    assert writes(world) == ["post", "mutation"]
+
+
+def test_advance_spec_to_plan_posts_no_comment(monkeypatch) -> None:
+    world = adv_world("Spec")
+    result = invoke_advance(world, monkeypatch, **{"--from": "Spec", "--to": "Plan"})
+    assert result.exit_code == 0 and result.output == "advanced\n"
+    assert writes(world) == ["mutation"]
+
+
+def test_advance_refusals_exit_one_and_a_person_move_exits_zero(monkeypatch) -> None:
+    world = adv_world("Plan")
+    result = invoke_advance(world, monkeypatch, **{"--from": "Plan", "--to": "Spec"})
+    assert result.exit_code == 1 and result.output == "refused:bad_transition\n"
+    assert world.argvs == []
+    moved = invoke_advance(adv_world("Done"), monkeypatch)
+    assert moved.exit_code == 0 and moved.output == "status_moved_by_person\n"
+    failing = adv_world("Plan")
+    failing.fail_post = True
+    result = invoke_advance(failing, monkeypatch)
+    assert result.exit_code == 1 and result.output == "failed:advance_marker\n"
+
+
+def test_advance_echoes_no_issue_text(monkeypatch) -> None:
+    world = adv_world("Plan")
+    world.other_comment("someone", f"{CANARY} hostile")
+    result = invoke_advance(world, monkeypatch)
+    assert CANARY not in result.output
+    assert result.output.strip() in complete.RESULT_WORDS
+
+
+def test_advance_is_listed_in_the_group_help() -> None:
+    assert "advance" in CliRunner().invoke(issue_pipeline_group, ["--help"]).output
+    help_text = CliRunner().invoke(issue_pipeline_group, ["advance", "--help"]).output
+    assert "--from" in help_text and "--to" in help_text

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents listed in the Q2b section below, if any.
Q2b (Grep floor): dependents of complete._validate/_items/_select outside the diff: none outside src/superclaude/cli/issue_pipeline/{complete,cli}.py. Known: test_approval_record.py::test_the_watcher_record_module_is_not_edited fails only on uncommitted record.py edits (Task 3), not a Task 11 defect. Implementer split _validate into _validate_target to keep the refusal order.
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
