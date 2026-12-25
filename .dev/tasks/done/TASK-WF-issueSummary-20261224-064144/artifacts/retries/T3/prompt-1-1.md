25b7386a8ef6d6fbc112e469aaf8382a854a42d2
Review one task for spec compliance.

Task brief: ## Task 3: Route proven screen and Orca questions

Depends on: Task 2

In `src/superclaude/cli/asks/decision_decide.py`, `_rule` gives `not_dispatch` unless the kind is `dispatch` or `marker` and `facts["dispatch"]` is set; add the token `person_typed` to `ROUTE_TOKENS` right after `not_dispatch` and give it when `facts["person_typed"]` is true, and add the token `no_terminal` right after `disagrees`, given when `facts["released"]` is true: a released worker's answer passes every check and still cannot be delivered. In `src/superclaude/cli/asks/decide_commands.py`, `route_command` takes `dispatch`, `person_typed` and `released` from the Task 2 proof (called only for open `dispatch` and `marker` rows), no longer from the ledger row. Its output adds `delivery` (`reply` for a dispatch row, `type` for a marker row, null when the route is not `answer`); `reply_text` is printed only for `delivery` `reply`. Update the rule table of the section "Routing a Decide result" in `docs/reference/decision-ledger.md`, which a test keeps equal to the code.

Covers: REQ-1685001, REQ-1685002, REQ-1685004

