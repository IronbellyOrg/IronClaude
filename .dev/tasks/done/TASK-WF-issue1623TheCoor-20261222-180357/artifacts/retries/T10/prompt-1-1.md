8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Review one task for spec compliance.

Task brief: 
## Task 10: Add the Dispatch-question paragraph to the worker contract

Depends on: Task 8

Edit `src/superclaude/core/WORKER-CONTRACT.md`. In the bullet at line 145 change only the clause "a `question` is answered with `reply --id` or forwarded to the person, and starts the ack clock" so it adds, before the comma, "(a Dispatch question the coordinator answers itself follows the paragraph "Decide on a relayed Dispatch question")"; no other word of that bullet changes. Add one new paragraph headed `**Decide on a relayed Dispatch question (issue 1623).**` directly after the `- **Never an ask:**` bullet of the "Terminal asks (S14)" list and before `**Ask safety net (issue 980, decision 4).**`. It says: the coordinator runs Decide on each newly relayed question that has a readable category and records the result with `superclaude asks decided` through `superclaude asks decide route`; until the owner's own chat words allow live answering, every result is a draft that the coordinator shows to the person with the relay, and the S14 rule above is unchanged; the coordinator may answer a Dispatch `question` itself, by `reply --id`, only with a text built by `superclaude asks decide reply-text`, which is one of three kinds, a Decide recommendation (only after those words are recorded and only when `route --live` printed `answer`), a cited fact labelled "Not an owner decision", or the owner's recorded words quoted with channel and date (a fact or owner reply needs no live words); a Decide answer is labelled as Decide's, shown to the person in the next report so it can be overruled, and an overruling answer is sent the same way; a Decide answer is a recommendation, not a settlement of the ask: the ask stays open until the person answers, so the S14 sentence that an earlier grant never covers a terminal ask is unchanged; a Ruling, a grant row, a plan approval, a permission prompt, a merge, push or other outward action, and every screen question stay with the person, and Decide only drafts for them; the receiving worker validates that cited evidence exists and says what is claimed, by deterministic tool calls where possible, before it acts, and follows a later overruling message and acknowledges it under WC-12. Do not edit the line that begins "The coordinator never answers an S14 ask by assumption", the line that begins "No order changes WC-3 and WC-13", or any sentence that `tests/skills/test_worker_contract.py` pins. Add `tests/skills/test_worker_contract_decide.py`.

Covers: REQ-1623002, REQ-1623003

Acceptance criteria:
- T10.AC1: `tests/skills/test_worker_contract.py` and `tests/skills/test_coordinator_startup_contract.py` pass unchanged; `git diff` of the file shows the one clause change at line 145, the new paragraph, and no changed line elsewhere.
- T10.AC2: The new test fails when any one of these is removed from the paragraph: the draft-only phase until the owner's own words allow live answering; the three reply kinds, the `route --live` condition and that only a Decide answer waits for the owner's live words; the Decide label and the recording and report duty; the statement that Rulings, grant rows, plan approvals, permission prompts, outward actions and screen questions stay with the person; the worker's evidence check.
- T10.AC3: The new test also asserts that the two S14 sentences named above still occur in the file exactly as before.
- T10.AC4: Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:145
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
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index b6e61a5d9..826aa29de 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -142,7 +142,7 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 - An unknown type puts its sender in S11 and is shown to the person, never silently acked.
 - `worker_done`, `question`, `escalation`, `handoff` and `merge_ready` are checked against the sender's current Task ID and Dispatch ID; a mismatch is quarantined: logged and shown to the person, never applied.
 - After three empty waits in a row, the coordinator enumerates its workers with `worker-list`.
