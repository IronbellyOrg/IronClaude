8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Review one task for spec compliance.

Task brief: 
## Task 4: Build the request builder and the no-draft refusals

Depends on: Task 2

Create `src/superclaude/cli/asks/decision_decide.py` (standard library plus imports from the `asks` and `sweep` packages only; it imports nothing from `src/superclaude/cli/review/`, whose `__init__` loads every review subcommand). It holds pure functions over plain dicts. `build_refusal(row, classified, decided_events)` returns the first of `unmatched`, `not_open`, `already_decided`, `no_category`, `bad_quality`, `multi_question`, `fewer_than_two_options` that applies, else None; it reads the ledger row's `status`, any `decided` line for the ask id, the `classified` event's category, `fields.quality` (checked against the hard-fail set `_HARD` of `src/superclaude/cli/sweep/ask_format.py` line 95 and `unparsed`), `fields.multi_select` or a `multi_question` quality id, and the number of `fields.options` (two or more are needed). `build_request(row, classified, *, run_id, output_dir)` returns the `decide-request/1` object: `schema` `decide-request/1`, `run_id`, `output_dir` (absolute), `repo` `IronbellyOrg/IronClaude`, `config` `v0`, `origin` `{"kind": "ask-ledger", "ask_id": ..., "labels": [the option labels in order]}`, and one decision `{"id": "d1", "title": <the first 80 characters of the question>, "question": fields.question as stored, "options": [{"id": "o1", "text": "<label>: <effect>"} ...] (just the label when the effect is empty), "context": <Context, then Risk, then Evidence, joined as labelled lines>}`. The question and labels are the sweep's sanitized copy, so they are word for word against the stored ledger text, not necessarily against the worker's raw text. It never writes the asker's `Recommend:` authority, reason or text into the request, so Decide answers independently and the disagreement check means something; keys named in `FORBIDDEN_FIELDS` of `src/superclaude/cli/review/decide/contract.py` (line 27) are never produced. The run id is `<UTC yyyymmddThhmmssZ>-<ledger code>`. Add `tests/asks/test_decision_decide_build.py`; the test file may import `validate_request` from `contract.py` to check the result.

Covers: REQ-1623001, REQ-1623005

Acceptance criteria:
- T4.AC1: A test builds a request from a stored marker ask with three options and a `Recommend:` line that has an authority and a reason, and `contract.validate_request(request)` returns no problem; the question text is identical to the stored `fields.question`; the option ids are `o1` to `o3`; the serialized request contains no `Recommend:` authority or reason text, and no key from `FORBIDDEN_FIELDS` at the top level or in the decision.
- T4.AC2: One test per refusal token: an unknown ask id gives `unmatched`, an answered ask gives `not_open`, an ask with any `decided` line gives `already_decided`, a row with no `classified` event gives `no_category` (the backlog guard), a quality list holding a hard-fail id or `unparsed` gives `bad_quality`, `multi_select` true or a `multi_question` quality id gives `multi_question`, and one option gives `fewer_than_two_options`; a valid ask gives no refusal.
- T4.AC3: The module imports no name from `superclaude.cli.review` (a test reads the module source for `superclaude.cli.review`).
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
(no tracked-file diff)