Acceptance criteria:
T3.AC1: A marker question of a worker started by this coordinator reaches the category check; one from the owner's own session, another project or an unknown session still gives `not_dispatch`, and tests in `tests/asks/test_decision_decide_route.py` and `tests/asks/test_decision_decide_commands.py` cover each.
T3.AC2: Without `--live`, no route is ever `answer`, for marker and dispatch rows alike.
T3.AC3: A dispatch row whose stored `dispatch` is empty is accepted when the proof holds, and a row with a stored id but no proof gives `not_dispatch`.
T3.AC4: The category, quality, reserved-action, pick and confidence checks give the same tokens as before for a proven row; `test_the_checks_run_in_the_documented_order` includes `person_typed` and `no_terminal`, and a released worker never gets the route `answer`.
T3.AC5: `tests/asks/test_decision_decide_docs.py` pins the new token count and passes; in `tests/asks/test_decision_decide_route.py` the seventeen-token list (lines 98-117), the marker case (lines 128-130) and the live marker escalation (lines 335-339) change with the rule (B2); the other `route` tests and `tests/asks/test_decision_shadow.py` pass with the proof stubbed where they call the command, in the commands file also lines 462-489 and 527-544 (B3).
T3.AC6: The seven saved requests under `.dev/decide/20261223T0621*` of the Coordinator checkout are rerun with this code, `route <ask id> --run-dir <folder> --dry-run`, with the seven output lines saved in ./artifacts/t3-rerun.log. Each question whose session holds a dispatch preamble of a Dispatch in the current Run gives a reason later than `not_dispatch`, a released or retired worker included. Run `20261223T062122Z-q-e7cdb9` is expected to give `not_dispatch`: its terminal was re-tasked by a typed message and holds no assignment, so nothing ties it to a worker; the pull request then says `Refs`, not `Fixes`, unless the coordinator says the criterion is met. The rerun needs a session bound to the coordinator's Run; a session that may not read Orca asks the coordinator to run it.
T3.AC7: Start state: coordinator session in the Coordinator checkout, Run bound to its terminal; id: Run id from `orca orchestration run-current` (`src/superclaude/cli/sweep/probes.py:609`); expected: a proven worker row passes `not_dispatch`; evidence: ./artifacts/t3-rerun.log
T3.AC8: Start state: session with no Run bound, for example an owner's plain session; id: none found; expected: `not_dispatch`; evidence: the no-Run case of `tests/asks/test_decision_decide_commands.py`
Global constraints: - Owner ruling on questions 1 and 2 (chat, 2026-12-24 06:14Z, relayed by the coordinator): the owner's word was "yes." to "may Decide's answers be typed into a worker's terminal automatically, except when he has typed there recently".
- So nothing is sent automatically when the person typed in that session after the question appeared or in the 15 minutes before it, checked again just before typing.
- And a screen question's answer is one line, labelled as Decide's recommendation and starting with `[coordinator]`, typed only into an idle terminal with an empty prompt; otherwise nothing is typed and the question goes to a person; it counts as delivered only after it is read back from the transcript.
- Settled (Decide, high confidence, relayed by the coordinator): look the assignment up in Orca when routing, for both kinds of question, check it belongs to this coordinator's Run, never rely on the ledger's stored `dispatch` field. Anything unproven (unreadable transcript or Orca list, another Run, a Coordinator checkout) goes to a person.
- Rows of the owner's own sessions, of other projects and of unknown sessions never get an automatic answer. Reserved categories and actions, a missing pick and a low confidence still go to a person. Without `--live`, no route is ever `answer`.
- The coordinator never runs `orca terminal send` for an answer; only the command of Task 4 types, through an argument list with no shell. `tests/skills/test_coordinator_protocol.py` stays unchanged and passing.
- In `src/superclaude/cli/asks/decision_decide.py` change only `_rule`, `ROUTE_TOKENS`, the `route` docstring and one new function for the typed line: issue 1720 edits the pick and depth parts of that file at the same time.
- Never run a paid test with GLM 5.4 or give a large model two seats; never run `superclaude install` or copy files into `~/.claude`.
- Merge `origin/integration` into the branch again right before the pull request.
Start sha: 25b7386a8ef6d6fbc112e469aaf8382a854a42d2
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064144/artifacts/t3-rerun.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064144/artifacts/t3-rerun.log
new file mode 100644
index 000000000..c79813f14
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064144/artifacts/t3-rerun.log
@@ -0,0 +1,7 @@
+20261223T062116Z-q-f376d5 status=open kind=marker proven=True released=True why='' route={ "status": "dry_run", "route": "escalate", "reason": "person_typed", "would_route": "escalate", "would_reason": "person_typed", "matched": null, "pick": "Park", "confidence": "high", "delivery": null, "reply_text": null }
+20261223T062117Z-q-4bae63 status=open kind=marker proven=True released=True why='' route={ "status": "dry_run", "route": "escalate", "reason": "person_typed", "would_route": "escalate", "would_reason": "person_typed", "matched": null, "pick": "Delete", "confidence": "high", "delivery": null, "reply_text": null }
+20261223T062117Z-q-d28e90 status=open kind=marker proven=True released=True why='' route={ "status": "dry_run", "route": "escalate", "reason": "person_typed", "would_route": "escalate", "would_reason": "person_typed", "matched": null, "pick": null, "confidence": null, "delivery": null, "reply_text": null }
+20261223T062118Z-q-cfc0a5 status=open kind=marker proven=True released=False why='' route={ "status": "dry_run", "route": "escalate", "reason": "person_typed", "would_route": "escalate", "would_reason": "person_typed", "matched": null, "pick": "Person only", "confidence": "high", "delivery": null, "reply_text": null }
+20261223T062119Z-q-5312a9 status=open kind=marker proven=True released=True why='' route={ "status": "dry_run", "route": "escalate", "reason": "person_typed", "would_route": "escalate", "would_reason": "person_typed", "matched": null, "pick": "Approve", "confidence": "high", "delivery": null, "reply_text": null }
+20261223T062119Z-q-84c9fb status=open kind=marker proven=True released=False why='' route={ "status": "dry_run", "route": "escalate", "reason": "person_typed", "would_route": "escalate", "would_reason": "person_typed", "matched": null, "pick": "Same filter", "confidence": "high", "delivery": null, "reply_text": null }
+20261223T062122Z-q-e7cdb9 status=open kind=marker proven=False released=False why='no dispatch preamble in the conversation' route={ "status": "dry_run", "route": "escalate", "reason": "not_dispatch", "would_route": "escalate", "would_reason": "not_dispatch", "matched": null, "pick": "Accept", "confidence": "high", "delivery": null, "reply_text": null }
diff --git a/docs/reference/decision-ledger.md b/docs/reference/decision-ledger.md
index 8c91562c3..684fc7c21 100644
--- a/docs/reference/decision-ledger.md
+++ b/docs/reference/decision-ledger.md
@@ -188,22 +188,24 @@ The written escalation rule of issue 1623. `superclaude asks decide route` runs
 | Order | Token | Fires when |
 |---|---|---|
 | 1 | `ask_closed` | the ask is no longer open (answered or withdrawn): the line is a draft, never an answer |
