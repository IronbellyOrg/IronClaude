8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Review one task for spec compliance.

Task brief: 
## Task 7: Add the optional `decided` fields and a record helper that takes the answer as text

Depends on: Task 2

Edit `src/superclaude/cli/asks/decision_record.py`, the `decided` entry of `_FIELDS` (line 283): add the optional fields `route` (null or `answer` or `escalate`), `reason` (null or a string), `would_route` (null or `answer` or `escalate`), `confidence` (null or a string) and `pick` (null or a string); the required fields and `PIPELINES` (line 60) are unchanged. Edit `src/superclaude/cli/asks/decision_commands.py`: change `_decided` (line 835) to accept an optional keyword `answer_text` that is used instead of reading `answer_file`, so the new `route` subcommand needs no temporary file; `decided_command` (line 933) and its behaviour, options and exit codes stay as they are. The event id of a `decided` line stays `decided:<ask_id>:<pipeline>:<config>:<attempt>` (`decision_record.py` line 89), so the same route call twice adds nothing and a changed body is the existing `event_conflict`. The other importers of `decision_record` (`decision_fold.py`, `src/superclaude/cli/observe/decision_adapter.py`, `tests/asks/test_decision_append.py`, `tests/asks/test_decision_limits.py`) must keep passing. Add `tests/asks/test_decision_decide_record.py`.

Covers: REQ-1623004, REQ-1623005

Acceptance criteria:
- T7.AC1: A `decided` line with `pipeline` `standard`, `config` `v0` and the five new fields validates; the same line without them validates; a `route` of `maybe` is `bad_field:route`; `PIPELINES` is still `("quick", "standard", "deep")`.
- T7.AC2: A test calls the helper twice with the same attempt and finds one line and a `duplicate` status the second time, and a call with a changed answer under the same attempt exits as `event_conflict`.
- T7.AC3: Every existing test of `asks decided` in `tests/asks/test_decision_consumers.py` and `tests/asks/test_decision_authority.py` passes unchanged, and `asks outstanding --json --with-decide` still shows the record with the new fields ignored.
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
diff --git a/src/superclaude/cli/asks/decision_commands.py b/src/superclaude/cli/asks/decision_commands.py
index 1f0429905..ba4dddc74 100644
--- a/src/superclaude/cli/asks/decision_commands.py
+++ b/src/superclaude/cli/asks/decision_commands.py
@@ -838,6 +838,8 @@ def _decided(
     answer_file: Path | None,
     git_runner: decision_store.GitRunner,
     now: datetime,
+    *,
+    answer_text: str | None = None,
 ) -> dict[str, Any]:
     """Run ``asks decided``; return what happened, or raise ``_Stop`` (refused or failed).
 
@@ -845,8 +847,15 @@ def _decided(
     is only an annotation: the fold never lets it change a status and the fingerprint never reads
     it (requirements 5.3, 10.4), so it may arrive after the owner has answered. Missing values are
     null, never zero (requirements 5.3).
+
+    ``answer_text`` (issue 1623) is the recommendation text itself, used instead of reading
+    ``answer_file``, so ``asks decide route`` needs no temporary file; ``fields`` may also carry the
+    optional ``route``, ``reason``, ``would_route``, ``confidence`` and ``pick``.
     """
-    answer = None if answer_file is None else _read_answer_file(answer_file)
+    if answer_text is not None:
+        answer = answer_text
+    else:
+        answer = None if answer_file is None else _read_answer_file(answer_file)
     cwd = Path.cwd()
     checkout = coordinator_checkout(git_runner, cwd)
     if isinstance(checkout, Failure):
diff --git a/src/superclaude/cli/asks/decision_record.py b/src/superclaude/cli/asks/decision_record.py
index 6ea274c6c..0f0b2b50c 100644
--- a/src/superclaude/cli/asks/decision_record.py
+++ b/src/superclaude/cli/asks/decision_record.py
@@ -59,6 +59,7 @@ FLAG_REASONS = (
 )
 PIPELINES = ("quick", "standard", "deep")
 DECIDED_STATUSES = ("succeeded", "failed", "cancelled", "timed_out")
+DECIDED_ROUTES = ("answer", "escalate")
 CORRECTED_STATUSES = ("open", "answered", "withdrawn")
 
 _HASH = re.compile(r"[0-9a-f]{64}")
