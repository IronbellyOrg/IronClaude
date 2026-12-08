e0849cc26453f3bb602825de601de8b887f85b83
Review one task for spec compliance.

Task brief: ## Task 2: Add the Project Status change read to the GitHub reader

In `src/superclaude/cli/issue_watch/predicates.py` add the frozen dataclass `StatusEvent` beside `LabelEvent` with the fields `created_at: datetime`, `status: str`, `previous_status: str`, `automated: bool`, `actor_id: int` (0 when the actor has no `databaseId`), `actor_type: str | None`, `actor_login: str | None` and `project_id: str | None`.

In `src/superclaude/cli/issue_watch/github.py`, beside `APPROVAL_EVENTS_QUERY`, add the constant `STATUS_EVENTS_QUERY`: the same variables as the other issue queries (`$owner: String!`, `$name: String!`, `$number: Int!`, `$after: String`), `repository(owner: $owner, name: $name)`, `issue(number: $number)`, `timelineItems(first: 100, after: $after, itemTypes: [PROJECT_V2_ITEM_STATUS_CHANGED_EVENT])`, and for `... on ProjectV2ItemStatusChangedEvent` the fields `__typename` (the event-level one, as `APPROVAL_EVENTS_QUERY` requests it; `_status_event` reads it for its type check; M-01) `createdAt previousStatus status wasAutomated actor { __typename login ... on User { databaseId } } project { id }` plus `pageInfo { hasNextPage endCursor }`. Add `argv_status_events(n, after=None, repo=REPO)` (the `_argv_graphql` form of `argv_approval_events`), the node parser `_status_event(node)` (a non-ProjectV2ItemStatusChangedEvent node, a missing key or a wrong type raises `_Malformed`; a null actor gives `actor_id` 0; a null project gives `project_id` None), and `status_events(runner, budget, n, timeout_for, *, reserved=False, repo=REPO)`, which pages through `_graphql_read` exactly as `approval_events` does and returns a `Read` of `StatusEvent` tuples, every failure being `events_unreadable`.

Add tests to `tests/issue_watch/test_github.py` next to the `approval_events` tests: the argv shape and the repo check (extend the argv-kind table near the `"approval_events": github.argv_approval_events(42, None, repo)` entry), a page of mixed events, paging with a cursor, a malformed node, a missing key, a wrong `wasAutomated` type, a repeated cursor and a failed call, each failing closed with `events_unreadable` and never an empty tuple. Add the new query to the three lists of `tests/issue_watch/test_security_invariants.py`: the `_QUERIES` tuple, the expected-argv builder that loops over cursors with `argv_approval_events`, and the parametrized `test_the_graphql_constants_take_the_repository_as_variables_and_only_read` names.

Acceptance criteria:
- `github.STATUS_EVENTS_QUERY`, `github.argv_status_events` and `github.status_events` exist; the query contains no mutation, no literal repository and exactly the two `String!` variables the security test counts.
- A reply with a User actor gives a `StatusEvent` with its `databaseId`; a Bot actor gives `actor_id` 0 and `actor_type` `Bot`; a null actor gives `actor_id` 0 and no type; a malformed, incomplete or failed read returns `events_unreadable` and never an empty tuple.
- `tests/issue_watch/test_github.py` and `tests/issue_watch/test_security_invariants.py` pass, including the three lists that now name the new query.

AC ids:
T2.AC1: `github.STATUS_EVENTS_QUERY`, `github.argv_status_events` and `github.status_events` exist; the query contains no mutation, no literal repository and exactly the two `String!` variables the security test counts.
T2.AC2: A reply with a User actor gives a `StatusEvent` with its `databaseId`; a Bot actor gives `actor_id` 0 and `actor_type` `Bot`; a null actor gives `actor_id` 0 and no type; a malformed, incomplete or failed read returns `events_unreadable` and never an empty tuple.
T2.AC3: `tests/issue_watch/test_github.py` and `tests/issue_watch/test_security_invariants.py` pass, including the three lists that now name the new query.
Global constraints: ## Constraints

- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Scope of the actor rule is the re-arm path of `cycle._rearm` only: a first claim at Implement and the other four Statuses (Research, Spec, Plan, Debug) keep their current behaviour, and the design note states that limit.
- The approval, assignment, label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`), the ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py`, the advance-marker rule (`predicates.advance_marker_newer`, `implement_coordinator_move`), the `_launch` ordering, the day cap and the origin check are not changed.
- The watcher and the coordinator share one `gh` login, so the coordinator's own moves are told apart by the advance marker, never by the actor of the Status change.
- The new GraphQL read is read only: the query holds no mutation, takes the repository as the two variables `$owner` and `$name`, and `tests/issue_watch/test_security_invariants.py` still shows `complete.py` and `repo_init.py` as the only GitHub writers.
- Automated checks use fake `gh` and Orca runners (the `gh_world` fixture of `tests/issue_watch/conftest.py`); no live issue or Project is touched.
- Focused suites that must pass: `tests/issue_watch`, `tests/issue_pipeline`, `tests/skills/test_worker_contract.py` and `tests/commands/test_issue_command.py`; `make lint` and `make verify-sync` pass.
Start sha: e0849cc26453f3bb602825de601de8b887f85b83
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/github.py b/src/superclaude/cli/issue_watch/github.py
index 5f5b24f7b..ad6b3c3d7 100644
--- a/src/superclaude/cli/issue_watch/github.py
+++ b/src/superclaude/cli/issue_watch/github.py
@@ -33,6 +33,7 @@ from .predicates import (
     Login,
     MarkerEvidence,
     ProjectItem,
+    StatusEvent,
     parse_utc,
     valid_issue_number,
 )
@@ -160,6 +161,32 @@ APPROVAL_EVENTS_QUERY = """query($owner: String!, $name: String!, $number: Int!,
 }"""
 """G8: the issue's issue-field events, who set a field and when (R35)."""
 
+STATUS_EVENTS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
+  repository(owner: $owner, name: $name) {
+    issue(number: $number) {
+      timelineItems(first: 100, after: $after, itemTypes: [PROJECT_V2_ITEM_STATUS_CHANGED_EVENT]) {
+        nodes {
+          __typename
+          ... on ProjectV2ItemStatusChangedEvent {
+            createdAt
+            previousStatus
+            status
+            wasAutomated
+            actor { __typename login ... on User { databaseId } }
+            project { id }
+          }
+        }
+        pageInfo { hasNextPage endCursor }
+      }
+    }
+  }
+}"""
+"""G9: the issue's Project Status changes, who moved the Status and when (issue 891).
+
+The event-level ``__typename`` is what ``_status_event`` reads for its type check,
+as ``APPROVAL_EVENTS_QUERY`` does for its events.
+"""
+
 # --- argv builders (design 8.1, G1 to G7) -----------------------------------
 # Every REST path call carries --method GET (gh defaults to POST once parameters
 # are added); the GraphQL calls are POST and carry no --method (DF-28).
@@ -354,6 +381,11 @@ def argv_approval_events(
     return _argv_graphql(APPROVAL_EVENTS_QUERY, n, after, repo)
 
 
+def argv_status_events(n: int, after: str | None = None, repo: str = REPO) -> list[str]:
+    """G9: one page of the issue's Project Status change events (issue 891)."""
+    return _argv_graphql(STATUS_EVENTS_QUERY, n, after, repo)
+
+
 def argv_reread(n: int, repo: str = REPO) -> list[str]:
     """G7: re-read the issue's number, state, labels and assignees (FR-011)."""
     return [
@@ -927,6 +959,38 @@ def _field_event(node: object) -> LabelEvent | None:
     )
 
 
