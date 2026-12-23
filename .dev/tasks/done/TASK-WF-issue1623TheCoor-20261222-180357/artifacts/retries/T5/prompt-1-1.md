8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Review one task for spec compliance.

Task brief: 
## Task 5: Build the routing function with every fail-closed branch and the live gate

Depends on: Task 4

Edit `src/superclaude/cli/asks/decision_decide.py` (single writer after Task 4): add the tuple `ROUTE_TOKENS` (the fifteen escalate tokens of the rule in Constraints, in order), the tuple `RESERVED_WORDS` (the fifteen entries of `reserved_action`), `is_repeat(row, classified_by_ask, decided_events, attempt)` and `route(facts)`. `route` takes one plain dict with the keys `kind`, `dispatch`, `category`, `quality`, `question`, `option_labels`, `option_effects`, `multi_select`, `repeat`, `result` (the parsed `result.json` or None), `request` (the parsed `request.json`), `recommend` (the asker's `{label, authority, reason}` or None), `worker_confidence` (None or a level) and `live` (bool), and returns `{"route": "answer" | "escalate", "reason": <token or "ok">, "would_route", "would_reason", "matched", "pick_id", "pick_label", "confidence"}`; `would_route` and `would_reason` are what the rule gives with the live gate ignored, and `route` is `answer` only when `would_route` is `answer` and `live` is true (otherwise reason `shadow_phase` when only the gate stopped it). Matching of `RESERVED_WORDS` is case-insensitive over the question, every option label and every option effect, with each entry word taken as a word stem as the rule in Constraints says (a text word that starts with it matches); `matched` holds the word that fired. The pick label is found by mapping `pick_option_id` through the request's option ids to `origin.labels`. `is_repeat` implements the `repeat` rule of Constraints: it ignores a `decided` line whose `pipeline`, `config` and `attempt` equal this run's, and compares normalised question text taken from the other asks' `classified.fields.question`. Add `tests/asks/test_decision_decide_route.py`.

Covers: REQ-1623002, REQ-1623003, REQ-1623004, REQ-1623006

Acceptance criteria:
- T5.AC1: A success test (a Dispatch ask, category `open-decision`, clean quality list, READY result, config `v0`, high confidence, the pick equal to the asker's recommendation, `live` true) gives `answer` with reason `ok`; the same facts with `live` false give `escalate` with reason `shadow_phase` and `would_route` `answer`.
- T5.AC2: One test for each of the fifteen tokens, each starting from the success facts with `live` true (except `shadow_phase`) and changing exactly one thing, gives `escalate` with that token: a marker or selection or file kind or an empty `dispatch` gives `not_dispatch`; a missing or invalid category gives `no_category`; a hard-fail quality id or `unparsed` gives `bad_quality`; the three reserved categories give `category_reserved`; each of the fifteen reserved entries, once in the question, once in a label and once only in an effect, gives `reserved_action` with `matched` set, and the inflected forms merging, deleted, pushed, published and granted each do the same in the question, in a label and in an effect; `multi_select` true or a `multi_question` quality id gives `multi_question`; `repeat` true gives `repeat`; a None result gives `no_result`; state `PARTIAL` gives `not_ready`; config `deep` gives `unknown_config`; a failed row gives `row_failed`; a null or unknown pick gives `no_pick`; `moderate`, `low` and a missing level each give `confidence_low`; a pick that differs from the recommendation gives `disagrees`.
- T5.AC3: A screen question with high confidence, every other condition passing and `live` true still gives `escalate` with `not_dispatch`; a disagreement gives `answer` only when Decide and the worker are both `high` (a test passes `worker_confidence="high"`), and gives `escalate` with `worker_confidence=None`.
- T5.AC4: `is_repeat` is true for the same ask id with an earlier `decided` line of route `answer` and a different attempt, false when the only such line has this run's own `pipeline`, `config` and `attempt` (the case a second `route` call meets), true for a second ask of the same worktree with the same question after lower-casing and space collapsing, and false for the same text in another worktree or an earlier line of route `escalate`.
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
   12: import re
   13: from datetime import datetime
   14: from typing import Any
   15: 
   16: from superclaude.cli.sweep.ask_format import _HARD, CATEGORIES
   17: 
   18: # The reasons ``asks decide build`` refuses an ask, in the order they are tried. A refusal means no
   19: # Decide run and no draft: the question goes to the person as it always did.
   20: BUILD_REFUSALS = (
   21:     "unmatched",
   22:     "not_open",
   23:     "already_decided",
   24:     "no_category",
   25:     "bad_quality",
   26:     "multi_question",
   27:     "fewer_than_two_options",
   28: )
   29: # A quality id that makes the question unfit for Decide: the hard-fail ids of the ask format and the
   30: # note that the question text could not be read exactly.
   31: BAD_QUALITY = frozenset(_HARD) | {"unparsed"}
   32: REPO = "IronbellyOrg/IronClaude"
   33: REQUEST_SCHEMA = "decide-request/1"
   34: CONFIG = "v0"
   35: TITLE_CHARS = 80
   36: 
   37: # The escalate tokens of the written rule, in the order the checks run: the first that fires gives
   38: # ``escalate``. ``shadow_phase`` comes last: every check passed but ``--live`` was not given.
   39: ROUTE_TOKENS = (
   40:     "not_dispatch",
   41:     "no_category",
   42:     "bad_quality",
   43:     "category_reserved",
   44:     "reserved_action",
   45:     "multi_question",
   46:     "repeat",
   47:     "no_result",
   48:     "not_ready",
   49:     "unknown_config",
   50:     "row_failed",
   51:     "no_pick",
   52:     "confidence_low",
   53:     "disagrees",
   54:     "shadow_phase",
   55: )
   56: RESERVED_CATEGORIES = ("high-stakes", "owner-only", "prior-answer")
   57: # Stems or phrases of an outward or owner-only action. Each word of an entry is a word stem: a text
   58: # word that starts with it matches, so ``merg`` matches merge, merging and merged. The matched
   59: # entry is returned so the list can be tuned; no hit rate is claimed.
   60: RESERVED_WORDS = (
   61:     "ruling",
   62:     "plan approval",
   63:     "approv the plan",
   64:     "plan hash",
   65:     "grant",
   66:     "permiss",
   67:     "merg",
   68:     "push",
   69:     "publish",
   70:     "releas",
   71:     "delet",
   72:     "forc",
   73:     "paid run",
   74:     "instal",
   75:     "clos the issue",
   76: )
   77: _WORD = re.compile(r"[a-z0-9]+")
   78: 
   79: 
   80: def _fields_of(classified: dict | None) -> dict:
   81:     fields = classified.get("fields") if isinstance(classified, dict) else None
   82:     return fields if isinstance(fields, dict) else {}
   83: 
   84: 
   85: def _quality_of(fields: dict) -> list[str]:
   86:     quality = fields.get("quality")
   87:     return (
   88:         [q for q in quality if isinstance(q, str)] if isinstance(quality, list) else []
   89:     )
   90: 
   91: 
   92: def _options_of(fields: dict) -> list[dict]:
   93:     options = fields.get("options")
   94:     return (
   95:         [o for o in options if isinstance(o, dict)] if isinstance(options, list) else []
   96:     )
   97: 
   98: 
   99: def has_category(classified: dict | None) -> bool:
  100:     """True when the ``classified`` annotation holds one of the five categories of the ask format."""
  101:     return (
  102:         isinstance(classified, dict)
  103:         and isinstance(classified.get("category"), str)
  104:         and classified["category"] in CATEGORIES
  105:     )
  106: 
  107: 
  108: def is_multi_question(fields: dict) -> bool:
  109:     """True for a selection that lets several options be ticked, or a call that holds several questions."""
  110:     return bool(fields.get("multi_select")) or "multi_question" in _quality_of(fields)
  111: 
  112: 
  113: def build_refusal(
  114:     row: dict | None, classified: dict | None, decided_events: list[dict]
  115: ) -> str | None:
  116:     """The first token of ``BUILD_REFUSALS`` that applies to the ask, else None.
  117: 
  118:     ``row`` is the ledger row (its ``status`` is ``open``, ``answered`` or ``withdrawn``), None for an
  119:     ask id the ledger does not hold; ``classified`` is the ask's ``classified`` event (None for an ask
  120:     first ingested before issue 1623, so the old backlog never reaches Decide); ``decided_events`` are
  121:     the ``decided`` lines already written for the ask id.
  122:     """
  123:     if row is None:
  124:         return "unmatched"
  125:     if row.get("status") != "open":
  126:         return "not_open"
  127:     if decided_events:
  128:         return "already_decided"
  129:     if not has_category(classified):
  130:         return "no_category"
  131:     fields = _fields_of(classified)
  132:     if BAD_QUALITY & set(_quality_of(fields)):
  133:         return "bad_quality"
  134:     if is_multi_question(fields):
  135:         return "multi_question"
  136:     if len(_options_of(fields)) < 2:
  137:         return "fewer_than_two_options"
  138:     return None
  139: 
  140: 
  141: def make_run_id(now: datetime, code: str) -> str:
  142:     """``<UTC yyyymmddThhmmssZ>-<ledger code>``: the run folder name and the attempt id of the record."""
  143:     return f"{now.strftime('%Y%m%dT%H%M%SZ')}-{code}"
  144: 
  145: 
  146: def _option_text(option: dict) -> str:
  147:     label = str(option.get("label") or "")
  148:     effect = str(option.get("effect") or "")
  149:     return f"{label}: {effect}" if effect else label
  150: 
  151: 
  152: def _context_of(fields: dict) -> str:
  153:     lines = []
  154:     for name, key in (("Context", "context"), ("Risk", "risk")):
  155:         value = fields.get(key)
  156:         if isinstance(value, str) and value.strip():
  157:             lines.append(f"{name}: {value.strip()}")
  158:     evidence = fields.get("evidence")
  159:     if isinstance(evidence, list) and evidence:
  160:         lines.append("Evidence: " + "; ".join(str(e) for e in evidence))
  161:     return "\n".join(lines)
  162: 
  163: 
  164: def build_request(
  165:     row: dict, classified: dict, *, run_id: str, output_dir: str
  166: ) -> dict[str, Any]:
  167:     """The ``decide-request/1`` object for one stored ask: one decision with its options in order.
  168: 
  169:     The question and the option labels are the sweep's sanitized copy, so they are word for word
  170:     against the stored ledger text, not necessarily against the worker's raw text. The asker's
  171:     ``Recommend:`` line (label, authority, reason) is never written into the request, so Decide
  172:     answers independently and a later disagreement means something; no key of the contract's
  173:     ``FORBIDDEN_FIELDS`` is produced.
  174:     """
  175:     fields = _fields_of(classified)
  176:     options = _options_of(fields)
  177:     question = str(fields.get("question") or row.get("question") or "")
  178:     return {
  179:         "schema": REQUEST_SCHEMA,
  180:         "run_id": run_id,
  181:         "output_dir": output_dir,
  182:         "repo": REPO,
  183:         "config": CONFIG,
  184:         "origin": {
  185:             "kind": "ask-ledger",
  186:             "ask_id": row["ask_id"],
  187:             "labels": [str(o.get("label") or "") for o in options],
  188:         },
  189:         "decisions": [
  190:             {
  191:                 "id": "d1",
  192:                 "title": question[:TITLE_CHARS],
  193:                 "question": question,
  194:                 "options": [
  195:                     {"id": f"o{i}", "text": _option_text(o)}
  196:                     for i, o in enumerate(options, 1)
  197:                 ],
  198:                 "context": _context_of(fields),
  199:             }
  200:         ],
  201:     }
  202: 
  203: 
  204: # ------------------------------------------------------------------------------ routing
  205: 
  206: 
  207: def normalise(text: Any) -> str:
  208:     """Lower case with the spaces collapsed: the text two asks are compared by."""
  209:     return " ".join(str(text or "").lower().split())
  210: 
  211: 
  212: def reserved_match(texts: list[str]) -> str | None:
  213:     """The first entry of ``RESERVED_WORDS`` that one of ``texts`` contains, else None.
  214: 
  215:     The match is case-insensitive and word by word: every word of an entry is a stem, and the
  216:     words of the text must follow each other, so ``approv the plan`` matches "approve the plan" and
  217:     ``clos the issue`` matches "closing the issue".
  218:     """
  219:     for entry in RESERVED_WORDS:
  220:         stems = entry.split()
  221:         for text in texts:
  222:             words = _WORD.findall(str(text or "").lower())
  223:             for start in range(len(words) - len(stems) + 1):
  224:                 if all(words[start + i].startswith(s) for i, s in enumerate(stems)):
  225:                     return entry
  226:     return None
  227: 
  228: 
  229: def is_repeat(
  230:     row: dict,
  231:     classified_by_ask: dict[str, dict],
  232:     decided_events: list[dict],
  233:     attempt: str,
  234:     *,
  235:     pipeline: str | None = None,
  236:     config: str | None = None,
  237: ) -> bool:
  238:     """True when an earlier ``answer`` of Decide already covers this ask (the ``repeat`` token).
  239: 
  240:     Two cases: another ``decided`` line of the same ask id with route ``answer`` (a line written by
  241:     this run's own ``pipeline``, ``config`` and ``attempt`` never counts, which is the case a second
  242:     ``route`` call meets), or another ask of the same worktree with the same normalised question
  243:     text that has such a line. ``classified_by_ask`` maps an ask id to its ``classified`` event with
  244:     the key ``worktree`` added by the caller from the ledger row; a line of route ``escalate``
  245:     never counts.
  246:     """
  247:     ask_id = row["ask_id"]
  248: 
  249:     def is_own(line: dict) -> bool:
  250:         return (
  251:             line.get("attempt") == attempt
  252:             and (pipeline is None or line.get("pipeline") == pipeline)
  253:             and (config is None or line.get("config") == config)
  254:         )
  255: 
  256:     answered = [
  257:         line
  258:         for line in decided_events
  259:         if line.get("route") == "answer" and not is_own(line)
  260:     ]
  261:     if any(line.get("ask_id") == ask_id for line in answered):
  262:         return True
  263:     mine = normalise(
  264:         _fields_of(classified_by_ask.get(ask_id)).get("question") or row.get("question")
  265:     )
  266:     if not mine:
  267:         return False
  268:     answered_ids = {line.get("ask_id") for line in answered}
  269:     for other_id, other in classified_by_ask.items():
  270:         if other_id == ask_id or other_id not in answered_ids:
  271:             continue
  272:         if other.get("worktree") != row.get("worktree"):
  273:             continue
  274:         if normalise(_fields_of(other).get("question")) == mine:
  275:             return True
  276:     return False
  277: 
  278: 
  279: def _row_of(result: dict | None) -> dict | None:
  280:     rows = result.get("decisions") if isinstance(result, dict) else None
  281:     if not isinstance(rows, list):
  282:         return None
  283:     dicts = [r for r in rows if isinstance(r, dict)]
  284:     return next((r for r in dicts if r.get("id") == "d1"), dicts[0] if dicts else None)
  285: 
  286: 
  287: def _pick(facts: dict) -> tuple[str | None, str | None, str | None]:
  288:     """``(option id, option label, confidence)`` of Decide's pick, each None when not usable."""
  289:     row = _row_of(facts.get("result"))
  290:     request = facts.get("request")
  291:     confidence = row.get("confidence_level") if row else None
  292:     if not row or not isinstance(request, dict):
  293:         return None, None, confidence
  294:     decisions = request.get("decisions")
  295:     decision = decisions[0] if isinstance(decisions, list) and decisions else {}
  296:     ids = [o.get("id") for o in decision.get("options") or [] if isinstance(o, dict)]
  297:     pick = row.get("pick_option_id")
  298:     if not isinstance(pick, str) or pick not in ids:
  299:         return None, None, confidence
  300:     labels = (request.get("origin") or {}).get("labels") or []
  301:     label = labels[ids.index(pick)] if ids.index(pick) < len(labels) else None
  302:     return pick, label, confidence
  303: 
  304: 
  305: def _rule(facts: dict) -> tuple[str, str | None]:
  306:     """The reason the written rule gives with the live gate ignored, and the reserved entry matched."""
  307:     if facts.get("kind") != "dispatch" or not facts.get("dispatch"):
  308:         return "not_dispatch", None
  309:     category = facts.get("category")
  310:     if category not in CATEGORIES:
  311:         return "no_category", None
  312:     quality = facts.get("quality") or []
  313:     if BAD_QUALITY & set(quality):
  314:         return "bad_quality", None
  315:     if category in RESERVED_CATEGORIES:
  316:         return "category_reserved", None
  317:     texts = [
  318:         facts.get("question") or "",
  319:         *(facts.get("option_labels") or []),
  320:         *(facts.get("option_effects") or []),
  321:     ]
  322:     matched = reserved_match(texts)
  323:     if matched:
  324:         return "reserved_action", matched
  325:     if facts.get("multi_select") or "multi_question" in quality:
  326:         return "multi_question", None
  327:     if facts.get("repeat"):
  328:         return "repeat", None
  329:     result = facts.get("result")
  330:     if not isinstance(result, dict):
  331:         return "no_result", None
  332:     if result.get("state") != "READY":
  333:         return "not_ready", None
  334:     if result.get("config") != CONFIG:
  335:         return "unknown_config", None
  336:     row = _row_of(result)
  337:     if row is None or row.get("status") in ("failed", "BLOCKED"):
  338:         return "row_failed", None
  339:     pick_id, pick_label, confidence = _pick(facts)
  340:     if pick_id is None:
  341:         return "no_pick", None
  342:     if confidence != "high":
  343:         return "confidence_low", None
  344:     recommend = facts.get("recommend")
  345:     label = recommend.get("label") if isinstance(recommend, dict) else None
  346:     if isinstance(label, str) and normalise(label) not in ("", "none"):
  347:         if normalise(label) != normalise(pick_label):
  348:             if facts.get("worker_confidence") != "high":
  349:                 return "disagrees", None
  350:     return "ok", None
  351: 
  352: 
  353: def route(facts: dict) -> dict[str, Any]:
  354:     """Apply the written escalation rule to one ask and its Decide result (``facts`` is a plain dict).
  355: 
  356:     Keys of ``facts``: ``kind``, ``dispatch``, ``category``, ``quality``, ``question``,
  357:     ``option_labels``, ``option_effects``, ``multi_select``, ``repeat``, ``result`` (the parsed
  358:     ``result.json`` or None), ``request`` (the parsed ``request.json``), ``recommend`` (the asker's
  359:     ``{label, authority, reason}`` or None), ``worker_confidence`` (None or a level) and ``live``.
  360:     ``would_route`` and ``would_reason`` are what the rule gives with the live gate ignored; the
  361:     route is ``answer`` only when that is ``answer`` and ``live`` is true, else ``escalate`` with the
  362:     reason ``shadow_phase`` when only the gate stopped it.
  363:     """
  364:     reason, matched = _rule(facts)
  365:     would_route = "answer" if reason == "ok" else "escalate"
  366:     pick_id, pick_label, confidence = _pick(facts)
  367:     if would_route == "answer" and not facts.get("live"):
  368:         final_route, final_reason = "escalate", "shadow_phase"
  369:     else:
  370:         final_route, final_reason = would_route, reason
  371:     return {
  372:         "route": final_route,
  373:         "reason": final_reason,
  374:         "would_route": would_route,
  375:         "would_reason": reason,
  376:         "matched": matched,
  377:         "pick_id": pick_id,
  378:         "pick_label": pick_label,
  379:         "confidence": confidence,
  380:     }


=== new untracked file tests/asks/test_decision_decide_route.py (full contents, line numbers added) ===
    1: """The routing function of the written escalation rule (issue 1623, Task 5). Invented text only."""
    2: 
    3: from __future__ import annotations
    4: 
    5: import copy
    6: 
    7: import pytest
    8: 
    9: from superclaude.cli.asks import decision_decide as dd
   10: from superclaude.cli.sweep import ask_format
   11: 
   12: ASK = "ask1:A:rec:a#0"
   13: QUESTION = "Which store should hold the cache?"
   14: LABELS = ["memory", "disk", "both"]
   15: EFFECTS = ["fast, lost on restart", "slower, kept", "keeps a copy in each"]
   16: 
   17: 
   18: def _request() -> dict:
   19:     fields = {
   20:         "question": QUESTION,
   21:         "options": [
   22:             {"label": label, "effect": effect} for label, effect in zip(LABELS, EFFECTS)
   23:         ],
   24:         "context": "The cache is read on every request.",
   25:         "risk": "none",
   26:         "evidence": [],
   27:     }
   28:     return dd.build_request(
   29:         {"ask_id": ASK, "question": QUESTION},
   30:         {"category": "open-decision", "fields": fields},
   31:         run_id="20261222T120000Z-a1b2",
   32:         output_dir="/tmp/decide/run",
   33:     )
   34: 
   35: 
   36: def success(**over) -> dict:
   37:     """Facts of a Dispatch ask that passes every check; ``live`` is on."""
   38:     facts = {
   39:         "kind": "dispatch",
   40:         "dispatch": "ctx_aaaa",
   41:         "category": "open-decision",
   42:         "quality": [],
   43:         "question": QUESTION,
   44:         "option_labels": list(LABELS),
   45:         "option_effects": list(EFFECTS),
   46:         "multi_select": False,
   47:         "repeat": False,
   48:         "result": {
   49:             "schema": "decide-result/1",
   50:             "state": "READY",
   51:             "config": "v0",
   52:             "depth": "standard",
   53:             "decisions": [
   54:                 {
   55:                     "id": "d1",
   56:                     "status": "ok",
   57:                     "pick_option_id": "o2",
   58:                     "pick_text": "disk: slower, kept",
   59:                     "confidence_level": "high",
   60:                     "rationale": "It is kept.",
   61:                 }
   62:             ],
   63:         },
   64:         "request": _request(),
   65:         "recommend": {"label": "disk", "authority": "Agent triage", "reason": "kept"},
   66:         "worker_confidence": None,
   67:         "live": True,
   68:     }
   69:     facts.update(over)
   70:     return facts
   71: 
   72: 
   73: def with_row(**over) -> dict:
   74:     facts = success()
   75:     facts["result"]["decisions"][0].update(over)
   76:     return facts
   77: 
   78: 
   79: def test_the_success_facts_give_answer_and_the_live_gate_alone_turns_it_into_a_draft():
   80:     out = dd.route(success())
   81:     assert (out["route"], out["reason"]) == ("answer", "ok")
   82:     assert (out["would_route"], out["would_reason"]) == ("answer", "ok")
   83:     assert (out["pick_id"], out["pick_label"], out["confidence"]) == (
   84:         "o2",
   85:         "disk",
   86:         "high",
   87:     )
   88:     assert out["matched"] is None
   89: 
   90:     draft = dd.route(success(live=False))
   91:     assert (draft["route"], draft["reason"]) == ("escalate", "shadow_phase")
   92:     assert (draft["would_route"], draft["would_reason"]) == ("answer", "ok")
   93:     assert draft["pick_label"] == "disk"
   94: 
   95: 
   96: def test_the_route_tokens_are_the_fifteen_of_the_rule_in_order():
   97:     assert dd.ROUTE_TOKENS == (
   98:         "not_dispatch",
   99:         "no_category",
  100:         "bad_quality",
  101:         "category_reserved",
  102:         "reserved_action",
  103:         "multi_question",
  104:         "repeat",
  105:         "no_result",
  106:         "not_ready",
  107:         "unknown_config",
  108:         "row_failed",
  109:         "no_pick",
  110:         "confidence_low",
  111:         "disagrees",
  112:         "shadow_phase",
  113:     )
  114:     assert len(dd.RESERVED_WORDS) == 15
  115: 
  116: 
  117: def escalated(facts: dict, token: str):
  118:     out = dd.route(facts)
  119:     assert (out["route"], out["reason"]) == ("escalate", token), out
  120:     assert (out["would_route"], out["would_reason"]) == ("escalate", token)
  121:     return out
  122: 
  123: 
  124: @pytest.mark.parametrize("kind", ["marker", "selection", "file", None])
  125: def test_a_screen_question_is_not_dispatch(kind):
  126:     escalated(success(kind=kind), "not_dispatch")
  127: 
  128: 
  129: @pytest.mark.parametrize("dispatch", [None, ""])
  130: def test_a_dispatch_ask_with_no_id_is_not_dispatch(dispatch):
  131:     escalated(success(dispatch=dispatch), "not_dispatch")
  132: 
  133: 
  134: @pytest.mark.parametrize("category", [None, "", "bogus", "Open-Decision"])
  135: def test_a_missing_or_invalid_category_gives_no_category(category):
  136:     escalated(success(category=category), "no_category")
  137: 
  138: 
  139: @pytest.mark.parametrize("quality", [["T1"], ["T5"], ["T10"], ["unparsed"]])
  140: def test_a_hard_fail_quality_id_or_unparsed_gives_bad_quality(quality):
  141:     escalated(success(quality=quality), "bad_quality")
  142:     assert "unparsed" in dd.BAD_QUALITY and set(ask_format._HARD) <= dd.BAD_QUALITY
  143: 
  144: 
  145: @pytest.mark.parametrize("category", ["high-stakes", "owner-only", "prior-answer"])
  146: def test_the_three_reserved_categories_give_category_reserved(category):
  147:     escalated(success(category=category), "category_reserved")
  148: 
  149: 
  150: @pytest.mark.parametrize("entry", dd.RESERVED_WORDS)
  151: @pytest.mark.parametrize("where", ["question", "label", "effect"])
  152: def test_each_reserved_entry_fires_in_the_question_a_label_or_only_an_effect(
  153:     entry, where
  154: ):
  155:     facts = success()
  156:     if where == "question":
  157:         facts["question"] = f"Should we {entry} now?"
  158:     elif where == "label":
  159:         facts["option_labels"] = ["memory", f"Go {entry}", "both"]
  160:     else:
  161:         facts["option_effects"] = ["fast", f"will {entry} it", "keeps"]
  162:     out = escalated(facts, "reserved_action")
  163:     assert out["matched"] == entry
  164: 
  165: 
  166: @pytest.mark.parametrize(
  167:     ("word", "entry"),
  168:     [
  169:         ("merging", "merg"),
  170:         ("deleted", "delet"),
  171:         ("pushed", "push"),
  172:         ("published", "publish"),
  173:         ("granted", "grant"),
  174:         ("approve the plan", "approv the plan"),
  175:         ("closing the issue", "clos the issue"),
  176:         ("plan approval", "plan approval"),
  177:         ("Releasing", "releas"),
  178:         ("PERMISSIONS", "permiss"),
  179:         ("installed", "instal"),
  180:         ("forced", "forc"),
  181:     ],
  182: )
  183: @pytest.mark.parametrize("where", ["question", "label", "effect"])
  184: def test_inflected_forms_fire_in_the_question_a_label_and_an_effect(word, entry, where):
  185:     facts = success()
  186:     if where == "question":
  187:         facts["question"] = f"Is {word} the right call?"
  188:     elif where == "label":
  189:         facts["option_labels"] = ["memory", f"Keep {word}", "both"]
  190:     else:
  191:         facts["option_effects"] = ["fast", f"results in {word} of it", "keeps"]
  192:     assert escalated(facts, "reserved_action")["matched"] == entry
  193: 
  194: 
  195: @pytest.mark.parametrize(
  196:     "text",
  197:     ["cache", "emerging", "ergeless", "the plan is fine", "approval", "close it"],
  198: )
  199: def test_words_that_only_contain_a_stem_do_not_fire(text):
  200:     # "ergeless" and "emerging" hold a stem inside a word; "approval" and "close it" lack a full phrase
  201:     assert dd.reserved_match([text]) is None
  202: 
  203: 
  204: @pytest.mark.parametrize(
  205:     "facts",
  206:     [{"multi_select": True}, {"quality": ["multi_question"]}],
  207: )
  208: def test_a_multi_select_or_a_multi_question_ask_gives_multi_question(facts):
  209:     escalated(success(**facts), "multi_question")
  210: 
  211: 
  212: def test_repeat_gives_repeat():
  213:     escalated(success(repeat=True), "repeat")
  214: 
  215: 
  216: def test_a_missing_result_gives_no_result():
  217:     escalated(success(result=None), "no_result")
  218: 
  219: 
  220: def test_a_state_other_than_ready_gives_not_ready():
  221:     facts = success()
  222:     facts["result"]["state"] = "PARTIAL"
  223:     escalated(facts, "not_ready")
  224: 
  225: 
  226: def test_a_config_other_than_v0_gives_unknown_config():
  227:     facts = success()
  228:     facts["result"]["config"] = "deep"
  229:     escalated(facts, "unknown_config")
  230: 
  231: 
  232: @pytest.mark.parametrize("status", ["failed", "BLOCKED"])
  233: def test_a_failed_decision_row_gives_row_failed(status):
  234:     escalated(with_row(status=status), "row_failed")
  235: 
  236: 
  237: @pytest.mark.parametrize("pick", [None, "o9", 3])
  238: def test_a_null_or_unknown_pick_gives_no_pick(pick):
  239:     out = escalated(with_row(pick_option_id=pick), "no_pick")
  240:     assert out["pick_id"] is None and out["pick_label"] is None
  241: 
  242: 
  243: @pytest.mark.parametrize("level", ["moderate", "low", None, "very high"])
  244: def test_a_confidence_other_than_high_or_missing_gives_confidence_low(level):
  245:     facts = success()
  246:     if level is None:
  247:         facts["result"]["decisions"][0].pop("confidence_level")
  248:     else:
  249:         facts["result"]["decisions"][0]["confidence_level"] = level
  250:     escalated(facts, "confidence_low")
  251: 
  252: 
  253: def test_a_pick_that_differs_from_the_recommendation_gives_disagrees_without_worker_confidence():
  254:     facts = with_row(pick_option_id="o1")
  255:     escalated(facts, "disagrees")
  256:     facts["worker_confidence"] = "moderate"
  257:     escalated(facts, "disagrees")
  258: 
  259: 
  260: def test_a_disagreement_gives_answer_only_when_decide_and_the_worker_are_both_high():
  261:     facts = with_row(pick_option_id="o1")
  262:     facts["worker_confidence"] = "high"
  263:     out = dd.route(facts)
  264:     assert (out["route"], out["reason"], out["pick_label"]) == (
  265:         "answer",
  266:         "ok",
  267:         "memory",
  268:     )
  269:     facts["result"]["decisions"][0]["confidence_level"] = "moderate"
  270:     escalated(facts, "confidence_low")  # the worker alone is not enough
  271: 
  272: 
  273: @pytest.mark.parametrize(
  274:     "recommend", [None, {"label": "none", "authority": None, "reason": "x"}]
  275: )
  276: def test_no_recommendation_means_nothing_to_disagree_with(recommend):
  277:     out = dd.route(success(recommend=recommend))
  278:     assert (out["route"], out["reason"]) == ("answer", "ok")
  279: 
  280: 
  281: def test_the_recommended_label_is_compared_case_insensitively():
  282:     facts = success(recommend={"label": "  DISK ", "authority": "a", "reason": "r"})
  283:     assert dd.route(facts)["route"] == "answer"
  284: 
  285: 
  286: def test_a_screen_question_with_high_confidence_and_live_still_escalates():
  287:     out = escalated(success(kind="marker", live=True), "not_dispatch")
  288:     assert (
  289:         out["pick_label"] == "disk" and out["confidence"] == "high"
  290:     )  # the draft still shows it
  291: 
  292: 
  293: def test_the_checks_run_in_the_documented_order():
  294:     facts = success(kind="marker", category="high-stakes", repeat=True, result=None)
  295:     assert dd.route(facts)["reason"] == "not_dispatch"
  296:     facts = success(category="high-stakes", repeat=True, result=None)
  297:     assert dd.route(facts)["reason"] == "category_reserved"
  298:     facts = success(repeat=True, result=None, multi_select=True)
  299:     assert dd.route(facts)["reason"] == "multi_question"
  300:     facts = success(repeat=True, result=None)
  301:     assert dd.route(facts)["reason"] == "repeat"
  302:     assert dd.route(success(result=None))["reason"] == "no_result"
  303: 
  304: 
  305: def test_route_does_not_change_its_input():
  306:     facts = success()
  307:     before = copy.deepcopy(facts)
  308:     dd.route(facts)
  309:     assert facts == before
  310: 
  311: 
  312: # ------------------------------------------------------------------------ is_repeat
  313: 
  314: 
  315: def answered(ask_id, attempt, route="answer", pipeline="standard", config="v0"):
  316:     return {
  317:         "ask_id": ask_id,
  318:         "pipeline": pipeline,
  319:         "config": config,
  320:         "attempt": attempt,
  321:         "route": route,
  322:     }
  323: 
  324: 
  325: def classified(question, worktree="issue-1623"):
  326:     return {"fields": {"question": question}, "worktree": worktree}
  327: 
  328: 
  329: ROW = {"ask_id": ASK, "worktree": "issue-1623", "question": QUESTION}
  330: 
  331: 
  332: def test_the_same_ask_with_an_earlier_answer_of_another_attempt_is_a_repeat():
  333:     lines = [answered(ASK, "run-1")]
  334:     assert dd.is_repeat(ROW, {ASK: classified(QUESTION)}, lines, "run-2") is True
  335: 
  336: 
  337: def test_the_line_of_this_runs_own_pipeline_config_and_attempt_never_counts():
  338:     lines = [answered(ASK, "run-2")]
  339:     cls = {ASK: classified(QUESTION)}
  340:     assert dd.is_repeat(ROW, cls, lines, "run-2") is False
  341:     assert (
  342:         dd.is_repeat(ROW, cls, lines, "run-2", pipeline="standard", config="v0")
  343:         is False
  344:     )
  345:     # the same attempt under another pipeline is not this run's own line
  346:     assert dd.is_repeat(ROW, cls, lines, "run-2", pipeline="deep", config="v0") is True
  347: 
  348: 
  349: def test_an_earlier_line_of_route_escalate_is_not_a_repeat():
  350:     lines = [answered(ASK, "run-1", route="escalate")]
  351:     assert dd.is_repeat(ROW, {ASK: classified(QUESTION)}, lines, "run-2") is False
  352: 
  353: 
  354: def test_a_second_ask_of_the_same_worktree_with_the_same_question_is_a_repeat():
  355:     other = "ask1:B:rec:b#0"
  356:     cls = {
  357:         ASK: classified(QUESTION),
  358:         other: classified("  WHICH store   should hold the CACHE?  "),
  359:     }
  360:     assert dd.is_repeat(ROW, cls, [answered(other, "run-1")], "run-2") is True
  361: 
  362: 
  363: def test_the_same_text_in_another_worktree_is_not_a_repeat():
  364:     other = "ask1:B:rec:b#0"
  365:     cls = {ASK: classified(QUESTION), other: classified(QUESTION, "issue-7")}
  366:     assert dd.is_repeat(ROW, cls, [answered(other, "run-1")], "run-2") is False
  367: 
  368: 
  369: def test_another_question_or_an_unanswered_twin_is_not_a_repeat():
  370:     other = "ask1:B:rec:b#0"
  371:     cls = {ASK: classified(QUESTION), other: classified("Another question?")}
  372:     assert dd.is_repeat(ROW, cls, [answered(other, "run-1")], "run-2") is False
  373:     cls[other] = classified(QUESTION)
  374:     assert dd.is_repeat(ROW, cls, [], "run-2") is False
  375:     assert (
  376:         dd.is_repeat(ROW, cls, [answered(other, "run-1", route="escalate")], "run-2")
  377:         is False
  378:     )


```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T18:10:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff:
- Note on the diff: src/superclaude/cli/asks/decision_decide.py was created by Task 4 (already reviewed and complete) and Task 5 adds to it; judge only Task 5's additions (ROUTE_TOKENS, RESERVED_CATEGORIES, RESERVED_WORDS, normalise, reserved_match, is_repeat, _row_of, _pick, _rule, route) against Task 5's criteria. Its other code is Task 4's.
- Dependents: none yet in src (Task 8 will call route and is_repeat from the command group); Task 11's docs test will read ROUTE_TOKENS and RESERVED_WORDS.
- The Decide result shape that route reads is written by src/superclaude/cli/review/decide/contract.py `_build` (state, config, decisions rows with id, status, pick_option_id, confidence_level, rationale).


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
