8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Review one task for spec compliance.

Task brief: 
## Task 8: Add the `build`, `route`, `reply-text` and `sent` commands and register the group

Depends on: Task 4, Task 5, Task 6, Task 7

Create `src/superclaude/cli/asks/decide_commands.py` with a click group `decide` and four subcommands, each printing one JSON object and using the exit codes of `asks decided` (0 applied, 2 refused with a token, 3 failed), and read the ledger the way `decided_command` does (`_read_world` at `src/superclaude/cli/asks/decision_commands.py` line 159, `fold`, and `annotations_of` from `decision_view`). `build <ask_id> [--out-root DIR]` runs `build_refusal`, then creates the run folder `<out-root>/<run_id>/` (default `<git top level>/.dev/decide`) as a new directory (it refuses an existing folder, so a planted symlink is never followed), writes `request.json` there with `O_EXCL` and prints `{"status": "built", "run_dir": ..., "request": ...}`, or `{"status": "refused", "reason": <token>}` with exit 2. `route <ask_id> --run-dir DIR [--live] [--dry-run]` reads `request.json` and `result.json` from the folder, runs `is_repeat` (passing the folder name as the attempt) and `route`, records the outcome (a `decided` line with `pipeline` taken from the result's `depth` when it is in `PIPELINES` else `standard`, `config` the result's config else `v0`, `attempt` the folder name, `answer` the pick label, a blank line and the rationale, `status` `succeeded` for READY and `failed` otherwise, `tokens` and `seconds` summed from `models.jsonl` when present else null, `result_ref` the repo-relative path of `result.json`, plus `route`, `reason`, `would_route`, `confidence`, `pick`) before it prints anything, and prints `{"status": "applied", "route": ..., "reason": ..., "would_route": ..., "matched": ..., "reply_text": <the Task 6 `decide` text, only when the route is `answer`, else null>}`; `--dry-run` records nothing. `reply-text <ask_id> --kind decide|fact|owner [--run-dir DIR] [--fact TEXT] [--source CITATION ...]` prints the Task 6 text. `sent [--since UTC_TIME]` prints, as plain lines, one per ask that is still open with a latest `decided` route `answer`, and one per ask with a route `answer` line recorded at or after the time given (an ask closed since is shown once), the line `Decide answered <code> (<first 60 characters of the question>): sent "<pick>" with high confidence on <date>. A recommendation, not your decision; tell the coordinator the new answer to overrule it.` and prints `No Decide answers are waiting for the owner.` when there are none. A Decide-answered ask stays open until the owner answers or withdraws it. Register the group in `src/superclaude/cli/asks/commands.py` (after line 301) and edit the two lists of command names in `tests/asks/test_asks.py` (the set near line 1564 and the sorted list near line 1587) to add `decide`, renaming the first test so its name stays true. Add `tests/asks/test_decision_decide_commands.py` using the ledger fixtures of `tests/asks/test_decision_consumers.py`.

Covers: REQ-1623001, REQ-1623002, REQ-1623004, REQ-1623006

Acceptance criteria:
- T8.AC1: `uv run superclaude asks decide --help` lists the four subcommands and `uv run superclaude asks --help` lists `decide` once.
- T8.AC2: An end-to-end test with a stored Dispatch ask runs `build`, writes a canned READY `result.json` into the run folder, runs `route --live`, and finds `route` `answer`, a `decide`-kind `reply_text`, and exactly one `decided` line with `config` `v0`, `pipeline` `standard` and `route` `answer`; a second `route --live` call prints the same `route` and adds no line (the case the first review found broken); a third ask with the same question text in the same worktree then routes to `escalate` with `repeat`; a second `build` for the first ask is refused as `already_decided`.
- T8.AC3: A test runs the same `route` without `--live` and finds `escalate` with reason `shadow_phase`, `would_route` `answer`, no `reply_text`, and one `decided` line with `route` `escalate` and `would_route` `answer`.
- T8.AC4: Tests show a screen ask (kind `marker`) with a READY, high-confidence result and `--live` routes to `escalate` with `not_dispatch` and still records a `decided` line (the draft); a result with a missing `confidence_level` routes to `escalate` with `confidence_low`; a missing `result.json` routes to `escalate` with `no_result`; `build` of an ask with no `classified` line exits 2 with `no_category`.
- T8.AC5: `sent` prints the labelled line for an open ask with a sent answer, prints one for an ask that was answered by the owner after `--since` earlier than its Decide line and none for one answered before `--since`, prints the "No Decide answers" line otherwise, and prints nothing about an escalated draft; further `sent` tests cover `--since` omitted (only open asks with a latest route `answer` are listed), an open ask whose answer line is older than `--since` (still listed, in every report until the owner answers), an ask that later gets an `escalate` line (not listed as open; listed only when its `answer` line is at or after `--since`), an answer recorded exactly at `--since` (listed, because the boundary is inclusive), and the time that counts, which is the time of the Decide `decided` record and not the time of the owner's answer.
- T8.AC6: `tests/asks/test_asks.py` passes with the edited name lists and every other existing `asks` test passes unchanged.
- T8.AC7: Start state: none, reads no runtime id at start: src/superclaude/cli/asks/decision_commands.py:159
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
diff --git a/src/superclaude/cli/asks/commands.py b/src/superclaude/cli/asks/commands.py
index c76738a9d..0ec21b148 100644
--- a/src/superclaude/cli/asks/commands.py
+++ b/src/superclaude/cli/asks/commands.py
@@ -18,6 +18,7 @@ from superclaude.cli.sweep import ledger as run_ledger
 
 from . import module as ask_module
 from . import net, relay, store