-| 2 | `not_dispatch` | the ledger row's kind is not `dispatch`, or its `dispatch` field is empty (a marker, selection or file question is a screen question) |
-| 3 | `no_category` | there is no `classified` annotation, or its category is not one of the five |
-| 4 | `bad_quality` | the classified quality list holds a hard-fail id of the ask format or `unparsed` |
-| 5 | `category_reserved` | the category is `high-stakes`, `owner-only` or `prior-answer` |
-| 6 | `reserved_action` | the question line, an option label or an option effect holds a reserved word (list below) |
-| 7 | `multi_question` | the classified fields hold `multi_select: true`, or the quality list holds `multi_question` |
-| 8 | `repeat` | another `decided` line of the same ask id with another attempt has route `answer`, or another ask of the same worktree with the same normalised question has one; the line of this run's own pipeline, config and attempt never counts |
-| 9 | `no_result` | the run folder holds no readable `result.json` |
-| 10 | `not_ready` | the result's `state` is not `READY` |
-| 11 | `unknown_config` | the result's `config` is not the `config` of the `request.json` it was built for |
-| 12 | `not_verified` | the result says `verified: false` (a quick run checks no evidence); a result with no `verified` field (a `v0` result) is not affected |
-| 13 | `row_failed` | the decision row's `status` is `failed` or `BLOCKED` |
-| 14 | `no_pick` | `pick_option_id` is null or not one of the request's option ids |
-| 15 | `confidence_low` | `confidence_level` is not `high`; a missing level counts as low |
-| 16 | `disagrees` | the asker's `Recommend:` label is not `none` and differs from Decide's pick label (case-insensitive), unless both Decide's confidence and the worker's confidence are `high` |
-| 17 | `shadow_phase` | every check above passed but `--live` was not given |
+| 2 | `not_dispatch` | the ledger row's kind is not `dispatch` or `marker` (a selection or file question is a screen question), or the asker is not proven to be a worker of this coordinator: the Dispatch named in the session's own saved conversation is in the worker list of the Run bound to this terminal, with that checkout and terminal. The row's stored `dispatch` field is never used |
+| 3 | `person_typed` | a person typed in that session after the question or in the 15 minutes before it |
+| 4 | `no_category` | there is no `classified` annotation, or its category is not one of the five |
+| 5 | `bad_quality` | the classified quality list holds a hard-fail id of the ask format or `unparsed` |
+| 6 | `category_reserved` | the category is `high-stakes`, `owner-only` or `prior-answer` |
+| 7 | `reserved_action` | the question line, an option label or an option effect holds a reserved word (list below) |
+| 8 | `multi_question` | the classified fields hold `multi_select: true`, or the quality list holds `multi_question` |
+| 9 | `repeat` | another `decided` line of the same ask id with another attempt has route `answer`, or another ask of the same worktree with the same normalised question has one; the line of this run's own pipeline, config and attempt never counts |
+| 10 | `no_result` | the run folder holds no readable `result.json` |
+| 11 | `not_ready` | the result's `state` is not `READY` |
+| 12 | `unknown_config` | the result's `config` is not the `config` of the `request.json` it was built for |
+| 13 | `not_verified` | the result says `verified: false` (a quick run checks no evidence); a result with no `verified` field (a `v0` result) is not affected |
+| 14 | `row_failed` | the decision row's `status` is `failed` or `BLOCKED` |
+| 15 | `no_pick` | `pick_option_id` is null or not one of the request's option ids |
+| 16 | `confidence_low` | `confidence_level` is not `high`; a missing level counts as low |
+| 17 | `disagrees` | the asker's `Recommend:` label is not `none` and differs from Decide's pick label (case-insensitive), unless both Decide's confidence and the worker's confidence are `high` |
+| 18 | `no_terminal` | the worker's terminal is released, so no answer can reach it |
+| 19 | `shadow_phase` | every check above passed but `--live` was not given |
 
 `asks decide build` refuses with no Decide run and no draft, for these tokens only, tried in this order:
 
