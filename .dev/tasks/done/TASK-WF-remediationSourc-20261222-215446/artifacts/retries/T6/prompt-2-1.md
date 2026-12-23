ef5a6ded4f2cf25d6792c141b8c01449508cfe6d
Review one task for spec compliance.

Task brief: T6: Rewrite the documented ambiguity rule and run the regression gate
Depends on: Task 3, Task 4, Task 5

Replace the whole-ledger rule in `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (section 7.5, line 484: "closes the named entry only if it is the only open entry in the whole fold") and in `docs/reference/decision-ledger.md` (line 108, the `ambiguous` row of the exit-2 table; the `candidates` keys (`ask_id`, `code`, `question`, `fits`, `relay_uuid`), `window_start_uuid`, `owner_record` and `dropped` keys of the refusal output; the new `detail` tokens) by the replacement text in section "Docs" of `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/adversarial/merged-output.md` (three accept cases: sole open entry; relay window plus fit with no other candidate fitting; bare affirmation with the question shown verbatim; every other case refused; the stored line unchanged; `--corrects` not gated). Rewrite to the same rule the other lines that state the old whole-ledger rule (F3): requirements lines 200 (the D4 "Falsified by" line, L1), 204 (the summary choice), 455 (the section 7.1 `chat` row), 503 (the withdrawal rule, which `--withdraw` now also follows), 672 (FR-005, "`named_by_cli` on the only open entry"), 674 (FR-007, its no-code clause, L1) and 832 (check L, its last clause, L1); add an exit-2 row for `not_owner_record`, the owner-record refusal token of Task 3 (R1:F9); and rewrite the damage rule of `docs/reference/decision-ledger.md` (line 129) and its `damaged_source` row (line 122) to separate the two paths: on the sole-open path, damage that could hide a second open entry still exits 3; on the relay path, exit 3 happens only when a relayed id does not resolve in the fold, so unrelated damage with every relayed id resolved does not stop an answer; damage to the named ask's own `asked` line and an unreadable whole source still exit 3 on both paths. Keep the examples of `docs/reference/decision-ledger.md` valid for `tests/asks/test_spec_examples.py`. This is the last task: it ends with the whole regression gate of the specification.
Acceptance criteria:
- T6.AC1: Neither file still says that a no-code record closes the named entry only if it is the only open entry of the whole fold; both name the relay window, the fit test, the verbatim-shown condition and the refusal keys; `grep -n "only open entry"` on both files finds no line that describes the closing rule as sole-open-only, and the damage rule and `damaged_source` row state the two paths as above (F3). Requirements lines 200, 674 and 832 no longer say that a no-code record closes nothing or exits 2 `ambiguous` merely because more than one entry is open (L1).
- T6.AC2: The command tests for line damage cover unrelated damage with every relayed id resolved (not stopped) and damage with an unresolved relayed id (exit 3), and both match the rewritten damage rule (F3).
- T6.AC3: `uv run pytest tests/asks/test_spec_examples.py -q` passes with the edited reference.
- T6.AC4: `git diff -U0` for the two files shows only hunks inside the 7.5 rule, requirements lines 200 (L1), 204, 455, 503, 672, 674 (L1) and 832 (L1), the exit-2 table rows (line 108 and the new owner-record refusal row), the `damaged_source` row (line 122), the damage rule (line 129) or the refusal-key rows (F3); no other section of either file changes.
- T6.AC5: The regression gate passes after all six tasks: `make lint` exits 0, `uv run pytest -q` (the whole suite, as `make test` runs it) exits 0, `make sync-dev` then `make verify-sync` exits 0, and `git diff --quiet origin/integration...HEAD -- src/superclaude/cli/sweep/asks.py` and `git diff --quiet -- src/superclaude/cli/sweep/asks.py` both exit 0 (compared with the base commit, not HEAD, so an edit committed by an earlier task fails it, R1:F2; the sweep prefix tuple and `_is_human_reply` were not edited); the outputs are saved to `./artifacts/t6-regression.log`.
Global constraints: - The specification of every rule is `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/adversarial/merged-output.md` (read it in full: Gate 0, reader and window, relay grammar, competitors, rules R1 to R9, label parser, refusal payload, contract bullet text, docs text, test plan) plus the implementer notes in `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/REPORT.md`; where this plan and that file differ, that file wins. Every task below also points at the rules it implements, so a task read alone gives the same answer.
- A reply ending in `?` stays `context_request` with no `candidates` (specification, "Accept and refuse rules" and "Refusal payload" give `candidates` to the `ambiguous` refusal only); where REQ-1628002 asks for a candidate list for a question reply, the specification wins (R1:F15).
- `_closing_event` in `src/superclaude/cli/asks/decision_commands.py` stays the only closing-event builder and the stored `evidence` stays unchanged (a retried body must stay byte-identical: `src/superclaude/cli/asks/decision_store.py:296-308`); `match` stays `named_by_cli`; `_owner_record` (lines 422-478) stays untouched; `src/superclaude/cli/asks/decision_match.py` stays pure (no file, no clock, no Orca call); the sweep prefix tuple `src/superclaude/cli/sweep/asks.py:39-46` is not changed.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Tests are written failing first on the unchanged code, and every guard row that passes on the old code names the mutant that makes it fail. Every new transcript fixture is written compact (`json.dumps(record, ensure_ascii=False, separators=(",", ":"))`), as real transcripts are, so the reader's byte filter parses them.
- Deferred, not part of this plan: the coordinator's recording of the two original refused replies, REQ-1628008 (q-8f5f00, owner record c95bbd15-661c-4c5b-87bc-c167135db75c; q-be8830, owner record 1058960e-2b57-458d-a4ae-31e1c47d5679), which runs after this change is merged and installed; the coordinator verifies both in resolved history through `superclaude asks outstanding --json --all` without closing unrelated entries and without fabricating a replacement owner message; also deferred: the `--corrects` fit gate; the sweep detector accepting `<task-notification>` records as typed replies; an append-time lock against double closure; the "unambiguous issue reference" route beyond the number test inside the relay window.
- After the last task, the independent post review (`/sc:reflect --mode post`) and the pull request review monitor run; they are not tasks of this plan.
Start sha: ef5a6ded4f2cf25d6792c141b8c01449508cfe6d
Diff against the start snapshot: 
diff --git a/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md b/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md
index fdfe710f1..943ee415e 100644
--- a/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md
+++ b/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md
@@ -197,11 +197,11 @@ One subsection per open question of the seed brief. Each gives the choice, why,
 - Choice: a bound short code or the chat closer's explicit ask id, verified against the saved question hash; selection results by their own tool use id; worker-session free text only flags (sections 7.4 to 7.6).
 - Why: one later message can follow several questions, and equal text is not identity.
 - Rejected: close every prior question, newest-question wins, text similarity and a model's confidence as a closing rule.
-- Falsified by: a fixture with two open asks and one reply naming no bound code that ends with either closed.
+- Falsified by: a fixture with two open asks and one reply naming no bound code that closes an ask that the coordinator's relay window (section 7.5) does not name, or whose words fit both relayed asks and still closes either.
 
 ### 4.5 D5 Authorized closers and human origin
 
-- Choice: in v1 only two routes close an ask: the asks engine module for a selection ask's own successful result, and the coordinator's `superclaude asks answer --channel chat`, which reads the owner's record itself, refuses machine records and requires a bound code or the only open entry. The relay and dashboard channels are defined but refused until their evidence has a producer, and worker-session free text only writes flags (section 7.1).
+- Choice: in v1 only two routes close an ask: the asks engine module for a selection ask's own successful result, and the coordinator's `superclaude asks answer --channel chat`, which reads the owner's record itself, refuses machine records and requires a bound code, the only open entry, or a relay window that names the ask together with a fit of the owner's words to its ledger row (section 7.5). The relay and dashboard channels are defined but refused until their evidence has a producer, and worker-session free text only writes flags (section 7.1).
 - Why: the writer's identity is not the answerer's identity. The existing injected-prefix filter is a rejection filter, not proof of a human sender.
 - Rejected: a caller-supplied human boolean, a user-role transcript record alone, worker completion, arbitrary file edits and recommendations as consent; a prefix list as proof of human origin (debate points X-006 and X-019).
 - Falsified by: any `answered` event whose answer text differs from the text of its cited record, or any closure from a record starting with or containing a machine marker.
@@ -452,7 +452,7 @@ The asks engine module gains a ledger-only reader; the relay detector stays unch
 |---|---|---|---|---|---|
 | `selection` | (a) the person's own choice in that session | asks engine module (`engine:asks`), through the tick and the forward reader | the `tool_result` for the ask's own tool use id, with no true `is_error`, each question's chosen label readable and one of that question's listed options | selection rule of section 7.4, with an `is_error` check like the Dispatch detector's (`sweep/asks.py:283-291`, verified) | closes |
 | `worker_session` (free text, coded or not) | (a) | asks engine module (`engine:asks`) | a user record after the ask in the same session | machine-marker constant (section 7.3) and the candidate window of section 7.6 | does not close: writes `flagged unverified_source` with the words and candidates; closable only after acceptance check F passes and `WORKER_SESSION_CLOSURE_RELEASED` becomes True |
-| `chat` | (a) the person's message in the coordinator's own conversation | `superclaude asks answer` run by the coordinator (`coordinator:<name>`) | the owner's record in the coordinator's own transcript, read by the CLI itself (the answer text is never passed as an argument), not a machine record, with a bound code equal to the code or ask id argument, or, when the record names no code, the named entry being the only open entry in the fold (`named_by_cli`), and `payload_hash` equal to the `asked` value | sections 7.3 and 7.5 | closes |
+| `chat` | (a) the person's message in the coordinator's own conversation | `superclaude asks answer` run by the coordinator (`coordinator:<name>`) | the owner's record in the coordinator's own transcript, read by the CLI itself (the answer text is never passed as an argument), not a machine record, with a bound code equal to the code or ask id argument, or, when the record names no code, the named entry being the only open entry in the fold or the entry that the coordinator's relay window names with the owner's words fitting its ledger row and no other relayed entry (`named_by_cli`, section 7.5), and `payload_hash` equal to the `asked` value | sections 7.3 and 7.5 | closes |
 | `relay` | (c) a coordinator relay quoting the person's words | none in v1 | owner-source receipt, owning Run, coordinator identity, date and exact scope | `superclaude asks answer --channel relay` exits 2 `relay_deferred` | deferred; the coordinator that holds the owner's words records them as `chat` |
 | `dashboard` | (b) an answer row under the person's authenticated login | none in v1 | `ledger-answer/1` from the released, authenticated answer adapter (section 10.3) | `superclaude asks answer --channel dashboard` exits 2 `dashboard_not_released` while `DASHBOARD_ANSWERS_RELEASED` is False | deferred |
 
@@ -481,7 +481,7 @@ A selection ask is answered only by the `tool_result` for its own tool use id th
 - A span that is empty, a nudge, or ends with `?` writes `flagged context_request` and closes nothing: a request for context is never an answer, even with valid human origin.
 - Codes listed together before one shared span (`q-a and q-b: approved`) each close with that span and carry `shared_span: true`, shown in the view.
 - An unbound code, or any code inside a quoted (`>`) line or a code fence, is a mention and changes nothing.
-- For the chat closer, the ask id or code argument must equal the record's bound code, else exit 2 `pointer_mismatch`. When the record names no bound code, the command closes the named entry only if it is the only open entry in the whole fold (`match: named_by_cli`), else exit 2 `ambiguous` and nothing is written, so the coordinator asks the owner which question.
+- For the chat closer, the ask id or code argument must equal the record's bound code, else exit 2 `pointer_mismatch`. A record that names an ask by id or code but carries no bound `q-` code closes that ask only in these cases. (1) The named ask is the only outstanding entry in the whole fold. (2) The named ask is open with a code and appears as a candidate in the relay window (the relays between the previous person-typed record and the owner's record), and the owner's words fit the named ask's ledger row (an option label of at least 4 characters that is not an affirmation word, or a number of 3 or more digits that is a whole token in the stored question) while no other candidate in the window fits. (3) The owner's words are a bare affirmation, the named ask is the only candidate, and the coordinator's last text before the record showed the question verbatim. Every other case is refused with exit 2 `ambiguous`, a specific `detail` and a `candidates` list, and nothing is written, so the coordinator reports the refusal, checks it against the original exchange and suggests a clearer reply. A relay line names a candidate question; it never proves who spoke or what they meant. The stored closing line is unchanged (`match: named_by_cli`, `evidence` unchanged). `--corrects` is not gated by this rule. A session-continuation summary record and a sidechain record are never the owner's record (exit 2 `not_owner_record`).
 - Every closing also checks the saved `payload_hash` and project identity. When the `payload_hash` the answer points at differs from the `asked` value, no closing event is written; the writer appends `flagged hash_mismatch` holding the answer's verbatim words and evidence, and the CLI exits 2 `hash_mismatch`. A changed question under one ask id is a conflict needing a new identity (section 5.5).
 
 ### 7.6 Worker-session free text and owner confirmation
@@ -500,7 +500,7 @@ Writers never refuse a closing event because another file might hold one; the fo
 
 ### 7.9 Withdrawal
 
-Withdrawal needs explicit owner direction in chat naming this question (by bound code, or as the only open entry) and is checked against its `payload_hash`, like an answer. It is recorded as `withdrawn` and never counted as an answer. Worker completion, retirement, missing scans and Decide results never withdraw questions. An answer after a withdrawal is not refused at write time: the fold shows `double_close` until an owner `corrected` event settles it.
+Withdrawal needs explicit owner direction in chat naming this question (by bound code, as the only open entry, or through the relay window and fit rule of section 7.5, which `--withdraw` follows too) and is checked against its `payload_hash`, like an answer. It is recorded as `withdrawn` and never counted as an answer. Worker completion, retirement, missing scans and Decide results never withdraw questions. An answer after a withdrawal is not refused at write time: the fold shows `double_close` until an owner `corrected` event settles it.
 
 <!-- Source: Variant B, "3.6 Where the change-only view lives" and "6. Change-only presentation" (command, fingerprint, output line, request path) with Base (Variant C) empty-state acceptance and per-root state; Round 3 rules for INV-004 and INV-007; Variant B FR-011 (contract change) — merged per Changes 26 to 30 -->
 ## 8. Change-only presentation
@@ -669,9 +669,9 @@ Issue requirements: durable unresolved questions (REQ-989001), repeated-input su
 | FR-002 | After a process restart or host reboot, `superclaude asks outstanding --json` lists the same open ask ids as before; an ask that leaves a scan or is coverage-excluded stays open. | REQ-989001, REQ-989004 | check B |
 | FR-003 | A repeated observation reuses the detector ask id and `payload_hash` and writes zero lines and no second relay; a changed payload under one ask id writes one `flagged payload_conflict` and no second `asked`. | REQ-989002 | check A; `tests/asks/test_decision_store.py` |
 | FR-004 | Relay receipt ownership stays with `asks.json`, including its uncertain-send behavior; nothing claims exactly-once delivery after a lost receipt. | REQ-989002 | `tests/asks/test_asks.py` |
-| FR-005 | A closing event is written only for a released row of the authority table (section 7.1), with a bound code, an argument equal to the record's bound code, or `named_by_cli` on the only open entry, and with `payload_hash` equal to the `asked` value; it closes at most the matched ask. | REQ-989003, REQ-989006 | check B, check L |
+| FR-005 | A closing event is written only for a released row of the authority table (section 7.1), with a bound code, an argument equal to the record's bound code, or `named_by_cli` on the only open entry or on the ask that the relay window and fit rule of section 7.5 select, and with `payload_hash` equal to the `asked` value; it closes at most the matched ask. | REQ-989003, REQ-989006 | check B, check L |
 | FR-006 | Every `answered`, `withdrawn` and `corrected` event holds the verbatim answer text read from the cited record, plus `channel`, `evidence`, `by`, `evidence_at` and `match`; `--json --all` returns them as resolved history and the outstanding list never does. | REQ-989003 | check B |
-| FR-007 | A worker-session reply closes zero asks; a chat record naming no bound code while more than one entry is open closes zero asks and exits 2 `ambiguous`. | REQ-989003, REQ-989006 | check C, check L |
+| FR-007 | A worker-session reply closes zero asks; a chat record naming no bound code closes the named ask only as section 7.5 says (the only open entry, or a relay window that names it with a fit and no other fit) and is otherwise refused with exit 2 `ambiguous`, closing zero asks. | REQ-989003, REQ-989006 | check C, check L |
 | FR-008 | Agent messages, nudges, `worker_done`, file edits, missing scans, Decide results, Dispatch `tool_result`s and machine records never produce a closing event (list in section 7.2). | REQ-989004 | check C, check K; section 14.2 |
 | FR-009 | Withdrawal is written only by `superclaude asks answer --withdraw` from an owner chat record that names the question and matches its `payload_hash`; it is never counted as an answer. | REQ-989003, REQ-989004 | check B |
 | FR-010 | Every registered worktree source has a byte mirror in the Coordinator folder within one tick of growing while the Coordinator checkout is healthy; mirrors retain resolved events. | REQ-989001, REQ-989003 | check O |
@@ -829,7 +829,7 @@ Three layers prove REQ-989004:
 | I | A chat closer answers an ask from worktree W: the `answered` line exists only in `Coordinator.jsonl`; deleting W's source and mirror after W is unregistered still folds to `answered` plus a `missing_evidence` flag for the absent `asked` line; deleting `Coordinator.jsonl` makes `asks outstanding` exit 3 naming that file. | FR-018, NFR-004 |
 | J | A selection ask and its valid result appended between two ticks give `asked` and `answered` with record times; a marker ask plus a reply between ticks give `asked` plus a flagged candidate; splitting ask and result across two reads still binds them; an unresolved ask before the old tail is found; truncating and rewriting the file adds no duplicate line; a crash before the cursor save adds no duplicate; a half-written last line waits; a read cut by the cap labels the view `cursor_behind`. | FR-001, FR-022 |
 | K | A fixture copied from the real delivered relay record (leading LF, notice header, `origin.kind: human`, `promptSource: typed`) writes no `answered` and one `flagged machine_record`; `q-ab12cd: use main` in an owner record answers `use main`. | FR-008, FR-023 |
-| L | `q-ab12cd: which branch?` gives no `answered`; `q-ab12cd: main. q-cd34ef: skip it` gives two answers with their own spans; `q-ab12cd and q-cd34ef: approved` gives two answers marked `shared_span`; `see q-ab12cd` and `> q-ab12cd: main` give nothing; a code matching two open asks refuses `ambiguous_code`; a chat record naming no code while two entries are open exits 2 `ambiguous`. | FR-005, FR-007, FR-024 |
+| L | `q-ab12cd: which branch?` gives no `answered`; `q-ab12cd: main. q-cd34ef: skip it` gives two answers with their own spans; `q-ab12cd and q-cd34ef: approved` gives two answers marked `shared_span`; `see q-ab12cd` and `> q-ab12cd: main` give nothing; a code matching two open asks refuses `ambiguous_code`; a chat record naming no code while two entries are open and no relay window names the ask exits 2 `ambiguous`, and with a relay window that names it and a fit only that ask closes (section 7.5). | FR-005, FR-007, FR-024 |
 | M | An `is_error: true` selection result stays open and flagged `selection_not_answered`; a result naming a listed label gives `answered` holding only that label; a successful result naming no listed label stays open and flagged; two questions both offering `Yes` are not closed by an unbound `Yes`. The label-reading fixture is copied from a live transcript (open item O-2). | FR-020 |
 | N | A selection answer at T1 in W's source and a different chat answer at T2 in `Coordinator.jsonl` fold to the T1 answer plus `double_close`; the same files read in any order give byte-identical output; equal times resolve by channel rank; the same text twice gives no flag; time to answer is null with the right reason for a missing or negative time. | FR-015, FR-021 |
 | O | A grown source reaches its mirror within one tick; a mirror that is not a byte prefix is kept and reported `mirror_diverged`; after a `repaired` event the old mirror is renamed `.diverged-<UTC time>.jsonl` and a fresh copy written; retire refuses while source and mirror differ; a reused worktree name gets a hash-suffixed mirror; retire appends `source_retired` for each open ask, shown as one counted line; the folder total only warns. | FR-010, FR-025, NFR-009 |
diff --git a/docs/reference/decision-ledger.md b/docs/reference/decision-ledger.md
index 8744b46dd..292a98c24 100644
--- a/docs/reference/decision-ledger.md
+++ b/docs/reference/decision-ledger.md
@@ -105,7 +105,8 @@ A reader handles `v` up to the highest it knows. A line with a higher `v` is not
 | 2 | `machine_record` | The record is automated text (a machine marker, an Orca notice, a nudge, a tool result), or it holds the question text or ask id outside a bound code |
 | 2 | `unbound_code` | The record names the code only as a mention |
 | 2 | `ambiguous_code` | The code matches two open asks |
-| 2 | `ambiguous` | The record names no code and the named ask is not the only open entry of the whole fold |
+| 2 | `not_owner_record` | The record is a session-continuation summary or a record of a sidechain, never the owner's words (`detail` is `summary_record` or `sidechain_record`) |
+| 2 | `ambiguous` | The record names no code and does not close the named ask under the plain-reply rule below; `detail` says why: `not_open`, `no_relay_evidence`, `several_fit`, `target_not_fit`, `affirmation_unseen`, `no_fit` or `window_overflow` |
 | 2 | `pointer_mismatch` | The record binds a code that is not the argument |
 | 2 | `hash_mismatch` | The saved `payload_hash` is not the hash of the saved question |
 | 2 | `context_request` | The words are empty, a nudge, or end with a question mark |
@@ -119,14 +120,18 @@ A reader handles `v` up to the highest it knows. A line with a higher `v` is not
 | 2 | `not_coordinator_checkout` | The command was not run in the Coordinator checkout |
 | 2 | `record_not_found` | The transcript holds no record with that uuid |
 | 3 | `lock_timeout` | The source stayed locked for ten seconds |
-| 3 | `damaged_source` | Damaged lines could hide the open entries (the no-code case) or the ask itself |
+| 3 | `damaged_source` | Damaged lines could hide the open entries (the no-code case on the sole-open path), a relayed ask id that no ledger row holds (the relay path), or the ask itself |
 | 3 | `newer_version` | A line of a newer format could hide them, or the target source holds one |
 | 3 | `missing_source` | A source cannot be read at all, so the open entries are unknown |
 | 3 | `coordinator_checkout_missing`, `coordinator_checkout_ambiguous` | Zero or two Coordinator checkouts |
 | 3 | `origin_unreadable`, `worktree_list_failed` | The git reads of the checkout lookup failed |
 | 3 | `io_error`, `exception` | A write failed, or an unexpected error |
 
-Damage rule: lines that cannot be read in some other source do not stop an answer. It exits 3 and appends nothing when the `asked` line of the named ask cannot be read, when a whole source cannot be read, or, for a record that names no code, when any damage could hide a second open entry.
+Plain-reply rule (a record that names an ask by id or code but carries no bound `q-` code): it closes that ask only in three cases. (1) The named ask is the only outstanding entry in the whole fold. (2) The named ask is open with a code and appears as a candidate in the relay window (the `[ASK-RELAY]` relays between the previous person-typed record and the owner's record), and the owner's words fit the named ask's ledger row (an option label of at least 4 characters that is not an affirmation word, or a number of 3 or more digits that is a whole token in the stored question) while no other candidate in the window fits. (3) The owner's words are a bare affirmation (yes, ok, sure, approved, no), the named ask is the only candidate, and the coordinator's last text before the record showed the question verbatim. Every other case is refused with reason `ambiguous`. A relay line names a candidate question; it never proves who spoke or what they meant. The stored closing line is unchanged (`match` stays `named_by_cli`, `evidence` unchanged). `--corrects` is not gated by this rule, and `--withdraw` follows it.
+
+An `ambiguous` refusal prints, besides `status`, `reason` and `detail`: `candidates` (one entry per relayed ask with the keys `ask_id`, `code`, `question` (at most 80 characters), `fits` and `relay_uuid`, the uuid of the record that relayed it), `window_start_uuid` (the record that opens the window), `owner_record` (the uuid given to `--record`) and `dropped` (relays refused as stale or for a wrong `Code:` line, each with its ask id and a reason `relay_code_mismatch` or `relay_text_mismatch`). These keys are in the refusal output only, never in a stored line.
+
+Damage rule: lines that cannot be read in some other source do not stop an answer. It exits 3 and appends nothing when the `asked` line of the named ask cannot be read or when a whole source cannot be read, on both paths. On the sole-open path (a record that names no code and the named ask is the only open entry), it also exits 3 when any damage could hide a second open entry. On the relay path, exit 3 happens only when a relayed id does not resolve in the fold: unrelated damage with every relayed id resolved does not stop an answer, and a relayed id that no row holds is ignored when nothing is damaged.
 
 `superclaude asks decided <ask id> --pipeline quick|standard|deep --config <name> --attempt <id> [--answer-file <path>] [--status succeeded|failed|cancelled|timed_out] [--tokens N] [--seconds S] [--result-ref <path>]` appends one `decided` annotation to `Coordinator.jsonl` and prints the same JSON object. Exit `0` is applied or a duplicate of a line already there, `2` is refused (no `decided` line is written), `3` is a failure. It uses the tokens above (`unmatched` means no ask has that ask id) and one more:
 
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t6-regression.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t6-regression.log
new file mode 100644
index 000000000..3a1812f7b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t6-regression.log
@@ -0,0 +1,72 @@
+# t6-regression.log: the regression gate after all six tasks, 2026-12-22T23:21:56Z
+
+$ make lint
+
+=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
+  ✅ [Check 11]: no contract-constant duplications
+
+=== Checks 5/7: NEEDS DESIGN (skipped) ===
+  ℹ️  Check 5 (inline protocol detection) — pending design
+  ℹ️  Check 7 (activation references correct skill) — pending design
+
+=== Summary ===
+  Errors:   0
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+scripts/ruff.sh check .
+All checks passed!
+rc=0
+
+$ uv run pytest -q   (the whole suite, as make test runs it)
+tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_sentinel_ambiguity_detected
+  /home/coder/workspaces/worktrees/IronClaude/issue-1628/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_replayed_event_offset' in scope 'class-level' (occurrence #2)
+    warnings = check_duplicate_variables(entries)
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/unit/test_ccsession_tag.py::test_orca_ctrl_c_cancels_without_starting_claude
+FAILED tests/unit/test_ccsession_tag.py::test_orca_ctrl_c_while_line_mode_is_off_restores_the_terminal
+FAILED tests/unit/test_ccsession_tag.py::test_ask_ctrl_c_while_line_mode_is_off_exits_130_and_restores
+FAILED tests/unit/test_ccsession_tag.py::test_ask_prints_only_the_name_on_stdout
+FAILED tests/unit/test_ccsession_tag.py::test_ask_default_limit_is_30_seconds_and_shown_in_the_question
+FAILED tests/unit/test_ccsession_tag.py::test_ask_limit_0_waits_for_ever_and_drops_the_limit_from_the_question
+FAILED tests/unit/test_ccsession_tag.py::test_ask_hint_placeholder_follows_the_limit
+FAILED tests/unit/test_ccsession_tag.py::test_ask_ctrl_c_while_pasted_text_is_collected_exits_130_and_restores
+= 8 failed, 46840 passed, 93 skipped, 8 xfailed, 16 warnings in 4088.26s (1:08:08) =
+rc=1
+
+$ make sync-dev
+   Commands:  46 files
+   Hooks:     21 files
+   Templates: 52 files
+   Output styles: 2 files
+rc=0
+$ make verify-sync
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+rc=0
+
+# the sweep prefix tuple and _is_human_reply were not edited (compared with the base commit, the working tree and the index)
+a86ab8f084d19e70f921407677db8f1f692b4ce4
+git diff --quiet origin/integration...HEAD -- src/superclaude/cli/sweep/asks.py  rc=0
+git diff --quiet -- src/superclaude/cli/sweep/asks.py  rc=0
+git diff --quiet --cached -- src/superclaude/cli/sweep/asks.py  rc=0
+git diff --quiet <base commit> -- src/superclaude/cli/sweep/asks.py  rc=0
+
+# staged paths under the dev copy folders (none allowed)
+0
+
+# Note on the full-suite result above (written after the run)
+The whole-suite run ended rc=1 with 8 failures, all in tests/unit/test_ccsession_tag.py (Ctrl-C and ask-prompt tests of the tag script), a file and a script this change does not touch. The machine was under heavy load during that 68 minute run (load average about 20, other worktrees running their own suites).
+Rerun of that whole file alone, 2026-12-23T00:44:37Z: 560 passed, 0 failed (load average about 21).
+Every other test of the suite passed in the whole run: 46840 passed, 93 skipped, 8 xfailed. The tests of this change (tests/asks, tests/skills, tests/sweep) passed in that run and in the focused runs of Tasks 1 to 5.
+So the first full run did NOT exit 0; the 8 failures are load-sensitive tests unrelated to this change. That run is kept above as the record. The gate result is the second run below.
+
+# Second whole-suite run (the gate result for `uv run pytest -q`)
+$ uv run pytest -q --no-header -p no:cacheprovider   (started 2026-12-23T00:46:19Z, load average 23.24 22.50 22.60; ended 2026-12-23T01:53:06Z)
+==== 46848 passed, 93 skipped, 8 xfailed, 16 warnings in 3999.06s (1:06:39) ====
+rc=0
+The 8 tests of tests/unit/test_ccsession_tag.py that failed in the first run passed in this run. The make lint, make sync-dev, make verify-sync and git diff results above are from the first gate run; the working tree has not changed since (only this log).

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T22:03:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1628
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1628
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): Q2b ran on the Grep/Read floor: the fix of finding F1.1 changed only the regression log artifacts/t6-regression.log (a file written by this task, read by no code). A second whole-suite run of uv run pytest -q ended rc=0 (46848 passed, 93 skipped, 8 xfailed, 1:06:39, started 2026-12-23T00:46:19Z, ended 2026-12-23T01:53:06Z); the log now has a section "Second whole-suite run (the gate result for uv run pytest -q)" with that result, and the first run's rc=1 block is kept above it as the record. No source, test or documentation file changed after the first review. The make lint, make sync-dev, make verify-sync and git diff --quiet lines were produced by the first gate run on the same unchanged tree.
Delta diff from the previous reviewed tree (empty on the first review): --- a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t6-regression.log
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t6-regression.log
@@ -63,4 +63,10 @@
 The whole-suite run ended rc=1 with 8 failures, all in tests/unit/test_ccsession_tag.py (Ctrl-C and ask-prompt tests of the tag script), a file and a script this change does not touch. The machine was under heavy load during that 68 minute run (load average about 20, other worktrees running their own suites).
 Rerun of that whole file alone, 2026-12-23T00:44:37Z: 560 passed, 0 failed (load average about 21).
 Every other test of the suite passed in the whole run: 46840 passed, 93 skipped, 8 xfailed. The tests of this change (tests/asks, tests/skills, tests/sweep) passed in that run and in the focused runs of Tasks 1 to 5.
-So the single full run did NOT exit 0; the 8 failures are load-sensitive tests unrelated to this change.
+So the first full run did NOT exit 0; the 8 failures are load-sensitive tests unrelated to this change. That run is kept above as the record. The gate result is the second run below.
+
+# Second whole-suite run (the gate result for `uv run pytest -q`)
+$ uv run pytest -q --no-header -p no:cacheprovider   (started 2026-12-23T00:46:19Z, load average 23.24 22.50 22.60; ended 2026-12-23T01:53:06Z)
+==== 46848 passed, 93 skipped, 8 xfailed, 16 warnings in 3999.06s (1:06:39) ====
+rc=0
+The 8 tests of tests/unit/test_ccsession_tag.py that failed in the first run passed in this run. The make lint, make sync-dev, make verify-sync and git diff results above are from the first gate run; the working tree has not changed since (only this log).

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T6.AC5 at=.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t6-regression.log:37 anchor="`uv run pytest -q` (the whole suite, as `make test` runs it) exits 0" chk=y,n,n,n family=regression-gate-suite-rc fix=rerun the whole suite `uv run pytest -q` until it exits 0 and record that run in the log first=A1 origin=new: the one whole-suite run ended rc=1 with 8 failures in tests/unit/test_ccsession_tag.py.
Saved-probe re-check hit locations (may be empty): (empty)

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
