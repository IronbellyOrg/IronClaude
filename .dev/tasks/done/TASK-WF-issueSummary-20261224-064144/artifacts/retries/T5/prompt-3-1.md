f72ca707dfa1c9b5734125d27cb6158d2858d398
Review one task for spec compliance.

Task brief: ## Task 5: Bring the coordinator rules in line

Depends on: Task 4

Change the text in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` (lines 5 and 22-33), `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` (the wave 5 command row and the `orca orchestration reply` row), `src/superclaude/core/WORKER-CONTRACT.md` (the S14 bullet at line 160, the Decide paragraph at line 166, the S14 table row at line 191 and the input veto and typed-copy text near lines 202-209) and `docs/reference/decision-ledger.md` (the refusal table near line 157, the `sent` paragraph at line 167 and the closing paragraph of the routing section). Say:
- Live answers are on, so `route` runs with `--live` (owner, chat, 2026-12-24: "Decide trial is also sufficien, we can turn that on officially and have it respond now to workers and start making decisions").
- A screen question of a proven worker may get a Decide answer. For `delivery` `type` the coordinator first probes the terminal and goes on only when it positively shows an idle, empty prompt, then runs `type-answer` at once, then `delivered --read-back`. When the probe or `type-answer` refuses, nothing is typed and the question goes to the person; after a `send_failed` or `not_read_back` the person is told the line may or may not have arrived, and nothing is typed again.
- Every line the coordinator types into a worker starts with `[coordinator]`, so it is never taken for the person's words.
- Every other screen question, a Ruling, a grant row, a plan approval, a permission prompt and every outward action stay with the person. The shadow-trial rules still apply while `shadow-status` prints `on`.

Covers: REQ-1685003

Acceptance criteria:
T5.AC1: The four files no longer say that live answering waits for the owner's words or that a screen question is never answered without naming the proven-worker exception.
T5.AC2: The skill's reading rule names `origin.worktree`, and a request without it reads only the own checkout: `src/superclaude/skills/sc-decide-protocol/SKILL.md` step 5 is unchanged and `tests/skills/test_decide_dispatch.py` passes.
T5.AC3: `tests/skills/test_coordinator_decide_step.py`, `tests/skills/test_coordinator_decide_depth.py`, `tests/skills/test_worker_contract_decide.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py` and `tests/asks/test_decision_decide_docs.py` pass, with pinned sentences updated to the new text where this task changes them.
T5.AC4: `tests/skills/test_coordinator_decide_step.py` pins in `watch.md`: probe first; type only on an idle, empty prompt; when refused, type nothing and ask the person; never retype after `send_failed` or `not_read_back` (A1).
T5.AC5: `make sync-dev` then `make verify-sync` passes, and no file under `.claude/` is staged.
T5.AC6: Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:166
Global constraints: - Owner ruling on questions 1 and 2 (chat, 2026-12-24 06:14Z, relayed by the coordinator): the owner's word was "yes." to "may Decide's answers be typed into a worker's terminal automatically, except when he has typed there recently".
- So nothing is sent automatically when the person typed in that session after the question appeared or in the 15 minutes before it, checked again just before typing.
- And a screen question's answer is one line, labelled as Decide's recommendation and starting with `[coordinator]`, typed only into an idle terminal with an empty prompt; otherwise nothing is typed and the question goes to a person; it counts as delivered only after it is read back from the transcript.
- Settled (Decide, high confidence, relayed by the coordinator): look the assignment up in Orca when routing, for both kinds of question, check it belongs to this coordinator's Run, never rely on the ledger's stored `dispatch` field. Anything unproven (unreadable transcript or Orca list, another Run, a Coordinator checkout) goes to a person.
- Rows of the owner's own sessions, of other projects and of unknown sessions never get an automatic answer. Reserved categories and actions, a missing pick and a low confidence still go to a person. Without `--live`, no route is ever `answer`.
- The coordinator never runs `orca terminal send` for an answer; only the command of Task 4 types, through an argument list with no shell. `tests/skills/test_coordinator_protocol.py` stays unchanged and passing.
- In `src/superclaude/cli/asks/decision_decide.py` change only `_rule`, `ROUTE_TOKENS`, the `route` docstring and one new function for the typed line: issue 1720 edits the pick and depth parts of that file at the same time.
- Never run a paid test with GLM 5.4 or give a large model two seats; never run `superclaude install` or copy files into `~/.claude`.
- Merge `origin/integration` into the branch again right before the pull request.
Start sha: f72ca707dfa1c9b5734125d27cb6158d2858d398
Diff against the start snapshot: diff --git a/docs/reference/decision-ledger.md b/docs/reference/decision-ledger.md
index 684fc7c21..a562a6486 100644
--- a/docs/reference/decision-ledger.md
+++ b/docs/reference/decision-ledger.md
@@ -148,14 +148,15 @@ The tokens of `outstanding` and `repair` are listed with their commands in the u
 
 ### `superclaude asks decide` (issue 1623)
 
-The coordinator runs these subcommands on each newly relayed Dispatch question; the four `shadow-` ones are for the side-by-side trial (`refs/watch.md`, "Shadow trial beside the person"). Each prints one JSON object (`sent` and `shadow-status` print plain lines) and uses the exit codes of `asks decided`: `0` applied, `2` refused with a token, `3` failed. The rule they apply is in "Routing a Decide result" below.
+The coordinator runs these subcommands on each newly relayed question; the four `shadow-` ones are for the side-by-side trial (`refs/watch.md`, "Shadow trial beside the person"). Each prints one JSON object (`sent` and `shadow-status` print plain lines) and uses the exit codes of `asks decided`: `0` applied, `2` refused with a token, `3` failed. The rule they apply is in "Routing a Decide result" below.
 
 | Subcommand | What it does | Refusals (exit 2) |
 |---|---|---|
 | `build <ask id> [--out-root DIR] [--depth quick\|standard\|deep]` | Writes `request.json` in a new run folder `<out-root>/<UTC stamp>-<code>-standard/` (default `.dev/decide` of the Coordinator checkout). Only `v0` runs for now (issue 917): the request's `config` is `v0` whatever the category, `--depth` is refused, and it names no model. The folder must not exist yet, so a planted link is never followed. The request names the worker's checkout as `origin.worktree` (the path of the one registered checkout whose folder name is the row's `worktree`) and the output prints it as `worktree`: Decide reads the files of the question there, and the absolute `output_dir` stays in the Coordinator checkout | the nine build refusals below, `run_dir_exists` and `depth_not_ready` |
-| `route <ask id> --run-dir DIR [--live] [--dry-run] [--timed-out]` | Reads `request.json` and `result.json`, applies the rule, records one `decided` line before it prints (its `pipeline` is the `depth` of the result and its `config` the result's `config`; with no result, or no depth in it, both come from `request.json`, a `v0` config as `standard`; its `attempt` is the folder name), and prints `route`, `reason`, `would_route`, the matched reserved entry and, only for the route `answer`, the `reply_text`. `--timed-out` records a run that left no `result.json` as `timed_out` with no pick. An ask that is no longer open gets a draft with the reason `ask_closed`, never `answer`, when the folder holds a result or `--timed-out` is given; a run folder that already has a line gets no second one. `--dry-run` records nothing | `unmatched`, `not_open` (a closed ask with no result and no `--timed-out`), `no_request`, `request_mismatch` (the folder was built for another ask) |
-| `reply-text <ask id> --kind decide\|fact\|owner [--run-dir DIR] [--fact TEXT] [--source CITATION ...]` | Prints the text a coordinator sends a worker: a labelled Decide recommendation (only for a run whose recorded route is `answer`), a cited fact labelled "Not an owner decision" (needs a source), or the owner's recorded words quoted with channel and date | `unmatched`, `no_request`, `request_mismatch`, `record_changed` (the folder no longer gives the pick and rationale `route` recorded), `not_routed_answer`, `no_fact`, `no_source`, `not_answered`, `no_pick`, `confidence_not_high` |
-| `delivered <ask id> --run-dir DIR --message-id ID` | Run only after the send succeeded. Writes `delivered.json` (schema `decide-delivered/1`: ask id, attempt, the id of the worker message the reply answered, time) in the run folder, written to a temporary file and renamed into place so an interrupted write leaves no half note (a missing, empty or cut note is written again on the retry); the same call again adds nothing. It needs a recorded route `answer` for that run folder | `unmatched`, `no_request`, `request_mismatch`, `not_routed_answer`, `bad_message_id`, `delivered_conflict` (a note of another ask or attempt is in the way) |
+| `route <ask id> --run-dir DIR [--live] [--dry-run] [--timed-out]` | Reads `request.json` and `result.json`, applies the rule, records one `decided` line before it prints (its `pipeline` is the `depth` of the result and its `config` the result's `config`; with no result, or no depth in it, both come from `request.json`, a `v0` config as `standard`; its `attempt` is the folder name), and prints `route`, `reason`, `would_route`, the matched reserved entry and, only for the route `answer`, the `delivery` (`reply` for a Dispatch ask, with its `reply_text`; `type` for a screen question, with no `reply_text`). Who asked is proven from the session's saved conversation and Orca, never from the row's stored `dispatch`. `--timed-out` records a run that left no `result.json` as `timed_out` with no pick. An ask that is no longer open gets a draft with the reason `ask_closed`, never `answer`, when the folder holds a result or `--timed-out` is given; a run folder that already has a line gets no second one. `--dry-run` records nothing | `unmatched`, `not_open` (a closed ask with no result and no `--timed-out`), `no_request`, `request_mismatch` (the folder was built for another ask) |
+| `reply-text <ask id> --kind decide\|fact\|owner [--run-dir DIR] [--fact TEXT] [--source CITATION ...]` | Prints the text a coordinator sends a worker: a labelled Decide recommendation (only for a run whose recorded route is `answer`), a cited fact labelled "Not an owner decision" (needs a source), or the owner's recorded words quoted with channel and date | `unmatched`, `no_request`, `request_mismatch`, `record_changed` (the folder no longer gives the pick and rationale `route` recorded), `not_routed_answer`, `no_fact`, `no_source`, `not_answered`, `no_pick`, `confidence_not_high`; for `--kind decide` also `screen_row` (a screen question is answered by `type-answer`), `ask_closed`, `not_dispatch`, `person_typed` |
+| `type-answer <ask id> --run-dir DIR` | For a screen question with a recorded route `answer`: checks again who asked, that nobody typed, that the session did not go on and that the screen shows an idle, empty prompt, writes `typed.json` in the run folder and types one line beginning `[coordinator]` into the worker's terminal, once | `unmatched`, `not_screen_row`, `ask_closed`, `not_routed_answer`, `no_request`, `request_mismatch`, `record_changed`, `already_typed`, `not_dispatch`, `person_typed`, `no_terminal`, `session_moved`, `moved_on`, `not_idle`; exit 3 `send_failed` (the line may or may not have arrived and is never typed again) |
+| `delivered <ask id> --run-dir DIR (--message-id ID \| --read-back)` | Run only after the send succeeded. With `--message-id` (a Dispatch ask) it takes the id of the worker message the reply answered; with `--read-back` (a screen question) it records only when the typed line is found in the worker's saved conversation, as `readback:<record id>`. Writes `delivered.json` (schema `decide-delivered/1`: ask id, attempt, that id, time) in the run folder, written to a temporary file and renamed into place so an interrupted write leaves no half note (a missing, empty or cut note is written again on the retry); the same call again adds nothing. It needs a recorded route `answer` for that run folder | `unmatched`, `no_request`, `request_mismatch`, `not_routed_answer`, `bad_flags`, `bad_message_id`, `not_screen_row`, `not_read_back`, `delivered_conflict` (a note of another ask or attempt is in the way) |
 | `sent [--since UTC_TIME]` | Prints one plain line for every open ask whose latest `decided` route is `answer` and whose send `delivered` recorded, and for every ask with such a route `answer` line recorded at or after `--since` (inclusive; the time of the Decide line counts, never the owner's answer time). Open asks whose latest route is `answer` with no recorded send follow under the heading "Routed but not sent (the worker has not received these):" so they are not lost. Prints "No Decide answers are waiting for the owner." when there are none of either | `bad_since` |
 | `shadow-status` | Prints `on` or `off`: `off` when the environment variable `SUPERCLAUDE_DECIDE_SHADOW` is `off` or `0`, else the shipped default, which is `off` | none |
 | `shadow-pair <ask id>` | Prints the class of the ask's category and the two depths that run beside the person: `fact` is F (`standard`, `quick`), `prior-answer` P (`standard`, `quick`), `open-decision` D (`standard`, `quick`), `high-stakes` H (`deep`, `quick`), `owner-only` N (none) | `unmatched`, `no_category` |
@@ -164,7 +165,7 @@ The coordinator runs these subcommands on each newly relayed Dispatch question;
 
 `route` prints `answer` only when it is called with `--live`. Without it every result is a draft: the route is `escalate`, the reason is `shadow_phase`, the route the rule would have given is recorded as `would_route`, and the coordinator shows the draft to the person. A draft and a live call on one run folder carry one event id with two different bodies, so the second is refused as an `event_conflict`. A run of the same open ask at another depth has its own folder and its own line, and `route --live` can answer it.
 
-A Dispatch ask answered by Decide stays open in the ledger until the owner answers or withdraws it, because a Dispatch ask's tool result never closes it. `sent` therefore lists it in every report until then. `route` records the answer before anything is sent, and the coordinator sends nothing when the worker's message id is unknown, so `sent` lists an answer as sent only when `delivered` recorded the send; a routed answer with no recorded send is listed apart, under "Routed but not sent".
+An ask answered by Decide stays open in the ledger until the owner answers or withdraws it: a Dispatch ask's tool result never closes it, and the typed `[coordinator]` line is never read as the person's reply. `sent` therefore lists it in every report until then. `route` records the answer before anything is sent, and the coordinator sends nothing when the worker's message id is unknown or the screen is not idle, so `sent` lists an answer as sent only when `delivered` recorded the send; a routed answer with no recorded send is listed apart, under "Routed but not sent", and for a screen question the line says to check the worker's terminal, type nothing again and ask the person.
 
 ### Side-by-side results
 
@@ -223,7 +224,7 @@ The written escalation rule of issue 1623. `superclaude asks decide route` runs
 
 The reserved words of `reserved_action`, matched case-insensitively with each word of an entry taken as a word stem (a text word that starts with it matches, so `merg` matches merge, merging and merged): `ruling`, `plan approval`, `approv the plan`, `plan hash`, `grant`, `permiss`, `merg`, `push`, `publish`, `releas`, `delet`, `forc`, `paid run`, `instal`, `clos the issue`, `deploy`, `drop`, `upload`, `revert`, `reset`, `send`, `pay`, `subscrib`, `remov`, `eras`, `overwrit`, `truncat`, `wipe`, `purg`, `purchas`, `rotat`, `revok`, `secret`, `credential`, `password`, `migrat`, `rollback`, `roll back`, `restor`, `disabl`, `sent`, `paid`. The last two are the irregular past forms that the stems `send` and `pay` cannot reach. The matched entry is printed so the list can be tuned; no hit rate is claimed. A word list cannot catch every phrasing, so it is a second net behind the category rule, not proof of safety.
 
-The ask block has no confidence field for the asker's `Recommend:` line, so the worker side of a disagreement is never high until the ask format carries a confidence, and every disagreement escalates. The screen-question rule of the worker contract is unchanged: the coordinator shows every relay to the person first, and a screen question, a Ruling, a grant row, a plan approval and a permission prompt are never answered by Decide.
+The ask block has no confidence field for the asker's `Recommend:` line, so the worker side of a disagreement is never high until the ask format carries a confidence, and every disagreement escalates. The coordinator shows every relay to the person first. One screen question may get a Decide answer: that of a worker `route` proved is this coordinator's own. Every other screen question, a Ruling, a grant row, a plan approval, a permission prompt and every outward action are never answered by Decide.
 
 ## Examples
 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 4cdbf3038..0b7506ef5 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -157,13 +157,13 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 **Terminal asks (S14).** A worker terminal whose last turn ends in an ask block that starts with a `DECISION NEEDED:` line (WC-20), or that stops at a pending interactive selection (an `AskUserQuestion` with no result yet), and whose ask id has no later answer, is state S14. It applies to every open worker terminal, with or without a Dispatch, including a session a person started.
 
 - **Delivery limit: 10 minutes on both channels** (15 minutes when degraded), measured from the time of the marker record, or of the selection's tool use, to an owner-visible relay. The relay is a message to the person whose first line is `[ASK-RELAY] <ask id>`, followed by the question word for word and, for a selection, every option label in the order shown. A message that only reached a mailbox, or a line in a report nobody read, is not a relay.
-- The coordinator never answers an S14 ask by assumption and never treats it as covered by an earlier grant, ruling or approval. Only the person's own answer (WC-3, WC-17) settles it. A person-started session is never messaged (WC-16); its ask goes to the person only. Standing order O4 does not reach it: a worker's permission prompt and a DECISION NEEDED line still go to the person.
+- The coordinator never answers an S14 ask by assumption and never treats it as covered by an earlier grant, ruling or approval. Only the person's own answer (WC-3, WC-17) settles it. A person-started session is never messaged (WC-16); its ask goes to the person only. Standing order O4 does not reach it: a worker's permission prompt and a DECISION NEEDED line still go to the person. One exception (issue 1685): a screen question of a worker that `superclaude asks decide route` proved is this coordinator's own may get a Decide answer, typed only by `superclaude asks decide type-answer` (see "Decide on a relayed Dispatch question" below); it is a recommendation and closes nothing.
 - **One ask, one relay.** The ask id is the dedupe key (WC-20). An ask that also arrived as a `question` on the Dispatch channel is one ask: the coordinator relays it once. The polling channel suppresses its own relay for an ask only while a durable delivery receipt for that id exists; with no receipt, polling relays it, so a lost push cannot leave an ask unseen.
 - **What counts as answered.** A selection is answered by its own `tool_result`. A marker ask stops being pending only when a later human user record (not a `tool_result`, not an injected system record) appears; the coordinator then records "reply observed; no longer pending; never approved", because approval is only the WC-17 check. A worker's own later message, a coordinator message, elapsed time and a bare `continue` settle nothing. A pending ask is re-reported every 15 minutes. An ask closed as `coverage_excluded` is no longer tracked by the ask net, is not settled and is not a reply.
 - Plain owner replies: when the owner's reply to a relayed question carries no `q-` code, record it with `superclaude asks answer <ask id or code> --channel chat --transcript <own transcript> --record <uuid>`, where `<uuid>` is the owner's own record. The owner need not type a code. Say which question the reply closed. If the command refuses (exit 2, reason `ambiguous`), the coordinator: (1) tells the owner what was refused; (2) re-reads the original relay and the owner's record and checks them against the refusal's `detail` and `candidates` (with `window_start_uuid` and `owner_record`) to confirm the ambiguity is genuine; if one relay was clearly answered, it reports a recording defect and never records by other means; (3) explains which interpretations remain; (4) suggests one clearer reply naming the question, for the owner to send as written, in a message that starts again with the `[ASK-RELAY] <ask id>` line and the question word for word (the refused reply opened a new relay window, so without that line the clearer reply is refused as `no_relay_evidence` unless the ask is the only open entry). The owner's words are kept exactly as typed. The suggestion is never recorded as the owner's answer and is never an approval; only the owner's next reply is recorded, as a new record with its own uuid.
 - **Never an ask:** a grey suggestion, the startup placeholder, text typed into the prompt, and the marker words inside a quote, a code fence or a tool result. They show on a screen read as plain `❯ <text>`, so a screen read never opens or settles an ask; it may only add context to one the transcript opened.
 
-**Decide on a relayed Dispatch question (issue 1623).** The coordinator runs Decide on each newly relayed question that has a readable category and records the result with `superclaude asks decided` through `superclaude asks decide route`. Until the owner's own chat words allow live answering, every result is a draft that the coordinator shows to the person with the relay, and the S14 rule above is unchanged. One exception, while the side-by-side trial is on (`superclaude asks decide shadow-status` prints `on`; issue 917): the coordinator tells the person that a Decide draft exists and is held back, and shows the draft itself right after the person's answer, because a draft seen first would influence the answer the trial compares it with. With the trial off, the draft is shown with the question, as above. The coordinator may answer a Dispatch `question` itself, by `reply --id`, only with a text built by `superclaude asks decide reply-text`, which is one of three kinds: a Decide recommendation (only after those words are recorded and only when `route --live` printed `answer`), a cited fact labelled "Not an owner decision", or the owner's recorded words quoted with channel and date (a fact or owner reply needs no live words). A Decide answer is labelled as Decide's, shown to the person in the next report so it can be overruled, and an overruling answer is sent the same way. The coordinator records a Decide answer as sent with `superclaude asks decide delivered` only after the send succeeded, and the report lists a routed answer with no recorded send apart, so an answer that never reached the worker is not reported as sent. A Decide answer is a recommendation, not a settlement of the ask: the ask stays open until the person answers, so the S14 sentence that an earlier grant never covers a terminal ask is unchanged. A Ruling, a grant row, a plan approval, a permission prompt, a merge, push or other outward action, and every screen question stay with the person, and Decide only drafts for them. The receiving worker validates that cited evidence exists and says what is claimed, by deterministic tool calls where possible, before it acts, and follows a later overruling message and acknowledges it under WC-12.
+**Decide on a relayed Dispatch question (issue 1623).** The coordinator runs Decide on each newly relayed question that has a readable category and records the result with `superclaude asks decided` through `superclaude asks decide route`. Live answering is on (issue 1685; owner, chat, 2026-12-24: "Decide trial is also sufficien, we can turn that on officially and have it respond now to workers and start making decisions"), so `route` runs with `--live`. A result that is not `answer` is a draft that the coordinator shows to the person with the relay, and the S14 rule above stands, with its one exception for a proven worker's screen question. One exception, while the side-by-side trial is on (`superclaude asks decide shadow-status` prints `on`; issue 917): the coordinator tells the person that a Decide draft exists and is held back, and shows the draft itself right after the person's answer, because a draft seen first would influence the answer the trial compares it with. With the trial off, the draft is shown with the question, as above. The coordinator may answer a Dispatch `question` itself, by `reply --id`, only with a text built by `superclaude asks decide reply-text`, which is one of three kinds: a Decide recommendation (only when `route --live` printed `answer`), a cited fact labelled "Not an owner decision", or the owner's recorded words quoted with channel and date (a fact or owner reply needs no `route` result). A screen question of a proven worker (`delivery` `type`) is answered by `superclaude asks decide type-answer` alone, which types one line beginning `[coordinator]`: the coordinator first probes the terminal and goes on only when it positively shows an idle, empty prompt, runs `type-answer` at once, then `superclaude asks decide delivered --read-back`. When the probe or `type-answer` refuses, nothing is typed and the question goes to the person. After `send_failed` or `not_read_back` the person is told the line may or may not have arrived, and nothing is typed again. A Decide answer is labelled as Decide's, shown to the person in the next report so it can be overruled; an overruling answer to a Dispatch question is sent the same way, and to a screen question the person answers the worker. The coordinator records a Decide answer as sent with `superclaude asks decide delivered` only after the send succeeded, and the report lists a routed answer with no recorded send apart, so an answer that never reached the worker is not reported as sent. A Decide answer is a recommendation, not a settlement of the ask: the ask stays open until the person answers, so the S14 sentence that an earlier grant never covers a terminal ask is unchanged. A Ruling, a grant row, a plan approval, a permission prompt, a merge, push or other outward action, and every other screen question stay with the person, and Decide only drafts for them. The shadow-trial rules still apply while `shadow-status` prints `on`. The receiving worker validates that cited evidence exists and says what is claimed, by deterministic tool calls where possible, before it acts, and follows a later overruling message and acknowledges it under WC-12.
 
 **Ask safety net (issue 980, decision 4).** Polling of every open worker session for asks is the `asks` module of the Sweep Engine tick (`superclaude engine tick`), with no Claude session and no model, and never a Monitor or a wait held in one session's memory. It is due every 5 minutes with the sweep (cadence 300 seconds, which is more often than the 10 minute delivery limit needs) and needs the sweep module of the same tick.
 
@@ -176,19 +176,19 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 
 | State | Trigger | Response |
 |---|---|---|
-| S0 starting | No progress token or transcript 10 minutes after start | L1, then L2 "begin your brief", then L5 by 15 minutes |
+| S0 starting | No progress token or transcript 10 minutes after start | L1, then L2 "[coordinator] begin your brief", then L5 by 15 minutes |
 | S1 progressing | Token changed within W and a semantic change within 10 minutes | L0 |
 | S2 long step | A declared window, or transcript activity under 5 minutes old | L1 at 10 minutes even inside the window (the window defers only nudges and typed text); past the window, L1, L3, then L5 by 15 minutes |
 | S3 idle at prompt | No token change for W, and all of: the last transcript entry is 5 minutes old or older with no `worker_done` in the final turn; the screen shows an empty prompt with no tool running; no pending ask (an open S14 terminal ask is a pending ask, so a terminal that waits on the person is never handled as a stall and never nudged) | L1, L2, L3; L4 only when Orca positively shows the worker is dead (an ended turn or an idle prompt alone is not proof of death); a third idle episode goes to L5. API-error evidence goes through S12 first, never the generic nudge or ask |
 | S4 blocked on a person prompt | `agentWait` is non-null | Capture the screen; L5 at 5 minutes plus Orca's own delay, re-reported every 15 minutes; never answer the prompt |
 | S5 blocked in ask | An open `question` | Answer it, then the ack timeline |
-| S6 context exhausted | Token unchanged for W while heartbeats arrive, or the S3 trigger fires; in both cases screen text such as `Autocompact is thrashing` confirmed by a second read 5 minutes later | Interrupt with "write your handoff file now, then end your turn" (the WC-14 exception); if the turn ends without `worker_done`, that alone is not proof of death: L5, and ask the person for a recorded stop; L4 only after that recorded stop or Orca's positive proof that the worker exited, within the budget |
+| S6 context exhausted | Token unchanged for W while heartbeats arrive, or the S3 trigger fires; in both cases screen text such as `Autocompact is thrashing` confirmed by a second read 5 minutes later | Interrupt with "[coordinator] write your handoff file now, then end your turn" (the WC-14 exception); if the turn ends without `worker_done`, that alone is not proof of death: L5, and ask the person for a recorded stop; L4 only after that recorded stop or Orca's positive proof that the worker exited, within the budget |
 | S7 unreachable | Liveness `unverifiable` | L5 after 10 minutes; never L4 |
 | S8 exited | Liveness `exited`, or an Orca exit notice for the worker | Run the exit check of WC-6 first; only a confirmed exit is settled under WC-6, then L4 or L5; a contradicted or unknown exit is a live attempt (L5 report, no L4) |
-| S9 finished but unreported | Contract present, the brief has no `Command:` line after the step that wrote it, and no `worker_done` within one sweep | L1 (read the contract), then L2 "send `worker_done` per WC-5 with `--report-path <path>`", then L5 by 10 minutes after the nudge |
+| S9 finished but unreported | Contract present, the brief has no `Command:` line after the step that wrote it, and no `worker_done` within one sweep | L1 (read the contract), then L2 "[coordinator] send `worker_done` per WC-5 with `--report-path <path>`", then L5 by 10 minutes after the nudge |
 | S10 settled | `worker_done` received | None |
 | S11 unknown | The deciding evidence is stale or unknown | L1, then as the resulting state; no typed input while S11 |
-| S14 terminal ask | The transcript tail shows a `DECISION NEEDED:` line in the last assistant text, or an `AskUserQuestion` with no result, and no later record answers that ask id (see "Terminal asks (S14)" above). With or without a Dispatch; sweep rule `terminal_ask` | L5 to the person within the delivery limit of 10 minutes (15 when degraded): the `[ASK-RELAY] <ask id>` message with the question word for word and every option in order; re-report every 15 minutes while open; one relay per ask id, shared with the Dispatch channel. Never answer, type into the terminal, nudge, or treat as covered by an earlier grant |
+| S14 terminal ask | The transcript tail shows a `DECISION NEEDED:` line in the last assistant text, or an `AskUserQuestion` with no result, and no later record answers that ask id (see "Terminal asks (S14)" above). With or without a Dispatch; sweep rule `terminal_ask` | L5 to the person within the delivery limit of 10 minutes (15 when degraded): the `[ASK-RELAY] <ask id>` message with the question word for word and every option in order; re-report every 15 minutes while open; one relay per ask id, shared with the Dispatch channel. Never answer, type into the terminal, nudge, or treat as covered by an earlier grant; the one exception is the Decide answer of a proven worker ("Decide on a relayed Dispatch question") |
 | S12 API-error halt | Terminal API error in the latest completed worker turn AND every S3 idle-at-prompt condition, with retry/failover completion positively established | L1, then **API-error continuation** (the same L2 allowance) or L5; no generic L3 text or L4 restart on this error |
 | S13 hook cap reached | The `/sc:sweep` report shows rule `cap_reached` for a dispatch: the worker-stop hook spent its 2 blocks and the worker stopped again (or, kind `retry_cap`, the StopFailure retries ended). The row is a hint from a file, not an Orca fact | L1 only (read-only: `worker-show`, `worker-read --source transcript`, a screen read, the contract `stat`), once when the row is first seen and again only after 15 minutes or a semantic change; then act as the state the probe shows (S3, S5, S6, S9, S12). Never L2, L3 or L4 on the row alone. The row never makes a worker stalled (WC-10) |
 
@@ -199,11 +199,11 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 - A2, at 5 minutes with no ack and no heartbeat showing the ask returned: L1 probe of `agentWait`, the transcript tail and the screen.
 - A3, at 5 minutes, only when the probe positively shows an idle, empty prompt: type ONE copy into the terminal with `orca terminal send --text "<copy>" --enter --wait-submit <s>`, at most one per message ID. Except for a reply that carries a relayed Ruling: A3 types nothing for it, see the bullet after Input veto.
 - A4, at 15 minutes: L5 report to the person with the message ID, the answer, the receipt fields and the probe results.
-- Input veto: never interrupt; never type into a busy, S11 or S4 session; never answer a person prompt. Without a positive idle identification, skip to A4. A worker with no terminal skips A3.
+- Input veto: never interrupt; never type into a busy, S11 or S4 session; never answer a person prompt. Without a positive idle identification, skip to A4. A worker with no terminal skips A3. The line `superclaude asks decide type-answer` types is held to the same veto, and only that command types it.
 - A reply that carries a relayed Ruling is never copied into a terminal: A1b and A3 type nothing for it, while A2 (the read-only probe) and A4 (the report to the person at 15 minutes) still run.
 - A duplicate ack is a no-op. An ack does not prove the answer was right: the outcome is still read from the contract after `worker_done`. At settlement, a pending ack closes as `unacked-at-settlement`.
 
-The typed copy is one line:
+Every line the coordinator types into a worker starts with `[coordinator`, so it is never taken for the person's words (issue 1685). The one exception is a slash command, whose first line must be the command (for example Continuation of Implement); Decide's check for a person's typing counts it as the person's. The typed copy is one line:
 
 ```text
 [coordinator] Answer to your message <message_id> (reply <R-task-n>): <answer>. If you already applied <message_id>, only send: ack <message_id> applied (duplicate). Otherwise send the ack first, then continue.
@@ -216,7 +216,7 @@ The typed copy is one line:
 | L0 observe | Watch only | Always | None |
 | L1 probe | Read-only: `worker-show`, `worker-read --source transcript`, a screen read, the contract `stat` | A trigger fired | Every sweep; at most 2 costly probes per triggered worker per sweep |
 | L2 nudge | Typed with `--wait-submit`; the S6 variant is an interrupt plus a handoff request | L1 confirms S3, S9 or S6 at an identified prompt | 1 per incident, 2 per lineage; a nudge with no turn start still counts |
-| L3 ask | Typed: "Reply with `status`: current step, what you are waiting for" | L2 failed once and the state is still ambiguous, except an API-error incident (S12 goes to L5, not a second typed message) | 1 per incident |
+| L3 ask | Typed: "[coordinator] Reply with `status`: current step, what you are waiting for" | L2 failed once and the state is still ambiguous, except an API-error incident (S12 goes to L5, not a second typed message) | 1 per incident |
 | L4 restart with resume note | Reconcile, stop the worker, settle it, set the old Task `failed --result cancelled`, create a new Task | Only with Orca's positive proof that the worker exited, or a person-directed cancellation with confirmed quiescence (WC-6), and only within the restart budget | 5 per lineage (the original Task plus every replacement), no hourly limit; WC-6's three-failed-starts rule also applies, whichever is stricter |
 | L5 report to the person | Report the state, its evidence and what was tried | Any person-only state, or any cap reached | S4 is re-reported every 15 minutes |
 
diff --git a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
index ec422c028..3708dad6b 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
@@ -61,7 +61,7 @@ Run the waves in order. Each ref is read only when the session reaches that wave
 | 2 | Start the worker | `refs/start-worker.md` | `orca orchestration worker-start`, `superclaude coordinator state` | none | the worker is running and its pending launch file is gone |
 | 3 | Plan approval | `refs/plan-approval.md` | `superclaude coordinator plan-check`, `state` | none | the plan passed review on disk and the worker is sent on (O1), a failed review runs the automatic fix cycle first, and the person's own answer is recorded only after a missing review or an escalation |
 | 4 | Hand the worker its chain | `refs/chain.md` | `superclaude coordinator plan-check` | none | the worker holds a chain that names the filed plan |
-| 5 | Watch the worker | `refs/watch.md` | `superclaude asks decide build`, `route`, `reply-text`, `delivered`, `sent`, `shadow-status`, `shadow-pair`, `shadow-map`, `shadow-record`, `orca orchestration reply` | `templates/escalation.md` | every worker question is answered by rule, shown to the person with its draft, or sits in a filed escalation |
+| 5 | Watch the worker | `refs/watch.md` | `superclaude asks decide build`, `route`, `reply-text`, `type-answer`, `delivered`, `sent`, `shadow-status`, `shadow-pair`, `shadow-map`, `shadow-record`, `orca orchestration reply` | `templates/escalation.md` | every worker question is answered by rule, shown to the person with its draft, or sits in a filed escalation |
 | 6 | Pull request | `refs/pull-request.md` | `/sc:pr-submit --monitor 3` in the worker's session or by the coordinator when the launch guard blocks it (O2, O3), `superclaude coordinator state` | none | the pull request is open and watched |
 | 7 | Merge gate | `refs/merge-gate.md` | `superclaude coordinator merge-gate`, `merge` | none | the gate output is shown and either the owner's own pull request meets the conditions of standing order O5, or the person's typed go for that one pull request is recorded |
 | 8 | Closeout and hand-back | `refs/closeout.md` | `/sc:closeout`, `superclaude coordinator audit`, `handback` | `templates/handoff.md` | closeout ran only under a go that names the close (or, on the owner's own pull requests, standing order O5) and every not-done issue is handed back for re-approval |
@@ -77,7 +77,7 @@ Every Orca command named anywhere in this skill folder (this file, `refs/`, `tem
 |---|---|---|---|
 | `orca skills get orchestration` | coordinator | Wave 0 and `scripts/load-guide.sh` | none |
 | `orca orchestration worker-start` | coordinator | Wave 2 and `refs/start-worker.md` | only after Wave 0 succeeded |
-| `orca orchestration reply` | coordinator | Wave 5 and `refs/watch.md` | only after `asks decide route --live` printed `answer`, or for a fact or owner reply built by `asks decide reply-text` |
+| `orca orchestration reply` | coordinator | Wave 5 and `refs/watch.md` | only after `asks decide route --live` printed `answer` with `delivery` `reply`, or for a fact or owner reply built by `asks decide reply-text` |
 
 ## Stub-first output files
 
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
index 58f2a6226..3cd3aa793 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
@@ -2,7 +2,7 @@
 
 Owner: issue 716 (the coordinator waves); the Decide step of this wave is issue 1623.
 Template: templates/escalation.md
-Commands: `superclaude asks decide build`, `route`, `reply-text`, `delivered`, `sent`, the four `shadow-` ones of the last section, and `orca orchestration reply`.
+Commands: `superclaude asks decide build`, `route`, `reply-text`, `type-answer`, `delivered`, `sent`, the four `shadow-` ones of the last section, and `orca orchestration reply`.
 Ends when: every worker question is answered by rule, shown to the person with its draft (held back during the shadow trial, below), or sits in a filed escalation; the coordinator answers none of the worker's permission prompts.
 
 Do this for each `[ASK-RELAY] <ask id>` message of this wake:
@@ -24,13 +24,16 @@ Do this for each `[ASK-RELAY] <ask id>` message of this wake:
 - A result with `verified: false` is never relayed as an owner label or as class P evidence.
 - For class P, D or H, run `superclaude asks decide build <ask id>`. When it refuses, stop there: the question goes to the person as today, with no draft. A refusal of `no_worktree` or `worktree_gone` goes the same way with that token as its reason, because Decide must never read another checkout.
 - Otherwise start one one-shot subagent (general-purpose). Its brief: run `/sc:decide` on the printed `request.json` through the Skill tool and return only the run folder path. The brief also says that it never sets `CLAUDE_CODE_SUBAGENT_MODEL` or a remapping spawn hook, and that it starts only after the Decide seat files are installed. The question may cite a file that is only in the worker's branch, so the checkout root of that run is the `worktree` folder that `build` printed: it reads the question's files there, and the absolute `output_dir` stays in the Coordinator checkout.
-- Run `superclaude asks decide route <ask id> --run-dir <folder>`. Add `--live` only when the owner's own chat words that allow live answering are recorded word for word in your run notes. Until then every result is a draft: show it to the person labelled "a recommendation, not an owner decision".
-- On `answer`, send `reply_text` with `orca orchestration reply --id <message id>`. The reply id is the id of the worker's `question` message as `check` shows it. Tell the person in one line. Only after the send succeeded, run `superclaude asks decide delivered <ask id> --run-dir <folder> --message-id <message id>`. When that id is not known, send nothing, run no `delivered` and relay the ask to the person.
+- Live answers are on (owner, chat, 2026-12-24: "Decide trial is also sufficien, we can turn that on officially and have it respond now to workers and start making decisions"). Run `superclaude asks decide route <ask id> --run-dir <folder> --live`. A draft (any result that is not `answer`) is shown to the person labelled "a recommendation, not an owner decision".
+- On `answer` with `delivery` `reply` (a Dispatch question), send `reply_text` with `orca orchestration reply --id <message id>`. The reply id is the id of the worker's `question` message as `check` shows it. Tell the person in one line. Only after the send succeeded, run `superclaude asks decide delivered <ask id> --run-dir <folder> --message-id <message id>`. When that id is not known, send nothing, run no `delivered` and relay the ask to the person.
+- On `answer` with `delivery` `type` (a screen question of a worker that `route` proved is yours), first probe the worker's terminal and go on only when the probe positively shows an idle, empty prompt. Then at once run `superclaude asks decide type-answer <ask id> --run-dir <folder>`, then `superclaude asks decide delivered <ask id> --run-dir <folder> --read-back`, and tell the person in one line. Never type the line yourself.
+- When the probe or `type-answer` refuses, type nothing and ask the person. After `send_failed` or `not_read_back`, tell the person the line may or may not have arrived, and never type it again.
+- Every line you type into a worker starts with `[coordinator]`, so it is never taken for the person's words; the worker contract's own typed texts that open `[coordinator ` count the same. The one exception is a slash command, whose first line must be the command: Decide's check for a person's typing counts it as the person's.
 - On `escalate`, give the person Decide's pick and rationale as a draft, using `templates/escalation.md`.
-- Never answer a screen question, a Ruling, a grant row, a plan approval or a permission prompt.
+- Every other screen question, a Ruling, a grant row, a plan approval, a permission prompt and every outward action stay with the person.
 - Never run Decide twice for one ask id and pipeline; `build` refuses it once `route` has recorded a result, so after an interruption before `route`, reuse the run folder `build` printed and do not build again.
-- A question of fact may instead be answered with `superclaude asks decide reply-text --kind fact` and a cited source. An owner answer that overrules a sent Decide answer is sent with `--kind owner`.
-- Neither a fact reply nor an owner reply needs the owner's live words; only a Decide answer waits for them.
+- A question of fact may instead be answered with `superclaude asks decide reply-text --kind fact` and a cited source. An owner answer that overrules a Decide answer sent to a Dispatch question is sent with `--kind owner`; for a screen question the person answers the worker.
+- Neither a fact reply nor an owner reply needs a `route` result; a Decide answer always does.
 - Whenever you show the outstanding decisions, print `superclaude asks decide sent --since <the time of your previous owner report, kept in your run notes>` right after them. It lists routed answers that have no recorded send under their own heading, so none is lost.
 - The rule itself is the section "Routing a Decide result" of `docs/reference/decision-ledger.md`.
 - Plain owner replies with no `q-` code: record and refusal handling follow the "Plain owner replies" bullet in `~/.claude/WORKER-CONTRACT.md`.
diff --git a/tests/asks/test_decision_decide_docs.py b/tests/asks/test_decision_decide_docs.py
index 63ec5803e..ef582ef6d 100644
--- a/tests/asks/test_decision_decide_docs.py
+++ b/tests/asks/test_decision_decide_docs.py
@@ -102,4 +102,4 @@ def test_the_section_states_the_worker_confidence_and_the_screen_rule_sentences(
         "the worker side of a disagreement is never high until the ask format carries a "
         "confidence"
     ) in body
-    assert "The screen-question rule of the worker contract is unchanged" in body
+    assert "that of a worker `route` proved is this coordinator's own" in body
diff --git a/tests/skills/test_coordinator_decide_depth.py b/tests/skills/test_coordinator_decide_depth.py
index b6e2f7d82..a5894281b 100644
--- a/tests/skills/test_coordinator_decide_depth.py
+++ b/tests/skills/test_coordinator_decide_depth.py
@@ -37,10 +37,7 @@ PINNED = {
         "run through Decide"
     ),
     "once per pipeline": "Never run Decide twice for one ask id and pipeline",
-    "live only on the owner's recorded words": (
-        "Add `--live` only when the owner's own chat words that allow live answering are "
-        "recorded word for word in your run notes."
-    ),
+    "live since the owner's words": "Live answers are on (owner, chat, 2026-12-24:",
 }
 
 
@@ -69,8 +66,10 @@ def test_removing_one_rule_fails_the_check(name):
         check(text.replace(PINNED[name], "", 1))
 
 
-def test_no_example_command_passes_live():
+def test_only_the_normal_route_command_passes_live():
+    """Issue 1685 turned live answers on; the shadow trial's runs stay without ``--live``."""
     text = WATCH.read_text(encoding="utf-8")
-    assert commands_with_live(text) == []
+    normal = "superclaude asks decide route <ask id> --run-dir <folder> --live"
+    assert commands_with_live(text) == [normal]
     mutated = text + "\n`superclaude asks decide route <ask id> --live`\n"
-    assert commands_with_live(mutated)
+    assert len(commands_with_live(mutated)) == 2
diff --git a/tests/skills/test_coordinator_decide_step.py b/tests/skills/test_coordinator_decide_step.py
index 30acd1991..ed1cc1e71 100644
--- a/tests/skills/test_coordinator_decide_step.py
+++ b/tests/skills/test_coordinator_decide_step.py
@@ -27,13 +27,29 @@ PINNED = {
     "relay shown first": "Show the relay to the person first",
     "trigger is a newly relayed ask": "the trigger is a newly relayed ask",
     "never the backlog": "never the outstanding list or the old backlog",
-    "live only after the owner's words": "Add `--live` only when the owner's own chat words",
-    "draft before that": "Until then every result is a draft",
-    "only a Decide answer waits": "only a Decide answer waits for them",
-    "a fact or owner reply does not": "Neither a fact reply nor an owner reply needs the owner's live words",
-    "never answered": (
-        "Never answer a screen question, a Ruling, a grant row, a plan approval or a "
-        "permission prompt"
+    # issue 1685: live answers are on, with one screen-question exception for a proven worker
+    "live answers are on": "`superclaude asks decide route <ask id> --run-dir <folder> --live`",
+    "the owner's words": '"Decide trial is also sufficien, we can turn that on officially',
+    "a fact or owner reply needs no route": (
+        "Neither a fact reply nor an owner reply needs a `route` result"
+    ),
+    "everything else stays with the person": (
+        "Every other screen question, a Ruling, a grant row, a plan approval, a permission "
+        "prompt and every outward action stay with the person."
+    ),
+    "probe first": "first probe the worker's terminal",
+    "type only on an idle empty prompt": (
+        "go on only when the probe positively shows an idle, empty prompt"
+    ),
+    "a refusal types nothing": (
+        "When the probe or `type-answer` refuses, type nothing and ask the person."
+    ),
+    "never typed again": (
+        "After `send_failed` or `not_read_back`, tell the person the line may or may not have "
+        "arrived, and never type it again."
+    ),
+    "typed lines are labelled": (
+        "Every line you type into a worker starts with `[coordinator]`"
     ),
     "never twice": "Never run Decide twice for one ask id",
     "sent after outstanding": "superclaude asks decide sent --since",
diff --git a/tests/skills/test_worker_contract_decide.py b/tests/skills/test_worker_contract_decide.py
index 7b022f971..d8f2ea17e 100644
--- a/tests/skills/test_worker_contract_decide.py
+++ b/tests/skills/test_worker_contract_decide.py
@@ -6,6 +6,7 @@ the paragraph; removing any one fails the check. The two S14 sentences stay as t
 
 from __future__ import annotations
 
+import re
 from pathlib import Path
 
 import pytest
@@ -31,14 +32,25 @@ ORDER_SENTENCE = "No order changes WC-3 and WC-13"
 
 # name -> the words of the paragraph that carry one rule
 PINNED = {
-    "draft-only phase": (
-        "Until the owner's own chat words allow live answering, every result is a draft"
+    # issue 1685: live answering is on, with one screen-question exception for a proven worker
+    "live answering is on": "Live answering is on (issue 1685; owner, chat, 2026-12-24:",
+    "route runs live": "so `route` runs with `--live`",
+    "S14 rule stands": (
+        "the S14 rule above stands, with its one exception for a proven worker's screen question"
     ),
-    "S14 rule unchanged": "the S14 rule above is unchanged",
     "trial exception next to the rule": (
-        "the S14 rule above is unchanged. One exception, while the side-by-side trial is on "
+        "screen question. One exception, while the side-by-side trial is on "
         "(`superclaude asks decide shadow-status` prints `on`; issue 917)"
     ),
+    "probe before typing": (
+        "the coordinator first probes the terminal and goes on only when it positively shows "
+        "an idle, empty prompt"
+    ),
+    "a refusal types nothing": (
+        "When the probe or `type-answer` refuses, nothing is typed and the question goes to "
+        "the person."
+    ),
+    "never typed again": "and nothing is typed again",
     "held back, then shown": (
         "tells the person that a Decide draft exists and is held back, and shows the draft "
         "itself right after the person's answer"
@@ -48,15 +60,13 @@ PINNED = {
     ),
     "records through route": "through `superclaude asks decide route`",
     "three kinds and the live condition": (
-        "a Decide recommendation (only after those words are recorded and only when "
-        "`route --live` printed `answer`)"
+        "a Decide recommendation (only when `route --live` printed `answer`)"
     ),
     "cited fact label": 'a cited fact labelled "Not an owner decision"',
     "owner words with channel and date": (
         "the owner's recorded words quoted with channel and date"
     ),
-    "fact or owner needs no live words": "(a fact or owner reply needs no live words)",
-    "only a Decide answer waits": "only after those words are recorded",
+    "fact or owner needs no route": "(a fact or owner reply needs no `route` result)",
     "Decide label and report duty": (
         "A Decide answer is labelled as Decide's, shown to the person in the next report "
         "so it can be overruled"
@@ -67,7 +77,7 @@ PINNED = {
     ),
     "stays with the person": (
         "A Ruling, a grant row, a plan approval, a permission prompt, a merge, push or "
-        "other outward action, and every screen question stay with the person"
+        "other outward action, and every other screen question stay with the person"
     ),
     "worker evidence check": (
         "The receiving worker validates that cited evidence exists and says what is claimed"
@@ -141,3 +151,32 @@ def test_the_two_s14_sentences_still_occur_exactly_as_before():
 def test_the_paragraph_never_says_a_decide_answer_settles_a_screen_question():
     body = paragraph(contract())
     assert "settles" not in body.replace("not a settlement", "")
+
+
+# A text the contract quotes for the coordinator to type, and the first line of its two typed blocks.
+QUOTED_TYPED = re.compile(r'(?:L2|Interrupt with|Typed:) "([^"]+)"')
+TYPED_BLOCKS = ("The typed copy is one line:", "The nudge, typed with")
+
+
+def untagged_typed_texts(text: str) -> list[str]:
+    """Typed texts that would be read as the person's words (issue 1685)."""
+    quoted = QUOTED_TYPED.findall(text)
+    assert len(quoted) == 4, quoted
+    blocks = [
+        text[text.index(lead) :].split("```text\n", 1)[1].splitlines()[0]
+        for lead in TYPED_BLOCKS
+    ]
+    return [t for t in (*quoted, *blocks) if not t.startswith("[coordinator")]
+
+
+def test_every_typed_text_of_the_contract_starts_as_the_coordinators():
+    assert untagged_typed_texts(contract()) == []
+
+
+@pytest.mark.parametrize("index", range(4))
+def test_a_quoted_typed_text_without_the_prefix_is_seen(index):
+    text = contract()
+    match = list(QUOTED_TYPED.finditer(text))[index]
+    bare = match[1].removeprefix("[coordinator] ")
+    broken = text[: match.start(1)] + bare + text[match.end(1) :]
+    assert untagged_typed_texts(broken) == [bare]

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/reference/decision-ledger.md b/docs/reference/decision-ledger.md
index 90178c1d1..a562a6486 100644
--- a/docs/reference/decision-ledger.md
+++ b/docs/reference/decision-ledger.md
@@ -224,7 +224,7 @@ The written escalation rule of issue 1623. `superclaude asks decide route` runs
 
 The reserved words of `reserved_action`, matched case-insensitively with each word of an entry taken as a word stem (a text word that starts with it matches, so `merg` matches merge, merging and merged): `ruling`, `plan approval`, `approv the plan`, `plan hash`, `grant`, `permiss`, `merg`, `push`, `publish`, `releas`, `delet`, `forc`, `paid run`, `instal`, `clos the issue`, `deploy`, `drop`, `upload`, `revert`, `reset`, `send`, `pay`, `subscrib`, `remov`, `eras`, `overwrit`, `truncat`, `wipe`, `purg`, `purchas`, `rotat`, `revok`, `secret`, `credential`, `password`, `migrat`, `rollback`, `roll back`, `restor`, `disabl`, `sent`, `paid`. The last two are the irregular past forms that the stems `send` and `pay` cannot reach. The matched entry is printed so the list can be tuned; no hit rate is claimed. A word list cannot catch every phrasing, so it is a second net behind the category rule, not proof of safety.
 
-The ask block has no confidence field for the asker's `Recommend:` line, so the worker side of a disagreement is never high until the ask format carries a confidence, and every disagreement escalates. The coordinator shows every relay to the person first. One screen question may get a Decide answer: that of a worker `route` proved is this coordinator's own. Every other screen question, a Ruling, a grant row, a plan approval and a permission prompt are never answered by Decide.
+The ask block has no confidence field for the asker's `Recommend:` line, so the worker side of a disagreement is never high until the ask format carries a confidence, and every disagreement escalates. The coordinator shows every relay to the person first. One screen question may get a Decide answer: that of a worker `route` proved is this coordinator's own. Every other screen question, a Ruling, a grant row, a plan approval, a permission prompt and every outward action are never answered by Decide.
 
 ## Examples
 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 12861d7eb..0b7506ef5 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -176,16 +176,16 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 
 | State | Trigger | Response |
 |---|---|---|
-| S0 starting | No progress token or transcript 10 minutes after start | L1, then L2 "begin your brief", then L5 by 15 minutes |
+| S0 starting | No progress token or transcript 10 minutes after start | L1, then L2 "[coordinator] begin your brief", then L5 by 15 minutes |
 | S1 progressing | Token changed within W and a semantic change within 10 minutes | L0 |
 | S2 long step | A declared window, or transcript activity under 5 minutes old | L1 at 10 minutes even inside the window (the window defers only nudges and typed text); past the window, L1, L3, then L5 by 15 minutes |
 | S3 idle at prompt | No token change for W, and all of: the last transcript entry is 5 minutes old or older with no `worker_done` in the final turn; the screen shows an empty prompt with no tool running; no pending ask (an open S14 terminal ask is a pending ask, so a terminal that waits on the person is never handled as a stall and never nudged) | L1, L2, L3; L4 only when Orca positively shows the worker is dead (an ended turn or an idle prompt alone is not proof of death); a third idle episode goes to L5. API-error evidence goes through S12 first, never the generic nudge or ask |
 | S4 blocked on a person prompt | `agentWait` is non-null | Capture the screen; L5 at 5 minutes plus Orca's own delay, re-reported every 15 minutes; never answer the prompt |
 | S5 blocked in ask | An open `question` | Answer it, then the ack timeline |
-| S6 context exhausted | Token unchanged for W while heartbeats arrive, or the S3 trigger fires; in both cases screen text such as `Autocompact is thrashing` confirmed by a second read 5 minutes later | Interrupt with "write your handoff file now, then end your turn" (the WC-14 exception); if the turn ends without `worker_done`, that alone is not proof of death: L5, and ask the person for a recorded stop; L4 only after that recorded stop or Orca's positive proof that the worker exited, within the budget |
+| S6 context exhausted | Token unchanged for W while heartbeats arrive, or the S3 trigger fires; in both cases screen text such as `Autocompact is thrashing` confirmed by a second read 5 minutes later | Interrupt with "[coordinator] write your handoff file now, then end your turn" (the WC-14 exception); if the turn ends without `worker_done`, that alone is not proof of death: L5, and ask the person for a recorded stop; L4 only after that recorded stop or Orca's positive proof that the worker exited, within the budget |
 | S7 unreachable | Liveness `unverifiable` | L5 after 10 minutes; never L4 |
 | S8 exited | Liveness `exited`, or an Orca exit notice for the worker | Run the exit check of WC-6 first; only a confirmed exit is settled under WC-6, then L4 or L5; a contradicted or unknown exit is a live attempt (L5 report, no L4) |
-| S9 finished but unreported | Contract present, the brief has no `Command:` line after the step that wrote it, and no `worker_done` within one sweep | L1 (read the contract), then L2 "send `worker_done` per WC-5 with `--report-path <path>`", then L5 by 10 minutes after the nudge |
+| S9 finished but unreported | Contract present, the brief has no `Command:` line after the step that wrote it, and no `worker_done` within one sweep | L1 (read the contract), then L2 "[coordinator] send `worker_done` per WC-5 with `--report-path <path>`", then L5 by 10 minutes after the nudge |
 | S10 settled | `worker_done` received | None |
 | S11 unknown | The deciding evidence is stale or unknown | L1, then as the resulting state; no typed input while S11 |
 | S14 terminal ask | The transcript tail shows a `DECISION NEEDED:` line in the last assistant text, or an `AskUserQuestion` with no result, and no later record answers that ask id (see "Terminal asks (S14)" above). With or without a Dispatch; sweep rule `terminal_ask` | L5 to the person within the delivery limit of 10 minutes (15 when degraded): the `[ASK-RELAY] <ask id>` message with the question word for word and every option in order; re-report every 15 minutes while open; one relay per ask id, shared with the Dispatch channel. Never answer, type into the terminal, nudge, or treat as covered by an earlier grant; the one exception is the Decide answer of a proven worker ("Decide on a relayed Dispatch question") |
@@ -203,7 +203,7 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 - A reply that carries a relayed Ruling is never copied into a terminal: A1b and A3 type nothing for it, while A2 (the read-only probe) and A4 (the report to the person at 15 minutes) still run.
 - A duplicate ack is a no-op. An ack does not prove the answer was right: the outcome is still read from the contract after `worker_done`. At settlement, a pending ack closes as `unacked-at-settlement`.
 
-Every line the coordinator types into a worker starts with `[coordinator`, so it is never taken for the person's words (issue 1685). The one exception is a slash command, whose first line must be the command (Continuation of Implement); it counts as the person's. The typed copy is one line:
+Every line the coordinator types into a worker starts with `[coordinator`, so it is never taken for the person's words (issue 1685). The one exception is a slash command, whose first line must be the command (for example Continuation of Implement); Decide's check for a person's typing counts it as the person's. The typed copy is one line:
 
 ```text
 [coordinator] Answer to your message <message_id> (reply <R-task-n>): <answer>. If you already applied <message_id>, only send: ack <message_id> applied (duplicate). Otherwise send the ack first, then continue.
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
index ffc8cdae4..3cd3aa793 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
@@ -28,7 +28,7 @@ Do this for each `[ASK-RELAY] <ask id>` message of this wake:
 - On `answer` with `delivery` `reply` (a Dispatch question), send `reply_text` with `orca orchestration reply --id <message id>`. The reply id is the id of the worker's `question` message as `check` shows it. Tell the person in one line. Only after the send succeeded, run `superclaude asks decide delivered <ask id> --run-dir <folder> --message-id <message id>`. When that id is not known, send nothing, run no `delivered` and relay the ask to the person.
 - On `answer` with `delivery` `type` (a screen question of a worker that `route` proved is yours), first probe the worker's terminal and go on only when the probe positively shows an idle, empty prompt. Then at once run `superclaude asks decide type-answer <ask id> --run-dir <folder>`, then `superclaude asks decide delivered <ask id> --run-dir <folder> --read-back`, and tell the person in one line. Never type the line yourself.
 - When the probe or `type-answer` refuses, type nothing and ask the person. After `send_failed` or `not_read_back`, tell the person the line may or may not have arrived, and never type it again.
-- Every line you type into a worker starts with `[coordinator]`, so it is never taken for the person's words; the worker contract's own typed texts that open `[coordinator ` count the same. The one exception is a slash command, whose first line must be the command: it counts as the person's.
+- Every line you type into a worker starts with `[coordinator]`, so it is never taken for the person's words; the worker contract's own typed texts that open `[coordinator ` count the same. The one exception is a slash command, whose first line must be the command: Decide's check for a person's typing counts it as the person's.
 - On `escalate`, give the person Decide's pick and rationale as a draft, using `templates/escalation.md`.
 - Every other screen question, a Ruling, a grant row, a plan approval, a permission prompt and every outward action stay with the person.
 - Never run Decide twice for one ask id and pipeline; `build` refuses it once `route` has recorded a result, so after an interruption before `route`, reuse the run folder `build` printed and do not build again.
diff --git a/tests/skills/test_worker_contract_decide.py b/tests/skills/test_worker_contract_decide.py
index 9f2a21422..d8f2ea17e 100644
--- a/tests/skills/test_worker_contract_decide.py
+++ b/tests/skills/test_worker_contract_decide.py
@@ -6,6 +6,7 @@ the paragraph; removing any one fails the check. The two S14 sentences stay as t
 
 from __future__ import annotations
 
+import re
 from pathlib import Path
 
 import pytest
@@ -150,3 +151,32 @@ def test_the_two_s14_sentences_still_occur_exactly_as_before():
 def test_the_paragraph_never_says_a_decide_answer_settles_a_screen_question():
     body = paragraph(contract())
     assert "settles" not in body.replace("not a settlement", "")
+
+
+# A text the contract quotes for the coordinator to type, and the first line of its two typed blocks.
+QUOTED_TYPED = re.compile(r'(?:L2|Interrupt with|Typed:) "([^"]+)"')
+TYPED_BLOCKS = ("The typed copy is one line:", "The nudge, typed with")
+
+
+def untagged_typed_texts(text: str) -> list[str]:
+    """Typed texts that would be read as the person's words (issue 1685)."""
+    quoted = QUOTED_TYPED.findall(text)
+    assert len(quoted) == 4, quoted
+    blocks = [
+        text[text.index(lead) :].split("```text\n", 1)[1].splitlines()[0]
+        for lead in TYPED_BLOCKS
+    ]
+    return [t for t in (*quoted, *blocks) if not t.startswith("[coordinator")]
+
+
+def test_every_typed_text_of_the_contract_starts_as_the_coordinators():
+    assert untagged_typed_texts(contract()) == []
+
+
+@pytest.mark.parametrize("index", range(4))
+def test_a_quoted_typed_text_without_the_prefix_is_seen(index):
+    text = contract()
+    match = list(QUOTED_TYPED.finditer(text))[index]
+    bare = match[1].removeprefix("[coordinator] ")
+    broken = text[: match.start(1)] + bare + text[match.end(1) :]
+    assert untagged_typed_texts(broken) == [bare]

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/core/WORKER-CONTRACT.md:206 anchor=src/superclaude/core/WORKER-CONTRACT.md:500 chk=n,y,n,n family=coordinator-prefix-universal fix=keep the sentence and name the slash-command exception beside it first=A1 origin=new: the new sentence says every typed line starts with `[coordinator`, but the Continuation of Implement sends an instruction whose first line must be `/sc:implement <tasklist path>`.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:31 anchor=src/superclaude/core/WORKER-CONTRACT.md:500 chk=n,y,n,n family=coordinator-prefix-universal fix=add the same exception after the sentence, keeping its pinned opening first=A1 origin=new: the same unqualified claim, which also names only the closed form `[coordinator]` while the contract's nudge and recovery texts start `[coordinator ` without the closing bracket.
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:35 anchor=src/superclaude/core/WORKER-CONTRACT.md:166 chk=n,y,n,n family=screen-overrule-route fix=limit the `--kind owner` sentence to Dispatch questions; for a screen question the person answers the worker first=A1 origin=new: the sentence now also covers typed screen answers, which the contract says the person answers, and a screen question has no message id to reply to.
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/core/WORKER-CONTRACT.md:206 anchor=src/superclaude/core/WORKER-CONTRACT.md:185 chk=n,y,n,n family=coordinator-prefix-universal fix=start the quoted typed texts of the S0, S6 and S9 rows (lines 179, 185, 188) with `[coordinator] `, as was done for the L3 row at line 219 first=A1 origin=late: line 206 says every typed line starts with `[coordinator` and that a slash command is the one exception. The S6 row still tells the coordinator to interrupt with the literal text "write your handoff file now, then end your turn", which has no prefix and is not a slash command. The S0 text "begin your brief" and the S9 text "send `worker_done` per WC-5 ..." have the same gap. Typed as written, these lines count as the person's words, because the check exempts only text that starts with `[coordinator`. watch.md line 31 makes the same claim, and the same fix makes it true.
Saved-probe re-check hit locations (may be empty): src/superclaude/core/WORKER-CONTRACT.md:206, src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:31, src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:35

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
