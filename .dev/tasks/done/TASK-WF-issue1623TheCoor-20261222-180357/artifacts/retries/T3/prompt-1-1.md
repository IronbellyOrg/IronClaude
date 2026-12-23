8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Review one task for spec compliance.

Task brief: 
## Task 3: Re-relay an ask reopened after a reply and carry the multi-question flag into the store

Edit `src/superclaude/cli/asks/store.py`, `observe` (line 145): where a stored row that is not pending is set back to pending (lines 236 to 238), set `delivery` back to `open` and `re_relay` to true only when the row's resolution was `reply_observed`; a row closed as `coverage_excluded` keeps its delivery as today (the worker contract says exclusion from monitoring is neither a settlement nor a reply, and `tests/asks/test_asks.py` lines 1247 to 1278 pin it). A new row also stores `multi_select` (the scan ask's flag as a bool). `finish_relay` (line 333) clears `re_relay` when a send succeeds, so the mark never outlives the one re-send. Neither key is part of `payload_hash` (line 95), so a change never sets the `conflict` flag. Edit `src/superclaude/cli/asks/relay.py`, `format_body` (line 424): after the existing quality and repair lines and before the `duplicate_possible` line, add the line `Asked again: this ask left the sweep and came back` when the row has `re_relay`; a row without `re_relay` gives a body byte-identical to today's. The callers are `relay.py` line 503 (`observe`) and line 617 (`format_body` in `send`). A question count is not carried: it needs a new sweep report field and a pinned contract change. Add `tests/asks/test_reopen_relay.py`.

Acceptance criteria:
- T3.AC1: A test shows a row that was delivered, then closed as `reply_observed`, then listed again by a scan comes back with `delivery` `open` and `re_relay` true, appears in `pending_relays`, and its body carries the "Asked again" line; after a successful send `re_relay` is cleared; a row that was never closed is not marked.
- T3.AC2: A test shows a delivered row closed as `coverage_excluded` and listed again keeps `delivery` `delivered` and is not relayed again.
- T3.AC3: A test shows a new row stores `multi_select` as a bool, and a row without `re_relay` gives the same body as before (the existing byte-identity tests near `tests/asks/test_asks.py` lines 889 to 940 pass unchanged).
- T3.AC4: `tests/asks/test_asks.py` (including lines 1247 to 1278), `tests/asks/test_module_relay.py` and `tests/engine/test_allowlist_asks.py` (the send policy must accept a real body) keep passing; the new line contains only text the policy already allows, or the test shows the policy needs no change.
Global constraints: 