-- Per type: `heartbeat` updates the worker's heartbeat record and is never a stall proof; a `status` whose first body line starts `[ASK-RELAY]` is an S14 relay: the coordinator shows it to the person at L5 word for word and never only logs it; a `status` whose first body line starts `[SWEEP-CHANGE]` is a change wake from the change watcher, accepted only when its payload `source` is `coord-watch`, its `version` is known and its `run` is this Run, and never judged by its sender; it is never S9, never an ack line and never a stall proof; the coordinator records its event id as `received` before `--ack`, reads the sweep report at once when it is fresh and scoped to this Run (else runs `/sc:sweep`), whatever the 5-minute bound on "The sweep.", acts under the state table, and records the event id as `handled` only after that processing succeeds; a payload that fails these checks is logged and shown to the person; a `status` carrying an ack line goes to the ack rules below, one naming a report path or saying the work is complete sets S9 when the brief has no later `Command:` line and is otherwise logged, any other is logged; `worker_done` opens the contract, and a second one for the same dispatch is logged and ignored; a `question` is answered with `reply --id` or forwarded to the person, and starts the ack clock; an `escalation` gets L1, then L5; a `decision_gate` goes to the person; a `handoff` leaves any new work to the coordinator's decision (WC-13); a `merge_ready` merges only on the person's instruction, or under standing order O5 for the owner's own pull requests; a `dispatch` is logged as unexpected. The coordinator never sends or synthesizes `worker_done` for a worker.
+- Per type: `heartbeat` updates the worker's heartbeat record and is never a stall proof; a `status` whose first body line starts `[ASK-RELAY]` is an S14 relay: the coordinator shows it to the person at L5 word for word and never only logs it; a `status` whose first body line starts `[SWEEP-CHANGE]` is a change wake from the change watcher, accepted only when its payload `source` is `coord-watch`, its `version` is known and its `run` is this Run, and never judged by its sender; it is never S9, never an ack line and never a stall proof; the coordinator records its event id as `received` before `--ack`, reads the sweep report at once when it is fresh and scoped to this Run (else runs `/sc:sweep`), whatever the 5-minute bound on "The sweep.", acts under the state table, and records the event id as `handled` only after that processing succeeds; a payload that fails these checks is logged and shown to the person; a `status` carrying an ack line goes to the ack rules below, one naming a report path or saying the work is complete sets S9 when the brief has no later `Command:` line and is otherwise logged, any other is logged; `worker_done` opens the contract, and a second one for the same dispatch is logged and ignored; a `question` is answered with `reply --id` or forwarded to the person (a Dispatch question the coordinator answers itself follows the paragraph "Decide on a relayed Dispatch question"), and starts the ack clock; an `escalation` gets L1, then L5; a `decision_gate` goes to the person; a `handoff` leaves any new work to the coordinator's decision (WC-13); a `merge_ready` merges only on the person's instruction, or under standing order O5 for the owner's own pull requests; a `dispatch` is logged as unexpected. The coordinator never sends or synthesizes `worker_done` for a worker.
 
 **The sweep.** After every wake, and on a wait timeout only while a worker runs, an outside job is lapsed, a deadline in the run notes is due or a pass skipped by this bound is waiting, at most once every 5 minutes, the coordinator runs one sweep: one `worker-list`, one prompt-wait listing (`worktree ps --agent-wait`) and one `stat` per worker contract path (WC-11), updating each worker's heartbeat record (arrival time, progress token, declared window). Costly probes (transcript tail, screen read) run only for workers a trigger fired for in this sweep. Each of those listings is first filtered to the coordinator's own project (WC-19). A pass skipped by the 5-minute bound re-arms the wait with the time left in the window. Reading the sweep report for a validated `[SWEEP-CHANGE]` wake is not bound by this limit.
 
@@ -158,6 +158,8 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 - **What counts as answered.** A selection is answered by its own `tool_result`. A marker ask stops being pending only when a later human user record (not a `tool_result`, not an injected system record) appears; the coordinator then records "reply observed; no longer pending; never approved", because approval is only the WC-17 check. A worker's own later message, a coordinator message, elapsed time and a bare `continue` settle nothing. A pending ask is re-reported every 15 minutes. An ask closed as `coverage_excluded` is no longer tracked by the ask net, is not settled and is not a reply.
 - **Never an ask:** a grey suggestion, the startup placeholder, text typed into the prompt, and the marker words inside a quote, a code fence or a tool result. They show on a screen read as plain `❯ <text>`, so a screen read never opens or settles an ask; it may only add context to one the transcript opened.
 