+from .decide_commands import decide_group
 from .decision_commands import (
     answer_command,
     decided_command,
@@ -301,3 +302,5 @@ asks_group.add_command(answer_command)
 asks_group.add_command(decided_command)
 asks_group.add_command(repair_command)
 asks_group.add_command(retire_copy_command)
+# Decide on a relayed Dispatch question and the written escalation rule (issue 1623).
+asks_group.add_command(decide_group)
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index a2f003c92..3930b27f9 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -1560,7 +1560,7 @@ def test_the_retire_command_exits_1_when_the_job_cannot_be_removed(monkeypatch):
     assert result.exit_code == 1 and json.loads(result.output)["status"] == "failed"
 
 
-def test_the_asks_group_has_the_relay_retire_status_check_repair_retire_copy_outstanding_answer_and_decided_commands_only():
+def test_the_asks_group_has_the_relay_retire_status_check_repair_retire_copy_outstanding_answer_decided_and_decide_commands_only():
     assert set(commands.asks_group.commands) == {
         "relay",
         "retire-net",
@@ -1571,6 +1571,7 @@ def test_the_asks_group_has_the_relay_retire_status_check_repair_retire_copy_out
         "outstanding",
         "answer",
         "decided",
+        "decide",
     }
 
 
@@ -1587,6 +1588,7 @@ def test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names()
     assert names == [
         "answer",
         "check",
+        "decide",
         "decided",
         "net-status",
         "outstanding",

=== new untracked file src/superclaude/cli/asks/decide_commands.py (full contents, line numbers added) ===
    1: """``superclaude asks decide``: build a Decide request, route its result, build a reply, list sent answers.
    2: 
    3: Four subcommands that the coordinator runs on each newly relayed Dispatch question (issue 1623,
    4: ``refs/watch.md``). Each prints one JSON object (``sent`` prints plain lines) and uses the exit codes
    5: of ``asks decided``: 0 applied, 2 refused with a token, 3 failed. The rule itself lives in
    6: ``decision_decide`` (pure functions); this module reads the ledger the way ``asks decided`` does,
    7: writes the run folder and records the outcome as a ``decided`` annotation before it prints anything.
    8: ``route`` prints ``answer`` only with ``--live``; without it the result is a draft.
    9: """
   10: 
   11: from __future__ import annotations
   12: 
   13: import dataclasses
   14: import json
   15: import os
   16: import stat
   17: import sys
   18: from pathlib import Path
   19: from typing import Any
   20: 
   21: import click
   22: 
   23: from superclaude.cli.engine.clock import iso_utc, parse_time, utc_now
   24: from superclaude.cli.engine.state import LockTimeout
   25: 
   26: from . import decision_decide as dd
   27: from . import decision_record, decision_store
   28: from . import decision_view as view_mod
   29: from .decision_commands import (
   30:     _decided,
   31:     _Failed,
   32:     _read_world,
   33:     _say,
   34:     _Stop,
   35: )
   36: from .decision_fold import Fold, fold
   37: from .decision_store import Failure, coordinator_checkout
   38: 
   39: DEFAULT_OUT_ROOT = Path(".dev") / "decide"
   40: SENT_QUESTION_CHARS = 60
   41: NO_SENT_LINE = "No Decide answers are waiting for the owner."
   42: _FILE_FLAGS = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC
   43: 
   44: 
   45: # ------------------------------------------------------------------------------ the ledger
   46: 
   47: 
   48: @dataclasses.dataclass
   49: class _State:
   50:     """One read of the ledger: the Coordinator checkout, the fold and the annotations by ask."""
   51: 
   52:     root: Path
   53:     ledger: Fold
   54:     classified: dict[str, dict]
   55:     decided: dict[str, list[dict]]
   56: 
   57:     def row(self, ask_id: str) -> dict | None:
   58:         found = next((r for r in self.ledger.rows if r.ask_id == ask_id), None)
   59:         return None if found is None else dataclasses.asdict(found)
   60: 
   61: 
   62: def _load() -> _State:
   63:     """Read every source of the decision ledger; raise ``_Stop`` (exit 3) when it cannot be trusted."""
   64:     git_runner = (
   65:         decision_store.default_git_runner
   66:     )  # looked up now, so a test can replace it
   67:     cwd = Path.cwd()
   68:     checkout = coordinator_checkout(git_runner, cwd)
   69:     if isinstance(checkout, Failure):
   70:         raise _Stop(3, checkout.reason)
   71:     try:
   72:         world = _read_world(git_runner, cwd)
   73:     except _Failed as exc:
   74:         raise _Stop(3, exc.reason) from exc
   75:     ledger = fold(world.pairs)
   76:     classified: dict[str, dict] = {}
   77:     decided: dict[str, list[dict]] = {}
   78:     seen: set[str] = set()
   79:     for event in view_mod.annotations_of(world.pairs):
   80:         event_id = event.get("event_id")
   81:         if event_id in seen:  # a mirror repeats its source's lines
   82:             continue
   83:         seen.add(event_id)
   84:         ask_id = event.get("ask_id")
   85:         if not isinstance(ask_id, str):
   86:             continue
   87:         if event.get("event") == "classified":
   88:             held = classified.get(ask_id)
   89:             if held is None or (event["at"], event_id) > (held["at"], held["event_id"]):
   90:                 classified[ask_id] = event
   91:         elif event.get("event") == "decided":
   92:             decided.setdefault(ask_id, []).append(event)
   93:     for lines in decided.values():
   94:         lines.sort(key=lambda e: (str(e.get("at")), str(e.get("event_id"))))
   95:     return _State(checkout.root, ledger, classified, decided)
   96: 
   97: 
   98: def _classified_by_ask(state: _State) -> dict[str, dict]:
   99:     """Each ask's ``classified`` event with the ledger row's worktree added (``is_repeat`` reads it)."""
  100:     out = {}
  101:     for ask_id, event in state.classified.items():
  102:         row = state.row(ask_id)
  103:         out[ask_id] = {**event, "worktree": row.get("worktree") if row else None}
  104:     return out
  105: 
  106: 
  107: def _all_decided(state: _State) -> list[dict]:
  108:     return [e for lines in state.decided.values() for e in lines]
  109: 
  110: 
  111: # ---------------------------------------------------------------------------- run folders
  112: 
  113: 
  114: def _read_json(path: Path) -> Any:
  115:     """The parsed JSON of a regular, non-symlink file, or None when it is missing or unreadable."""
  116:     try:
  117:         fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK)
  118:     except OSError:
  119:         return None
  120:     try:
  121:         if not stat.S_ISREG(os.fstat(fd).st_mode):
  122:             return None
  123:         with os.fdopen(fd, "rb") as handle:
  124:             fd = -1
  125:             return json.loads(handle.read(decision_record.MAX_EVENT_BYTES * 4))
  126:     except (OSError, ValueError):
  127:         return None
  128:     finally:
  129:         if fd >= 0:
  130:             os.close(fd)
  131: 
  132: 
  133: def _models_totals(path: Path) -> tuple[int | None, float | None]:
  134:     """``(tokens, seconds)`` summed over the rows of ``models.jsonl``; None for a value no row has."""
  135:     try:
  136:         text = path.read_text(encoding="utf-8")
  137:     except (OSError, ValueError):
  138:         return None, None
  139:     tokens: int | None = None
  140:     seconds: float | None = None
  141:     for line in text.splitlines():
  142:         try:
  143:             row = json.loads(line)
  144:         except ValueError:
  145:             continue
  146:         if not isinstance(row, dict):
  147:             continue
  148:         for key in ("tokens_in", "tokens_out"):
  149:             value = row.get(key)
  150:             if isinstance(value, int) and not isinstance(value, bool):
  151:                 tokens = (tokens or 0) + value
  152:         value = row.get("seconds")
  153:         if isinstance(value, (int, float)) and not isinstance(value, bool):
  154:             seconds = (seconds or 0.0) + float(value)
  155:     return tokens, seconds
  156: 
  157: 
  158: def _ref_of(path: Path, root: Path) -> str:
  159:     try:
  160:         return str(path.resolve().relative_to(root.resolve()))
  161:     except ValueError:
  162:         return str(path)
  163: 
  164: 
  165: # ------------------------------------------------------------------------------ plumbing
  166: 
  167: 
  168: def _finish(run) -> None:
  169:     """Run one subcommand body; print its JSON object and exit with its code (the ``decided`` way)."""
  170:     try:
  171:         out = run()
  172:         code = 0
  173:     except _Stop as stop:
  174:         code = stop.code
  175:         out = {
  176:             "status": "refused" if stop.code == 2 else "failed",
  177:             "reason": stop.reason,
  178:             "detail": stop.detail,
  179:         }
  180:     except LockTimeout:
  181:         code, out = 3, {"status": "failed", "reason": "lock_timeout", "detail": None}
  182:     except Exception as exc:  # a signal (BaseException) must still kill the process
  183:         code = 3
  184:         out = {
  185:             "status": "failed",
  186:             "reason": "exception",
  187:             "detail": f"{type(exc).__name__}: {exc}",
  188:         }
  189:     if out is not None:
  190:         _say(**out)
  191:     sys.exit(code)
  192: 
  193: 
  194: @click.group("decide")
  195: def decide_group() -> None:
  196:     """Run Decide on a relayed Dispatch question and apply the written escalation rule (issue 1623).
  197: 
  198:     Subcommands: ``build`` (a request, or a refusal and no draft), ``route`` (record the result and
  199:     say answer or escalate; ``answer`` needs ``--live``), ``reply-text`` (the text to send a worker)
  200:     and ``sent`` (the answers the owner has not yet seen). Exit 0 applied, 2 refused, 3 failed.
  201:     """
  202: 
  203: 
  204: # ---------------------------------------------------------------------------------- build
  205: 
  206: 
  207: @decide_group.command("build")
  208: @click.argument("ask_id")
  209: @click.option(
  210:     "--out-root",
  211:     type=click.Path(path_type=Path),
  212:     default=None,
  213:     help="The folder that holds the run folders (default: .dev/decide of the Coordinator checkout).",
  214: )
  215: def build_command(ask_id: str, out_root: Path | None) -> None:
  216:     """Write ``request.json`` for ASK_ID in a new run folder, or refuse with a token and no draft.
  217: 
  218:     Refusals (exit 2, nothing written): unmatched, not_open, already_decided, no_category,
  219:     bad_quality, multi_question, fewer_than_two_options, run_dir_exists.
  220:     """
  221: 
  222:     def run() -> dict:
  223:         state = _load()
  224:         row = state.row(ask_id)
  225:         refusal = dd.build_refusal(
  226:             row, state.classified.get(ask_id), state.decided.get(ask_id, [])
  227:         )
  228:         if refusal:
  229:             raise _Stop(2, refusal)
  230:         root = out_root if out_root is not None else state.root / DEFAULT_OUT_ROOT
  231:         run_id = dd.make_run_id(utc_now(), row.get("code") or "ask")
  232:         run_dir = Path(root) / run_id
  233:         try:
  234:             run_dir.parent.mkdir(parents=True, exist_ok=True)
  235:             run_dir.mkdir()  # new directory only: an existing folder or a planted link is refused
  236:         except FileExistsError as exc:
  237:             raise _Stop(2, "run_dir_exists") from exc
  238:         request = dd.build_request(
  239:             row,
  240:             state.classified[ask_id],
  241:             run_id=run_id,
  242:             output_dir=str(run_dir.resolve()),
  243:         )
  244:         fd = os.open(run_dir / "request.json", _FILE_FLAGS, 0o644)
  245:         with os.fdopen(fd, "w", encoding="utf-8") as handle:
  246:             json.dump(request, handle, indent=2)
  247:             handle.write("\n")
  248:         return {
  249:             "status": "built",
  250:             "run_dir": str(run_dir.resolve()),
  251:             "request": request,
  252:         }
  253: 
  254:     _finish(run)
  255: 
  256: 
  257: # ---------------------------------------------------------------------------------- route
  258: 
  259: 
  260: def _decision_row(result: Any) -> dict:
  261:     row = dd._row_of(result)
  262:     return row if row is not None else {}
  263: 
  264: 
  265: @decide_group.command("route")
  266: @click.argument("ask_id")
  267: @click.option(
  268:     "--run-dir",
  269:     "run_dir",
  270:     required=True,
  271:     type=click.Path(path_type=Path),
  272:     help="The run folder that `build` made and Decide wrote its result into.",
  273: )
  274: @click.option(
  275:     "--live",
  276:     is_flag=True,
  277:     help="Allow the route `answer`. Without it every result is a draft (reason shadow_phase).",
  278: )
  279: @click.option(
  280:     "--dry-run", is_flag=True, help="Record nothing; print what would be recorded."
  281: )
  282: def route_command(ask_id: str, run_dir: Path, live: bool, dry_run: bool) -> None:
  283:     """Apply the escalation rule to Decide's result for ASK_ID and record it as a ``decided`` line.
  284: 
  285:     Prints ``route`` (answer or escalate), the ``reason`` token, ``would_route`` (the route with the
  286:     live gate ignored), the matched reserved entry and, only for the route ``answer``, the
  287:     ``reply_text`` to send. The line is written before anything is printed; the same call again
  288:     adds nothing. Exit 2 (nothing recorded): unmatched, not_open, no_request.
  289:     """
  290: 
  291:     def run() -> dict:
  292:         state = _load()
  293:         row = state.row(ask_id)
  294:         if row is None:
  295:             raise _Stop(2, "unmatched")
  296:         if row.get("status") != "open":
  297:             raise _Stop(2, "not_open")
  298:         request = _read_json(run_dir / "request.json")
  299:         if not isinstance(request, dict):
  300:             raise _Stop(2, "no_request")
  301:         result = _read_json(run_dir / "result.json")
  302:         result = result if isinstance(result, dict) else None
  303:         classified = state.classified.get(ask_id) or {}
  304:         fields = classified.get("fields") if isinstance(classified, dict) else None
  305:         fields = fields if isinstance(fields, dict) else {}
  306:         options = [o for o in fields.get("options") or [] if isinstance(o, dict)]
  307:         depth = result.get("depth") if result else None
  308:         pipeline = depth if depth in decision_record.PIPELINES else "standard"
  309:         config = (
  310:             result.get("config")
  311:             if result and isinstance(result.get("config"), str) and result["config"]
  312:             else dd.CONFIG
  313:         )
  314:         attempt = Path(run_dir).name
  315:         repeat = dd.is_repeat(
  316:             row,
  317:             _classified_by_ask(state),
  318:             _all_decided(state),
  319:             attempt,
  320:             pipeline=pipeline,
  321:             config=config,
  322:         )
  323:         facts = {
  324:             "kind": row.get("kind"),
  325:             "dispatch": row.get("dispatch"),
  326:             "category": classified.get("category"),
  327:             "quality": fields.get("quality") or [],
  328:             "question": fields.get("question") or row.get("question"),
  329:             "option_labels": [str(o.get("label") or "") for o in options],
  330:             "option_effects": [str(o.get("effect") or "") for o in options],
  331:             "multi_select": bool(fields.get("multi_select")),
  332:             "repeat": repeat,
  333:             "result": result,
  334:             "request": request,
  335:             "recommend": fields.get("recommend"),
  336:             "worker_confidence": None,  # the ask block carries no confidence (see the plan)
  337:             "live": live,
  338:         }
  339:         outcome = dd.route(facts)
  340:         decision = _decision_row(result)
  341:         rationale = decision.get("rationale")
  342:         label = outcome["pick_label"]
  343:         answer = (
  344:             f"{label}\n\n{rationale}"
  345:             if label and isinstance(rationale, str) and rationale
  346:             else label
  347:         )
  348:         tokens, seconds = _models_totals(Path(run_dir) / "models.jsonl")
  349:         recorded = {
  350:             "pipeline": pipeline,
  351:             "config": config,
  352:             "attempt": attempt,
  353:             "status": "succeeded"
  354:             if result and result.get("state") == "READY"
  355:             else "failed",
  356:             "tokens": tokens,
  357:             "seconds": seconds,
  358:             "result_ref": _ref_of(Path(run_dir) / "result.json", state.root)
  359:             if result is not None
  360:             else None,
  361:             "route": outcome["route"],
  362:             "reason": outcome["reason"],
  363:             "would_route": outcome["would_route"],
  364:             "confidence": outcome["confidence"],
  365:             "pick": outcome["pick_label"],
  366:         }
  367:         status = "dry_run"
  368:         if not dry_run:
  369:             done = _decided(
  370:                 ask_id,
  371:                 recorded,
  372:                 None,
  373:                 decision_store.default_git_runner,
  374:                 utc_now(),
  375:                 answer_text=answer,
  376:             )
  377:             status = (
  378:                 "applied"
  379:                 if done["status"] in ("applied", "duplicate")
  380:                 else done["status"]
  381:             )
  382:         reply = None
  383:         if outcome["route"] == "answer":
  384:             reply = dd.reply_text(
  385:                 "decide",
  386:                 pick=label,
  387:                 confidence=outcome["confidence"],
  388:                 rationale=rationale,
  389:             )
  390:         return {
  391:             "status": status,
  392:             "route": outcome["route"],
  393:             "reason": outcome["reason"],
  394:             "would_route": outcome["would_route"],
  395:             "would_reason": outcome["would_reason"],
  396:             "matched": outcome["matched"],
  397:             "pick": label,
  398:             "confidence": outcome["confidence"],
  399:             "reply_text": reply,
  400:         }
  401: 
  402:     _finish(run)
  403: 
  404: 
  405: # ------------------------------------------------------------------------------ reply-text
  406: 
  407: 
  408: @decide_group.command("reply-text")
  409: @click.argument("ask_id")
  410: @click.option(
  411:     "--kind",
  412:     type=click.Choice(list(dd.REPLY_KINDS)),
  413:     required=True,
  414:     help="decide (a recorded live answer), fact (a cited fact) or owner (the owner's recorded words).",
  415: )
  416: @click.option("--run-dir", "run_dir", type=click.Path(path_type=Path), default=None)
  417: @click.option("--fact", "fact", default=None, help="The fact, for --kind fact.")
  418: @click.option(
  419:     "--source",
  420:     "sources",
  421:     multiple=True,
  422:     help="A citation (path:line or a link) of the fact; repeat it. Needed for --kind fact.",
  423: )
  424: def reply_text_command(
  425:     ask_id: str,
  426:     kind: str,
  427:     run_dir: Path | None,
  428:     fact: str | None,
  429:     sources: tuple[str, ...],
  430: ) -> None:
  431:     """Print the text to send a worker with ``orca orchestration reply`` (in a JSON object).
  432: 
  433:     ``decide`` needs ``--run-dir`` and the route ``answer`` recorded for that run (so a draft is
  434:     never sent). ``fact`` needs ``--fact`` and at least one ``--source``. ``owner`` quotes the
  435:     answer the ledger applies. Exit 2 (refused): unmatched, not_routed_answer, no_request, or a
  436:     token of the reply text (no_source, no_fact, not_answered, confidence_not_high, no_pick).
  437:     """
  438: 
  439:     def run() -> dict:
  440:         state = _load()
  441:         row = state.row(ask_id)
  442:         if row is None:
  443:             raise _Stop(2, "unmatched")
  444:         try:
  445:             if kind == "decide":
  446:                 text = dd.reply_text("decide", **_decide_parts(state, ask_id, run_dir))
  447:             elif kind == "fact":
  448:                 text = dd.reply_text("fact", fact=fact, sources=list(sources))
  449:             else:
  450:                 resolved = next(
  451:                     (r for r in state.ledger.resolved if r.ask_id == ask_id), None
  452:                 )
  453:                 text = dd.reply_text("owner", resolved=resolved)
  454:         except dd.ReplyRefused as refusal:
  455:             raise _Stop(2, refusal.reason) from refusal
  456:         return {"status": "built", "kind": kind, "ask_id": ask_id, "text": text}
  457: 
  458:     _finish(run)
  459: 
  460: 
  461: def _decide_parts(state: _State, ask_id: str, run_dir: Path | None) -> dict:
  462:     """Pick, confidence and rationale of Decide's result, once the route ``answer`` is recorded."""
  463:     if run_dir is None:
  464:         raise _Stop(2, "no_request")
  465:     attempt = Path(run_dir).name
  466:     lines = [e for e in state.decided.get(ask_id, []) if e.get("attempt") == attempt]
  467:     if not lines or lines[-1].get("route") != "answer":
  468:         raise _Stop(2, "not_routed_answer")
  469:     request = _read_json(Path(run_dir) / "request.json")
  470:     result = _read_json(Path(run_dir) / "result.json")
  471:     if not isinstance(request, dict) or not isinstance(result, dict):
  472:         raise _Stop(2, "no_request")
  473:     _, label, confidence = dd._pick({"result": result, "request": request})
  474:     return {
  475:         "pick": label,
  476:         "confidence": confidence,
  477:         "rationale": _decision_row(result).get("rationale"),
  478:     }
  479: 
  480: 
  481: # ------------------------------------------------------------------------------------ sent
  482: 
  483: 
  484: def _sent_line(row: dict, line: dict) -> str:
  485:     question = " ".join(str(row.get("question") or "").split())[:SENT_QUESTION_CHARS]
  486:     date = str(line.get("at") or "")[:10]
  487:     return (
  488:         f'Decide answered {row.get("code")} ({question}): sent "{line.get("pick")}" '
  489:         f"with high confidence on {date}. A recommendation, not your decision; tell the "
  490:         "coordinator the new answer to overrule it."
  491:     )
  492: 
  493: 
  494: def sent_lines(state: _State, since: str | None) -> list[str]:
  495:     """The lines of ``asks decide sent``: open asks whose latest route is ``answer``, plus asks
  496:     with a route ``answer`` line recorded at or after ``since`` (inclusive; an ask closed since is
  497:     shown once). The time that counts is the ``at`` of the ``decided`` line, never the owner's."""
  498:     out: list[tuple[str, str, str]] = []
  499:     for row in state.ledger.rows:
  500:         lines = state.decided.get(row.ask_id, [])
  501:         if not lines:
  502:             continue
  503:         info = dataclasses.asdict(row)
  504:         latest = lines[-1]
  505:         listed = row.status == "open" and latest.get("route") == "answer"
  506:         recent = [
  507:             e
  508:             for e in lines
  509:             if e.get("route") == "answer"
  510:             and since is not None
  511:             and str(e.get("at")) >= since
  512:         ]
  513:         if listed:
  514:             chosen = latest
  515:         elif recent:
  516:             chosen = recent[-1]
  517:         else:
  518:             continue
  519:         out.append((str(chosen.get("at")), row.ask_id, _sent_line(info, chosen)))
  520:     return [line for _, _, line in sorted(out)]
  521: 
  522: 
  523: @decide_group.command("sent")
  524: @click.option(
  525:     "--since",
  526:     "since",
  527:     default=None,
  528:     help="UTC time (like 2026-12-22T12:00:00Z) of the previous owner report; includes answers "
  529:     "recorded at or after it.",
  530: )
  531: def sent_command(since: str | None) -> None:
  532:     """Print the Decide answers the owner has not yet seen, one plain line each.
  533: 
  534:     Lists every open ask whose latest ``decided`` route is ``answer`` (until the owner answers or
  535:     withdraws it) and every ask with a route ``answer`` line recorded at or after ``--since``.
  536:     Prints "No Decide answers are waiting for the owner." when there are none. Exit 0, or 3 when
  537:     the ledger cannot be read, 2 for a bad ``--since``.
  538:     """
  539:     stamp: str | None = None
  540:     if since is not None:
  541:         parsed = parse_time(since)
  542:         if parsed is None:
  543:             _say(status="refused", reason="bad_since", detail=since)
  544:             sys.exit(2)
  545:         stamp = iso_utc(parsed)
  546:     try:
  547:         lines = sent_lines(_load(), stamp)
  548:     except _Stop as stop:
  549:         _say(status="failed", reason=stop.reason, detail=stop.detail)
  550:         sys.exit(stop.code)
  551:     click.echo("\n".join(lines) if lines else NO_SENT_LINE)


=== new untracked file tests/asks/test_decision_decide_commands.py (full contents, line numbers added) ===
    1: """The ``superclaude asks decide`` commands, end to end on the ledger fixtures (issue 1623, Task 8).
    2: 
    3: Invented text only. Every file lives under ``tmp_path``; the clock of the new module is pinned.
    4: """
    5: 
    6: from __future__ import annotations
    7: 
    8: import json
    9: from datetime import datetime, timezone
   10: from pathlib import Path
   11: 
   12: import pytest
   13: from click.testing import CliRunner
   14: 
   15: from superclaude.cli.asks import decide_commands as dcm
   16: from superclaude.cli.asks.commands import asks_group
   17: from superclaude.cli.asks.decision_store import append
   18: from tests.asks import test_decision_consumers as consumers
   19: from tests.asks.test_decision_matching import ask_id, real_ask
   20: 
   21: # the ledger world of the decided-command tests: a Coordinator checkout and two worktrees
   22: world = consumers.world
   23: decided_lines = consumers.decided_lines
   24: 
   25: NOW = datetime(2026, 12, 18, 10, 0, 0, tzinfo=timezone.utc)
   26: QUESTION = "Which store should hold the cache?"
   27: OPTIONS = [
   28:     {"label": "memory", "description": "fast, lost on restart"},
   29:     {"label": "disk", "description": "slower, kept"},
   30:     {"label": "both", "description": "keeps a copy in each"},
   31: ]
   32: 
   33: 
   34: @pytest.fixture(autouse=True)
   35: def pinned_clock(monkeypatch):
   36:     monkeypatch.setattr(dcm, "utc_now", lambda: NOW)
   37: 
   38: 
   39: def run(*args: str):
   40:     result = CliRunner().invoke(asks_group, ["decide", *args])
   41:     return result.exit_code, result.output
   42: 
   43: 
   44: def run_json(*args: str):
   45:     code, out = run(*args)
   46:     return code, json.loads(out)
   47: 
   48: 
   49: def classified(n: int, **over) -> dict:
   50:     ask = ask_id(n)
   51:     fields = {
   52:         "question": QUESTION,
   53:         "options": [{"label": o["label"], "effect": o["description"]} for o in OPTIONS],
   54:         "recommend": {"label": "disk", "authority": "Agent triage", "reason": "kept"},
   55:         "context": "The cache is read on every request.",
   56:         "risk": "none",
   57:         "evidence": [],
   58:         "prior_answer": None,
   59:         "multi_select": False,
   60:         "quality": [],
   61:     }
   62:     category = over.pop("category", "open-decision")
   63:     fields.update(over)
   64:     return {
   65:         "event": "classified",
   66:         "event_id": f"classified:{ask}:ask-format/1",
   67:         "ask_id": ask,
   68:         "at": "2026-12-18T08:00:00Z",
   69:         "by": "engine:asks",
   70:         "v": 1,
   71:         "category": category,
   72:         "complexity": "standard",
   73:         "taxonomy_version": "ask-format/1",
   74:         "fields": fields,
   75:     }
   76: 
   77: 
   78: def dispatch_ask(n: int, **over) -> dict:
   79:     return real_ask(
   80:         n,
   81:         question=over.pop("question", QUESTION),
   82:         options=OPTIONS,
   83:         kind=over.pop("kind", "dispatch"),
   84:         dispatch=over.pop("dispatch", f"ctx_{n:04d}"),
   85:         **over,
   86:     )
   87: 
   88: 
   89: def result_json(**row_over) -> dict:
   90:     row = {
   91:         "id": "d1",
   92:         "class": "OPEN",
   93:         "status": "ok",
   94:         "pick_option_id": "o2",
   95:         "pick_text": "disk: slower, kept",
   96:         "confidence_level": "high",
   97:         "rationale": "It is kept across restarts.",
   98:     }
   99:     row.update(row_over)
  100:     return {
  101:         "schema": "decide-result/1",
  102:         "run_id": "r",
  103:         "config": "v0",
  104:         "depth": "standard",
  105:         "state": "READY",
  106:         "exit_code": 0,
  107:         "decisions": [row],
  108:     }
  109: 
  110: 
  111: def build(world, tmp_path, n: int = 1):
  112:     code, out = run_json("build", ask_id(n), "--out-root", str(tmp_path / "runs"))
  113:     return code, out
  114: 
  115: 
  116: def write_result(run_dir: str, result: dict | None):
  117:     if result is not None:
  118:         (Path(run_dir) / "result.json").write_text(json.dumps(result), encoding="utf-8")
  119: 
  120: 
  121: def seeded(world, *asks_and_notes):
  122:     world.write_asks(*asks_and_notes)
  123: 
  124: 
  125: def decided_of(world) -> list[dict]:
  126:     return decided_lines(world)
  127: 
  128: 
  129: # ------------------------------------------------------------------------------- help
  130: 
  131: 
  132: def test_the_group_lists_its_four_subcommands_and_asks_lists_decide_once():
  133:     from superclaude.cli.main import main
  134: 
  135:     code, out = run("--help")
  136:     assert code == 0
  137:     block = out.split("Commands:", 1)[1]
  138:     names = sorted(ln.split()[0] for ln in block.splitlines() if ln.startswith("  "))
  139:     assert names == ["build", "reply-text", "route", "sent"]
  140: 
  141:     top = CliRunner().invoke(main, ["asks", "--help"])
  142:     assert top.exit_code == 0, top.output
  143:     listed = [
  144:         ln.split()[0]
  145:         for ln in top.output.split("Commands:", 1)[1].splitlines()
  146:         if ln.startswith("  ")
  147:     ]
  148:     assert listed.count("decide") == 1
  149: 
  150: 
  151: # --------------------------------------------------------------------- the whole path
  152: 
  153: 
  154: def test_build_then_route_live_records_one_decided_line_and_a_second_call_adds_none(
  155:     world,
  156:     tmp_path,
  157: ):
  158:     seeded(world, dispatch_ask(1), classified(1))
  159:     code, built = run_json(
  160:         "build", ask_id(1)
  161:     )  # the default folder: .dev/decide of the checkout
  162:     assert (code, built["status"]) == (0, "built")
  163:     run_dir = built["run_dir"]
  164:     assert Path(run_dir).name == "20261218T100000Z-q-000001"
  165:     assert Path(run_dir).parent == (world.coord / ".dev" / "decide").resolve()
  166:     request = json.loads((Path(run_dir) / "request.json").read_text())
  167:     assert request == built["request"] and request["config"] == "v0"
  168:     assert request["output_dir"] == run_dir
  169:     assert request["origin"]["labels"] == ["memory", "disk", "both"]
  170:     write_result(run_dir, result_json())
  171: 
  172:     code, out = run_json("route", ask_id(1), "--run-dir", run_dir, "--live")
  173:     assert code == 0 and out["status"] == "applied"
  174:     assert (out["route"], out["reason"], out["would_route"]) == (
  175:         "answer",
  176:         "ok",
  177:         "answer",
  178:     )
  179:     assert out["reply_text"].startswith("Decide recommendation (not an owner decision")
  180:     assert "Pick: disk" in out["reply_text"]
  181:     (line,) = decided_of(world)
  182:     assert (line["config"], line["pipeline"], line["route"]) == (
  183:         "v0",
  184:         "standard",
  185:         "answer",
  186:     )
  187:     assert (line["pick"], line["confidence"], line["status"]) == (
  188:         "disk",
  189:         "high",
  190:         "succeeded",
  191:     )
  192:     assert line["attempt"] == Path(run_dir).name and line["answer"].startswith(
  193:         "disk\n\n"
  194:     )
  195:     assert line["result_ref"] == f".dev/decide/{Path(run_dir).name}/result.json"
  196:     held = world.coord_source.read_bytes()
  197: 
  198:     code, again = run_json("route", ask_id(1), "--run-dir", run_dir, "--live")
  199:     assert (
  200:         code == 0 and again["route"] == "answer"
  201:     )  # the first review found this broken
  202:     assert world.coord_source.read_bytes() == held
  203:     assert len(decided_of(world)) == 1
  204: 
  205:     code, refused = run_json("build", ask_id(1))
  206:     assert (code, refused) == (
  207:         2,
  208:         {"status": "refused", "reason": "already_decided", "detail": None},
  209:     )
  210: 
  211: 
  212: def test_a_third_ask_with_the_same_question_in_the_same_worktree_is_a_repeat(
  213:     world, tmp_path
  214: ):
  215:     seeded(
  216:         world,
  217:         dispatch_ask(1),
  218:         classified(1),
  219:         dispatch_ask(3),
  220:         classified(3),
  221:     )
  222:     _, one = build(world, tmp_path, 1)
  223:     write_result(one["run_dir"], result_json())
  224:     assert (
  225:         run_json("route", ask_id(1), "--run-dir", one["run_dir"], "--live")[1]["route"]
  226:         == "answer"
  227:     )
  228: 
  229:     _, three = build(world, tmp_path, 3)
  230:     write_result(three["run_dir"], result_json())
  231:     code, out = run_json("route", ask_id(3), "--run-dir", three["run_dir"], "--live")
  232:     assert (code, out["route"], out["reason"]) == (0, "escalate", "repeat")
  233:     assert out["reply_text"] is None
  234:     assert [d["route"] for d in decided_of(world)] == ["answer", "escalate"]
  235: 
  236: 
  237: # ----------------------------------------------------------------------- the live gate
  238: 
  239: 
  240: def test_without_live_the_result_is_a_draft_recorded_with_its_would_be_route(
  241:     world, tmp_path
  242: ):
  243:     seeded(world, dispatch_ask(1), classified(1))
  244:     _, built = build(world, tmp_path)
  245:     write_result(built["run_dir"], result_json())
  246:     code, out = run_json("route", ask_id(1), "--run-dir", built["run_dir"])
  247:     assert code == 0
  248:     assert (out["route"], out["reason"], out["would_route"]) == (
  249:         "escalate",
  250:         "shadow_phase",
  251:         "answer",
  252:     )
  253:     assert out["reply_text"] is None
  254:     (line,) = decided_of(world)
  255:     assert (line["route"], line["reason"], line["would_route"]) == (
  256:         "escalate",
  257:         "shadow_phase",
  258:         "answer",
  259:     )
  260:     assert line["pick"] == "disk"  # the draft keeps Decide's pick for the owner
  261: 
  262: 
  263: def test_dry_run_records_nothing(world, tmp_path):
  264:     seeded(world, dispatch_ask(1), classified(1))
  265:     _, built = build(world, tmp_path)
  266:     write_result(built["run_dir"], result_json())
  267:     code, out = run_json(
  268:         "route", ask_id(1), "--run-dir", built["run_dir"], "--live", "--dry-run"
  269:     )
  270:     assert (code, out["status"], out["route"]) == (0, "dry_run", "answer")
  271:     assert decided_of(world) == []
  272: 
  273: 
  274: # ---------------------------------------------------------------- the escalate cases
  275: 
  276: 
  277: def test_a_screen_ask_still_escalates_with_live_and_is_recorded_as_a_draft(
  278:     world, tmp_path
  279: ):
  280:     seeded(world, real_ask(1, question=QUESTION, options=OPTIONS), classified(1))
  281:     run_dir = tmp_path / "runs" / "manual-run"
  282:     run_dir.mkdir(parents=True)
  283:     from superclaude.cli.asks import decision_decide as dd
  284: 
  285:     request = dd.build_request(
  286:         {"ask_id": ask_id(1), "question": QUESTION},
  287:         classified(1),
  288:         run_id="manual-run",
  289:         output_dir=str(run_dir),
  290:     )
  291:     (run_dir / "request.json").write_text(json.dumps(request))
  292:     write_result(str(run_dir), result_json())
  293:     code, out = run_json("route", ask_id(1), "--run-dir", str(run_dir), "--live")
  294:     assert (code, out["route"], out["reason"]) == (0, "escalate", "not_dispatch")
  295:     (line,) = decided_of(world)
  296:     assert (line["route"], line["reason"], line["pick"]) == (
  297:         "escalate",
  298:         "not_dispatch",
  299:         "disk",
  300:     )
  301: 
  302: 
  303: def test_a_missing_confidence_or_result_escalates(world, tmp_path):
  304:     seeded(
  305:         world,
  306:         dispatch_ask(1),
  307:         classified(1),
  308:         dispatch_ask(2, question="Other question?"),
  309:         classified(2, question="Other question?"),
  310:     )
  311:     _, one = build(world, tmp_path, 1)
  312:     row = result_json()
  313:     del row["decisions"][0]["confidence_level"]
  314:     write_result(one["run_dir"], row)
  315:     out = run_json("route", ask_id(1), "--run-dir", one["run_dir"], "--live")[1]
  316:     assert (out["route"], out["reason"]) == ("escalate", "confidence_low")
  317: 
  318:     _, two = build(world, tmp_path, 2)  # no result.json written at all
  319:     out = run_json("route", ask_id(2), "--run-dir", two["run_dir"], "--live")[1]
  320:     assert (out["route"], out["reason"]) == ("escalate", "no_result")
  321:     assert {d["status"] for d in decided_of(world) if d["ask_id"] == ask_id(2)} == {
  322:         "failed"
  323:     }
  324: 
  325: 
  326: def test_build_of_an_ask_with_no_classified_line_exits_2_with_no_category(
  327:     world, tmp_path
  328: ):
  329:     seeded(world, dispatch_ask(1))
  330:     code, out = run_json("build", ask_id(1), "--out-root", str(tmp_path / "runs"))
  331:     assert (code, out["reason"]) == (2, "no_category")
  332:     assert not (tmp_path / "runs").exists()  # nothing written, no draft
  333: 
  334: 
  335: def test_route_refuses_an_unknown_ask_a_closed_ask_and_a_folder_with_no_request(
  336:     world, tmp_path
  337: ):
  338:     seeded(world, dispatch_ask(1), classified(1))
  339:     assert (
  340:         run_json("route", ask_id(9), "--run-dir", str(tmp_path))[1]["reason"]
  341:         == "unmatched"
  342:     )
  343:     assert (
  344:         run_json("route", ask_id(1), "--run-dir", str(tmp_path))[1]["reason"]
  345:         == "no_request"
  346:     )
  347:     assert decided_of(world) == []
  348:     assert world.say("q-000001", "q-000001: memory")[0] == 0
  349:     code, out = run_json("route", ask_id(1), "--run-dir", str(tmp_path))
  350:     assert (code, out["reason"]) == (2, "not_open")
  351: 
  352: 
  353: def test_build_never_follows_an_existing_run_folder(world, tmp_path):
  354:     seeded(world, dispatch_ask(1), classified(1))
  355:     planted = tmp_path / "runs" / "20261218T100000Z-q-000001"
  356:     planted.parent.mkdir(parents=True)
  357:     (tmp_path / "elsewhere").mkdir()
  358:     planted.symlink_to(tmp_path / "elsewhere")
  359:     code, out = run_json("build", ask_id(1), "--out-root", str(tmp_path / "runs"))
  360:     assert (code, out["reason"]) == (2, "run_dir_exists")
  361:     assert list((tmp_path / "elsewhere").iterdir()) == []
  362: 
  363: 
  364: # ---------------------------------------------------------------------- reply-text
  365: 
  366: 
  367: def test_reply_text_decide_needs_the_recorded_answer_route(world, tmp_path):
  368:     other = "Another question?"
  369:     seeded(
  370:         world,
  371:         dispatch_ask(1),
  372:         classified(1),
  373:         dispatch_ask(2, question=other),
  374:         classified(2, question=other),
  375:     )
  376:     _, draft = build(world, tmp_path, 1)
  377:     write_result(draft["run_dir"], result_json())
  378:     args = ("reply-text", ask_id(1), "--kind", "decide", "--run-dir", draft["run_dir"])
  379:     code, out = run_json(*args)
  380:     assert (code, out["reason"]) == (2, "not_routed_answer")  # nothing recorded yet
  381:     run_json("route", ask_id(1), "--run-dir", draft["run_dir"])  # a draft, no --live
  382:     assert run_json(*args)[1]["reason"] == "not_routed_answer"  # a draft is never sent
  383:     # the same folder cannot be re-routed live: its line is a draft, a changed body is a conflict
  384:     code, out = run_json("route", ask_id(1), "--run-dir", draft["run_dir"], "--live")
  385:     assert (code, out["reason"]) == (2, "event_conflict")
  386: 
  387:     _, live = build(world, tmp_path, 2)
  388:     write_result(live["run_dir"], result_json())
  389:     run_json("route", ask_id(2), "--run-dir", live["run_dir"], "--live")
  390:     code, out = run_json(
  391:         "reply-text", ask_id(2), "--kind", "decide", "--run-dir", live["run_dir"]
  392:     )
  393:     assert code == 0 and out["status"] == "built"
  394:     assert "Pick: disk" in out["text"] and out["text"].endswith("as WC-12 says.")
  395: 
  396: 
  397: def test_reply_text_fact_and_owner(world, tmp_path):
  398:     seeded(world, dispatch_ask(1), classified(1))
  399:     code, out = run_json(
  400:         "reply-text", ask_id(1), "--kind", "fact", "--fact", "It is 12."
  401:     )
  402:     assert (code, out["reason"]) == (2, "no_source")
  403:     code, out = run_json(
  404:         "reply-text",
  405:         ask_id(1),
  406:         "--kind",
  407:         "fact",
  408:         "--fact",
  409:         "It is 12.",
  410:         "--source",
  411:         "a.py:3",
  412:     )
  413:     assert (
  414:         code == 0
  415:         and "Source: a.py:3" in out["text"]
  416:         and out["text"].startswith("Not an owner decision.")
  417:     )
  418:     assert (
  419:         run_json("reply-text", ask_id(1), "--kind", "owner")[1]["reason"]
  420:         == "not_answered"
  421:     )
  422:     assert world.say("q-000001", "q-000001: memory")[0] == 0
  423:     code, out = run_json("reply-text", ask_id(1), "--kind", "owner")
  424:     assert code == 0 and "\nmemory\n" in out["text"] and "Channel: chat" in out["text"]
  425:     assert (
  426:         run_json("reply-text", ask_id(7), "--kind", "owner")[1]["reason"] == "unmatched"
  427:     )
  428: 
  429: 
  430: # --------------------------------------------------------------------------- sent
  431: 
  432: SENT = (
  433:     'Decide answered q-{n:06x} (Question {n}?): sent "disk" with high confidence on {date}. '
  434:     "A recommendation, not your decision; tell the coordinator the new answer to overrule it."
  435: )
  436: 
  437: 
  438: def put_decided(world, n: int, at: str, route: str = "answer", attempt: str = "run-a"):
  439:     event = {
  440:         "event": "decided",
  441:         "event_id": f"decided:{ask_id(n)}:standard:v0:{attempt}",
  442:         "ask_id": ask_id(n),
  443:         "at": at,
  444:         "pipeline": "standard",
  445:         "config": "v0",
  446:         "attempt": attempt,
  447:         "answer": "disk\n\nIt is kept.",
  448:         "tokens": None,
  449:         "seconds": None,
  450:         "result_ref": None,
  451:         "status": "succeeded",
  452:         "route": route,
  453:         "reason": "ok" if route == "answer" else "disagrees",
  454:         "would_route": route,
  455:         "confidence": "high",
  456:         "pick": "disk",
  457:     }
  458:     assert append(world.coord_source, event, by="decide:v0").ok
  459: 
  460: 
  461: def sent(*flags: str) -> list[str]:
  462:     code, out = run("sent", *flags)
  463:     assert code == 0, out
  464:     return out.strip().splitlines()
  465: 
  466: 
  467: def test_sent_lists_an_open_ask_with_a_sent_answer_and_nothing_for_a_draft(world):
  468:     seeded(world, real_ask(1), real_ask(2))
  469:     assert sent() == ["No Decide answers are waiting for the owner."]
  470:     put_decided(world, 1, "2026-12-20T10:00:00Z")
  471:     put_decided(world, 2, "2026-12-20T11:00:00Z", route="escalate")  # a draft
  472:     assert sent() == [SENT.format(n=1, date="2026-12-20")]
  473: 
  474: 
  475: def test_an_open_ask_whose_answer_line_is_older_than_since_is_still_listed(world):
  476:     seeded(world, real_ask(1))
  477:     put_decided(world, 1, "2026-12-20T10:00:00Z")
  478:     assert sent("--since", "2026-12-22T00:00:00Z") == [
  479:         SENT.format(n=1, date="2026-12-20")
  480:     ]
  481:     assert sent() == sent("--since", "2026-12-22T00:00:00Z")
  482: 
  483: 
  484: def test_an_ask_the_owner_answered_is_listed_once_by_the_time_of_its_decide_line(world):
  485:     seeded(world, real_ask(1), real_ask(2))
  486:     put_decided(world, 1, "2026-12-20T10:00:00Z")  # a Decide line after --since
  487:     put_decided(world, 2, "2026-12-18T09:00:00Z")  # a Decide line before --since
  488:     assert world.say("q-000001", "q-000001: memory", "rec-1")[0] == 0
  489:     assert world.say("q-000002", "q-000002: memory", "rec-2")[0] == 0
  490:     assert sent() == [
  491:         "No Decide answers are waiting for the owner."
  492:     ]  # both closed, no --since
  493:     # the owner's answers are both timed after --since, but only the Decide line counts
  494:     assert sent("--since", "2026-12-19T00:00:00Z") == [
  495:         SENT.format(n=1, date="2026-12-20")
  496:     ]
  497: 
  498: 
  499: def test_an_ask_that_later_gets_an_escalate_line_is_not_listed_as_open(world):
  500:     seeded(world, real_ask(1))
  501:     put_decided(world, 1, "2026-12-20T10:00:00Z", attempt="run-a")
  502:     put_decided(world, 1, "2026-12-21T10:00:00Z", route="escalate", attempt="run-b")
  503:     assert sent() == ["No Decide answers are waiting for the owner."]
  504:     assert sent("--since", "2026-12-21T00:00:00Z") == [
  505:         "No Decide answers are waiting for the owner."
  506:     ]
  507:     assert sent("--since", "2026-12-20T00:00:00Z") == [
  508:         SENT.format(n=1, date="2026-12-20")
  509:     ]
  510: 
  511: 
  512: def test_an_answer_recorded_exactly_at_since_is_listed_because_the_boundary_is_inclusive(
  513:     world,
  514: ):
  515:     seeded(world, real_ask(1))
  516:     put_decided(world, 1, "2026-12-20T10:00:00Z")
  517:     assert (
  518:         world.say("q-000001", "q-000001: memory")[0] == 0
  519:     )  # closed, so only --since can list it
  520:     assert sent("--since", "2026-12-20T10:00:00Z") == [
  521:         SENT.format(n=1, date="2026-12-20")
  522:     ]
  523:     assert sent("--since", "2026-12-20T10:00:01Z") == [
  524:         "No Decide answers are waiting for the owner."
  525:     ]
  526: 
  527: 
  528: def test_a_bad_since_is_refused(world):
  529:     seeded(world, real_ask(1))
  530:     code, out = run("sent", "--since", "yesterday")
  531:     assert code == 2 and json.loads(out)["reason"] == "bad_since"


```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T18:10:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff:
- Dependents of the new group: src/superclaude/cli/asks/commands.py registers `decide_group` (the only caller); the two command-name lists of tests/asks/test_asks.py (near lines 1563 and 1587) were edited in place as the plan's Constraints allow, and the first test was renamed so its name stays true.
- decide_commands.py imports `_decided`, `_Failed`, `_read_world`, `_say` and `_Stop` from decision_commands.py (same package; `_decided` gained the `answer_text` keyword in Task 7) and the pure functions of decision_decide.py (Tasks 4 to 6).
- Whole folder tests/asks plus tests/engine/test_allowlist_asks.py pass (1318 passed); tests/engine, tests/sweep and tests/cli pass except tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero, which fails only because `.claude/` has not been synced in this checkout yet (`make sync-dev` runs in Task 9; it fails the same way without any change of this task).
- Task 9 will call `superclaude asks decide build|route|reply-text|sent` from the coordinator wave body.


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