- Allowed files: `src/superclaude/cli/asks/`, `src/superclaude/cli/sweep/`, `src/superclaude/skills/sc-coordinator-protocol/`, `src/superclaude/core/WORKER-CONTRACT.md`, `docs/reference/decision-ledger.md`, and tests under `tests/`. No file under `src/superclaude/cli/review/decide/` is edited. The diff is planned at under 1,200 changed lines. A task that finds it needs a file outside this list, a GitHub write, or a change to an existing test other than the four in-place edits named below makes no edit and ends with one `DECISION NEEDED:` line naming the file or test.
- Four in-place edits of existing tests are part of the plan and need no question: the `BUILT_WAVES` constant and its comment in `tests/skills/test_coordinator_protocol.py` (Task 9, the step issues 785 and 784 took for waves 0 and 9); the same file's `test_twelve_allowed_rows_pass_and_a_thirteenth_fails` (Task 9), which assumes the real table has 2 rows and must read its start count from the real table; and the two lists of `asks` command names in `tests/asks/test_asks.py` near line 1563 (Task 8). Any other existing assertion that fails is a stop, not an edit. Task 3 must keep `tests/asks/test_asks.py` lines 1247 to 1278 passing as they are.
- Decision adapter: there is one adapter, the `superclaude asks decide` group (subcommands `build`, `route`, `reply-text`, `sent`), and the plan-2 pair `superclaude review decide from-relay` and `reply-text` is not built. Reasons: the ledger stores a marker ask's question as one flattened line (no newlines), so a relay body cannot be parsed into options, while the ledger row plus the `classified` annotation of Task 2 can; the plan-2 tasks that the pair needs (its Tasks 1, 2 and 7) are not built; one group keeps the ledger code in `asks`.
- Decision v0 recording: a v0 result is recorded with `--pipeline standard --config v0`. The pipeline value is the `depth` that the v0 `result.json` carries (it defaults to `standard`), the config is the result's `config` (`v0`), and `PIPELINES` in `decision_record.py` is not changed, so no stored line and no older reader is affected.
- Decision runner: Decide runs in a one-shot subagent of the coordinator (the Agent tool, general-purpose type) that runs `/sc:decide <request.json>` through the Skill tool and returns only the run folder path. No Orca Task is started.
- Decision live gate (the first review's finding that live answering departs from the issue's "Start with shadow recording" and from the worker contract's rule that only the person settles a terminal ask, which every Dispatch ask also is because the ask format puts the `DECISION NEEDED:` line first): `superclaude asks decide route` prints `answer` only when it is called with `--live`. Without `--live` the result is `escalate` with reason `shadow_phase`, the route it would have given is recorded as `would_route`, and the coordinator shows the draft to the owner. The coordinator passes `--live` only after the owner's own chat words allow live answering, recorded word for word in its run notes. The final result file of the run raises that one owner question; nothing in this plan turns `--live` on. Every ask drafted in the shadow phase is recorded as decided, so `build` refuses it as `already_decided` and a later `route --live` on that folder is an `event_conflict`; once live answering is on, only asks first seen later can be answered by Decide, and the older ones stay with the person.
- Decision backlog guard: the `classified` annotation is written only when an ask is first ingested after this change, never backfilled. `asks decide build` refuses an ask with no `classified` category, so the 250 old open entries never reach Decide. A `classified` write that fails (a lock timeout) is not retried: the ask goes to the owner, and the failure is listed in the tick's `unwritten` summary.
- Decision worker confidence: the ask block has no confidence field for the asker's `Recommend:` line, so the worker side of a disagreement is always read as not high; every disagreement escalates until the ask format carries a confidence. The routing function still takes the worker confidence as an argument so the both-high path is tested.
- Decision screen rule: the sentences of `src/superclaude/core/WORKER-CONTRACT.md` that begin "The coordinator never answers an S14 ask by assumption" and "No order changes WC-3 and WC-13" are not edited. The S14 relay of every `[ASK-RELAY]` message to the person stays as written: the coordinator shows each relay to the person first, then runs Decide.
- Lifecycle of a Decide-answered Dispatch ask: it stays open in the ledger until the owner answers or withdraws it (a Dispatch ask's tool result never closes it). `superclaude asks decide sent` lists every open ask whose latest route is `answer`, plus every ask with a route `answer` line recorded at or after `--since`, so an answer is reported once the owner has seen it and never lost by closing early. The coordinator passes `--since` with the time of its previous owner report from its run notes.
- The escalation rule, written once here (Task 5 implements it, Task 11 copies it into the reference document, and a test keeps the two equal). The checks run in this order; the first that fires gives `escalate` with its token, and `answer` is given only when none fires and `--live` is set:
- `not_dispatch`: the ledger row's `kind` is not `dispatch`, or its `dispatch` field is empty (a marker, selection or file question is a screen question; a transcript-row Dispatch ask has no id to reply to).
- `no_category`: no `classified` annotation, or its category is not one of `fact`, `prior-answer`, `open-decision`, `high-stakes`, `owner-only`.
- `bad_quality`: the classified `quality` list holds a hard-fail id of the ask format (the set `_HARD` at `src/superclaude/cli/sweep/ask_format.py` line 95) or `unparsed`.
- `category_reserved`: the category is `high-stakes`, `owner-only` or `prior-answer`.
- `reserved_action`: the question line, an option label or an option effect contains one of these stems or phrases, matched case-insensitively with each entry word taken as a word stem (a text word that starts with it matches, so `merg` matches merge, merging and merged): ruling, plan approval, approv the plan, plan hash, grant, permiss, merg, push, publish, releas, delet, forc, paid run, instal, clos the issue. The matched word is printed so the list can be tuned; no hit rate is claimed.
- `multi_question`: the classified fields hold `multi_select: true`, or the quality list holds `multi_question`.
- `repeat`: another decision line of the same ask id, with a different `attempt`, has route `answer`, or another ask of the same worktree with the same normalised question text (lower case, spaces collapsed) has one. The line written by the same `pipeline`, `config` and `attempt` never counts.
- `no_result`: the run folder holds no readable `result.json`.
- `not_ready`: the result's `state` is not `READY`.
- `unknown_config`: the result's `config` is not `v0`.
- `row_failed`: the decision row's `status` is `failed` or `BLOCKED`.
- `no_pick`: `pick_option_id` is null or is not one of the request's option ids.
- `confidence_low`: `confidence_level` is not `high`; a missing level counts as low.
- `disagrees`: the asker's `Recommend:` label is not `none` and differs (case-insensitive) from Decide's pick label, unless both Decide's confidence and the worker's confidence are `high`.
- `shadow_phase`: every check above passed but `--live` was not given.
- `asks decide build` refuses, with no Decide run and no draft, for these tokens only: `unmatched` (no such ask id), `not_open` (the ask is answered or withdrawn), `already_decided` (the ask id already has any `decided` line), `no_category`, `bad_quality`, `multi_question`, `fewer_than_two_options`. A question of fact with fewer than two options is answered by the coordinator through `reply-text --kind fact`, not through Decide.
- A sent answer is labelled as a Decide recommendation and never as the owner's answer; a fact reply is labelled "Not an owner decision" (owner answer OD-2, `.dev/issues/917/owner-direction-20261217-addendum-2.md`, row 2: yes, on the condition that the receiving worker validates that the cited evidence exists and says what is claimed, with deterministic tool calls where possible). A reply built from the owner's recorded words quotes them verbatim with channel and date.
- Reuse of issue 917 plan 2 (the task package TASK-WF-mergedDesignSpec-20261217-222137): its Task 21 becomes Tasks 1 to 3 here, corrected against the code; its Task 22 becomes Tasks 4, 6 and 8; its Task 23 becomes Task 9, with the body in the existing `refs/watch.md` because a new `refs/relay-handling.md` would change the exact-14 path pin; its Task 24 becomes Tasks 6 and 10; its Tasks 25 to 27 (file questions, shadow recorder and table) are out of scope, because the ledger already holds the Decide result, its `would_route` and the owner's later answer, so a match rate can be computed later without a recorder.
- Out of scope: the panel pipeline and depths, the dashboard answer path, automatic permission approval, any change to the screen-question rule, and answering a Ruling, grant row, plan approval or permission prompt in any case.
- Distributable files are edited under `src/superclaude/` and mirrored by `make sync-dev`; nothing under `.claude/` is ever staged. Tests use invented text only and run with `uv run pytest`. The regression gates are `make lint`, `make verify-sync` and `uv run pytest tests/`.
Start sha: 8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Diff against the start snapshot: 
```diff
diff --git a/src/superclaude/cli/asks/relay.py b/src/superclaude/cli/asks/relay.py
index 00b591f72..8589ac562 100644
--- a/src/superclaude/cli/asks/relay.py
+++ b/src/superclaude/cli/asks/relay.py
@@ -426,7 +426,8 @@ def format_body(row: dict, code: str | None = None) -> str:
 
     Issue 1298 adds, only when the row carries them: ``File: <path>`` after the ``Kind:`` line,
     ``Quality: <plain words>`` after the options, then ``Repair of: <id>; the earlier ask also
-    remains pending``. The first line (the id line) never changes.
+    remains pending``. Issue 1623 adds ``Asked again: ...`` when the row carries ``re_relay``.
+    The first line (the id line) never changes.
 
     ``code`` is the short code of the ask's ``asked`` ledger event (issue 989), appended to the
     ``Kind:`` line; with none the body is what it always was.
@@ -450,6 +451,8 @@ def format_body(row: dict, code: str | None = None) -> str:
         lines.append(
             f"Repair of: {row['repairs']}; the earlier ask also remains pending"
         )
+    if row.get("re_relay"):
+        lines.append("Asked again: this ask left the sweep and came back")
     if row.get("duplicate_possible"):
         lines.append("(a copy of this ask may already have been sent)")
     return "\n".join(lines)
diff --git a/src/superclaude/cli/asks/store.py b/src/superclaude/cli/asks/store.py
index 1cea617d5..6337cdd25 100644
--- a/src/superclaude/cli/asks/store.py
+++ b/src/superclaude/cli/asks/store.py
@@ -211,6 +211,11 @@ def observe(
                     "delivery": "open",
                     "resolution": "pending",
                 }
+                if "multi_select" in ask:
+                    # issue 1623: the scan ask's flag as a bool, outside the payload hash like the
+                    # keys above; a scan ask always carries it, and a hand-made one that does not
+                    # keeps the exact key set that tests/asks/test_asks.py pins
+                    rows[ask_id]["multi_select"] = bool(ask["multi_select"])
                 if recovered:
                     # the lost file may hold a receipt: a repeat relay is labelled, not hidden
                     rows[ask_id]["duplicate_possible"] = True
@@ -234,6 +239,12 @@ def observe(
                 "expired_at", None
             )  # listed again as not expired: the session is active
             if row.get("resolution") != "pending":
+                if row.get("resolution") == "reply_observed":
+                    # issue 1623: an ask that came back after a reply was seen is sent once more,
+                    # marked ``re_relay``. A ``coverage_excluded`` row is neither a settlement nor
+                    # a reply, so it keeps its delivery and is not sent again.
+                    row["delivery"] = "open"
+                    row["re_relay"] = True
                 row["resolution"] = "pending"
                 row.pop("resolved_at", None)
         for ask_id, row in rows.items():
@@ -344,4 +355,7 @@ def finish_relay(
         if ok:
             row["delivered_at"] = iso_utc(now)
             row["receipt"] = receipt
+            row.pop(
+                "re_relay", None
+            )  # the mark never outlives the one re-send (issue 1623)
         write_atomic(path, data)

=== new untracked file tests/asks/test_reopen_relay.py (full contents, line numbers added) ===
    1: """An ask that comes back after a reply was seen is relayed once more (issue 1623, Task 3).
    2: 
    3: Only a row closed as ``reply_observed`` is reopened; a ``coverage_excluded`` row keeps its delivery.
    4: A new row also stores the scan ask's ``multi_select`` flag as a bool.
    5: """
    6: 
    7: from __future__ import annotations
    8: 
    9: from datetime import datetime, timedelta, timezone
   10: 
   11: import pytest
   12: 
   13: from superclaude.cli.asks import relay, store
   14: from superclaude.cli.engine.allowlist import check
   15: from tests.engine.test_allowlist_asks import SEND, send_args
   16: 
   17: NOW = datetime(2026, 12, 22, 12, 0, tzinfo=timezone.utc)
   18: RUN = "run_0123456789ab"
   19: ASK = "ask1:S1:rec:u-1#0"
   20: SESSION_ROW = "transcript:S1"
   21: 
   22: 
   23: def an_ask(**kw) -> dict:
   24:     base = {
   25:         "ask_id": ASK,
   26:         "kind": "marker",
   27:         "row_id": SESSION_ROW,
   28:         "question": "Merge PR 12?",
   29:         "options": [],
   30:         "project_key": "-home-w-worktrees-IronClaude-issue-1623",
   31:     }
   32:     base.update(kw)
   33:     return base
   34: 
   35: 
   36: @pytest.fixture
   37: def ledger(tmp_path):
   38:     return tmp_path / "asks.json"
   39: 
   40: 
   41: def row_of(ledger) -> dict:
   42:     return store.read_store(ledger)["asks"][ASK]
   43: 
   44: 
   45: def deliver(ledger, when, ok=True):
   46:     assert store.begin_relay(ledger, ASK, when)
   47:     store.finish_relay(ledger, ASK, when, ok, "msg_1" if ok else None)
   48: 
   49: 
   50: def close_as_reply(ledger, when):
   51:     out = store.observe(ledger, [], when, True, run_id=RUN)
   52:     assert out["resolved"] == [ASK]
   53: 
   54: 
   55: def test_a_delivered_ask_that_comes_back_after_a_reply_is_marked_and_relayed_again(
   56:     ledger,
   57: ):
   58:     store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
   59:     deliver(ledger, NOW)
   60:     assert "re_relay" not in row_of(ledger)
   61:     close_as_reply(ledger, NOW + timedelta(minutes=1))
   62:     assert row_of(ledger)["resolution"] == "reply_observed"
   63:     assert store.pending_relays(ledger, NOW, RUN) == []
   64: 
   65:     again = NOW + timedelta(minutes=2)
   66:     store.observe(ledger, [an_ask()], again, True, run_id=RUN)
   67:     row = row_of(ledger)
   68:     assert (row["resolution"], row["delivery"], row["re_relay"]) == (
   69:         "pending",
   70:         "open",
   71:         True,
   72:     )
   73:     assert "conflict" not in row
   74:     assert [r["ask_id"] for r in store.pending_relays(ledger, again, RUN)] == [ASK]
   75:     assert "Asked again: this ask left the sweep and came back" in relay.format_body(
   76:         row
   77:     )
   78: 
   79:     deliver(ledger, again)  # a successful send clears the mark
   80:     row = row_of(ledger)
   81:     assert "re_relay" not in row and row["delivery"] == "delivered"
   82:     assert store.pending_relays(ledger, again, RUN) == []
   83:     assert "Asked again" not in relay.format_body(row)
   84: 
   85: 
   86: def test_a_failed_re_send_keeps_the_mark_so_the_next_pass_still_says_asked_again(
   87:     ledger,
   88: ):
   89:     store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
   90:     deliver(ledger, NOW)
   91:     close_as_reply(ledger, NOW + timedelta(minutes=1))
   92:     again = NOW + timedelta(minutes=2)
   93:     store.observe(ledger, [an_ask()], again, True, run_id=RUN)
   94:     deliver(ledger, again, ok=False)
   95:     row = row_of(ledger)
   96:     assert row["delivery"] == "uncertain" and row["re_relay"] is True
   97: 
   98: 
   99: def test_a_row_that_was_never_closed_is_not_marked(ledger):
  100:     store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
  101:     deliver(ledger, NOW)
  102:     store.observe(ledger, [an_ask()], NOW + timedelta(minutes=1), True, run_id=RUN)
  103:     row = row_of(ledger)
  104:     assert "re_relay" not in row and row["delivery"] == "delivered"
  105: 
  106: 
  107: def test_a_coverage_excluded_row_keeps_its_delivery_and_is_not_relayed_again(ledger):
  108:     store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
  109:     deliver(ledger, NOW)
  110:     out = store.observe(
  111:         ledger,
  112:         [],
  113:         NOW + timedelta(minutes=1),
  114:         True,
  115:         run_id=RUN,
  116:         excluded=frozenset({SESSION_ROW}),
  117:     )
  118:     assert out["excluded"] == [ASK] and out["resolved"] == []
  119:     assert row_of(ledger)["resolution"] == "coverage_excluded"
  120: 
  121:     again = NOW + timedelta(minutes=2)
  122:     store.observe(ledger, [an_ask()], again, True, run_id=RUN)
  123:     row = row_of(ledger)
  124:     assert (row["resolution"], row["delivery"]) == ("pending", "delivered")
  125:     assert "re_relay" not in row
  126:     assert store.pending_relays(ledger, again, RUN) == []
  127: 
  128: 
  129: @pytest.mark.parametrize(
  130:     "flag, expected", [(False, False), (True, True), (1, True), (None, False)]
  131: )
  132: def test_a_new_row_stores_the_scan_asks_multi_select_as_a_bool(ledger, flag, expected):
  133:     store.observe(ledger, [an_ask(multi_select=flag)], NOW, True, run_id=RUN)
  134:     assert row_of(ledger)["multi_select"] is expected
  135: 
  136: 
  137: def test_a_hand_made_ask_without_the_flag_keeps_the_old_key_set(ledger):
  138:     store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
  139:     assert "multi_select" not in row_of(ledger)
  140: 
  141: 
  142: def test_a_changed_multi_select_flag_never_sets_the_conflict_flag(ledger):
  143:     store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
  144:     store.observe(
  145:         ledger,
  146:         [an_ask(multi_select=True)],
  147:         NOW + timedelta(minutes=1),
  148:         True,
  149:         run_id=RUN,
  150:     )
  151:     assert "conflict" not in row_of(ledger)
  152:     assert store.payload_hash(an_ask()) == store.payload_hash(an_ask(multi_select=True))
  153: 
  154: 
  155: def test_a_row_without_re_relay_gives_the_body_it_always_gave(ledger):
  156:     store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
  157:     row = row_of(ledger)
  158:     expected = "\n".join(
  159:         [
  160:             f"[ASK-RELAY] {ASK}",
  161:             f"Kind: marker  Handle: {SESSION_ROW}  First seen: {row['first_seen']}",
  162:             "",
  163:             "Merge PR 12?",
  164:         ]
  165:     )
  166:     assert relay.format_body(row) == expected
  167:     again = relay.format_body({**row, "re_relay": True})
  168:     assert again == expected + "\nAsked again: this ask left the sweep and came back"
  169: 
  170: 
  171: def test_the_send_policy_accepts_the_body_of_a_re_relayed_ask(ledger):
  172:     store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
  173:     body = relay.format_body({**row_of(ledger), "re_relay": True})
  174:     assert "Asked again" in body
  175:     check(SEND, send_args("Ask relay: a question", body))  # the policy needs no change


```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T18:10:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff:
- src/superclaude/cli/asks/relay.py line 503 calls store.observe and line 617 calls format_body in send; the new `Asked again` line is added only when the row has re_relay.
- needs_relay (store.py line 110) and pending_relays read `delivery` and `resolution`; a reopened reply_observed row is `open`, so it is relayed once more; finish_relay clears re_relay on success.
- tests/asks/test_asks.py pins the exact key set of a delivered row (line 657): a hand-made scan ask without `multi_select` keeps that key set because the store writes `multi_select` only when the scan ask carries the key (this task's own choice; no existing test was edited).
- tests/asks/test_asks.py lines 1247-1278 (coverage_excluded stays delivered), tests/asks/test_module_relay.py and tests/engine/test_allowlist_asks.py pass (whole folder tests/asks plus the allowlist test: 1113 passed).


Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (none)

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