+**Decide on a relayed Dispatch question (issue 1623).** The coordinator runs Decide on each newly relayed question that has a readable category and records the result with `superclaude asks decided` through `superclaude asks decide route`. Until the owner's own chat words allow live answering, every result is a draft that the coordinator shows to the person with the relay, and the S14 rule above is unchanged. The coordinator may answer a Dispatch `question` itself, by `reply --id`, only with a text built by `superclaude asks decide reply-text`, which is one of three kinds: a Decide recommendation (only after those words are recorded and only when `route --live` printed `answer`), a cited fact labelled "Not an owner decision", or the owner's recorded words quoted with channel and date (a fact or owner reply needs no live words). A Decide answer is labelled as Decide's, shown to the person in the next report so it can be overruled, and an overruling answer is sent the same way. A Decide answer is a recommendation, not a settlement of the ask: the ask stays open until the person answers, so the S14 sentence that an earlier grant never covers a terminal ask is unchanged. A Ruling, a grant row, a plan approval, a permission prompt, a merge, push or other outward action, and every screen question stay with the person, and Decide only drafts for them. The receiving worker validates that cited evidence exists and says what is claimed, by deterministic tool calls where possible, before it acts, and follows a later overruling message and acknowledges it under WC-12.
+
 **Ask safety net (issue 980, decision 4).** Polling of every open worker session for asks is the `asks` module of the Sweep Engine tick (`superclaude engine tick`), with no Claude session and no model, and never a Monitor or a wait held in one session's memory. It is due every 5 minutes with the sweep (cadence 300 seconds, which is more often than the 10 minute delivery limit needs) and needs the sweep module of the same tick.
 
 - **Started by the host tick, created by no command.** The tick is started by the host cron line, which no `superclaude` command installs, and no command creates the module. The module reads the scan the sweep module of the same tick just made, finds the coordinator Run named `COORD-<RepoName>`, relays each unrelayed ask once, and records the time of a complete scan in the Run ledger. The old Orca automation named `ironclaude-ask-net` is no longer created by anything; `superclaude asks relay --check` and `--send` remain commands a person can run.