=== new untracked file src/superclaude/cli/asks/decision_decide.py (full contents, line numbers added) ===
    1: """Turn a ledger ask into a Decide request, route Decide's result and build the reply texts (issue 1623).
    2: 
    3: Pure functions over plain dicts: they read no file, run no command and write nothing, so every rule
    4: of the written escalation rule (``docs/reference/decision-ledger.md``, "Routing a Decide result") is
    5: tested without a ledger. The command group that reads the ledger and records the result is
    6: ``decide_commands``. This module imports from the ``sweep`` package only, never from the review
    7: package, whose ``__init__`` loads every review subcommand.
    8: """
    9: 
   10: from __future__ import annotations
   11: 
   12: from datetime import datetime
   13: from typing import Any
   14: 
   15: from superclaude.cli.sweep.ask_format import _HARD, CATEGORIES
   16: 
   17: # The reasons ``asks decide build`` refuses an ask, in the order they are tried. A refusal means no
   18: # Decide run and no draft: the question goes to the person as it always did.
   19: BUILD_REFUSALS = (
   20:     "unmatched",
   21:     "not_open",
   22:     "already_decided",
   23:     "no_category",
   24:     "bad_quality",
   25:     "multi_question",
   26:     "fewer_than_two_options",
   27: )
   28: # A quality id that makes the question unfit for Decide: the hard-fail ids of the ask format and the
   29: # note that the question text could not be read exactly.
   30: BAD_QUALITY = frozenset(_HARD) | {"unparsed"}
   31: REPO = "IronbellyOrg/IronClaude"
   32: REQUEST_SCHEMA = "decide-request/1"
   33: CONFIG = "v0"
   34: TITLE_CHARS = 80
   35: 
   36: 
   37: def _fields_of(classified: dict | None) -> dict:
   38:     fields = classified.get("fields") if isinstance(classified, dict) else None
   39:     return fields if isinstance(fields, dict) else {}
   40: 
   41: 
   42: def _quality_of(fields: dict) -> list[str]:
   43:     quality = fields.get("quality")
   44:     return (
   45:         [q for q in quality if isinstance(q, str)] if isinstance(quality, list) else []
   46:     )
   47: 
   48: 
   49: def _options_of(fields: dict) -> list[dict]:
   50:     options = fields.get("options")
   51:     return (
   52:         [o for o in options if isinstance(o, dict)] if isinstance(options, list) else []
   53:     )
   54: 
   55: 
   56: def has_category(classified: dict | None) -> bool:
   57:     """True when the ``classified`` annotation holds one of the five categories of the ask format."""
   58:     return (
   59:         isinstance(classified, dict)
   60:         and isinstance(classified.get("category"), str)
   61:         and classified["category"] in CATEGORIES
   62:     )
   63: 
   64: 
   65: def is_multi_question(fields: dict) -> bool:
   66:     """True for a selection that lets several options be ticked, or a call that holds several questions."""
   67:     return bool(fields.get("multi_select")) or "multi_question" in _quality_of(fields)
   68: 
   69: 
   70: def build_refusal(
   71:     row: dict | None, classified: dict | None, decided_events: list[dict]
   72: ) -> str | None:
   73:     """The first token of ``BUILD_REFUSALS`` that applies to the ask, else None.
   74: 
   75:     ``row`` is the ledger row (its ``status`` is ``open``, ``answered`` or ``withdrawn``), None for an
   76:     ask id the ledger does not hold; ``classified`` is the ask's ``classified`` event (None for an ask
   77:     first ingested before issue 1623, so the old backlog never reaches Decide); ``decided_events`` are
   78:     the ``decided`` lines already written for the ask id.
   79:     """
   80:     if row is None:
   81:         return "unmatched"
   82:     if row.get("status") != "open":
   83:         return "not_open"
   84:     if decided_events:
   85:         return "already_decided"
   86:     if not has_category(classified):
   87:         return "no_category"
   88:     fields = _fields_of(classified)
   89:     if BAD_QUALITY & set(_quality_of(fields)):
   90:         return "bad_quality"
   91:     if is_multi_question(fields):
   92:         return "multi_question"
   93:     if len(_options_of(fields)) < 2:
   94:         return "fewer_than_two_options"
   95:     return None
   96: 
   97: 
   98: def make_run_id(now: datetime, code: str) -> str:
   99:     """``<UTC yyyymmddThhmmssZ>-<ledger code>``: the run folder name and the attempt id of the record."""
  100:     return f"{now.strftime('%Y%m%dT%H%M%SZ')}-{code}"
  101: 
  102: 
  103: def _option_text(option: dict) -> str:
  104:     label = str(option.get("label") or "")
  105:     effect = str(option.get("effect") or "")
  106:     return f"{label}: {effect}" if effect else label
  107: 
  108: 
  109: def _context_of(fields: dict) -> str:
  110:     lines = []
  111:     for name, key in (("Context", "context"), ("Risk", "risk")):
  112:         value = fields.get(key)
  113:         if isinstance(value, str) and value.strip():
  114:             lines.append(f"{name}: {value.strip()}")
  115:     evidence = fields.get("evidence")
  116:     if isinstance(evidence, list) and evidence:
  117:         lines.append("Evidence: " + "; ".join(str(e) for e in evidence))
  118:     return "\n".join(lines)
  119: 
  120: 
  121: def build_request(
  122:     row: dict, classified: dict, *, run_id: str, output_dir: str
  123: ) -> dict[str, Any]:
  124:     """The ``decide-request/1`` object for one stored ask: one decision with its options in order.
  125: 
  126:     The question and the option labels are the sweep's sanitized copy, so they are word for word
  127:     against the stored ledger text, not necessarily against the worker's raw text. The asker's
  128:     ``Recommend:`` line (label, authority, reason) is never written into the request, so Decide
  129:     answers independently and a later disagreement means something; no key of the contract's
  130:     ``FORBIDDEN_FIELDS`` is produced.
  131:     """
  132:     fields = _fields_of(classified)
  133:     options = _options_of(fields)
  134:     question = str(fields.get("question") or row.get("question") or "")
  135:     return {
  136:         "schema": REQUEST_SCHEMA,
  137:         "run_id": run_id,
  138:         "output_dir": output_dir,
  139:         "repo": REPO,
  140:         "config": CONFIG,
  141:         "origin": {
  142:             "kind": "ask-ledger",
  143:             "ask_id": row["ask_id"],
  144:             "labels": [str(o.get("label") or "") for o in options],
  145:         },
  146:         "decisions": [
  147:             {
  148:                 "id": "d1",
  149:                 "title": question[:TITLE_CHARS],
  150:                 "question": question,
  151:                 "options": [
  152:                     {"id": f"o{i}", "text": _option_text(o)}
  153:                     for i, o in enumerate(options, 1)
  154:                 ],
  155:                 "context": _context_of(fields),
  156:             }
  157:         ],
  158:     }