diff --git a/src/superclaude/cli/asks/decide_commands.py b/src/superclaude/cli/asks/decide_commands.py
index 6b9f27350..694900138 100644
--- a/src/superclaude/cli/asks/decide_commands.py
+++ b/src/superclaude/cli/asks/decide_commands.py
@@ -28,8 +28,8 @@ import click
 from superclaude.cli.engine.clock import iso_utc, parse_time, utc_now
 from superclaude.cli.engine.state import LockTimeout, write_atomic
 
+from . import decide_worker, decision_record, decision_shadow, decision_store
 from . import decision_decide as dd
-from . import decision_record, decision_shadow, decision_store
 from . import decision_view as view_mod
 from .decision_commands import (
     _decided,
@@ -383,7 +383,9 @@ def route_command(
 
     Prints ``route`` (answer or escalate), the ``reason`` token, ``would_route`` (the route with the
     live gate ignored), the matched reserved entry and, only for the route ``answer``, the
-    ``reply_text`` to send. The line is written before anything is printed; the same call again
+    ``delivery``: ``reply`` for a Dispatch ask, with the ``reply_text`` to send, or ``type`` for a
+    screen question. Only an asker proven to be a worker of this coordinator can get ``answer``.
+    The line is written before anything is printed; the same call again
     adds nothing. An ask that is no longer open gets a draft with the reason ask_closed, when the
     folder holds a result or --timed-out is given. Exit 2 (nothing recorded): unmatched, not_open
     (a closed ask with neither), no_request, request_mismatch (the folder was built for another
@@ -422,10 +424,16 @@ def route_command(
             pipeline=pipeline,
             config=config,
         )
+        # who asked is read from the session and Orca, never from the row's stored Dispatch
+        proof = decide_worker.Proof()
+        if not closed and row.get("kind") in ("dispatch", "marker"):
+            proof = decide_worker.prove(row)
         facts = {
             "closed": closed,
             "kind": row.get("kind"),
-            "dispatch": row.get("dispatch"),
+            "dispatch": proof.dispatch,
+            "person_typed": proof.person_typed,
+            "released": proof.released,
             "category": classified.get("category"),
             "quality": fields.get("quality") or [],
             "question": fields.get("question") or row.get("question"),
@@ -489,8 +497,10 @@ def route_command(
                 if done["status"] in ("applied", "duplicate")
                 else done["status"]
             )
-        reply = None
+        reply = delivery = None
         if outcome["route"] == "answer":
+            delivery = "reply" if row.get("kind") == "dispatch" else "type"
+        if delivery == "reply":
             reply = dd.reply_text(
                 "decide",
                 pick=label,
@@ -506,6 +516,7 @@ def route_command(
             "matched": outcome["matched"],
             "pick": label,
             "confidence": outcome["confidence"],
+            "delivery": delivery,
             "reply_text": reply,
         }
 
diff --git a/src/superclaude/cli/asks/decision_decide.py b/src/superclaude/cli/asks/decision_decide.py
index 53cb15273..63d8c49c5 100644
--- a/src/superclaude/cli/asks/decision_decide.py
+++ b/src/superclaude/cli/asks/decision_decide.py
@@ -52,6 +52,7 @@ TITLE_CHARS = 80
 ROUTE_TOKENS = (
     "ask_closed",
     "not_dispatch",
+    "person_typed",
     "no_category",
     "bad_quality",
     "category_reserved",
@@ -66,6 +67,7 @@ ROUTE_TOKENS = (
     "no_pick",
     "confidence_low",
     "disagrees",
+    "no_terminal",
     "shadow_phase",
 )
 RESERVED_CATEGORIES = ("high-stakes", "owner-only", "prior-answer")
@@ -391,8 +393,11 @@ def _rule(facts: dict) -> tuple[str, str | None]:
     """The reason the written rule gives with the live gate ignored, and the reserved entry matched."""
     if facts.get("closed"):
         return "ask_closed", None
-    if facts.get("kind") != "dispatch" or not facts.get("dispatch"):
+    # ``dispatch`` is the proven worker assignment (``decide_worker.prove``), not the ledger's field
+    if facts.get("kind") not in ("dispatch", "marker") or not facts.get("dispatch"):
         return "not_dispatch", None
+    if facts.get("person_typed"):
+        return "person_typed", None
     category = facts.get("category")
     if category not in CATEGORIES:
         return "no_category", None
@@ -438,13 +443,17 @@ def _rule(facts: dict) -> tuple[str, str | None]:
         if normalise(label) != normalise(pick_label):
             if facts.get("worker_confidence") != "high":
                 return "disagrees", None
+    if facts.get("released"):  # every check passed, but nothing can be delivered
+        return "no_terminal", None
     return "ok", None
 
 
 def route(facts: dict) -> dict[str, Any]:
     """Apply the written escalation rule to one ask and its Decide result (``facts`` is a plain dict).
 
-    Keys of ``facts``: ``closed`` (the ask is no longer open), ``kind``, ``dispatch``, ``category``, ``quality``, ``question``,
+    Keys of ``facts``: ``closed`` (the ask is no longer open), ``kind``, ``dispatch`` (the proven
+    worker assignment, else None), ``person_typed``, ``released`` (the worker's terminal is
+    released), ``category``, ``quality``, ``question``,
     ``option_labels``, ``option_effects``, ``multi_select``, ``repeat``, ``result`` (the parsed
     ``result.json`` or None), ``request`` (the parsed ``request.json``), ``recommend`` (the asker's
     ``{label, authority, reason}`` or None), ``worker_confidence`` (None or a level) and ``live``.
diff --git a/tests/asks/test_decision_decide_commands.py b/tests/asks/test_decision_decide_commands.py
index b91e946e5..ff2007e3d 100644
--- a/tests/asks/test_decision_decide_commands.py
+++ b/tests/asks/test_decision_decide_commands.py
@@ -14,12 +14,15 @@ import pytest
 from click.testing import CliRunner
 
 from superclaude.cli.asks import decide_commands as dcm
+from superclaude.cli.asks import decide_worker as dw
 from superclaude.cli.asks import decision_decide as dd
 from superclaude.cli.asks import decision_store as ds
 from superclaude.cli.asks.commands import asks_group
 from superclaude.cli.asks.decision_store import append
 from superclaude.cli.review.decide import contract
+from superclaude.cli.sweep import probes
 from tests.asks import test_decision_consumers as consumers
+from tests.asks import test_decision_decide_worker as workers
 from tests.asks.test_decision_matching import ask_id, real_ask
 from tests.asks.test_decision_rollup import FakeGit, porcelain
 from tests.asks.test_decision_store import write_source
@@ -31,6 +34,7 @@ world = consumers.world
 decided_lines = consumers.decided_lines
 
 NOW = datetime(2026, 12, 18, 10, 0, 0, tzinfo=timezone.utc)
+REAL_PROVE = dw.prove  # the ``proof`` fixture stubs it
 QUESTION = "Which store should hold the cache?"
 OPTIONS = [
     {"label": "memory", "description": "fast, lost on restart"},
@@ -44,6 +48,14 @@ def pinned_clock(monkeypatch):
     monkeypatch.setattr(dcm, "utc_now", lambda: NOW)
 
 
+@pytest.fixture(autouse=True)
+def proof(monkeypatch):
+    """Every asker is a proven worker; a test changes the returned dict to say otherwise."""
+    held = {"dispatch": "ctx_proven", "terminal": "term_proven"}
+    monkeypatch.setattr(dcm.decide_worker, "prove", lambda row: dw.Proof(**held))
+    return held
+
+
 def run(*args: str):
     result = CliRunner().invoke(asks_group, ["decide", *args])
     return result.exit_code, result.output
@@ -292,30 +304,85 @@ def test_dry_run_records_nothing(world, tmp_path):
 # ---------------------------------------------------------------- the escalate cases
 
 
-def test_a_screen_ask_still_escalates_with_live_and_is_recorded_as_a_draft(
-    world, tmp_path
-):
-    seeded(world, real_ask(1, question=QUESTION, options=OPTIONS), classified(1))
-    run_dir = tmp_path / "runs" / "manual-run"
-    run_dir.mkdir(parents=True)
-    from superclaude.cli.asks import decision_decide as dd
+def routed_live(world, tmp_path, ask: dict) -> dict:
+    """Build and route ``ask`` with ``--live``; the printed object."""
+    seeded(world, ask, classified(1))
+    _, built = build(world, tmp_path)
+    write_result(built["run_dir"], result_json())
+    code, out = run_json("route", ask_id(1), "--run-dir", built["run_dir"], "--live")
+    assert code == 0
+    return out
 
-    request = dd.build_request(
-        {"ask_id": ask_id(1), "question": QUESTION},
-        classified(1),
-        run_id="manual-run",
-        output_dir=str(run_dir),
+
+def test_a_screen_ask_of_a_proven_worker_is_answered_by_typing(world, tmp_path):
+    out = routed_live(world, tmp_path, real_ask(1, question=QUESTION, options=OPTIONS))
+    assert (out["route"], out["delivery"], out["reply_text"]) == (
+        "answer",
+        "type",
+        None,
     )
-    (run_dir / "request.json").write_text(json.dumps(request))
-    write_result(str(run_dir), result_json())
-    code, out = run_json("route", ask_id(1), "--run-dir", str(run_dir), "--live")
-    assert (code, out["route"], out["reason"]) == (0, "escalate", "not_dispatch")
-    (line,) = decided_of(world)
-    assert (line["route"], line["reason"], line["pick"]) == (
-        "escalate",
-        "not_dispatch",
-        "disk",
+
+
+def test_a_dispatch_ask_is_answered_by_reply_without_a_stored_dispatch(world, tmp_path):
+    out = routed_live(world, tmp_path, dispatch_ask(1, dispatch=None))
+    assert (out["route"], out["delivery"]) == ("answer", "reply")
+    assert out["reply_text"]
+
+
+def test_a_stored_dispatch_without_a_proof_is_not_enough(world, tmp_path, proof):
+    proof.clear()
+    out = routed_live(world, tmp_path, dispatch_ask(1))
+    assert (out["reason"], out["delivery"]) == ("not_dispatch", None)
+
+
+@pytest.mark.parametrize(
+    "who", ["owner-session", "other-project", "unknown-session", "no-run"]
+)
+def test_an_asker_the_real_proof_refuses_is_not_dispatch(
+    world, tmp_path, monkeypatch, who
+):
+    seen = workers.World(tmp_path)
+    rows = [workers.worker()]
+
+    def resolve():
+        if who == "no-run":
+            raise probes.BindingError("no Run bound: pass --run <id>")
+        return workers.RUN
+
+    if who == "owner-session":
+        seen.transcript(workers.user("please look at this"))
+    elif who == "other-project":
+        rows = [workers.worker(path="/home/u/worktrees/Other/issue-1220")]
+    elif who == "unknown-session":
+        seen.projects = tmp_path / "none"
+    proofs = []
+
+    def prove(row):
+        fake = {**row, "ask_id": workers.ASK_ID, "worktree": "issue-1220"}
+        proofs.append(
+            REAL_PROVE(
+                fake,
+                resolve_run=resolve,
+                runner=workers.Orca(rows),
+                projects=seen.projects,
+                tab_dir=seen.tabs,
+            )
+        )
+        return proofs[-1]
+
+    monkeypatch.setattr(dcm.decide_worker, "prove", prove)
+    out = routed_live(world, tmp_path, real_ask(1, question=QUESTION, options=OPTIONS))
+    assert (out["route"], out["reason"]) == ("escalate", "not_dispatch")
+    assert proofs[0].why.startswith(
+        {
+            "owner-session": "no dispatch preamble",
+            "other-project": "the conversation belongs to another checkout",
+            "unknown-session": "no single saved conversation",
+            "no-run": "no Run bound",
+        }[who]
     )
+    (line,) = decided_of(world)
+    assert (line["reason"], line["pick"]) == ("not_dispatch", "disk")
 
 
 def test_a_missing_confidence_or_result_escalates(world, tmp_path):
diff --git a/tests/asks/test_decision_decide_docs.py b/tests/asks/test_decision_decide_docs.py
index 885882d18..63ec5803e 100644
--- a/tests/asks/test_decision_decide_docs.py
+++ b/tests/asks/test_decision_decide_docs.py
@@ -40,7 +40,7 @@ def test_the_tokens_appear_in_the_order_the_checks_run():
     body = section(DOC.read_text(encoding="utf-8"))
     positions = [body.index(f"| `{token}` |") for token in dd.ROUTE_TOKENS]
     assert positions == sorted(positions)
-    assert len(dd.ROUTE_TOKENS) == 17 and len(dd.BUILD_REFUSALS) == 9
+    assert len(dd.ROUTE_TOKENS) == 19 and len(dd.BUILD_REFUSALS) == 9
     assert len(dd.RESERVED_WORDS) == 42
     assert "a second net behind the category rule, not proof of safety" in body
 
diff --git a/tests/asks/test_decision_decide_route.py b/tests/asks/test_decision_decide_route.py
index 750df5521..5c3e1b0a6 100644
--- a/tests/asks/test_decision_decide_route.py
+++ b/tests/asks/test_decision_decide_route.py
@@ -95,10 +95,11 @@ def test_the_success_facts_give_answer_and_the_live_gate_alone_turns_it_into_a_d
     assert draft["pick_label"] == "disk"
 
 
-def test_the_route_tokens_are_the_seventeen_of_the_rule_in_order():
+def test_the_route_tokens_are_the_nineteen_of_the_rule_in_order():
     assert dd.ROUTE_TOKENS == (
         "ask_closed",
         "not_dispatch",
+        "person_typed",
         "no_category",
         "bad_quality",
         "category_reserved",
@@ -113,6 +114,7 @@ def test_the_route_tokens_are_the_seventeen_of_the_rule_in_order():
         "no_pick",
         "confidence_low",
         "disagrees",
+        "no_terminal",
         "shadow_phase",
     )
     assert len(dd.RESERVED_WORDS) == 42
@@ -125,14 +127,22 @@ def escalated(facts: dict, token: str):
     return out
 
 
-@pytest.mark.parametrize("kind", ["marker", "selection", "file", None])
-def test_a_screen_question_is_not_dispatch(kind):
+@pytest.mark.parametrize("kind", ["selection", "file", None])
+def test_a_selection_or_file_question_is_not_dispatch(kind):
     escalated(success(kind=kind), "not_dispatch")
 
 
+@pytest.mark.parametrize("kind", ["dispatch", "marker"])
 @pytest.mark.parametrize("dispatch", [None, ""])
-def test_a_dispatch_ask_with_no_id_is_not_dispatch(dispatch):
-    escalated(success(dispatch=dispatch), "not_dispatch")
+def test_an_asker_that_is_not_proven_is_not_dispatch(kind, dispatch):
+    escalated(success(kind=kind, dispatch=dispatch), "not_dispatch")
+
+
+@pytest.mark.parametrize("kind", ["dispatch", "marker"])
+def test_a_proven_asker_of_either_kind_is_answered_only_with_live(kind):
+    assert dd.route(success(kind=kind))["route"] == "answer"
+    draft = dd.route(success(kind=kind, live=False))
+    assert (draft["route"], draft["would_route"]) == ("escalate", "answer")
 
 
 @pytest.mark.parametrize("category", [None, "", "bogus", "Open-Decision"])
@@ -332,16 +342,28 @@ def test_the_recommended_label_is_compared_case_insensitively():
     assert dd.route(facts)["route"] == "answer"
 
 
-def test_a_screen_question_with_high_confidence_and_live_still_escalates():
-    out = escalated(success(kind="marker", live=True), "not_dispatch")
-    assert (
-        out["pick_label"] == "disk" and out["confidence"] == "high"
-    )  # the draft still shows it
+def test_an_unproven_screen_question_escalates_and_the_draft_still_shows_the_pick():
+    out = escalated(success(kind="marker", dispatch=None), "not_dispatch")
+    assert out["pick_label"] == "disk" and out["confidence"] == "high"
+
+
+@pytest.mark.parametrize("live", [True, False])
+def test_a_released_worker_never_gets_an_answer(live):
+    escalated(success(released=True, live=live), "no_terminal")
 
 
 def test_the_checks_run_in_the_documented_order():
-    facts = success(kind="marker", category="high-stakes", repeat=True, result=None)
+    over = {"category": "high-stakes", "repeat": True, "result": None}
+    facts = success(kind="marker", dispatch=None, person_typed=True, **over)
     assert dd.route(facts)["reason"] == "not_dispatch"
+    facts = success(kind="marker", person_typed=True, **over)
+    assert dd.route(facts)["reason"] == "person_typed"
+    facts = with_row(pick_option_id="o1")
+    facts["released"] = True
+    assert dd.route(facts)["reason"] == "disagrees"
+    assert dd.route(success(released=True))["reason"] == "no_terminal"
+    facts = success(kind="marker", category="high-stakes", repeat=True, result=None)
+    assert dd.route(facts)["reason"] == "category_reserved"
     facts = success(category="high-stakes", repeat=True, result=None)
     assert dd.route(facts)["reason"] == "category_reserved"
     facts = success(repeat=True, result=None, multi_select=True)
diff --git a/tests/asks/test_decision_shadow.py b/tests/asks/test_decision_shadow.py
index 8bff3763a..fa1eac224 100644
--- a/tests/asks/test_decision_shadow.py
+++ b/tests/asks/test_decision_shadow.py
@@ -17,6 +17,7 @@ from tests.asks.test_decision_decide_commands import (
     build_at,
     classified,
     dispatch_ask,
+    proof,  # noqa: F401 - autouse: every asker is a proven worker
     result_at,
     route_at,
     run,
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064144/artifacts/t3-rerun.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064144/artifacts/t3-rerun.log
new file mode 100644
index 000000000..c79813f14
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064144/artifacts/t3-rerun.log
@@ -0,0 +1,7 @@
+20261223T062116Z-q-f376d5 status=open kind=marker proven=True released=True why='' route={ "status": "dry_run", "route": "escalate", "reason": "person_typed", "would_route": "escalate", "would_reason": "person_typed", "matched": null, "pick": "Park", "confidence": "high", "delivery": null, "reply_text": null }
+20261223T062117Z-q-4bae63 status=open kind=marker proven=True released=True why='' route={ "status": "dry_run", "route": "escalate", "reason": "person_typed", "would_route": "escalate", "would_reason": "person_typed", "matched": null, "pick": "Delete", "confidence": "high", "delivery": null, "reply_text": null }
+20261223T062117Z-q-d28e90 status=open kind=marker proven=True released=True why='' route={ "status": "dry_run", "route": "escalate", "reason": "person_typed", "would_route": "escalate", "would_reason": "person_typed", "matched": null, "pick": null, "confidence": null, "delivery": null, "reply_text": null }
+20261223T062118Z-q-cfc0a5 status=open kind=marker proven=True released=False why='' route={ "status": "dry_run", "route": "escalate", "reason": "person_typed", "would_route": "escalate", "would_reason": "person_typed", "matched": null, "pick": "Person only", "confidence": "high", "delivery": null, "reply_text": null }
+20261223T062119Z-q-5312a9 status=open kind=marker proven=True released=True why='' route={ "status": "dry_run", "route": "escalate", "reason": "person_typed", "would_route": "escalate", "would_reason": "person_typed", "matched": null, "pick": "Approve", "confidence": "high", "delivery": null, "reply_text": null }
+20261223T062119Z-q-84c9fb status=open kind=marker proven=True released=False why='' route={ "status": "dry_run", "route": "escalate", "reason": "person_typed", "would_route": "escalate", "would_reason": "person_typed", "matched": null, "pick": "Same filter", "confidence": "high", "delivery": null, "reply_text": null }
+20261223T062122Z-q-e7cdb9 status=open kind=marker proven=False released=False why='no dispatch preamble in the conversation' route={ "status": "dry_run", "route": "escalate", "reason": "not_dispatch", "would_route": "escalate", "would_reason": "not_dispatch", "matched": null, "pick": "Accept", "confidence": "high", "delivery": null, "reply_text": null }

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
