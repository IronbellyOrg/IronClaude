8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Review one task for spec compliance.

Task brief: 
## Task 11: Document the ledger fields, the v0 mapping, the commands and the escalation rule

Depends on: Task 5, Task 7, Task 8

Edit `docs/reference/decision-ledger.md`: in the annotation table, add the optional `fields` of `classified` (line 41 names the annotations; the `decided` row is at line 53) and the five optional fields of `decided`; replace the sentence that the `decided` fields "are provisional until issue 917 merges" with the v0 mapping (a v0 result is recorded with `--pipeline standard --config v0`, the pipeline being the `depth` of its `result.json`); add the four `superclaude asks decide` subcommands with their exit codes and tokens next to the `asks decided` section (line 131), including the `--live` gate and the lifecycle of a Decide-answered ask; and add a section "Routing a Decide result" that holds the escalation rule of this plan's Constraints as a table of the fifteen tokens in order, the seven build refusals, the fifteen reserved words, the sentence that the worker side of a disagreement is never high until the ask format carries a confidence, and the sentence that the screen-question rule of the worker contract is unchanged. Add `tests/asks/test_decision_decide_docs.py`, which reads the document and asserts that every token of `ROUTE_TOKENS`, every reserved word of `RESERVED_WORDS` and every build refusal token of `decision_decide.py` appears in that section, so the code and the written rule cannot drift apart.

Covers: REQ-1623004, REQ-1623005