=== new untracked file tests/skills/test_worker_contract_decide.py (full contents, line numbers added) ===
    1: """The Dispatch-question paragraph of the worker contract (issue 1623, Task 10).
    2: 
    3: Static text checks of ``src/superclaude/core/WORKER-CONTRACT.md``. Each pinned phrase is one rule of
    4: the paragraph; removing any one fails the check. The two S14 sentences stay as they were.
    5: """
    6: 
    7: from __future__ import annotations
    8: 
    9: from pathlib import Path
   10: 
   11: import pytest
   12: 
   13: CONTRACT = (
   14:     Path(__file__).resolve().parents[2]
   15:     / "src"
   16:     / "superclaude"
   17:     / "core"
   18:     / "WORKER-CONTRACT.md"
   19: )
   20: HEADING = "**Decide on a relayed Dispatch question (issue 1623).**"
   21: BEFORE = "- **Never an ask:**"
   22: AFTER = "**Ask safety net (issue 980, decision 4).**"
   23: 
   24: CLAUSE = (
   25:     "a `question` is answered with `reply --id` or forwarded to the person (a Dispatch "
   26:     'question the coordinator answers itself follows the paragraph "Decide on a relayed '
   27:     'Dispatch question"), and starts the ack clock;'
   28: )
   29: S14_SENTENCE = "The coordinator never answers an S14 ask by assumption"
   30: ORDER_SENTENCE = "No order changes WC-3 and WC-13"
   31: 
   32: # name -> the words of the paragraph that carry one rule
   33: PINNED = {
   34:     "draft-only phase": (
   35:         "Until the owner's own chat words allow live answering, every result is a draft"
   36:     ),
   37:     "S14 rule unchanged": "the S14 rule above is unchanged",
   38:     "records through route": "through `superclaude asks decide route`",
   39:     "three kinds and the live condition": (
   40:         "a Decide recommendation (only after those words are recorded and only when "
   41:         "`route --live` printed `answer`)"
   42:     ),
   43:     "cited fact label": 'a cited fact labelled "Not an owner decision"',
   44:     "owner words with channel and date": (
   45:         "the owner's recorded words quoted with channel and date"
   46:     ),
   47:     "fact or owner needs no live words": "(a fact or owner reply needs no live words)",
   48:     "only a Decide answer waits": "only after those words are recorded",
   49:     "Decide label and report duty": (
   50:         "A Decide answer is labelled as Decide's, shown to the person in the next report "
   51:         "so it can be overruled"
   52:     ),
   53:     "recommendation not a settlement": (
   54:         "A Decide answer is a recommendation, not a settlement of the ask: the ask stays "
   55:         "open until the person answers"
   56:     ),
   57:     "stays with the person": (
   58:         "A Ruling, a grant row, a plan approval, a permission prompt, a merge, push or "
   59:         "other outward action, and every screen question stay with the person"
   60:     ),
   61:     "worker evidence check": (
   62:         "The receiving worker validates that cited evidence exists and says what is claimed"
   63:     ),
   64:     "overruling acknowledged": (
   65:         "follows a later overruling message and acknowledges it under WC-12"
   66:     ),
   67: }
   68: 
   69: 
   70: def contract() -> str:
   71:     return CONTRACT.read_text(encoding="utf-8")
   72: 
   73: 
   74: def paragraph(text: str) -> str:
   75:     start = text.index(HEADING)
   76:     return text[start : text.index(AFTER, start)]
   77: 
   78: 
   79: def check_paragraph(text: str) -> None:
   80:     body = paragraph(text)
   81:     for name, words in PINNED.items():
   82:         assert words in body, f"the paragraph lacks: {name}"
   83: 
   84: 
   85: def test_the_paragraph_sits_after_the_never_an_ask_bullet_and_before_the_safety_net():
   86:     text = contract()
   87:     assert text.count(HEADING) == 1
   88:     assert text.index(BEFORE) < text.index(HEADING) < text.index(AFTER)
   89:     between = text[text.index(BEFORE) : text.index(HEADING)]
   90:     assert (
   91:         between.count("\n- **") == 0
   92:     )  # the bullet list ended: the paragraph is not a bullet
   93:     check_paragraph(text)
   94: 
   95: 
   96: @pytest.mark.parametrize("name", sorted(PINNED))
   97: def test_removing_one_pinned_phrase_fails_the_check(name):
   98:     text = contract()
   99:     body = paragraph(text)
  100:     assert body.count(PINNED[name]) >= 1
  101:     broken = text.replace(body, body.replace(PINNED[name], "", 1))
  102:     with pytest.raises(AssertionError, match="the paragraph lacks"):
  103:         check_paragraph(broken)
  104: 
  105: 
  106: def test_the_bullet_at_the_question_type_carries_the_one_clause():
  107:     text = contract()
  108:     assert text.count(CLAUSE) == 1
  109:     line = next(ln for ln in text.splitlines() if CLAUSE in ln)
  110:     assert line.startswith("- Per type: `heartbeat` updates")
  111: 
  112: 
  113: def test_the_two_s14_sentences_still_occur_exactly_as_before():
  114:     text = contract()
  115:     lines = text.splitlines()
  116:     s14 = [ln for ln in lines if ln.startswith(f"- {S14_SENTENCE}")]
  117:     assert len(s14) == 1
  118:     assert (
  119:         "never treats it as covered by an earlier grant, ruling or approval. Only the "
  120:         "person's own answer (WC-3, WC-17) settles it."
  121:     ) in s14[0]
  122:     order = [ln for ln in lines if ln.startswith(ORDER_SENTENCE)]
  123:     assert len(order) == 1
  124:     assert (
  125:         "the S14 rule that only the person's own answer settles a terminal ask"
  126:         in order[0]
  127:     )
  128: 
  129: 
  130: def test_the_paragraph_never_says_a_decide_answer_settles_a_screen_question():
  131:     body = paragraph(contract())
  132:     assert "settles" not in body.replace("not a settlement", "")


```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T18:10:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff:
- Verification already run by the implementer: `git diff -U0` of src/superclaude/core/WORKER-CONTRACT.md has exactly 2 hunks (the one clause at the question bullet, line 145, and the new paragraph; 3 insertions, 1 deletion); tests/skills/test_worker_contract.py (1,600+ pins) and tests/skills/test_coordinator_startup_contract.py pass unchanged (1671 passed with the new test).
- The two S14 sentences named in the task are untouched: the line beginning "The coordinator never answers an S14 ask by assumption" (line 156) and the line beginning "No order changes WC-3 and WC-13" (line 339).
- Dependents: the contract is read by the coordinator skill and by tests/skills/test_worker_contract.py (its pins read the file text); no other copy exists in src (the only other copy is inside .venv).
- Tasks 8 and 9 (reviewed and complete) hold the commands and the Wave 5 body that the paragraph names; Task 11 writes docs/reference/decision-ledger.md later in this plan.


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