=== new untracked file tests/asks/test_decision_decide_build.py (full contents, line numbers added) ===
    1: """The Decide request builder and its no-draft refusals (issue 1623, Task 4). Invented text only."""
    2: 
    3: from __future__ import annotations
    4: 
    5: import json
    6: from datetime import datetime, timezone
    7: from pathlib import Path
    8: 
    9: import pytest
   10: 
   11: from superclaude.cli.asks import decision_decide as dd
   12: from superclaude.cli.review.decide import contract
   13: from superclaude.cli.sweep import ask_format
   14: 
   15: ASK = "ask1:A:rec:a#0"
   16: 
   17: 
   18: def fields(**over) -> dict:
   19:     base = {
   20:         "question": "Which store should hold the cache?",
   21:         "options": [
   22:             {"label": "memory", "effect": "fast, lost on restart"},
   23:             {"label": "disk", "effect": "slower, kept"},
   24:             {"label": "both", "effect": ""},
   25:         ],
   26:         "recommend": {
   27:             "label": "disk",
   28:             "authority": "Zebra authority",
   29:             "reason": "quokka reason",
   30:         },
   31:         "context": "The cache is read on every request.",
   32:         "risk": "none",
   33:         "evidence": ["docs/cache.md:3", "src/cache.py:10"],
   34:         "prior_answer": None,
   35:         "multi_select": False,
   36:         "quality": [],
   37:     }
   38:     base.update(over)
   39:     return base
   40: 
   41: 
   42: def classified(**over) -> dict:
   43:     return {
   44:         "event": "classified",
   45:         "ask_id": ASK,
   46:         "category": "open-decision",
   47:         "complexity": "standard",
   48:         "taxonomy_version": "ask-format/1",
   49:         "fields": fields(**over),
   50:     }
   51: 
   52: 
   53: def row(**over) -> dict:
   54:     base = {
   55:         "ask_id": ASK,
   56:         "status": "open",
   57:         "kind": "dispatch",
   58:         "dispatch": "ctx_aaaa",
   59:         "question": "Which store should hold the cache?",
   60:     }
   61:     base.update(over)
   62:     return base
   63: 
   64: 
   65: def test_a_request_built_from_a_stored_ask_passes_the_decide_contract():
   66:     request = dd.build_request(
   67:         row(),
   68:         classified(),
   69:         run_id="20261222T120000Z-a1b2",
   70:         output_dir="/tmp/decide/run",
   71:     )
   72:     assert contract.validate_request(request) == []
   73:     assert request["schema"] == "decide-request/1" == contract.SCHEMAS["request"]
   74:     assert request["repo"] == "IronbellyOrg/IronClaude"
   75:     assert request["config"] == "v0"
   76:     assert request["origin"] == {
   77:         "kind": "ask-ledger",
   78:         "ask_id": ASK,
   79:         "labels": ["memory", "disk", "both"],
   80:     }
   81:     (decision,) = request["decisions"]
   82:     assert decision["question"] == classified()["fields"]["question"]
   83:     assert [o["id"] for o in decision["options"]] == ["o1", "o2", "o3"]
   84:     assert [o["text"] for o in decision["options"]] == [
   85:         "memory: fast, lost on restart",
   86:         "disk: slower, kept",
   87:         "both",  # no effect: just the label
   88:     ]
   89:     assert decision["title"] == decision["question"][:80]
   90:     assert decision["context"] == (
   91:         "Context: The cache is read on every request.\n"
   92:         "Risk: none\n"
   93:         "Evidence: docs/cache.md:3; src/cache.py:10"
   94:     )
   95: 
   96: 
   97: def test_the_request_never_carries_the_askers_recommendation_or_a_forbidden_key():
   98:     request = dd.build_request(row(), classified(), run_id="r", output_dir="/tmp/x")
   99:     text = json.dumps(request)
  100:     assert "Zebra authority" not in text and "quokka reason" not in text
  101:     assert "Recommend" not in text
  102:     for key in contract.FORBIDDEN_FIELDS:
  103:         assert key not in request
  104:         assert key not in request["decisions"][0]
  105:     # the recommended label is still an option label, so the word may appear there
  106:     assert "disk" in text
  107: 
  108: 
  109: def test_a_long_question_is_cut_to_80_characters_in_the_title_only():
  110:     long = "Why " * 60
  111:     request = dd.build_request(
  112:         row(), classified(question=long), run_id="r", output_dir="/tmp/x"
  113:     )
  114:     (decision,) = request["decisions"]
  115:     assert len(decision["title"]) == 80 and decision["question"] == long
  116: 
  117: 
  118: def test_the_run_id_is_the_utc_stamp_and_the_ledger_code():
  119:     now = datetime(2026, 12, 22, 9, 5, 7, tzinfo=timezone.utc)
  120:     assert dd.make_run_id(now, "k4m2") == "20261222T090507Z-k4m2"
  121: 
  122: 
  123: # ------------------------------------------------------------------ the refusals
  124: 
  125: 
  126: def decided(**over) -> dict:
  127:     base = {"event": "decided", "ask_id": ASK, "config": "v0", "attempt": "x"}
  128:     base.update(over)
  129:     return base
  130: 
  131: 
  132: def test_a_valid_ask_has_no_refusal():
  133:     assert dd.build_refusal(row(), classified(), []) is None
  134: 
  135: 
  136: @pytest.mark.parametrize(
  137:     ("token", "args"),
  138:     [
  139:         ("unmatched", (None, classified(), [])),
  140:         ("not_open", (row(status="answered"), classified(), [])),
  141:         ("not_open", (row(status="withdrawn"), classified(), [])),
  142:         ("already_decided", (row(), classified(), [decided()])),
  143:         ("no_category", (row(), None, [])),  # the backlog guard
  144:         ("no_category", (row(), {**classified(), "category": "bogus"}, [])),
  145:         ("bad_quality", (row(), classified(quality=["T5"]), [])),
  146:         ("bad_quality", (row(), classified(quality=["unparsed"]), [])),
  147:         ("multi_question", (row(), classified(multi_select=True), [])),
  148:         ("multi_question", (row(), classified(quality=["multi_question"]), [])),
  149:         (
  150:             "fewer_than_two_options",
  151:             (row(), classified(options=[{"label": "only", "effect": "x"}]), []),
  152:         ),
  153:     ],
  154: )
  155: def test_one_refusal_per_token(token, args):
  156:     assert dd.build_refusal(*args) == token
  157: 
  158: 
  159: def test_every_hard_fail_quality_id_and_unparsed_refuses_and_a_soft_one_does_not():
  160:     for hard in ask_format._HARD | {"unparsed"}:
  161:         assert dd.build_refusal(row(), classified(quality=[hard]), []) == "bad_quality"
  162:     for soft in ("W1", "W4", "W5", "legacy_marker"):
  163:         assert dd.build_refusal(row(), classified(quality=[soft]), []) is None
  164: 
  165: 
  166: def test_the_refusals_are_tried_in_the_documented_order():
  167:     both = classified(quality=["T1"], multi_select=True, options=[])
  168:     assert dd.build_refusal(None, both, [decided()]) == "unmatched"
  169:     assert dd.build_refusal(row(status="answered"), both, [decided()]) == "not_open"
  170:     assert dd.build_refusal(row(), both, [decided()]) == "already_decided"
  171:     assert dd.build_refusal(row(), both, []) == "bad_quality"
  172:     assert dd.BUILD_REFUSALS == (
  173:         "unmatched",
  174:         "not_open",
  175:         "already_decided",
  176:         "no_category",
  177:         "bad_quality",
  178:         "multi_question",
  179:         "fewer_than_two_options",
  180:     )
  181: 
  182: 
  183: def test_the_module_imports_nothing_from_the_review_package():
  184:     source = Path(dd.__file__).read_text(encoding="utf-8")
  185:     assert "superclaude.cli.review" not in source


```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T18:10:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
call codegraph only when index_state: fresh, never to widen scope
Q2b: no dependents outside the touched set were found by Grep.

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