+def _status_event(node: object) -> StatusEvent:
+    """One G9 node as a ``StatusEvent``; any other node, key or type is malformed.
+
+    A null actor, or an actor without ``databaseId`` (a bot), gives ``actor_id``
+    0, which is never an approver; a null project gives ``project_id`` None. A
+    null ``previousStatus`` (the first Status the item ever had) reads as "".
+    """
+    d = _obj(node)
+    _check(_text(d.get("__typename")) == "ProjectV2ItemStatusChangedEvent")
+    created = _time(d.get("createdAt"))
+    for key in ("previousStatus", "status", "wasAutomated", "actor", "project"):
+        _check(key in d)
+    _check(type(d["wasAutomated"]) is bool)
+    actor_id, login, actor_type = 0, None, None
+    if d["actor"] is not None:
+        a = _obj(d["actor"])
+        login, actor_type = _text(a.get("login")), _text(a.get("__typename"))
+        db = a.get("databaseId")
+        actor_id = _pos_int(db) if db is not None else 0
+    project_id = None if d["project"] is None else _text(_obj(d["project"]).get("id"))
+    return StatusEvent(
+        created_at=created,
+        status=_text(d["status"]),
+        previous_status=_opt_text(d["previousStatus"]) or "",
+        automated=d["wasAutomated"],
+        actor_id=actor_id,
+        actor_type=actor_type,
+        actor_login=login,
+        project_id=project_id,
+    )
+
+
 def _single_select(value: object) -> str | None:
     """Name of one single-select value; an absent value (null) has no name."""
     if value is None:
@@ -1162,6 +1226,33 @@ def approval_events(
     return Read(tuple(e for e in out[1] if e is not None))
 
 
+def status_events(
+    runner: Runner,
+    budget: CallBudget,
+    n: int,
+    timeout_for: Callable[[], float | None],
+    *,
+    reserved: bool = False,
+    repo: str = REPO,
+) -> Read:
+    """G9: a tuple of ``StatusEvent``, the issue's Project Status changes (issue 891).
+
+    Every failure is ``events_unreadable``, never an empty tuple.
+    """
+    out = _graphql_read(
+        runner,
+        budget,
+        timeout_for,
+        lambda after: argv_status_events(n, after, repo),
+        "timelineItems",
+        lambda issue: None,
+        _status_event,
+        "events_unreadable",
+        reserved,
+    )
+    return out if isinstance(out, Read) else Read(out[1])
+
+
 def reread(
     runner: Runner,
     budget: CallBudget,
diff --git a/src/superclaude/cli/issue_watch/predicates.py b/src/superclaude/cli/issue_watch/predicates.py
index b2fe749bd..8f50db359 100644
--- a/src/superclaude/cli/issue_watch/predicates.py
+++ b/src/superclaude/cli/issue_watch/predicates.py
@@ -110,6 +110,24 @@ class LabelEvent:
     created_at: datetime
 
 
+@dataclass(frozen=True)
+class StatusEvent:
+    """One Project Status change of an issue (``ProjectV2ItemStatusChangedEvent``).
+
+    ``actor_id`` is 0 when the actor has no ``databaseId`` (a bot or a deleted
+    account); ``project_id`` is None when the event names no Project.
+    """
+
+    created_at: datetime
+    status: str
+    previous_status: str
+    automated: bool
+    actor_id: int
+    actor_type: str | None
+    actor_login: str | None
+    project_id: str | None
+
+
 @dataclass(frozen=True)
 class IssueSnapshot:
     """Issue state, labels and assignees from the pre-launch re-read."""
diff --git a/tests/issue_watch/test_github.py b/tests/issue_watch/test_github.py
index 5c96bfafc..8d84ece8a 100644
--- a/tests/issue_watch/test_github.py
+++ b/tests/issue_watch/test_github.py
@@ -27,6 +27,7 @@ from superclaude.cli.issue_watch.predicates import (
     Login,
     MarkerEvidence,
     ProjectItem,
+    StatusEvent,
     advance_marker_newer,
     approval_of,
 )
@@ -301,6 +302,7 @@ def _every_argv_for(repo: str) -> dict[str, list[str]]:
         "edits": github.argv_edits(42, None, repo),
         "project_items": github.argv_project_items(42, None, repo),
         "approval_events": github.argv_approval_events(42, None, repo),
+        "status_events": github.argv_status_events(42, None, repo),
         "reread": github.argv_reread(42, repo),
     }
 
@@ -310,7 +312,7 @@ def test_every_argv_carries_the_passed_repo_and_not_the_default() -> None:
     for kind, argv in _every_argv_for(OTHER).items():
         joined = "\n".join(argv)
         assert "IronbellyOrg" not in joined and "IronClaude" not in joined, kind
-        if kind in ("edits", "project_items", "approval_events"):
+        if kind in ("edits", "project_items", "approval_events", "status_events"):
             assert f"owner={owner}" in argv and f"name={name}" in argv, kind
         else:
             assert OTHER in joined, kind
@@ -335,6 +337,7 @@ def test_a_repo_that_is_not_owner_slash_name_is_refused_before_any_call(
         lambda: github.argv_edits(42, None, bad),
         lambda: github.argv_project_items(42, None, bad),
         lambda: github.argv_approval_events(42, None, bad),
+        lambda: github.argv_status_events(42, None, bad),
         lambda: github.argv_reread(42, bad),
     ):
         with pytest.raises(ValueError):
@@ -1748,6 +1751,143 @@ def test_approval_events_read_the_recorded_shape_fixture__r35(fake_runner):
     assert [(e.event, e.actor_id) for e in got.value] == [("labeled", 7361222)]
 
 
+# --- G9: the Project Status change events (issue 891) --------------------------
+
+
+def status_node(**over: object) -> dict:
+    """One G9 node; the shape was read from a live issue on 2026-11-30."""
+    node: dict = {
+        "__typename": "ProjectV2ItemStatusChangedEvent",
+        "createdAt": STAMP,
+        "previousStatus": "In review",
+        "status": "Implement",
+        "wasAutomated": False,
+        "actor": {"__typename": "User", "login": "ironbelly", "databaseId": 7361222},
+        "project": {"id": "PVT_test_project_0001"},
+    }
+    node.update(over)
+    return node
+
+
+def status_page(nodes: list, more: bool = False, cursor: object = None):
+    return gql("timelineItems", nodes, more, cursor)
+
+
+def read_status_events(fake_runner, replies: list):
+    runner = fake_runner(cursor_script(github.argv_status_events, replies))
+    return github.status_events(runner, github.CallBudget(), 42, timeout)
+
+
+def test_status_events_argv_is_the_graphql_form_with_the_repo_variables__i891() -> None:
+    argv = github.argv_status_events(42)
+    assert argv == github._argv_graphql(github.STATUS_EVENTS_QUERY, 42, None)
+    assert argv[:3] == ["gh", "api", "graphql"]
+    assert f"query={github.STATUS_EVENTS_QUERY}" in argv
+    assert all(
+        v in argv for v in ("owner=IronbellyOrg", "name=IronClaude", "number=42")
+    )
+    assert "PROJECT_V2_ITEM_STATUS_CHANGED_EVENT" in github.STATUS_EVENTS_QUERY
+    # the event-level __typename is what the parser's type check reads (M-01)
+    assert "nodes {\n          __typename" in github.STATUS_EVENTS_QUERY
+    assert github.argv_status_events(42, "Y3Vyc29yOjE=") != argv
+
+
+def test_status_events_a_user_actor_keeps_its_database_id__i891(fake_runner):
+    got = read_status_events(fake_runner, [status_page([status_node()])])
+    assert (got.reason, got.kind) == (None, "ok")
+    (event,) = got.value
+    assert event == StatusEvent(
+        created_at=STAMPED,
+        status="Implement",
+        previous_status="In review",
+        automated=False,
+        actor_id=7361222,
+        actor_type="User",
+        actor_login="ironbelly",
+        project_id="PVT_test_project_0001",
+    )
+
+
+def test_status_events_bot_null_actor_null_project_and_null_previous__i891(
+    fake_runner,
+):
+    nodes = [
+        status_node(actor={"__typename": "Bot", "login": "github-project-automation"}),
+        status_node(actor=None),
+        status_node(project=None, previousStatus=None, wasAutomated=True),
+    ]
+    got = read_status_events(fake_runner, [status_page(nodes)])
+    bot, deleted, odd = got.value
+    assert (bot.actor_id, bot.actor_type, bot.actor_login) == (
+        0,
+        "Bot",
+        "github-project-automation",
+    )
+    assert (deleted.actor_id, deleted.actor_type, deleted.actor_login) == (
+        0,
+        None,
+        None,
+    )
+    assert (odd.project_id, odd.previous_status, odd.automated) == (None, "", True)
+
+
+def test_status_events_page_through_a_cursor__i891(fake_runner):
+    replies = [
+        status_page([status_node(status="Plan")], True, "c1"),
+        status_page([status_node(status="Implement")]),
+    ]
+    got = read_status_events(fake_runner, replies)
+    assert [e.status for e in got.value] == ["Plan", "Implement"]
+
+
+@pytest.mark.parametrize(
+    "over",
+    [
+        {"createdAt": None},
+        {"createdAt": "x"},
+        {"__typename": "Surprise"},
+        {"__typename": None},
+        {"wasAutomated": "false"},
+        {"wasAutomated": None},
+        {"status": None},
+        {"actor": 5},
+        {"actor": {"__typename": "User", "login": "x", "databaseId": True}},
+        {"actor": {"__typename": "User", "login": "x", "databaseId": 0}},
+        {"project": 5},
+        {"project": {"id": None}},
+    ],
+)
+def test_status_events_malformed_node_is_unreadable__i891(fake_runner, over):
+    got = read_status_events(fake_runner, [status_page([status_node(**over)])])
+    assert (got.value, got.reason) == (None, "events_unreadable")
+
+
+@pytest.mark.parametrize(
+    "key", ["createdAt", "previousStatus", "status", "wasAutomated", "actor", "project"]
+)
+def test_status_events_missing_key_is_unreadable__i891(fake_runner, key):
+    node = status_node()
+    del node[key]
+    got = read_status_events(fake_runner, [status_page([node])])
+    assert (got.value, got.reason) == (None, "events_unreadable")
+
+
+def test_status_events_repeated_end_cursor_is_incomplete__i891(fake_runner):
+    replies = [
+        status_page([status_node()], True, "c1"),
+        status_page([status_node()], True, "c1"),
+    ]
+    got = read_status_events(fake_runner, replies)
+    assert (got.value, got.reason) == (None, "events_unreadable")
+
+
+def test_status_events_failed_call_is_not_an_empty_tuple__i891(fake_runner) -> None:
+    argv = tuple(github.argv_status_events(42))
+    runner = fake_runner({argv: result(returncode=1, stderr="boom", argv=argv)})
+    got = github.status_events(runner, github.CallBudget(), 42, timeout)
+    assert got.value is None and got.reason == "events_unreadable"
+
+
 def test_reread_projection_shows_an_approved_yes_field_as_the_pseudo_label__r35():
     """REREAD_JQ turns ``Approved`` = ``Yes`` into the pseudo label (jq is not run here)."""
     assert '"issue-field:Approved"' in github.REREAD_JQ
diff --git a/tests/issue_watch/test_security_invariants.py b/tests/issue_watch/test_security_invariants.py
index cb7347120..5c5c05ea9 100644
--- a/tests/issue_watch/test_security_invariants.py
+++ b/tests/issue_watch/test_security_invariants.py
@@ -84,6 +84,7 @@ _QUERIES = (
     "query=" + github.EDITS_QUERY,
     "query=" + github.PROJECT_ITEMS_QUERY,
     "query=" + github.APPROVAL_EVENTS_QUERY,
+    "query=" + github.STATUS_EVENTS_QUERY,
 )
 _T_MARK = T_APPROVED + timedelta(minutes=1)  # a claim marker after the approval
 
@@ -758,6 +759,7 @@ def test_every_argv_builder_of_the_package_gives_an_allowed_form(tmp_path):
             expected.append((github.argv_edits(n, cursor), "graphql"))
             expected.append((github.argv_project_items(n, cursor), "graphql"))
             expected.append((github.argv_approval_events(n, cursor), "graphql"))
+            expected.append((github.argv_status_events(n, cursor), "graphql"))
         expected.append(
             (
                 launch_argv(ORCA_PATH, worktree, build_claim_prompt(n, "Plan", "Full")),
@@ -945,7 +947,13 @@ def test_no_string_constant_of_github_py_contains_mutation():
 
 
 @pytest.mark.parametrize(
-    "name", ["EDITS_QUERY", "PROJECT_ITEMS_QUERY", "APPROVAL_EVENTS_QUERY"]
+    "name",
+    [
+        "EDITS_QUERY",
+        "PROJECT_ITEMS_QUERY",
+        "APPROVAL_EVENTS_QUERY",
+        "STATUS_EVENTS_QUERY",
+    ],
 )
 def test_the_graphql_constants_take_the_repository_as_variables_and_only_read(name):
     query = getattr(github, name)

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
