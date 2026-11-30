da5e2a8b88e10cdd6fa51d463b82ee88273f67fd
Review one task for spec compliance.

Task brief: ## Task 4: Serve Status change events from the fake GitHub world

Depends on: Task 2

In `tests/issue_watch/conftest.py`, extend `GhWorld`: add the spec key `status_events` to the key tuple that `_check_keys` validates (next to `advance_markers`), default it to None in `issue()`, describe it in the class docstring, register `script[tuple(github.argv_status_events(n, None, repo))] = self._served("status_events", n, lambda argv: self._status_events_reply(argv, n))` beside the `approval_events` registration, and add `_status_events_reply(argv, n)` building the GraphQL reply (`data.repository.issue.timelineItems.nodes` with `__typename` `ProjectV2ItemStatusChangedEvent`, `createdAt`, `previousStatus`, `status`, `wasAutomated`, `actor` with `__typename`, `login` and `databaseId`, `project.id`, and a `pageInfo` of `hasNextPage` false). With the spec value None the world serves one authorized event: status `Implement`, previous status `In review`, `wasAutomated` false, actor a User with `APPROVER_ID` and the world's login, the configured `project_id`, created one second before `CYCLE_NOW`. A spec list of dicts replaces it (keys `status`, `previous_status`, `actor_id`, `actor_type`, `actor_login`, `automated`, `project_id`, `created_at`), and `world.fail("status_events", ...)` injects a failure like the other served reads.

In `tests/issue_watch/test_cycle.py`, add the name `status:<n>` for `github.argv_status_events(n)` to the `_trace` helper's argv-name map (the block that names `approval:<n>`), so call-order assertions can see the new read.

Acceptance criteria:
- A world built with `gh_world` serves the default authorized move for any issue and a spec list for a test that sets `status_events`; an unscripted status read is still reported through `world.runner.unexpected`.
- `world.fail("status_events", "timeout", n=9)` makes the read fail like the other served reads.
- `uv run pytest tests/issue_watch -q` passes with no cycle change yet, because nothing reads the new events.

AC ids:
T4.AC1: A world built with `gh_world` serves the default authorized move for any issue and a spec list for a test that sets `status_events`; an unscripted status read is still reported through `world.runner.unexpected`.
T4.AC2: `world.fail("status_events", "timeout", n=9)` makes the read fail like the other served reads.
T4.AC3: `uv run pytest tests/issue_watch -q` passes with no cycle change yet, because nothing reads the new events.
Global constraints: ## Constraints

- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Scope of the actor rule is the re-arm path of `cycle._rearm` only: a first claim at Implement and the other four Statuses (Research, Spec, Plan, Debug) keep their current behaviour, and the design note states that limit.
- The approval, assignment, label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`), the ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py`, the advance-marker rule (`predicates.advance_marker_newer`, `implement_coordinator_move`), the `_launch` ordering, the day cap and the origin check are not changed.
- The watcher and the coordinator share one `gh` login, so the coordinator's own moves are told apart by the advance marker, never by the actor of the Status change.
- The new GraphQL read is read only: the query holds no mutation, takes the repository as the two variables `$owner` and `$name`, and `tests/issue_watch/test_security_invariants.py` still shows `complete.py` and `repo_init.py` as the only GitHub writers.
- Automated checks use fake `gh` and Orca runners (the `gh_world` fixture of `tests/issue_watch/conftest.py`); no live issue or Project is touched.
- Focused suites that must pass: `tests/issue_watch`, `tests/issue_pipeline`, `tests/skills/test_worker_contract.py` and `tests/commands/test_issue_command.py`; `make lint` and `make verify-sync` pass.
Start sha: da5e2a8b88e10cdd6fa51d463b82ee88273f67fd
Diff against the start snapshot: diff --git a/tests/issue_watch/conftest.py b/tests/issue_watch/conftest.py
index 1fd56fcfb..0095c13b5 100644
--- a/tests/issue_watch/conftest.py
+++ b/tests/issue_watch/conftest.py
@@ -518,6 +518,7 @@ _ISSUE_KEYS = frozenset(
         "events",
         "markers",
         "advance_markers",
+        "status_events",
         "edits",
         "items",
         "reread",
@@ -547,6 +548,14 @@ class GhWorld:
     - ``markers``: G4 items from ``marker_comment`` (default none);
     - ``advance_markers``: the G4 read of the advance marker (default none), the
       same items; the ``advance`` call fails like ``comments``;
+    - ``status_events``: the G9 Project Status changes (issue 891). Default one
+      authorized move: status ``Implement`` from ``In review``, not automated, by a
+      User with ``APPROVER_ID`` and the world's login, in the configured project,
+      one second before ``CYCLE_NOW``. A list of dicts replaces it (keys
+      ``status``, ``previous_status``, ``actor_id``, ``actor_type`` (None serves a
+      null actor), ``actor_login``, ``automated``, ``project_id``,
+      ``created_at``; any key left out takes the default). The call is
+      ``status_events``;
     - ``edits``: ``created_at``, ``edited_at`` and ``comments`` (list of
       ``{id, author, created_at, edited_at}``); default the fixture as it is;
     - ``items``: Project items (list of ``{project_id, status, archived}``);
@@ -559,8 +568,8 @@ class GhWorld:
 
     ``fail(call, how)`` makes a call fail and ``on(call, fn)`` runs ``fn`` when
     it is made. ``call`` is ``user``, ``discover``, ``origin``, ``probe``,
-    ``events``, ``comments``, ``edits``, ``items`` or ``reread``; the last five
-    take an issue number or None for every issue.
+    ``events``, ``comments``, ``edits``, ``items``, ``status_events`` or
+    ``reread``; the last six take an issue number or None for every issue.
     """
 
     def __init__(
@@ -617,6 +626,7 @@ class GhWorld:
             "events": None,
             "markers": [],
             "advance_markers": [],
+            "status_events": None,
             "edits": None,
             "items": None,
             "reread": None,
@@ -761,6 +771,9 @@ class GhWorld:
         script[tuple(github.argv_approval_events(n, None, repo))] = self._served(
             "approval_events", n, lambda argv: self._approval_reply(argv, n)
         )
+        script[tuple(github.argv_status_events(n, None, repo))] = self._served(
+            "status_events", n, lambda argv: self._status_events_reply(argv, n)
+        )
         script[tuple(github.argv_edits(n, None, repo))] = self._served(
             "edits", n, lambda argv: self._ok(argv, self._edits_payload(n))
         )
@@ -902,6 +915,49 @@ class GhWorld:
         }
         return self._ok(argv, payload)
 
+    def _status_events_reply(self, argv: tuple[str, ...], n: int) -> CommandResult:
+        """The GraphQL Status changes G9: the default is one authorized approver move."""
+        specs = self.issues[n]["status_events"]
+        if specs is None:
+            specs = [{}]
+        nodes: list[dict] = []
+        for s in specs:
+            actor_type = s.get("actor_type", "User")
+            actor = None
+            if actor_type is not None:
+                actor = {
+                    "__typename": actor_type,
+                    "login": s.get("actor_login", self.login),
+                }
+                if actor_type == "User":
+                    actor["databaseId"] = s.get("actor_id", APPROVER_ID)
+            nodes.append(
+                {
+                    "__typename": "ProjectV2ItemStatusChangedEvent",
+                    "createdAt": _stamp(
+                        s.get("created_at", CYCLE_NOW - timedelta(seconds=1))
+                    ),
+                    "previousStatus": s.get("previous_status", "In review"),
+                    "status": s.get("status", "Implement"),
+                    "wasAutomated": s.get("automated", False),
+                    "actor": actor,
+                    "project": {"id": s.get("project_id", self.config.project_id)},
+                }
+            )
+        payload = {
+            "data": {
+                "repository": {
+                    "issue": {
+                        "timelineItems": {
+                            "nodes": nodes,
+                            "pageInfo": {"hasNextPage": False, "endCursor": None},
+                        }
+                    }
+                }
+            }
+        }
+        return self._ok(argv, payload)
+
     def _comments_reply(
         self, argv: tuple[str, ...], n: int, page: int
     ) -> CommandResult:
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 7f0206c95..ad3562ecc 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -2413,6 +2413,7 @@ def _trace(world) -> list[str]:
                 )
             ] = f"advance:{n}"
         names[tuple(github.argv_approval_events(n))] = f"approval:{n}"
+        names[tuple(github.argv_status_events(n))] = f"status:{n}"
         names[tuple(github.argv_edits(n))] = f"edits:{n}"
         names[tuple(github.argv_project_items(n))] = f"items:{n}"
         names[tuple(github.argv_reread(n))] = f"reread:{n}"
@@ -2439,7 +2440,7 @@ def _approval_calls(world) -> int:
     return sum(
         1
         for argv, _ in world.runner.calls
-        if argv[0] == "gh" and any("timelineItems" in a for a in argv)
+        if argv[0] == "gh" and f"query={github.APPROVAL_EVENTS_QUERY}" in argv
     )
 
 
@@ -5455,6 +5456,54 @@ def _untouched(tmp_state, seeded, before):
     return after
 
 
+def test_gh_world_serves_the_default_authorized_status_move_a_spec_list_and_a_failure__i891(
+    gh_world,
+):
+    """T4 of the 891 follow-up: the fake world's Status events read."""
+    world = _world(gh_world)
+
+    def read():
+        return github.status_events(world.runner, github.CallBudget(), 9, lambda: 10.0)
+
+    (move,) = read().value
+    assert (move.status, move.previous_status, move.automated) == (
+        "Implement",
+        "In review",
+        False,
+    )
+    assert (move.actor_id, move.actor_type, move.actor_login) == (
+        APPROVER_ID,
+        "User",
+        world.login,
+    )
+    assert move.project_id == world.config.project_id
+    assert move.created_at == CYCLE_NOW - timedelta(seconds=1)
+
+    world.update(
+        9,
+        status_events=[
+            {"status": "Plan", "actor_type": "Bot", "automated": True},
+            {"actor_type": None},
+        ],
+    )
+    bot, ghost = read().value
+    assert (bot.status, bot.actor_id, bot.actor_type, bot.automated) == (
+        "Plan",
+        0,
+        "Bot",
+        True,
+    )
+    assert (ghost.actor_id, ghost.actor_type) == (0, None)
+
+    world.update(9, status_events=[])
+    assert read().value == ()
+
+    world.fail("status_events", "timeout", n=9)
+    failed = read()
+    assert (failed.value, failed.reason) == (None, "events_unreadable")
+    assert world.runner.unexpected == []
+
+
 # -- B1, B2, B3: the launch from each source Status ---------------------------
 
 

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
