8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Review one task for spec compliance.

Task brief: 
## Task 2: Write the `classified` annotation with the parsed fields and the quality list when an ask is first ingested

Edit `src/superclaude/cli/asks/decision_record.py`: give the `classified` entry of `_FIELDS` (line 279) the optional field `fields` (an object, checked with the existing `_is_nobject`); the three required fields stay. Edit `src/superclaude/cli/asks/decision_ingest.py`: add the constant `TAXONOMY_VERSION = "ask-format/1"`, and in `record_scan` (line 318), right after the `asked` line of a NEW ask has been emitted (the `held is None` branch, never for an ask already in the ledger), emit one `classified` event to the same destination when the scan ask carries a `fields` object whose `category` (stripped, lower case) is in `ask_format.CATEGORIES` (`src/superclaude/cli/sweep/ask_format.py` line 31). The event is `{"event": "classified", "event_id": build_event_id("classified", ask_id=..., taxonomy_version=TAXONOMY_VERSION), "ask_id", "at": stamp, "category", "complexity", "taxonomy_version", "fields"}`; `complexity` is the parsed `Complexity` word when it is `quick`, `standard` or `deep`, else `unspecified`; `fields` holds `question`, `options` (the list of `{label, effect}`), `recommend` (the `{label, authority, reason}` object or null), `context`, `risk`, `evidence` (list), `prior_answer`, `multi_select` (the scan ask's flag, false when absent) and `quality` (the scan ask's list of quality ids, empty when absent), all taken from `ask["fields"]` and `ask["quality"]` as the sweep report carries them (`src/superclaude/cli/sweep/report.py` lines 1164 to 1171). An ask with no `fields`, or a category outside the five, gets no `classified` line, which is what makes the later routing fail closed. A failed `classified` append is not retried (shortcut: a lock timeout leaves the ask uncategorised and it goes to the owner; upgrade only if the tick's `unwritten` list shows it often): `_Writer.emit` already records it in `summary.unwritten`. `_Writer.emit` (line 294) counts every non-`asked` event as `flagged`: add `classified: int = 0` to `IngestSummary` (line 144) and count it there. The stored text is the sweep's sanitized copy (`report.py` lines 386 to 394 fold newlines and neutralize `|`, tags and links), so later tasks compare normalised text. The dependents are `src/superclaude/cli/asks/module.py` (line 279, the tick caller), `src/superclaude/cli/asks/decision_view.py` (`_notes` line 161 reads `category` and `complexity`), `src/superclaude/cli/asks/decision_fold.py` and `src/superclaude/cli/observe/decision_adapter.py` (both import `decision_record`), and the many `record_scan` tests under `tests/asks/`. Add `tests/asks/test_decision_classified.py`.

Covers: REQ-1623001, REQ-1623005

Acceptance criteria:
- T2.AC1: A new test ingests a marker ask whose parsed block has `Category: open-decision`, two options, a `Recommend:` line and quality list `["multi_question"]`, and finds one `asked` line and one `classified` line whose `category`, `complexity`, `taxonomy_version`, `fields.options` and `fields.quality` match; a second `record_scan` of the same scan adds no line.
- T2.AC2: A test ingests an ask with no `fields`, one with category `bogus` and one with no category, and finds an `asked` line and no `classified` line for each; a test that pre-writes an `asked` line for an ask and then scans it finds no `classified` line (the old backlog is never backfilled).
- T2.AC3: A test makes the `classified` append fail with a lock timeout and finds the `asked` line, no `classified` line and an `unwritten` entry for the ask.
- T2.AC4: The `IngestSummary` counts `classified` apart from `flagged`; `tests/asks/test_decision_cursor.py`, `tests/asks/test_module_relay.py`, `tests/asks/test_asks.py`, `tests/asks/test_decision_view.py`, `tests/asks/test_decision_append.py` and `tests/asks/test_decision_limits.py` keep passing; a ledger written before this change still loads and `asks outstanding --json` shows category null for it.
- T2.AC5: A line with a `classified` event that carries `fields` validates through `validate_line`, and the same event without `fields` still validates.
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
diff --git a/src/superclaude/cli/asks/decision_ingest.py b/src/superclaude/cli/asks/decision_ingest.py
index b17cb923d..bd9b16caa 100644
--- a/src/superclaude/cli/asks/decision_ingest.py
+++ b/src/superclaude/cli/asks/decision_ingest.py
@@ -73,6 +73,7 @@ from superclaude.cli.engine.state import (
     root_key,
     write_atomic,
 )
+from superclaude.cli.sweep.ask_format import CATEGORIES
 from superclaude.cli.sweep.asks import (
     _PENDING_RESULT,
     AskEvidence,
@@ -111,6 +112,9 @@ from .decision_store import (
 )
 
 BY = "engine:asks"  # requirements 5.1: the writer of the tick
+# The version of the question format a ``classified`` line was read with (issue 1623).
+TAXONOMY_VERSION = "ask-format/1"
+_COMPLEXITIES = ("quick", "standard", "deep")
 
 
 @dataclass(frozen=True)
@@ -144,13 +148,14 @@ class Unwritten:
 class IngestSummary:
     """The counts of one ``record_scan`` and the asks it could not write.
 
-    ``asked`` and ``flagged`` count lines appended; ``unchanged`` counts asks already in the
-    ledger with the same payload (zero lines); ``unwritten`` lists the asks whose line was refused
-    or not tried, each with the reason token of the refusal; ``lock_timeout`` is True when any
-    source was busy for the whole wait.
+    ``asked``, ``classified`` and ``flagged`` count lines appended; ``unchanged`` counts asks
+    already in the ledger with the same payload (zero lines); ``unwritten`` lists the asks whose
+    line was refused or not tried, each with the reason token of the refusal; ``lock_timeout`` is
+    True when any source was busy for the whole wait.
     """
 
     asked: int = 0
+    classified: int = 0
     flagged: int = 0
     unchanged: int = 0
     unwritten: list[Unwritten] = field(default_factory=list)
@@ -250,6 +255,47 @@ def _asked(
     }
 
 
+def _classified(ask: dict[str, Any], stamp: str) -> dict[str, Any] | None:
+    """The ``classified`` event of a scan ask, or None when it has no readable category.
+
+    The category must be one of the five of the ask format; an ask with no parsed ``fields``, no
+    category or another one gets no line, which is what makes the later routing fail closed
+    (issue 1623). ``fields`` holds what the sweep parsed, as its sanitized copy.
+    """
+    fields = ask.get("fields")
+    if not isinstance(fields, dict):
+        return None
+    category = fields.get("category")
+    category = category.strip().lower() if isinstance(category, str) else ""
+    if category not in CATEGORIES:
+        return None
+    complexity = fields.get("complexity")
+    complexity = complexity.strip().lower() if isinstance(complexity, str) else ""
+    quality = ask.get("quality")
+    return {
+        "event": "classified",
+        "event_id": build_event_id(
+            "classified", ask_id=ask["ask_id"], taxonomy_version=TAXONOMY_VERSION
+        ),
+        "ask_id": ask["ask_id"],
+        "at": stamp,
+        "category": category,
+        "complexity": complexity if complexity in _COMPLEXITIES else "unspecified",
+        "taxonomy_version": TAXONOMY_VERSION,
+        "fields": {
+            "question": fields.get("question"),
+            "options": fields.get("options") or [],
+            "recommend": fields.get("recommend"),
+            "context": fields.get("context"),
+            "risk": fields.get("risk"),
+            "evidence": fields.get("evidence") or [],
+            "prior_answer": fields.get("prior_answer"),
+            "multi_select": bool(ask.get("multi_select")),
+            "quality": list(quality) if isinstance(quality, list) else [],
+        },
+    }
+
+
 def _flag(
     reason: str,
     ask_id: str,
@@ -310,6 +356,8 @@ class _Writer:
         if result.status == "appended":
             if event["event"] == "asked":
                 self.summary.asked += 1
+            elif event["event"] == "classified":
+                self.summary.classified += 1
             else:
                 self.summary.flagged += 1
         return True
@@ -357,6 +405,13 @@ def record_scan(
             taken.add(code)
             if not writer.emit(dest, _asked(ask, code, source, run, stamp)):
                 continue
+            # Only an ask first ingested now is classified, never an old one (issue 1623). A failed
+            # append is not retried: the ask stays uncategorised, goes to the owner, and is listed
+            # in ``summary.unwritten``. shortcut: a lock timeout loses the category for good;
+            # upgrade only if the tick's unwritten list shows it often.
+            classified = _classified(ask, stamp)
+            if classified is not None:
+                writer.emit(dest, classified)
         elif held.payload_hash != store.payload_hash(ask):
             refused = {
                 **_asked(ask, held.code, source, run, stamp),
diff --git a/src/superclaude/cli/asks/decision_record.py b/src/superclaude/cli/asks/decision_record.py
index 6ea274c6c..8a554a903 100644
--- a/src/superclaude/cli/asks/decision_record.py
+++ b/src/superclaude/cli/asks/decision_record.py
@@ -278,7 +278,7 @@ _FIELDS: dict[str, tuple[dict, dict]] = {
     ),
     "classified": (
         {"category": _is_str, "complexity": _is_str, "taxonomy_version": _is_str},
-        {},
+        {"fields": _is_nobject},
     ),
     "decided": (
         {

=== new untracked file tests/asks/test_decision_classified.py (full contents, line numbers added) ===
    1: """The ``classified`` annotation written when an ask is first ingested (issue 1623, Task 2).
    2: 
    3: A new ask whose parsed block has a readable category gets one ``classified`` line beside its
    4: ``asked`` line, with the parsed fields and the quality list. An ask with no readable category, and
    5: every ask already in the ledger, gets none, which is what makes the later routing fail closed.
    6: """
    7: 
    8: from __future__ import annotations
    9: 
   10: import json
   11: 
   12: import pytest
   13: 
   14: from superclaude.cli.asks import decision_ingest as di
   15: from superclaude.cli.asks import decision_view
   16: from superclaude.cli.asks.decision_ingest import (
   17:     TAXONOMY_VERSION,
   18:     Unwritten,
   19:     record_scan,
   20: )
   21: from superclaude.cli.asks.decision_record import Problem, validate_line
   22: from superclaude.cli.asks.decision_store import AppendResult, read_source
   23: from tests.asks.test_decision_append import lines_of
   24: from tests.asks.test_decision_cursor import LATER, NOW, World, world  # noqa: F401
   25: 
   26: ASK = "ask1:A:rec:a#0"
   27: 
   28: 
   29: def _fields(**over) -> dict:
   30:     base = {
   31:         "question": "Which store should hold the cache?",
   32:         "category": "Open-Decision",
   33:         "context": "The cache is read on every request.",
   34:         "options": [
   35:             {"label": "memory", "effect": "fast, lost on restart"},
   36:             {"label": "disk", "effect": "slower, kept"},
   37:         ],
   38:         "recommend": {"label": "disk", "authority": "Agent triage", "reason": "kept"},
   39:         "risk": "none",
   40:         "evidence": ["docs/cache.md:3"],
   41:         "complexity": "Standard",
   42:         "prior_answer": None,
   43:     }
   44:     base.update(over)
   45:     return base
   46: 
   47: 
   48: def _events(path, name: str) -> list[dict]:
   49:     return [e for e in lines_of(path) if e["event"] == name]
   50: 
   51: 
   52: def test_a_new_ask_gets_one_classified_line_with_the_parsed_fields(world):  # noqa: F811
   53:     ask = world.ask(
   54:         ASK,
   55:         world.w1,
   56:         fields=_fields(),
   57:         quality=["multi_question"],
   58:         multi_select=False,
   59:         kind="dispatch",
   60:         row_id="orca:ctx_aaaa",
   61:     )
   62:     payload = world.payload(ask)
   63:     first = record_scan(payload, NOW, sources=world.sources)
   64: 
   65:     assert (first.asked, first.classified, first.flagged) == (1, 1, 0)
   66:     asked = _events(world.w1_file, "asked")
   67:     classified = _events(world.w1_file, "classified")
   68:     assert len(asked) == 1 and len(classified) == 1
   69:     line = classified[0]
   70:     assert line["ask_id"] == ASK
   71:     assert line["category"] == "open-decision"
   72:     assert line["complexity"] == "standard"
   73:     assert line["taxonomy_version"] == TAXONOMY_VERSION == "ask-format/1"
   74:     assert line["event_id"] == f"classified:{ASK}:{TAXONOMY_VERSION}"
   75:     fields = line["fields"]
   76:     assert fields["options"] == _fields()["options"]
   77:     assert fields["quality"] == ["multi_question"]
   78:     assert fields["multi_select"] is False
   79:     assert fields["recommend"]["label"] == "disk"
   80:     assert fields["question"] == "Which store should hold the cache?"
   81:     assert fields["evidence"] == ["docs/cache.md:3"]
   82: 
   83:     before = world.w1_file.read_bytes()
   84:     second = record_scan(payload, LATER, sources=world.sources)
   85:     assert (second.asked, second.classified, second.unchanged) == (0, 0, 1)
   86:     assert world.w1_file.read_bytes() == before
   87: 
   88: 
   89: def test_an_unknown_complexity_is_unspecified_and_multi_select_is_a_bool(world):  # noqa: F811
   90:     ask = world.ask(
   91:         ASK,
   92:         world.w1,
   93:         fields=_fields(complexity="huge"),
   94:         multi_select=True,
   95:     )
   96:     record_scan(world.payload(ask), NOW, sources=world.sources)
   97:     (line,) = _events(world.w1_file, "classified")
   98:     assert line["complexity"] == "unspecified"
   99:     assert line["fields"]["multi_select"] is True
  100:     assert line["fields"]["quality"] == []
  101: 
  102: 
  103: @pytest.mark.parametrize(
  104:     "extra",
  105:     [
  106:         {},  # no fields at all
  107:         {"fields": None},
  108:         {"fields": _fields(category="bogus")},
  109:         {"fields": _fields(category=None)},
  110:         {"fields": _fields(category="   ")},
  111:     ],
  112: )
  113: def test_an_ask_with_no_readable_category_gets_no_classified_line(world, extra):  # noqa: F811
  114:     summary = record_scan(
  115:         world.payload(world.ask(ASK, world.w1, **extra)), NOW, sources=world.sources
  116:     )
  117:     assert (summary.asked, summary.classified) == (1, 0)
  118:     assert len(_events(world.w1_file, "asked")) == 1
  119:     assert _events(world.w1_file, "classified") == []
  120: 
  121: 
  122: def test_an_ask_already_in_the_ledger_is_never_backfilled(world):  # noqa: F811
  123:     record_scan(world.payload(world.ask(ASK, world.w1)), NOW, sources=world.sources)
  124:     assert _events(world.w1_file, "classified") == []
  125: 
  126:     later = world.ask(ASK, world.w1, fields=_fields())
  127:     summary = record_scan(world.payload(later), LATER, sources=world.sources)
  128:     assert (summary.asked, summary.classified, summary.unchanged) == (0, 0, 1)
  129:     assert _events(world.w1_file, "classified") == []
  130: 
  131:     notes, _ = decision_view._notes(
  132:         decision_view.annotations_of([("issue-989", read_source(world.w1_file))])
  133:     )
  134:     assert notes[ASK].category is None  # an old ledger still loads, category null
  135: 
  136: 
  137: def test_a_failed_classified_append_is_not_retried_and_is_listed(world, monkeypatch):  # noqa: F811
  138:     real = di.append
  139: 
  140:     def flaky(dest, event, **kw):
  141:         if event["event"] == "classified":
  142:             return AppendResult("refused", reason="lock_timeout")
  143:         return real(dest, event, **kw)
  144: 
  145:     monkeypatch.setattr(di, "append", flaky)
  146:     payload = world.payload(world.ask(ASK, world.w1, fields=_fields()))
  147:     summary = record_scan(payload, NOW, sources=world.sources)
  148: 
  149:     assert summary.asked == 1 and summary.classified == 0
  150:     assert summary.unwritten == [Unwritten(ASK, "lock_timeout")]
  151:     assert len(_events(world.w1_file, "asked")) == 1
  152:     assert _events(world.w1_file, "classified") == []
  153: 
  154:     monkeypatch.setattr(di, "append", real)
  155:     retry = record_scan(
  156:         payload, LATER, sources=world.sources
  157:     )  # the next tick: not retried
  158:     assert (retry.asked, retry.classified, retry.unchanged) == (0, 0, 1)
  159:     assert _events(world.w1_file, "classified") == []
  160: 
  161: 
  162: def test_a_classified_line_validates_with_and_without_fields(world):  # noqa: F811
  163:     record_scan(
  164:         world.payload(world.ask(ASK, world.w1, fields=_fields())),
  165:         NOW,
  166:         sources=world.sources,
  167:     )
  168:     (line,) = _events(world.w1_file, "classified")
  169:     with_fields = json.dumps(line).encode()
  170:     assert not isinstance(validate_line(with_fields), Problem)
  171: 
  172:     bare = {k: v for k, v in line.items() if k != "fields"}
  173:     assert not isinstance(validate_line(json.dumps(bare).encode()), Problem)
  174: 
  175:     bad = validate_line(json.dumps({**line, "fields": "text"}).encode())
  176:     assert isinstance(bad, Problem) and bad.reason == "bad_field:fields"


```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T18:10:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff:
- src/superclaude/cli/asks/module.py (around line 279) calls record_scan and reads the IngestSummary counts; the new `classified` count is an added field with a default, so the caller is unchanged.
- src/superclaude/cli/asks/decision_view.py `_notes` (line 161) reads `category` and `complexity` of a classified event and ignores `fields`.
- src/superclaude/cli/asks/decision_fold.py and src/superclaude/cli/observe/decision_adapter.py import decision_record; the `classified` entry of `_FIELDS` gained one optional key.
- Tests: tests/asks/test_decision_cursor.py, test_module_relay.py, test_asks.py, test_decision_view.py, test_decision_append.py, test_decision_limits.py all pass (whole folder tests/asks: 1036 passed).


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