@@ -278,7 +279,7 @@ _FIELDS: dict[str, tuple[dict, dict]] = {
     ),
     "classified": (
         {"category": _is_str, "complexity": _is_str, "taxonomy_version": _is_str},
-        {},
+        {"fields": _is_nobject},
     ),
     "decided": (
         {
@@ -290,7 +291,15 @@ _FIELDS: dict[str, tuple[dict, dict]] = {
             "seconds": lambda v: v is None or _is_number(v),
             "result_ref": _is_nstr,
         },
-        {"status": lambda v: v is None or _in(DECIDED_STATUSES)(v)},
+        {
+            "status": lambda v: v is None or _in(DECIDED_STATUSES)(v),
+            # issue 1623: how the coordinator routed the result (``asks decide route``)
+            "route": lambda v: v is None or _in(DECIDED_ROUTES)(v),
+            "reason": _is_nstr,
+            "would_route": lambda v: v is None or _in(DECIDED_ROUTES)(v),
+            "confidence": _is_nstr,
+            "pick": _is_nstr,
+        },
     ),
     "repaired": (
         {"source": _is_str, "evidence_copy": _is_str, "valid_bytes": _is_count},

=== new untracked file tests/asks/test_decision_decide_record.py (full contents, line numbers added) ===
    1: """The optional ``decided`` fields and the answer-as-text record helper (issue 1623, Task 7)."""
    2: 
    3: from __future__ import annotations
    4: 
    5: import json
    6: from datetime import datetime, timezone
    7: 
    8: import pytest
    9: from click.testing import CliRunner
   10: 
   11: from superclaude.cli.asks import decision_commands as dc
   12: from superclaude.cli.asks import decision_record as dr
   13: from superclaude.cli.asks import decision_store
   14: from superclaude.cli.asks.commands import asks_group
   15: from superclaude.cli.asks.decision_record import Problem, validate_line
   16: from tests.asks.test_decision_consumers import decided_lines, item, quick, view, world  # noqa: F401
   17: from tests.asks.test_decision_matching import ask_id, real_ask
   18: 
   19: NEW_FIELDS = {
   20:     "route": "escalate",
   21:     "reason": "shadow_phase",
   22:     "would_route": "answer",
   23:     "confidence": "high",
   24:     "pick": "disk",
   25: }
   26: NOW = datetime(2026, 12, 22, 12, 0, tzinfo=timezone.utc)
   27: 
   28: 
   29: def decided_event(**over) -> dict:
   30:     base = {
   31:         "event": "decided",
   32:         "event_id": f"decided:{ask_id(1)}:standard:v0:run-1",
   33:         "ask_id": ask_id(1),
   34:         "at": "2026-12-22T12:00:00Z",
   35:         "v": dr.RECORD_VERSION,
   36:         "by": "decide:v0",
   37:         "pipeline": "standard",
   38:         "config": "v0",
   39:         "attempt": "run-1",
   40:         "answer": "disk\n\nIt is kept.",
   41:         "tokens": None,
   42:         "seconds": None,
   43:         "result_ref": None,
   44:         "status": "succeeded",
   45:     }
   46:     base.update(over)
   47:     return base
   48: 
   49: 
   50: def check(event: dict):
   51:     return validate_line(json.dumps(event).encode())
   52: 
   53: 
   54: def test_a_decided_line_with_the_five_new_fields_validates_and_without_them_too():
   55:     assert not isinstance(check(decided_event(**NEW_FIELDS)), Problem)
   56:     assert not isinstance(check(decided_event()), Problem)
   57:     for none in ({k: None for k in NEW_FIELDS},):
   58:         assert not isinstance(check(decided_event(**none)), Problem)
   59: 
   60: 
   61: @pytest.mark.parametrize(
   62:     ("field", "value", "reason"),
   63:     [
   64:         ("route", "maybe", "bad_field:route"),
   65:         ("would_route", "maybe", "bad_field:would_route"),
   66:         ("reason", 3, "bad_field:reason"),
   67:         ("confidence", ["high"], "bad_field:confidence"),
   68:         ("pick", 1, "bad_field:pick"),
   69:     ],
   70: )
   71: def test_a_bad_new_field_is_refused_by_name(field, value, reason):
   72:     problem = check(decided_event(**{field: value}))
   73:     assert isinstance(problem, Problem) and problem.reason == reason
   74: 
   75: 
   76: def test_the_pipeline_list_and_the_required_fields_are_unchanged():
   77:     assert dr.PIPELINES == ("quick", "standard", "deep")
   78:     required, optional = dr._FIELDS["decided"]
   79:     assert set(required) == {
   80:         "pipeline",
   81:         "config",
   82:         "attempt",
   83:         "answer",
   84:         "tokens",
   85:         "seconds",
   86:         "result_ref",
   87:     }
   88:     assert set(optional) == {"status", *NEW_FIELDS}
   89: 
   90: 
   91: def fields_of(**over) -> dict:
   92:     base = {
   93:         "pipeline": "standard",
   94:         "config": "v0",
   95:         "attempt": "run-1",
   96:         "status": "succeeded",
   97:         "tokens": None,
   98:         "seconds": None,
   99:         "result_ref": None,
  100:         **NEW_FIELDS,
  101:     }
  102:     base.update(over)
  103:     return base
  104: 
  105: 
  106: def record(fields: dict, text: str | None):
  107:     return dc._decided(
  108:         ask_id(1),
  109:         fields,
  110:         None,
  111:         decision_store.default_git_runner,
  112:         NOW,
  113:         answer_text=text,
  114:     )
  115: 
  116: 
  117: def test_the_helper_takes_the_answer_as_text_and_the_same_call_twice_adds_one_line(
  118:     world,  # noqa: F811
  119: ):
  120:     world.write_asks(real_ask(1))
  121:     first = record(fields_of(), "disk\n\nIt is kept.")
  122:     assert first["status"] == "applied"
  123:     held = world.coord_source.read_bytes()
  124:     again = record(fields_of(), "disk\n\nIt is kept.")
  125:     assert again["status"] == "duplicate" and again["event_id"] == first["event_id"]
  126:     assert world.coord_source.read_bytes() == held
  127:     (line,) = decided_lines(world)
  128:     assert line["answer"] == "disk\n\nIt is kept."
  129:     assert line["event_id"] == f"decided:{ask_id(1)}:standard:v0:run-1"
  130:     assert line["by"] == "decide:v0"
  131:     for key, value in NEW_FIELDS.items():
  132:         assert line[key] == value
  133: 
  134: 
  135: def test_a_changed_answer_under_one_attempt_is_an_event_conflict(world):  # noqa: F811
  136:     world.write_asks(real_ask(1))
  137:     record(fields_of(), "disk")
  138:     held = world.coord_source.read_bytes()
  139:     with pytest.raises(dc._Stop) as stop:
  140:         record(fields_of(), "memory")
  141:     assert (stop.value.code, stop.value.reason) == (2, "event_conflict")
  142:     with pytest.raises(dc._Stop) as stop:
  143:         record(
  144:             fields_of(route="answer"), "disk"
  145:         )  # a changed route is a changed body too
  146:     assert stop.value.reason == "event_conflict"
  147:     # the first line stands; the ledger writer records each refused body once, as a flag
  148:     assert world.coord_source.read_bytes().startswith(held)
  149:     (kept,) = decided_lines(world)
  150:     assert kept["answer"] == "disk" and kept["route"] == "escalate"
  151:     flags = [
  152:         e
  153:         for e in world.lines()
  154:         if e["event"] == "flagged" and e["reason"] == "event_conflict"
  155:     ]
  156:     assert len(flags) == 2
  157: 
  158: 
  159: def test_the_answer_text_wins_over_a_file_and_an_unknown_ask_is_unmatched(world):  # noqa: F811
  160:     world.write_asks(real_ask(1))
  161:     with pytest.raises(dc._Stop) as stop:
  162:         dc._decided(
  163:             ask_id(2),
  164:             fields_of(),
  165:             None,
  166:             decision_store.default_git_runner,
  167:             NOW,
  168:             answer_text="x",
  169:         )
  170:     assert stop.value.reason == "unmatched"
  171: 
  172: 
  173: def test_asks_decided_still_works_from_a_file_and_outstanding_shows_the_record(world):  # noqa: F811
  174:     world.write_asks(real_ask(1))
  175:     assert quick(world)[0] == 0  # the existing command, with an answer file
  176:     record(fields_of(), "disk")
  177:     both = item(world, ask_id(1), "--with-decide")["decided"]
  178:     assert [d["pipeline"] for d in both] == ["quick", "standard"]
  179:     assert both[1]["answer"] == "disk" and both[1]["config"] == "v0"
  180:     for (
  181:         key
  182:     ) in NEW_FIELDS:  # the view lists the old keys only; the new fields are ignored
  183:         assert key not in both[1]
  184:     assert view(world, "--with-decide")["items"][0]["status"] == "open"
  185:     assert CliRunner().invoke(asks_group, ["outstanding"]).exit_code == 0


```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T18:10:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff:
- Note on the diff: src/superclaude/cli/asks/decision_record.py also shows Task 2's one-line change (the optional `fields` of the `classified` entry, already reviewed and complete); judge only Task 7's changes: DECIDED_ROUTES, the five optional `decided` fields, and the `answer_text` keyword of `_decided` in decision_commands.py.
- src/superclaude/cli/asks/decision_commands.py `decided_command` (line ~933) still calls `_decided` with no `answer_text`; its options, behaviour and exit codes are unchanged. The new `route` subcommand of Task 8 will call `_decided(..., answer_text=...)`.
- Other importers of decision_record: src/superclaude/cli/asks/decision_fold.py, src/superclaude/cli/observe/decision_adapter.py, tests/asks/test_decision_append.py, tests/asks/test_decision_limits.py; the `decided` view in decision_view.py `_notes` copies a fixed key list, so the five new fields are ignored there.
- Whole folder tests/asks passes (1234 passed), including tests/asks/test_decision_consumers.py and tests/asks/test_decision_authority.py unchanged.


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
