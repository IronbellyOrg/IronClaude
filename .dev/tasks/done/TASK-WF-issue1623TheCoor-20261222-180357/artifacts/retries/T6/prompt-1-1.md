8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Review one task for spec compliance.

Task brief: 
## Task 6: Build the reply texts for a Decide answer, a cited fact and an owner answer

Depends on: Task 5

Edit `src/superclaude/cli/asks/decision_decide.py` (single writer after Task 5): add `reply_text(kind, **parts)` with three kinds and no other. Kind `decide`: first line `Decide recommendation (not an owner decision; the owner has not reviewed it yet).`, then `Pick: <label>`, `Confidence: high`, `Why: <rationale>` (the result row's rationale, at most 150 words), and a line saying the owner sees it in the next report and that a later message from the coordinator overrules it. Kind `fact`: first line `Not an owner decision.`, then `Fact: <text>` and one or more `Source: <citation>` lines (it refuses with no source), then a line telling the worker to check the cited source itself, by reading the file, searching it or running `git show` before it acts, which is the owner's condition of 2026-12-17. Kind `owner`: first line `Owner answer, quoted from the ledger.`, then the effective answer verbatim (the answer of the last valid `corrected` event when the row has one, else that of its `answered` event, as `src/superclaude/cli/asks/decision_fold.py` applies it), then `Channel: <channel>` and `Date: <evidence_at>` of that same event; it refuses when the ask has no `answered` event. Every text ends with the line `Acknowledge this answer as WC-12 says.` The `decide` kind never carries any other Decide field than the pick label, the confidence and the rationale; the `fact` and `owner` kinds never carry a `pick`, `pick_text` or `rationale` at all. Add `tests/asks/test_decision_decide_reply.py`.

Covers: REQ-1623002, REQ-1623004

Acceptance criteria:
- T6.AC1: One test per kind checks the exact first line, the required lines in order and the closing acknowledgement line.
- T6.AC2: The `fact` kind with no source raises the refusal and builds no text; the `owner` kind for an open ask raises the refusal; the `owner` text contains the ledger's answer string character for character, including its internal spacing; a test with a later valid `corrected` event gives the corrected answer with that event's channel and date, not the first answer's.
- T6.AC3: A test shows the `fact` and `owner` texts contain none of the words `pick_text`, `rationale` or `Decide`, and the first line of the `decide` text names Decide and says it is not an owner decision.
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
  381: 
  382: 
  383: # ------------------------------------------------------------------------ reply texts
  384: 
  385: REPLY_KINDS = ("decide", "fact", "owner")
  386: ACK_LINE = "Acknowledge this answer as WC-12 says."
  387: MAX_RATIONALE_WORDS = 150
  388: _DECIDE_PARTS = frozenset({"pick", "confidence", "rationale"})
  389: _FACT_PARTS = frozenset({"fact", "sources"})
  390: _OWNER_PARTS = frozenset({"resolved"})
  391: 
  392: 
  393: class ReplyRefused(ValueError):
  394:     """The reply text cannot be built; ``reason`` is the token the command prints."""
  395: 
  396:     def __init__(self, reason: str):
  397:         super().__init__(reason)
  398:         self.reason = reason
  399: 
  400: 
  401: def _get(source: Any, key: str) -> Any:
  402:     if isinstance(source, dict):
  403:         return source.get(key)
  404:     return getattr(source, key, None)
  405: 
  406: 
  407: def reply_text(kind: str, **parts: Any) -> str:
  408:     """The text the coordinator sends a worker with ``orca orchestration reply``: one of three kinds.
  409: 
  410:     ``decide`` (parts ``pick``, ``confidence``, ``rationale``): a labelled Decide recommendation, never
  411:     the owner's answer; it carries no other Decide field. ``fact`` (parts ``fact``, ``sources``): a
  412:     cited fact labelled "Not an owner decision", refused with no source (owner answer OD-2, issue
  413:     917: the receiving worker checks the cited source itself). ``owner`` (part ``resolved``, the
  414:     folded ledger answer of the ask: ``status``, ``answer``, ``channel``, ``evidence_at``): the
  415:     owner's recorded words, quoted verbatim with channel and date; ``resolved`` is what the fold
  416:     applies, so a later valid ``corrected`` event wins over the first answer. It is refused unless
  417:     that effective status is ``answered``. Every text ends with the acknowledgement line.
  418:     Raises ``ReplyRefused``.
  419:     """
  420:     allowed = {"decide": _DECIDE_PARTS, "fact": _FACT_PARTS, "owner": _OWNER_PARTS}.get(
  421:         kind
  422:     )
  423:     if allowed is None:
  424:         raise ReplyRefused("unknown_kind")
  425:     extra = sorted(set(parts) - allowed)
  426:     if extra:
  427:         raise ReplyRefused(f"unknown_part:{extra[0]}")
  428:     if kind == "decide":
  429:         lines = _decide_lines(parts)
  430:     elif kind == "fact":
  431:         lines = _fact_lines(parts)
  432:     else:
  433:         lines = _owner_lines(parts)
  434:     return "\n".join([*lines, ACK_LINE])
  435: 
  436: 
  437: def _decide_lines(parts: dict) -> list[str]:
  438:     pick = str(parts.get("pick") or "").strip()
  439:     if not pick:
  440:         raise ReplyRefused("no_pick")
  441:     if parts.get("confidence") != "high":
  442:         raise ReplyRefused("confidence_not_high")
  443:     words = str(parts.get("rationale") or "").split()
  444:     why = " ".join(words[:MAX_RATIONALE_WORDS])
  445:     return [
  446:         "Decide recommendation (not an owner decision; the owner has not reviewed it yet).",
  447:         f"Pick: {pick}",
  448:         "Confidence: high",
  449:         f"Why: {why}",
  450:         "The owner sees this in the next report; a later message from the coordinator "
  451:         "overrules it.",
  452:     ]
  453: 
  454: 
  455: def _fact_lines(parts: dict) -> list[str]:
  456:     fact = str(parts.get("fact") or "").strip()
  457:     sources = [str(s).strip() for s in parts.get("sources") or [] if str(s).strip()]
  458:     if not fact:
  459:         raise ReplyRefused("no_fact")
  460:     if not sources:
  461:         raise ReplyRefused("no_source")
  462:     return [
  463:         "Not an owner decision.",
  464:         f"Fact: {fact}",
  465:         *(f"Source: {s}" for s in sources),
  466:         "Check each cited source yourself before you act: read the file, search it, or run "
  467:         "git show on it.",
  468:     ]
  469: 
  470: 
  471: def _owner_lines(parts: dict) -> list[str]:
  472:     resolved = parts.get("resolved")
  473:     answer = _get(resolved, "answer")
  474:     if (
  475:         resolved is None
  476:         or _get(resolved, "status") != "answered"
  477:         or not isinstance(answer, str)
  478:         or not answer
  479:     ):
  480:         raise ReplyRefused("not_answered")
  481:     return [
  482:         "Owner answer, quoted from the ledger.",
  483:         answer,
  484:         f"Channel: {_get(resolved, 'channel')}",
  485:         f"Date: {_get(resolved, 'evidence_at') or 'unknown'}",
  486:     ]


=== new untracked file tests/asks/test_decision_decide_reply.py (full contents, line numbers added) ===
    1: """The three reply texts of a coordinator that answers a Dispatch question (issue 1623, Task 6).
    2: 
    3: Invented text only. The owner kind reads the answer the ledger fold applies, so a correction wins.
    4: """
    5: 
    6: from __future__ import annotations
    7: 
    8: import re
    9: 
   10: import pytest
   11: 
   12: from superclaude.cli.asks import decision_decide as dd
   13: from superclaude.cli.asks.decision_fold import fold
   14: from superclaude.cli.asks.decision_record import build_event_id
   15: from superclaude.cli.asks.decision_store import append, read_source
   16: from tests.asks.test_decision_append import (
   17:     ASK,
   18:     AT,
   19:     LATER,
   20:     TRANSCRIPT,
   21:     answered,
   22:     asked,
   23: )
   24: 
   25: ACK = "Acknowledge this answer as WC-12 says."
   26: 
   27: 
   28: # ----------------------------------------------------------------------- decide kind
   29: 
   30: 
   31: def test_the_decide_text_has_the_exact_first_line_the_fields_in_order_and_the_ack_last():
   32:     text = dd.reply_text(
   33:         "decide",
   34:         pick="disk",
   35:         confidence="high",
   36:         rationale="It is kept\nacross restarts.",
   37:     )
   38:     lines = text.split("\n")
   39:     assert lines[0] == (
   40:         "Decide recommendation (not an owner decision; the owner has not reviewed it yet)."
   41:     )
   42:     assert lines[1:4] == [
   43:         "Pick: disk",
   44:         "Confidence: high",
   45:         "Why: It is kept across restarts.",
   46:     ]
   47:     assert "owner sees this in the next report" in lines[4]
   48:     assert "a later message from the coordinator overrules it" in lines[4]
   49:     assert lines[-1] == ACK and len(lines) == 6
   50: 
   51: 
   52: def test_the_decide_rationale_is_cut_to_150_words():
   53:     text = dd.reply_text(
   54:         "decide", pick="a", confidence="high", rationale=" ".join(["w"] * 400)
   55:     )
   56:     why = next(line for line in text.split("\n") if line.startswith("Why: "))
   57:     assert len(why.removeprefix("Why: ").split()) == 150
   58: 
   59: 
   60: @pytest.mark.parametrize(
   61:     ("parts", "reason"),
   62:     [
   63:         ({"pick": "", "confidence": "high", "rationale": "x"}, "no_pick"),
   64:         (
   65:             {"pick": "a", "confidence": "moderate", "rationale": "x"},
   66:             "confidence_not_high",
   67:         ),
   68:         ({"pick": "a", "rationale": "x"}, "confidence_not_high"),
   69:         (
   70:             {"pick": "a", "confidence": "high", "rationale": "x", "pick_text": "t"},
   71:             "unknown_part:pick_text",
   72:         ),
   73:     ],
   74: )
   75: def test_the_decide_kind_refuses_no_pick_low_confidence_and_any_other_decide_field(
   76:     parts, reason
   77: ):
   78:     with pytest.raises(dd.ReplyRefused) as err:
   79:         dd.reply_text("decide", **parts)
   80:     assert err.value.reason == reason
   81: 
   82: 
   83: def test_the_decide_text_names_decide_and_says_it_is_not_an_owner_decision():
   84:     first = dd.reply_text("decide", pick="a", confidence="high", rationale="r").split(
   85:         "\n"
   86:     )[0]
   87:     assert "Decide" in first and "not an owner decision" in first
   88: 
   89: 
   90: # ------------------------------------------------------------------------ fact kind
   91: 
   92: 
   93: def test_the_fact_text_has_the_label_the_fact_every_source_and_the_check_line():
   94:     text = dd.reply_text(
   95:         "fact", fact="The limit is 12 rows.", sources=["tests/a.py:691", "docs/b.md:3"]
   96:     )
   97:     lines = text.split("\n")
   98:     assert lines[0] == "Not an owner decision."
   99:     assert lines[1] == "Fact: The limit is 12 rows."
  100:     assert lines[2:4] == ["Source: tests/a.py:691", "Source: docs/b.md:3"]
  101:     assert "yourself before you act" in lines[4]
  102:     assert "git show" in lines[4]
  103:     assert lines[-1] == ACK and len(lines) == 6
  104: 
  105: 
  106: @pytest.mark.parametrize(
  107:     ("parts", "reason"),
  108:     [
  109:         ({"fact": "x", "sources": []}, "no_source"),
  110:         ({"fact": "x"}, "no_source"),
  111:         ({"fact": "x", "sources": ["  "]}, "no_source"),
  112:         ({"fact": "", "sources": ["a:1"]}, "no_fact"),
  113:         ({"fact": "x", "sources": ["a:1"], "pick": "p"}, "unknown_part:pick"),
  114:     ],
  115: )
  116: def test_the_fact_kind_with_no_source_raises_the_refusal_and_builds_no_text(
  117:     parts, reason
  118: ):
  119:     with pytest.raises(dd.ReplyRefused) as err:
  120:         dd.reply_text("fact", **parts)
  121:     assert err.value.reason == reason
  122: 
  123: 
  124: # ----------------------------------------------------------------------- owner kind
  125: 
  126: 
  127: def resolved_of(tmp_path, *, correct: str | None = None):
  128:     """The fold's applied answer for one ask answered in chat, optionally corrected later."""
  129:     path = tmp_path / "Coordinator.jsonl"
  130:     asked_event = asked(
  131:         0, at=AT, ask_id=ASK, event_id=build_event_id("asked", ask_id=ASK)
  132:     )
  133:     assert append(path, asked_event, by="coordinator:test").ok
  134:     first = {**answered("keep  the   disk\nstore"), "at": AT}
  135:     assert append(path, first, by="coordinator:test").ok
  136:     if correct is not None:
  137:         record = "e5f6a7b8-c9d0-4e1f-8a2b-3c4d5e6f7081"
  138:         correction = {
  139:             "event": "corrected",
  140:             "event_id": build_event_id("corrected", ask_id=ASK, record_uuid=record),
  141:             "ask_id": ASK,
  142:             "at": LATER,
  143:             "corrects": first["event_id"],
  144:             "status": "answered",
  145:             "answer": correct,
  146:             "channel": "chat",
  147:             "match": "bound_code",
  148:             "evidence_at": LATER,
  149:             "payload_hash": "a" * 64,
  150:             "evidence": {"record_uuid": record, "transcript": TRANSCRIPT},
  151:         }
  152:         assert append(path, correction, by="coordinator:test").ok
  153:     ledger = fold([("Coordinator.jsonl", read_source(path))])
  154:     return next(r for r in ledger.resolved if r.ask_id == ASK), ledger
  155: 
  156: 
  157: def test_the_owner_text_quotes_the_ledger_answer_character_for_character(tmp_path):
  158:     resolved, _ = resolved_of(tmp_path)
  159:     text = dd.reply_text("owner", resolved=resolved)
  160:     lines = text.split("\n")
  161:     assert lines[0] == "Owner answer, quoted from the ledger."
  162:     assert (
  163:         "keep  the   disk\nstore" in text
  164:     )  # internal spacing and the line break survive
  165:     assert lines[-3:] == ["Channel: chat", f"Date: {AT}", ACK]
  166: 
  167: 
  168: def test_a_later_valid_corrected_event_gives_the_corrected_answer_with_its_own_channel_and_date(
  169:     tmp_path,
  170: ):
  171:     resolved, _ = resolved_of(tmp_path, correct="use memory instead")
  172:     assert resolved.via == "corrected"
  173:     text = dd.reply_text("owner", resolved=resolved)
  174:     assert "use memory instead" in text
  175:     assert "keep  the   disk" not in text  # the first answer is superseded
  176:     assert text.split("\n")[-3:] == ["Channel: chat", f"Date: {LATER}", ACK]
  177: 
  178: 
  179: def test_the_owner_kind_for_an_open_ask_raises_the_refusal(tmp_path):
  180:     path = tmp_path / "Coordinator.jsonl"
  181:     event = asked(0, at=AT, ask_id=ASK, event_id=build_event_id("asked", ask_id=ASK))
  182:     assert append(path, event, by="coordinator:test").ok
  183:     ledger = fold([("Coordinator.jsonl", read_source(path))])
  184:     assert ledger.resolved == []
  185:     for resolved in (None, {}, {"status": "open", "answer": "x"}):
  186:         with pytest.raises(dd.ReplyRefused) as err:
  187:             dd.reply_text("owner", resolved=resolved)
  188:         assert err.value.reason == "not_answered"
  189: 
  190: 
  191: @pytest.mark.parametrize(
  192:     "resolved",
  193:     [
  194:         {"status": "withdrawn", "answer": "x", "channel": "chat"},
  195:         {"status": "answered", "answer": None, "channel": "chat"},
  196:         {"status": "answered", "answer": "", "channel": "chat"},
  197:     ],
  198: )
  199: def test_a_withdrawn_or_empty_answer_is_refused_even_after_a_correction(resolved):
  200:     with pytest.raises(dd.ReplyRefused):
  201:         dd.reply_text("owner", resolved=resolved)
  202: 
  203: 
  204: # ---------------------------------------------------------------------- all the kinds
  205: 
  206: 
  207: def test_the_fact_and_owner_texts_never_carry_decide_fields(tmp_path):
  208:     resolved, _ = resolved_of(tmp_path)
  209:     for text in (
  210:         dd.reply_text("fact", fact="A fact.", sources=["a.py:1"]),
  211:         dd.reply_text("owner", resolved=resolved),
  212:     ):
  213:         assert not re.search(r"pick_text|rationale|decide", text, re.IGNORECASE)
  214:         assert "Pick:" not in text
  215: 
  216: 
  217: def test_an_unknown_kind_is_refused_and_every_text_ends_with_the_ack_line(tmp_path):
  218:     with pytest.raises(dd.ReplyRefused) as err:
  219:         dd.reply_text("other")
  220:     assert err.value.reason == "unknown_kind"
  221:     assert dd.REPLY_KINDS == ("decide", "fact", "owner")
  222:     resolved, _ = resolved_of(tmp_path)
  223:     for kind, parts in (
  224:         ("decide", {"pick": "a", "confidence": "high", "rationale": "r"}),
  225:         ("fact", {"fact": "f", "sources": ["s:1"]}),
  226:         ("owner", {"resolved": resolved}),
  227:     ):
  228:         assert dd.reply_text(kind, **parts).endswith("\n" + ACK)


```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T18:10:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff:
- Note on the diff: src/superclaude/cli/asks/decision_decide.py already holds Task 4 and Task 5 code (both reviewed and complete); judge only Task 6's additions (REPLY_KINDS, ACK_LINE, MAX_RATIONALE_WORDS, ReplyRefused, _get, reply_text, _decide_lines, _fact_lines, _owner_lines) against Task 6's criteria.
- The owner kind reads the `Resolved` row that src/superclaude/cli/asks/decision_fold.py `fold` produces (status, answer, channel, evidence_at, via); decision_fold.py lines 301-302 apply the last valid corrected event (`applied = corrections[-1]`), so the effective answer is the fold's, not the first answered event's.
- Dependents: none yet in src (Task 8 will call reply_text from the command group).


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