Acceptance criteria:
- T11.AC1: The new test passes, and fails when a token is removed from the document or a token is added to `ROUTE_TOKENS` without a document row.
- T11.AC2: The document contains the string `--pipeline standard --config v0` and no longer says the `decided` fields are provisional until issue 917 merges; the `decided` row of the annotation table lists `route`, `reason`, `would_route`, `confidence` and `pick`.
- T11.AC3: Every test that reads `docs/reference/decision-ledger.md` (search `tests/` for the file name) still passes; `make lint` passes.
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
diff --git a/docs/reference/decision-ledger.md b/docs/reference/decision-ledger.md
index 8744b46dd..8a3f88e98 100644
--- a/docs/reference/decision-ledger.md
+++ b/docs/reference/decision-ledger.md
@@ -49,8 +49,8 @@ In the tables below "optional" means the key may be absent. Every other listed k
 | `withdrawn` | The `answered` fields, except that `channel` is always `chat` and `match` is never `tool_result`, plus `reason` (string, the owner's verbatim record text) |
 | `corrected` | `corrects` (string, the `event_id` being corrected); `status` (one of `open`, `answered`, `withdrawn`); `answer` (string or null, the owner's verbatim words); `channel` (always `chat`); `match` (one of `bound_code`, `named_by_cli`); `evidence_at`; `payload_hash`; `evidence` |
 | `flagged` | `reason` (see the flag reasons below); `candidates` (list of ask ids, may be empty); `words` (string or null, verbatim text); `evidence` (object or null); optional `offset` (integer byte offset, required for `torn_tail`); optional `refused` (object, the refused event body, for `event_conflict` and `payload_conflict`) |
-| `classified` | `category`, `complexity` and `taxonomy_version` (strings). It changes neither the question text nor who may close an ask. Version 1 writes none; the example is labelled example-only |
-| `decided` | `pipeline` (one of `quick`, `standard`, `deep`); `config`; `attempt`; `answer` (string or null); optional `status` (one of `succeeded`, `failed`, `cancelled`, `timed_out`); `tokens` (integer or null); `seconds` (number or null); `result_ref` (string or null). The fields are provisional until issue 917 merges, and a missing value is null, never zero |
+| `classified` | `category`, `complexity` and `taxonomy_version` (strings); optional `fields` (an object that holds the parsed question: `question`, `options` as a list of `label` and `effect`, `recommend`, `context`, `risk`, `evidence`, `prior_answer`, `multi_select` and `quality`). It changes neither the question text nor who may close an ask. The asks tick writes one for an ask it first ingests with one of the five categories of the ask format (issue 1623); an ask already in the ledger is never backfilled, and an ask with no readable category gets none. The example below is labelled example-only |
+| `decided` | `pipeline` (one of `quick`, `standard`, `deep`); `config`; `attempt`; `answer` (string or null); optional `status` (one of `succeeded`, `failed`, `cancelled`, `timed_out`); `tokens` (integer or null); `seconds` (number or null); `result_ref` (string or null); optional `route` (`answer`, `escalate` or null), `reason` (string or null), `would_route` (`answer`, `escalate` or null), `confidence` (string or null) and `pick` (string or null), written by `asks decide route`. A v0 result is recorded with `--pipeline standard --config v0`: the pipeline is the `depth` of its `result.json`, which defaults to `standard`. A missing value is null, never zero |
 | `repaired` | `source` (the source file name); `evidence_copy` (the path of the preserved original); `valid_bytes` (the length of the validated prefix that was kept) |
 | `source_retired` | `source` (the source file name); `retired_at` (UTC time of the retire step) |
 
@@ -138,6 +138,59 @@ A `decided` line never closes an ask. A call with a changed body under one `deci
 
 The tokens of `outstanding` and `repair` are listed with their commands in the user guide.
 
+### `superclaude asks decide` (issue 1623)
+
+The coordinator runs these four subcommands on each newly relayed Dispatch question. Each prints one JSON object (`sent` prints plain lines) and uses the exit codes of `asks decided`: `0` applied, `2` refused with a token, `3` failed. The rule they apply is in "Routing a Decide result" below.
+
+| Subcommand | What it does | Refusals (exit 2) |
+|---|---|---|
+| `build <ask id> [--out-root DIR]` | Writes `request.json` in a new run folder `<out-root>/<UTC stamp>-<code>/` (default `.dev/decide` of the Coordinator checkout). The folder must not exist yet, so a planted link is never followed | the seven build refusals below, and `run_dir_exists` |
+| `route <ask id> --run-dir DIR [--live] [--dry-run]` | Reads `request.json` and `result.json`, applies the rule, records one `decided` line before it prints (its `pipeline` is the `depth` of the result and its `config` the result's `config`, which default to `standard` and `v0`; its `attempt` is the folder name), and prints `route`, `reason`, `would_route`, the matched reserved entry and, only for the route `answer`, the `reply_text`. `--dry-run` records nothing | `unmatched`, `not_open`, `no_request` |
+| `reply-text <ask id> --kind decide\|fact\|owner [--run-dir DIR] [--fact TEXT] [--source CITATION ...]` | Prints the text a coordinator sends a worker: a labelled Decide recommendation (only for a run whose recorded route is `answer`), a cited fact labelled "Not an owner decision" (needs a source), or the owner's recorded words quoted with channel and date | `unmatched`, `no_request`, `not_routed_answer`, `no_fact`, `no_source`, `not_answered`, `no_pick`, `confidence_not_high` |
+| `sent [--since UTC_TIME]` | Prints one plain line for every open ask whose latest `decided` route is `answer`, and for every ask with a route `answer` line recorded at or after `--since` (inclusive; the time of the Decide line counts, never the owner's answer time). Prints "No Decide answers are waiting for the owner." when there are none | `bad_since` |
+
+`route` prints `answer` only when it is called with `--live`. Without it every result is a draft: the route is `escalate`, the reason is `shadow_phase`, the route the rule would have given is recorded as `would_route`, and the coordinator shows the draft to the person. A draft and a live call on one run folder carry one event id with two different bodies, so the second is an `event_conflict`: an ask drafted in the shadow phase is not answered by Decide later, and only asks first seen after live answering is on can be.
+
+A Dispatch ask answered by Decide stays open in the ledger until the owner answers or withdraws it, because a Dispatch ask's tool result never closes it. `sent` therefore lists it in every report until then.
+
+## Routing a Decide result
+
+The written escalation rule of issue 1623. `superclaude asks decide route` runs the checks below in this order; the first that fires gives `escalate` with its token, and `answer` is given only when none fires and `--live` is set. The code is `ROUTE_TOKENS` and `RESERVED_WORDS` in `src/superclaude/cli/asks/decision_decide.py`, and a test keeps this section and the code equal.
+
+| Order | Token | Fires when |
+|---|---|---|
+| 1 | `not_dispatch` | the ledger row's kind is not `dispatch`, or its `dispatch` field is empty (a marker, selection or file question is a screen question) |
+| 2 | `no_category` | there is no `classified` annotation, or its category is not one of the five |
+| 3 | `bad_quality` | the classified quality list holds a hard-fail id of the ask format or `unparsed` |
+| 4 | `category_reserved` | the category is `high-stakes`, `owner-only` or `prior-answer` |
+| 5 | `reserved_action` | the question line, an option label or an option effect holds a reserved word (list below) |
+| 6 | `multi_question` | the classified fields hold `multi_select: true`, or the quality list holds `multi_question` |
+| 7 | `repeat` | another `decided` line of the same ask id with another attempt has route `answer`, or another ask of the same worktree with the same normalised question has one; the line of this run's own pipeline, config and attempt never counts |
+| 8 | `no_result` | the run folder holds no readable `result.json` |
+| 9 | `not_ready` | the result's `state` is not `READY` |
+| 10 | `unknown_config` | the result's `config` is not `v0` |
+| 11 | `row_failed` | the decision row's `status` is `failed` or `BLOCKED` |
+| 12 | `no_pick` | `pick_option_id` is null or not one of the request's option ids |
+| 13 | `confidence_low` | `confidence_level` is not `high`; a missing level counts as low |
+| 14 | `disagrees` | the asker's `Recommend:` label is not `none` and differs from Decide's pick label (case-insensitive), unless both Decide's confidence and the worker's confidence are `high` |
+| 15 | `shadow_phase` | every check above passed but `--live` was not given |
+
+`asks decide build` refuses with no Decide run and no draft, for these tokens only, tried in this order:
+
+| Token | Meaning |
+|---|---|
+| `unmatched` | no ask has that ask id |
+| `not_open` | the ask is answered or withdrawn |
+| `already_decided` | the ask id already has a `decided` line |
+| `no_category` | the ask has no `classified` annotation (the old backlog never reaches Decide) |
+| `bad_quality` | a hard-fail quality id or `unparsed` |
+| `multi_question` | `multi_select` is true or the quality list holds `multi_question` |
+| `fewer_than_two_options` | the ask has fewer than two options; a question of fact is answered through `reply-text --kind fact` instead |
+
+The reserved words of `reserved_action`, matched case-insensitively with each word of an entry taken as a word stem (a text word that starts with it matches, so `merg` matches merge, merging and merged): `ruling`, `plan approval`, `approv the plan`, `plan hash`, `grant`, `permiss`, `merg`, `push`, `publish`, `releas`, `delet`, `forc`, `paid run`, `instal`, `clos the issue`. The matched entry is printed so the list can be tuned; no hit rate is claimed.
+
+The ask block has no confidence field for the asker's `Recommend:` line, so the worker side of a disagreement is never high until the ask format carries a confidence, and every disagreement escalates. The screen-question rule of the worker contract is unchanged: the coordinator shows every relay to the person first, and a screen question, a Ruling, a grant row, a plan approval and a permission prompt are never answered by Decide.
+
 ## Examples
 
 Each line is a standalone example, not one consistent history. The hashes and short codes are real: `payload_hash` was computed with `superclaude.cli.asks.store.payload_hash` over each example's kind, question and options, and each code is `q-` plus the first 6 hexadecimal characters of the SHA-256 of its ask id. The example asks are:

=== new untracked file tests/asks/test_decision_decide_docs.py (full contents, line numbers added) ===
    1: """The written escalation rule and the code cannot drift apart (issue 1623, Task 11).
    2: 
    3: The section "Routing a Decide result" of ``docs/reference/decision-ledger.md`` must name every route
    4: token, every reserved word and every build refusal of ``decision_decide``.
    5: """
    6: 
    7: from __future__ import annotations
    8: 
    9: from pathlib import Path
   10: 
   11: import pytest
   12: 
   13: from superclaude.cli.asks import decision_decide as dd
   14: 
   15: DOC = Path(__file__).resolve().parents[2] / "docs" / "reference" / "decision-ledger.md"
   16: HEADING = "## Routing a Decide result"
   17: 
   18: 
   19: def section(text: str) -> str:
   20:     start = text.index(HEADING)
   21:     end = text.find("\n## ", start + len(HEADING))
   22:     return text[start : end if end != -1 else len(text)]
   23: 
   24: 
   25: def missing(text: str, route_tokens=None, words=None, refusals=None) -> list[str]:
   26:     body = section(text)
   27:     names = [
   28:         *(route_tokens if route_tokens is not None else dd.ROUTE_TOKENS),
   29:         *(words if words is not None else dd.RESERVED_WORDS),
   30:         *(refusals if refusals is not None else dd.BUILD_REFUSALS),
   31:     ]
   32:     return [n for n in dict.fromkeys(names) if f"`{n}`" not in body]
   33: 
   34: 
   35: def test_every_token_every_reserved_word_and_every_refusal_is_in_the_section():
   36:     assert missing(DOC.read_text(encoding="utf-8")) == []
   37: 
   38: 
   39: def test_the_tokens_appear_in_the_order_the_checks_run():
   40:     body = section(DOC.read_text(encoding="utf-8"))
   41:     positions = [body.index(f"| `{token}` |") for token in dd.ROUTE_TOKENS]
   42:     assert positions == sorted(positions)
   43:     assert len(dd.ROUTE_TOKENS) == 15 and len(dd.BUILD_REFUSALS) == 7
   44:     assert len(dd.RESERVED_WORDS) == 15
   45: 
   46: 
   47: @pytest.mark.parametrize(
   48:     "name", [*dd.ROUTE_TOKENS, *dd.RESERVED_WORDS, *dd.BUILD_REFUSALS]
   49: )
   50: def test_removing_one_name_from_the_section_fails_the_check(name):
   51:     text = DOC.read_text(encoding="utf-8")
   52:     body = section(text)
   53:     broken = text.replace(body, body.replace(f"`{name}`", name))
   54:     assert name in missing(broken)
   55: 
   56: 
   57: def test_a_token_added_to_the_code_without_a_row_fails_the_check():
   58:     text = DOC.read_text(encoding="utf-8")
   59:     assert missing(text, route_tokens=(*dd.ROUTE_TOKENS, "invented_token")) == [
   60:         "invented_token"
   61:     ]
   62:     assert missing(text, words=(*dd.RESERVED_WORDS, "invented word")) == [
   63:         "invented word"
   64:     ]
   65:     assert missing(text, refusals=(*dd.BUILD_REFUSALS, "invented_refusal")) == [
   66:         "invented_refusal"
   67:     ]
   68: 
   69: 
   70: def test_the_document_holds_the_v0_mapping_and_no_longer_says_the_fields_are_provisional():
   71:     text = DOC.read_text(encoding="utf-8")
   72:     assert "--pipeline standard --config v0" in text
   73:     assert "provisional until issue 917" not in text
   74:     row = next(
   75:         ln for ln in text.splitlines() if ln.startswith("| `decided` | `pipeline`")
   76:     )
   77:     for field in ("route", "reason", "would_route", "confidence", "pick"):
   78:         assert f"`{field}`" in row
   79:     classified = next(
   80:         ln for ln in text.splitlines() if ln.startswith("| `classified` |")
   81:     )
   82:     assert "`fields`" in classified and "never backfilled" in classified
   83: 
   84: 
   85: def test_the_four_subcommands_the_live_gate_and_the_lifecycle_are_documented():
   86:     text = DOC.read_text(encoding="utf-8")
   87:     for name in ("build", "route", "reply-text", "sent"):
   88:         assert f"| `{name} " in text
   89:     assert "`route` prints `answer` only when it is called with `--live`" in text
   90:     assert "stays open in the ledger until the owner answers or withdraws it" in text
   91: 
   92: 
   93: def test_the_section_states_the_worker_confidence_and_the_screen_rule_sentences():
   94:     body = section(DOC.read_text(encoding="utf-8"))
   95:     assert (
   96:         "the worker side of a disagreement is never high until the ask format carries a "
   97:         "confidence"
   98:     ) in body
   99:     assert "The screen-question rule of the worker contract is unchanged" in body


```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T18:10:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff:
- Verification already run by the implementer: tests/asks/test_decision_decide_docs.py (new) and tests/asks/test_spec_examples.py pass (83 passed); every other reader of the document passes (tests/asks/test_decision_store.py, tests/worktree_cleanup/test_retire_copy.py: 129 passed); `uv run ruff check src tests` prints "All checks passed!".
- Dependents of the document: tests/asks/test_spec_examples.py reads only the jsonl example blocks (unchanged); docs/user-guide/cli-groups.md, docs/developer-guide/sweep-engine.md and docs/releases/v6.5.0.md name the file but are not edited by this task.
- The tokens, refusals and reserved words in the section "Routing a Decide result" are checked against ROUTE_TOKENS, BUILD_REFUSALS and RESERVED_WORDS of src/superclaude/cli/asks/decision_decide.py (Tasks 4 and 5, reviewed and complete).
- Note on the plan's wording "the fifteen reserved words": the plan's Constraints list fifteen stems or phrases, written as stems after the Medium pass; the section copies them.


Delta diff from the previous reviewed tree (empty on the first review): The only change since the first review is one clause of one table row, docs/reference/decision-ledger.md line 148 (the `route` row):

BEFORE: records one `decided` line (`pipeline` `standard`, `config` `v0`, `attempt` the folder name) before it prints,
AFTER:  records one `decided` line before it prints (its `pipeline` is the `depth` of the result and its `config` the result's `config`, which default to `standard` and `v0`; its `attempt` is the folder name),

The probe file entry for family doc-route-record was written before the fix and its after-output appended (the defect form has no hit left).

Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=docs/reference/decision-ledger.md:148 anchor=src/superclaude/cli/asks/decide_commands.py:307-313 chk=amiss:n,false:y,harm:n,constraint:n family=doc-route-record fix=Reword the `route` row to say the line records the result's `depth` (default `standard`) and its `config` (default `v0`), with `attempt` the run folder name: the doc says `pipeline` `standard` and `config` `v0` are always recorded, but the code takes both from `result.json` when present.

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
