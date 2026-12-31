# Decision ledger record format

This page defines the record format (version 1) of the outstanding-decision ledger: the append-only files that keep the owner's unresolved questions and, separately, the owner's verbatim answers. The code that reads and writes the format is in `src/superclaude/cli/asks/decision_record.py` and `src/superclaude/cli/asks/decision_store.py`. The example records at the end of this page are parsed and checked by `tests/asks/test_spec_examples.py`, so an example that stops being true fails a test.

## Privacy

The sources hold the owner's answers (`answer`, `reason`) and the flag `words` verbatim: those words are stored exactly as written, with no redaction. Question and option text is not verbatim: it is stored in the form the sweep publishes (`sanitize` in `src/superclaude/cli/sweep/report.py`), in which line breaks and tabs become a space, control, escape and bidi characters are dropped, and `\`, `|`, `<`, `>`, `[` and `]` are escaped. Both writers (the forward reader and the scan) store that one form on purpose, so their payload hashes agree and a later scan finds no `payload_conflict`. The exact words of a question cannot be recovered from the file. The files are therefore private. Every source and mirror file is created with mode 0600 and every folder that holds them with mode 0700, and a writer refuses a symbolic link as a source. Display code undoes those escapes and cleans the text once before it is shown; the file never cleans an answer, a reason or flag words.

## Files

- A source file, `<worktree root>/.dev/decisions/<worktree-name>.jsonl`, holds the events of one worktree.
- The Coordinator source, `<Coordinator root>/.dev/decisions/Coordinator.jsonl`, holds the events written by the coordinator and the events of asks that match no registered worktree.
- A mirror, `<Coordinator root>/.dev/decisions/<worktree-name>.jsonl`, is a byte copy of a worktree source. A mirror last written before its worktree was created belongs to an earlier worktree of the same name: it is not read as this worktree's, and it does not make a missing source `missing_source`.
- `decisions.lock` beside the files serializes the writers of one folder.

## Who may close a decision

The fold decides who closed a decision from where a line was read, never from the line's own `by` text, which anyone who can edit a file can write. A `chat` closer (an `answered`, `withdrawn` or `corrected` line with `channel: chat`) counts only when it is read from `Coordinator.jsonl`, the one file its writer (`superclaude asks answer`, run in the Coordinator checkout) appends to. The same line in a worktree source or in a mirror is kept, shown with the `invalid_close` flag, and closes nothing. When two sources carry the name `Coordinator.jsonl` (a worktree folder called `Coordinator`), neither is trusted: the fold is incomplete (`duplicate_source`), no chat closer counts, and the commands that read the fold fail closed.

A `selection` closer is written by the engine into the worktree source of its ask, so it cannot be bound to a file. The fold accepts `channel: selection` with `by: engine:asks` as written and does not verify it against the transcript, so a worker that can edit its own worktree source can still forge a selection closer for its own asks. The supported trust boundary excludes a hostile process of the same operating-system user; verifying selection closers is not part of version 1.

Files only ever grow: an existing byte is never rewritten. One JSON object is one line, encoded as UTF-8 and ended by LF. Times are UTC, `YYYY-MM-DDTHH:MM:SSZ`. Hash fields hold 64 lowercase hexadecimal characters. A line is at most 262144 bytes without its LF, a source at most 67108864 bytes and a decisions folder at most 268435456 bytes. There is no header block: the `v` key on each line is the whole version marker.

## Envelope

Every line carries these six keys and no others at the envelope level. The fields of each event are flat beside them, with no nested `data` object.

| Key | Type | Meaning |
|---|---|---|
| `v` | integer, always 1 | The record format version |
| `event` | string | The event name |
| `event_id` | string | The deterministic id built by the patterns below |
| `ask_id` | string, or null | The detector's ask id. It is null only on `repaired` lines and on `flagged` lines with reason `torn_tail`, because those concern a file rather than one ask |
| `at` | string, UTC time | When the line was written |
| `by` | string | The writer: `engine:asks`, `coordinator:<name>`, `dashboard:<login>` (reserved, refused in version 1), `decide:<config>`, `retire` or `repair` |

## Events

Status events are a closed set: `asked`, `answered`, `withdrawn` and `corrected`. Adding or changing one bumps `v` and needs a fold change plus a test.

Annotations are an open set: `flagged`, `classified`, `decided`, `repaired` and `source_retired`, and `human_option` (written by `asks decide shadow-map`). They never change status. An unknown event name is kept and ignored by the fold.

In the tables below "optional" means the key may be absent. Every other listed key is required, and is null only where the type says so.

| Event | Fields after the envelope |
|---|---|
| `asked` | `code` (string, the short code); `worktree` (string or null); `session` (string); `run` (string or null); `dispatch` (string or null); `kind` (one of `marker`, `selection`, `dispatch`; `file` is reserved); `question` (string, as the sweep publishes it: cleaned once by `sanitize`, see the top of this page); `options` (ordered list of objects with `label` and `description`, cleaned the same way); `payload_hash` (string, the hash that `store.payload_hash` gives for the kind, the stored question and the stored options); `asked_at` (string or null, the time of the ask record, never the scan time) |
| `answered` | `answer` (string, the verbatim bound span or the selected labels); `channel` (one of `selection` or `chat`; `worker_session`, `relay` and `dashboard` are reserved and refused in version 1); `evidence_at` (string or null); `match` (one of `tool_result`, `bound_code`, `named_by_cli`, `confirmed`); `payload_hash` (string, equal to the `asked` value); `evidence` (an object with `record_uuid` or `tool_use_id`, plus `transcript`); optional `selected_options` (list of zero-based option indexes); optional `shared_span` (true when one span answered several codes) |
| `withdrawn` | The `answered` fields, except that `channel` is always `chat` and `match` is never `tool_result`, plus `reason` (string, the owner's verbatim record text) |
| `corrected` | `corrects` (string, the `event_id` being corrected); `status` (one of `open`, `answered`, `withdrawn`); `answer` (string or null, the owner's verbatim words); `channel` (always `chat`); `match` (one of `bound_code`, `named_by_cli`); `evidence_at`; `payload_hash`; `evidence` |
| `flagged` | `reason` (see the flag reasons below); `candidates` (list of ask ids, may be empty); `words` (string or null, verbatim text); `evidence` (object or null); optional `offset` (integer byte offset, required for `torn_tail`); optional `refused` (object, the refused event body, for `event_conflict` and `payload_conflict`) |
| `classified` | `category`, `complexity` and `taxonomy_version` (strings); optional `fields` (an object that holds the parsed question: `question`, `options` as a list of `label` and `effect`, `recommend`, `context`, `risk`, `evidence`, `prior_answer`, `multi_select` and `quality`). It changes neither the question text nor who may close an ask. The asks tick writes one for an ask it first ingests with one of the five categories of the ask format (issue 1623); an ask already in the ledger is never backfilled, and an ask with no readable category gets none. The example below is labelled example-only |
| `decided` | `pipeline` (one of `quick`, `standard`, `deep`); `config`; `attempt`; `answer` (string or null); optional `status` (one of `succeeded`, `failed`, `cancelled`, `timed_out`); `tokens` (integer or null); `seconds` (number or null); `result_ref` (string or null); optional `route` (`answer`, `escalate` or null), `reason` (string or null), `would_route` (`answer`, `escalate` or null), `confidence` (string or null), `pick` (string or null), `pick_option_id` (string or null) and `state` (the result's own `state`; the key is absent with no result), written by `asks decide route`. A v0 result is recorded with `--pipeline standard --config v0`: the pipeline is the `depth` of its `result.json`, which defaults to `standard`. A missing value is null, never zero |
| `human_option` | `option` (`o1`, `o2`, ... as `build` numbers the ask's options, or `other`): the option the coordinator read in the person's chat words, written by `asks decide shadow-map` with the event id `human_option:<ask id>`; one per ask |
| `repaired` | `source` (the source file name); `evidence_copy` (the path of the preserved original); `valid_bytes` (the length of the validated prefix that was kept) |
| `source_retired` | `source` (the source file name); `retired_at` (UTC time of the retire step) |

Unknown keys are accepted, kept by every copy and ignored by the fold.

## Flag reasons

Each written flag reason is a `flagged` line.

| Reason | Meaning |
|---|---|
| `ambiguous_reply` | A reply had more than one candidate and no bound code. Nothing writes it in version 1 |
| `unverified_source` | Worker-session free text that might answer the candidates; it closes nothing |
| `hash_mismatch` | The answer points at a `payload_hash` that differs from the `asked` value |
| `selection_not_answered` | A selection result that is an error, a rejection or an interrupt, or names no listed label |
| `machine_record` | A cited record refused because it starts with or contains a machine marker |
| `context_request` | A bound span that is empty, a nudge, or ends with a question mark |
| `unresolved_worktree` | No registered worktree resolves for the ask, so its events go to `Coordinator.jsonl` |
| `torn_tail` | The source did not end with LF; `offset` names the byte offset of the torn fragment |
| `event_conflict` | The same `event_id` came with a different body; `refused` holds the refused body |
| `payload_conflict` | A changed `payload_hash` under an ask id that already has `asked`; `refused` holds the refused `asked` body |
| `ambiguous_code` | A code that matches two open asks |

## Event ids

The `event_id` is built from the parts below and never from an observation time, so a repeated scan, a mirror copy or a retry produces the same id and writes no second line.

| Event | Pattern |
|---|---|
| `asked` | `asked:<ask_id>` |
| `answered` | `answered:<ask_id>:<evidence ref>`, where the evidence ref is the cited record uuid, or `tu:<tool use id>` for a selection result |
| `withdrawn` | `withdrawn:<ask_id>:<record uuid>` |
| `corrected` | `corrected:<ask_id>:<record uuid>` |
| `flagged` | `flagged:<reason>:<ask_id>:<evidence ref or byte offset>`; when `ask_id` is null the source file name stands in its place; for `payload_conflict` the last part is the refused `payload_hash` |
| `classified` | `classified:<ask_id>:<taxonomy_version>` |
| `decided` | `decided:<ask_id>:<pipeline>:<config>:<attempt>` |
| `repaired` | `repaired:<source name>:<UTC time>` |
| `source_retired` | `source_retired:<ask_id>:<source name>` |

Under the lock the writer looks for the `event_id` in the file. The same id with the same body, ignoring `at`, writes nothing. The same id with a different body is refused and recorded as `flagged event_conflict`; for an `asked` event it is recorded as `flagged payload_conflict`, because a changed question under one ask id is a conflict and never an overwrite.

## Versioning

A reader handles `v` up to the highest it knows. A line with a higher `v` is not valid: it is skipped and counted as a `newer_version` problem, it makes the view incomplete, and writers refuse to append to a source that holds one. Adding an annotation event or an optional key does not bump `v`. Adding or changing a status event, or changing the meaning of a key, does.

## Exit tokens of the commands

`superclaude asks answer <code or ask id> --channel chat --transcript <path> --record <uuid> [--withdraw | --corrects <event id>]` prints one JSON object with `status` (`applied`, `duplicate`, `refused` or `failed`) and `reason` (a token below). Exit `0` is applied or a duplicate of a line already there, `2` is refused (the closing line is not written), `3` is a failure. The answer text is read from the owner's record in the transcript and is never an argument. Three refusals also leave one `flagged` line: `hash_mismatch` and `context_request` (written by the command, holding the owner's words) and `event_conflict` (written by the ledger writer, holding the refused body in `refused`; the writer records that refusal once).

| Exit | Token | Meaning |
|---|---|---|
| 2 | `machine_record` | The record is automated text (a machine marker, an Orca notice, a nudge, a tool result), or it holds the question text or ask id outside a bound code |
| 2 | `unbound_code` | The record names the code only as a mention |
| 2 | `ambiguous_code` | The code matches two open asks |
| 2 | `not_owner_record` | The record is a session-continuation summary or a record of a sidechain, never the owner's words (`detail` is `summary_record` or `sidechain_record`) |
| 2 | `ambiguous` | The record names no code and does not close the named ask under the plain-reply rule below; `detail` says why: `not_open`, `no_relay_evidence`, `several_fit`, `target_not_fit`, `affirmation_unseen`, `no_fit` or `window_overflow` |
| 2 | `pointer_mismatch` | The record binds a code that is not the argument |
| 2 | `hash_mismatch` | The saved `payload_hash` is not the hash of the saved question |
| 2 | `context_request` | The words are empty, a nudge, or end with a question mark |
| 2 | `relay_deferred` | `--channel relay` has no writer in version 1 |
| 2 | `dashboard_not_released` | `--channel dashboard` while `DASHBOARD_ANSWERS_RELEASED` is False |
| 2 | `unsupported_channel` | `--channel dashboard` after that constant is True: the dashboard answer is not written by this command |
| 2 | `event_conflict` | The same `event_id` is already in the source with a different body |
| 2 | `oversized` | The line would pass the event or source size limit |
| 2 | `unmatched` | No ask has that code or ask id, or `--corrects` names no closing line of that ask |
| 2 | `not_coordinator_transcript` | The transcript is not a regular `.jsonl` file that is not a symbolic link, or the record's `cwd` is not the Coordinator checkout, or its `sessionId` is not the file name |
| 2 | `not_coordinator_checkout` | The command was not run in the Coordinator checkout |
| 2 | `record_not_found` | The transcript holds no record with that uuid |
| 3 | `lock_timeout` | The source stayed locked for ten seconds |
| 3 | `damaged_source` | Damaged lines could hide the open entries (the no-code case on the sole-open path), a relayed ask id that no ledger row holds (the relay path), or the ask itself |
| 3 | `newer_version` | A line of a newer format could hide them, or the target source holds one |
| 3 | `missing_source` | A source cannot be read at all, so the open entries are unknown |
| 3 | `coordinator_checkout_missing`, `coordinator_checkout_ambiguous` | Zero or two Coordinator checkouts |
| 3 | `origin_unreadable`, `worktree_list_failed` | The git reads of the checkout lookup failed |
| 3 | `io_error`, `exception` | A write failed, or an unexpected error |

Plain-reply rule (a record that names an ask by id or code but carries no bound `q-` code): it closes that ask only in three cases. (1) The named ask is the only outstanding entry in the whole fold. (2) The named ask is open with a code and appears as a candidate in the relay window (the `[ASK-RELAY]` relays between the previous person-typed record and the owner's record), and the owner's words fit the named ask's ledger row (an option label of at least 4 characters that is not an affirmation word, or a number of 3 or more digits that is a whole token in the stored question) while no other candidate in the window fits. (3) The owner's words are a bare affirmation (yes, ok, sure, approved, no), the named ask is the only candidate, and the coordinator's last text before the record showed the question verbatim. Every other case is refused with reason `ambiguous`. A relay line names a candidate question; it never proves who spoke or what they meant. The stored closing line is unchanged (`match` stays `named_by_cli`, `evidence` unchanged). `--corrects` is not gated by this rule, and `--withdraw` follows it.

An `ambiguous` refusal prints, besides `status`, `reason` and `detail`: `candidates` (one entry per relayed ask with the keys `ask_id`, `code`, `question` (at most 80 characters), `fits` and `relay_uuid`, the uuid of the record that relayed it), `window_start_uuid` (the record that opens the window), `owner_record` (the uuid given to `--record`) and `dropped` (relays refused as stale or for a wrong `Code:` line, each with its ask id and a reason `relay_code_mismatch` or `relay_text_mismatch`). These keys are in the refusal output only, never in a stored line.

Damage rule: lines that cannot be read in some other source do not stop an answer. It exits 3 and appends nothing when the `asked` line of the named ask cannot be read or when a whole source cannot be read, on both paths. On the sole-open path (a record that names no code and the named ask is the only open entry), it also exits 3 when any damage could hide a second open entry. On the relay path, exit 3 happens only when a relayed id does not resolve in the fold: unrelated damage with every relayed id resolved does not stop an answer, and a relayed id that no row holds is ignored when nothing is damaged.

`superclaude asks outstanding` reads a never-created Coordinator ledger as empty and fails with `missing_source` only for one that was deleted; its tokens are listed in the [user guide](../user-guide/cli-groups.md).

`superclaude asks decided <ask id> --pipeline quick|standard|deep --config <name> --attempt <id> [--answer-file <path>] [--status succeeded|failed|cancelled|timed_out] [--tokens N] [--seconds S] [--result-ref <path>]` appends one `decided` annotation to `Coordinator.jsonl` and prints the same JSON object. Exit `0` is applied or a duplicate of a line already there, `2` is refused (no `decided` line is written), `3` is a failure. It uses the tokens above (`unmatched` means no ask has that ask id) and one more:

| Exit | Token | Meaning |
|---|---|---|
| 2 | `answer_file_invalid` | `--answer-file` is missing, a symbolic link, not a regular file or not UTF-8 (a file over 262144 bytes is `oversized`) |

A `decided` line never closes an ask. A call with a changed body under one `decided:<ask id>:<pipeline>:<config>:<attempt>` event id exits 2 `event_conflict`, and the ledger writer then records one `flagged` line `event_conflict` for the ask (a flag is shown like any other). A value that was not given is null, never zero.

The tokens of `outstanding` and `repair` are listed with their commands in the user guide.

### `superclaude asks decide` (issue 1623)

The coordinator runs these subcommands on each newly relayed question; the four `shadow-` ones are for the side-by-side trial (`refs/watch.md`, "Shadow trial beside the person"). Each prints one JSON object (`sent` and `shadow-status` print plain lines) and uses the exit codes of `asks decided`: `0` applied, `2` refused with a token, `3` failed. The rule they apply is in "Routing a Decide result" below.

| Subcommand | What it does | Refusals (exit 2) |
|---|---|---|
| `build <ask id> [--out-root DIR] [--depth quick\|standard\|deep]` | Writes `request.json` in a new run folder `<out-root>/<UTC stamp>-<code>-standard/` (default `.dev/decide` of the Coordinator checkout). When the question already has one run folder of that depth under the out-root and no recorded result, `build` returns that folder (its output adds `reused` and `result_present`) if it holds only its request or a readable result, and writes no run folder and no request. Only `v0` runs for now (issue 917): the request's `config` is `v0` whatever the category, `--depth` is refused, and it names no model. A run folder that is a link, half-written, built for another question, started and not finished, holding a damaged result, or one of several is refused `run_dir_exists`, with the folder and the next step named in `detail`. A link is never followed, and a linked out-root, a linked folder above it (a folder directly under `/` is not checked) or a linked lock file is refused the same way, as is an out-root with a `..` part, an out-root that is not a folder or a lock file that is not a regular file. A build takes the lock file `build.lock` in the out-root; when another build holds it for more than 10 seconds the build ends with exit 3 `lock_timeout` and makes no run folder: run it again. A limit on the number of runs per coordinator wake is not part of this command. The request names the worker's checkout as `origin.worktree` (the path of the one registered checkout whose folder name is the row's `worktree`) and the output prints it as `worktree`: Decide reads the files of the question there, and the absolute `output_dir` stays in the Coordinator checkout | the nine build refusals below, `run_dir_exists` and `depth_not_ready` |
| `route <ask id> --run-dir DIR [--live] [--dry-run] [--timed-out]` | Reads `request.json` and `result.json`, applies the rule, records one `decided` line before it prints, after building the reply (with no `result.json` and no `--timed-out` it records none and prints `status` `not_ready`; its `pipeline` is the `depth` of the result and its `config` the result's `config`; with no result, or no depth in it, both come from `request.json`, a `v0` config as `standard`; its `attempt` is the folder name), and prints `route`, `reason`, `would_route`, the matched reserved entry and, only for the route `answer`, the `delivery` (`reply` for a Dispatch ask, with its `reply_text`; `type` for a screen question, with no `reply_text`). Who asked is proven from the session's saved conversation and Orca, never from the row's stored `dispatch`. `--timed-out` records a run that left no `result.json` as `timed_out` with no pick. An ask that is no longer open gets a draft with the reason `ask_closed`, never `answer`, when the folder holds a result or `--timed-out` is given; a run folder that already has a line gets no second one. `--dry-run` records nothing | `unmatched`, `not_open` (a closed ask with no result and no `--timed-out`), `no_request`, `request_mismatch` (the folder was built for another ask) |
| `reply-text <ask id> --kind decide\|fact\|owner [--run-dir DIR] [--fact TEXT] [--source CITATION ...]` | Prints the text a coordinator sends a worker: a labelled Decide recommendation (only for a run whose recorded route is `answer`), a cited fact labelled "Not an owner decision" (needs a source), or the owner's recorded words quoted with channel and date | `unmatched`, `no_request`, `request_mismatch`, `record_changed` (the folder no longer gives the pick and rationale `route` recorded), `not_routed_answer`, `no_fact`, `no_source`, `not_answered`, `no_pick`, `confidence_not_high`; for `--kind decide` also `screen_row` (a screen question is answered by `type-answer`), `ask_closed`, `not_dispatch`, `person_typed` |
| `type-answer <ask id> --run-dir DIR` | For a screen question with a recorded route `answer`: checks again who asked, that nobody typed, that the session did not go on and that the screen shows an idle, empty prompt, writes `typed.json` in the run folder and types one line beginning `[coordinator]` into the worker's terminal, once | `unmatched`, `not_screen_row`, `ask_closed`, `not_routed_answer`, `no_request`, `request_mismatch`, `record_changed`, `already_typed`, `not_dispatch`, `person_typed`, `no_terminal`, `session_moved`, `moved_on`, `not_idle`; exit 3 `send_failed` (the line may or may not have arrived and is never typed again) |
| `delivered <ask id> --run-dir DIR (--message-id ID \| --read-back)` | Run only after the send succeeded. With `--message-id` (a Dispatch ask) it takes the id of the worker message the reply answered; with `--read-back` (a screen question) it records only when the typed line is found in the worker's saved conversation, as `readback:<record id>`. Writes `delivered.json` (schema `decide-delivered/1`: ask id, attempt, that id, time) in the run folder, written to a temporary file and renamed into place so an interrupted write leaves no half note (a missing, empty or cut note is written again on the retry); the same call again adds nothing. It needs a recorded route `answer` for that run folder | `unmatched`, `no_request`, `request_mismatch`, `not_routed_answer`, `bad_flags`, `bad_message_id`, `not_screen_row`, `not_read_back`, `delivered_conflict` (a note of another ask or attempt is in the way) |
| `sent [--since UTC_TIME]` | Prints one plain line for every open ask whose latest `decided` route is `answer` and whose send `delivered` recorded, and for every ask with such a route `answer` line recorded at or after `--since` (inclusive; the time of the Decide line counts, never the owner's answer time). Open asks whose latest route is `answer` with no recorded send follow under the heading "Routed but not sent (the worker has not received these):" so they are not lost. Prints "No Decide answers are waiting for the owner." when there are none of either | `bad_since` |
| `shadow-status` | Prints `on` or `off`: `off` when the environment variable `SUPERCLAUDE_DECIDE_SHADOW` is `off` or `0`, else the shipped default, which is `off` | none |
| `shadow-pair <ask id>` | Prints the class of the ask's category and the two depths that run beside the person: `fact` is F (`standard`, `quick`), `prior-answer` P (`standard`, `quick`), `open-decision` D (`standard`, `quick`), `high-stakes` H (`deep`, `quick`), `owner-only` N (none) | `unmatched`, `no_category` |
| `shadow-map <ask id> --option ID` | Records which option the person's chat words mean (`o1`, `o2`, ... or `other`) as one `human_option` line; the same call again adds nothing | `unmatched`, `no_category`, `bad_option`, `event_conflict` (another option is already recorded) |
| `shadow-record <ask id> --worktree PATH --login LOGIN [--give-up] [--out-root DIR]` | For an answered ask, appends one line to the results file in the worker's checkout (see "Side-by-side results"): an outward write into another checkout. One line per ask | `unmatched`, `no_category`, `not_answered`, `bad_login`, `unknown_worktree`, `symlink`, `runs_pending` (a depth of the pair has no `decided` line; `--give-up` covers only a depth that has no run folder) |

`route` prints `answer` only when it is called with `--live`. Without it every result is a draft: the route is `escalate`, the reason is `shadow_phase`, the route the rule would have given is recorded as `would_route`, and the coordinator shows the draft to the person. A draft and a live call on one run folder carry one event id with two different bodies, so the second is refused as an `event_conflict`. A run of the same open ask at another depth has its own folder and its own line, and `route --live` can answer it.

An ask answered by Decide stays open in the ledger until the owner answers or withdraws it: a Dispatch ask's tool result never closes it, and the typed `[coordinator]` line is never read as the person's reply. `sent` therefore lists it in every report until then. `route` records the answer before anything is sent, and the coordinator sends nothing when the worker's message id is unknown or the screen is not idle, so `sent` lists an answer as sent only when `delivered` recorded the send; a routed answer with no recorded send is listed apart, under "Routed but not sent", and for a screen question the line says to check the worker's terminal, type nothing again and ask the person.

### Side-by-side results

`shadow-record` appends to `<worktree>/.dev/decide/shadow/<login>/<issue>-<worktree>.jsonl`, where `<issue>` is the number of a folder named `issue-<N>...` and `noissue` otherwise. No part of the path may be a symbolic link. A line holds no words of a question or an option:

```json
{"v": 1, "ask_hash": "16 hex", "question_hash": "16 hex", "options_hash": "16 hex",
 "class": "D", "complexity": "open", "pair": ["standard", "quick"],
 "asked_at": "UTC time or null", "answered_at": "UTC time or null", "human_s": "seconds or null",
 "human": "o1, o2, ..., other or null",
 "runs": [{"pipeline": "standard", "config": "standard", "pick_option_id": "o2",
           "state": "READY", "tokens": null, "seconds": null}]}
```

`state` is `timeout` for a `timed_out` line; else it is the `state` of the `decided` line when that is `READY`, `PARTIAL`, `EMPTY` or `BLOCKED`; a line with no `state` key reads `READY` when its `status` is `succeeded`; anything else is `failed`. `tokens` and `seconds` are null when unknown, never zero; `seconds` is the sum of the per-call `wall_s` and leaves out `timings.panel_s`, so it cannot be compared with `human_s`. A depth given up with `--give-up` has `state` `failed` and `reason` `not_built`. An ask with no run has `runs: []` and a `reason`: `owner_only`, the `build` refusal that stops it (such as `fewer_than_two_options`) or `answered_before_build`.

## Routing a Decide result

The written escalation rule of issue 1623. `superclaude asks decide route` runs the checks below in this order; the first that fires gives `escalate` with its token, and `answer` is given only when none fires and `--live` is set. The code is `ROUTE_TOKENS` and `RESERVED_WORDS` in `src/superclaude/cli/asks/decision_decide.py`, and a test keeps this section and the code equal.

| Order | Token | Fires when |
|---|---|---|
| 1 | `ask_closed` | the ask is no longer open (answered or withdrawn): the line is a draft, never an answer |
| 2 | `not_dispatch` | the ledger row's kind is not `dispatch` or `marker` (a selection or file question is a screen question), or the asker is not proven to be a worker of this coordinator: the Dispatch named in the session's own saved conversation is in the worker list of the Run bound to this terminal, with that checkout and terminal. The row's stored `dispatch` field is never used |
| 3 | `person_typed` | a person typed in that session after the question or in the 15 minutes before it |
| 4 | `no_category` | there is no `classified` annotation, or its category is not one of the five |
| 5 | `bad_quality` | the classified quality list holds a hard-fail id of the ask format or `unparsed` |
| 6 | `category_reserved` | the category is `high-stakes`, `owner-only` or `prior-answer` |
| 7 | `reserved_action` | the question line, an option label or an option effect holds a reserved word (list below) |
| 8 | `multi_question` | the classified fields hold `multi_select: true`, or the quality list holds `multi_question` |
| 9 | `repeat` | another `decided` line of the same ask id with another attempt has route `answer`, or another ask of the same worktree with the same normalised question has one; the line of this run's own pipeline, config and attempt never counts |
| 10 | `no_result` | the run folder holds no readable `result.json` |
| 11 | `not_ready` | the result's `state` is not `READY` |
| 12 | `unknown_config` | the result's `config` is not the `config` of the `request.json` it was built for |
| 13 | `not_verified` | the result says `verified: false` (a quick run checks no evidence); a result with no `verified` field (a `v0` result) is not affected |
| 14 | `row_failed` | the decision row's `status` is `failed` or `BLOCKED` |
| 15 | `no_pick` | `pick_option_id` is null or not one of the request's option ids |
| 16 | `confidence_low` | `confidence_level` is not `high`; a missing level counts as low |
| 17 | `disagrees` | the asker's `Recommend:` label is not `none` and differs from Decide's pick label (case-insensitive), unless both Decide's confidence and the worker's confidence are `high` |
| 18 | `no_terminal` | the worker's terminal is released, so no answer can reach it |
| 19 | `shadow_phase` | every check above passed but `--live` was not given |

`asks decide build` refuses with no Decide run and no draft, for these tokens only, tried in this order:

| Token | Meaning |
|---|---|
| `unmatched` | no ask has that ask id |
| `not_open` | the ask is answered or withdrawn |
| `already_decided` | the ask id already has a `decided` line of the same pipeline (depth) |
| `no_category` | the ask has no `classified` annotation (the old backlog never reaches Decide) |
| `bad_quality` | a hard-fail quality id or `unparsed` |
| `multi_question` | `multi_select` is true or the quality list holds `multi_question` |
| `fewer_than_two_options` | the ask has fewer than two options; a question of fact is answered through `reply-text --kind fact` instead |
| `no_worktree` | the ledger row names no worker checkout, so the files of the question could only be read in some other checkout |
| `worktree_gone` | the checkout the row names is not listed by `git worktree list`, is listed more than once, or is no longer on disk (a retired worktree read from its mirror); Decide is not run and never reads another checkout |

The reserved words of `reserved_action`, matched case-insensitively with each word of an entry taken as a word stem (a text word that starts with it matches, so `merg` matches merge, merging and merged): `ruling`, `plan approval`, `approv the plan`, `plan hash`, `grant`, `permiss`, `merg`, `push`, `publish`, `releas`, `delet`, `forc`, `paid run`, `instal`, `clos the issue`, `deploy`, `drop`, `upload`, `revert`, `reset`, `send`, `pay`, `subscrib`, `remov`, `eras`, `overwrit`, `truncat`, `wipe`, `purg`, `purchas`, `rotat`, `revok`, `secret`, `credential`, `password`, `migrat`, `rollback`, `roll back`, `restor`, `disabl`, `sent`, `paid`. The last two are the irregular past forms that the stems `send` and `pay` cannot reach. The matched entry is printed so the list can be tuned; no hit rate is claimed. A word list cannot catch every phrasing, so it is a second net behind the category rule, not proof of safety.

The ask block has no confidence field for the asker's `Recommend:` line, so the worker side of a disagreement is never high until the ask format carries a confidence, and every disagreement escalates. The coordinator shows every relay to the person first. One screen question may get a Decide answer: that of a worker `route` proved is this coordinator's own. Every other screen question, a Ruling, a grant row, a plan approval, a permission prompt and every outward action are never answered by Decide.

## Examples

Each line is a standalone example, not one consistent history. The hashes and short codes are real: `payload_hash` was computed with `superclaude.cli.asks.store.payload_hash` over each example's kind, question and options, and each code is `q-` plus the first 6 hexadecimal characters of the SHA-256 of its ask id. The example asks are:

| Ask | `ask_id` | `code` | `payload_hash` |
|---|---|---|---|
| marker ask 1 | `ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0` | `q-ff6c8d` | `51ebd1cfba8d2ba0174b71483bae04900cb845ba6af55f628c2fed16f0658ffd` |
| selection ask 2 | `ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC` | `q-64835c` | `6e38f83b7bb7784ed76e2e3eed8bc0747a61e6ed046581011278a57f8ed3ad46` |
| marker ask 3 | `ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0` | `q-045c5a` | `5b3dc59c880234758e5b459199fce8bfc79b8666ec82120309f42c27c254d882` |
| marker ask 4 | `ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1` | `q-3ed68e` | `60679489f28e03f6e11c7183bd15a956de68f505a18639842f6594f44ec52bde` |

The shape of a successful selection result is not yet captured from a live transcript. The selection examples show only the ledger lines, and the `words` of the `selection_not_answered` example is an illustrative result text, not a captured one. The two candidates of the `ambiguous_code` example do not really share a code; the test fixture that exercises this flag forces the collision.

One example per event, including `corrected`:

```jsonl
{"v":1,"event":"asked","event_id":"asked:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:10:05Z","by":"engine:asks","code":"q-ff6c8d","worktree":"issue-989","session":"6f1c2d40","run":null,"dispatch":null,"kind":"marker","question":"Approve the plan at .dev/tasks/to-do/x/x.md?","options":[],"payload_hash":"51ebd1cfba8d2ba0174b71483bae04900cb845ba6af55f628c2fed16f0658ffd","asked_at":"2026-12-17T19:06:41Z"}
{"v":1,"event":"asked","event_id":"asked:ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC","ask_id":"ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC","at":"2026-12-17T19:10:05Z","by":"engine:asks","code":"q-64835c","worktree":"issue-989","session":"6f1c2d40","run":null,"dispatch":null,"kind":"selection","question":"Which branch should the fix target?","options":[{"label":"integration","description":"the testing branch"},{"label":"master","description":"the production branch"}],"payload_hash":"6e38f83b7bb7784ed76e2e3eed8bc0747a61e6ed046581011278a57f8ed3ad46","asked_at":"2026-12-17T19:07:30Z"}
{"v":1,"event":"answered","event_id":"answered:ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC:tu:toolu_01Hk8vQm2xYzA3bC","ask_id":"ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC","at":"2026-12-17T19:10:05Z","by":"engine:asks","answer":"integration","channel":"selection","evidence_at":"2026-12-17T19:08:02Z","match":"tool_result","payload_hash":"6e38f83b7bb7784ed76e2e3eed8bc0747a61e6ed046581011278a57f8ed3ad46","evidence":{"tool_use_id":"toolu_01Hk8vQm2xYzA3bC","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"},"selected_options":[0]}
{"v":1,"event":"answered","event_id":"answered:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:21:03Z","by":"coordinator:COORD-IronClaude","answer":"approved","channel":"chat","evidence_at":"2026-12-17T19:20:41Z","match":"bound_code","payload_hash":"51ebd1cfba8d2ba0174b71483bae04900cb845ba6af55f628c2fed16f0658ffd","evidence":{"record_uuid":"d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
{"v":1,"event":"answered","event_id":"answered:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:e1f2a3b4-c5d6-4e7f-8a9b-0c1d2e3f4a5b","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","at":"2026-12-17T20:05:30Z","by":"coordinator:COORD-IronClaude","answer":"approved","channel":"chat","evidence_at":"2026-12-17T20:05:12Z","match":"bound_code","payload_hash":"5b3dc59c880234758e5b459199fce8bfc79b8666ec82120309f42c27c254d882","evidence":{"record_uuid":"e1f2a3b4-c5d6-4e7f-8a9b-0c1d2e3f4a5b","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"},"shared_span":true}
{"v":1,"event":"withdrawn","event_id":"withdrawn:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1:f0e1d2c3-b4a5-4968-8776-5a4b3c2d1e0f","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1","at":"2026-12-17T20:30:22Z","by":"coordinator:COORD-IronClaude","answer":"drop it, not needed now","channel":"chat","evidence_at":"2026-12-17T20:30:00Z","match":"bound_code","payload_hash":"60679489f28e03f6e11c7183bd15a956de68f505a18639842f6594f44ec52bde","evidence":{"record_uuid":"f0e1d2c3-b4a5-4968-8776-5a4b3c2d1e0f","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"},"reason":"q-3ed68e: drop it, not needed now"}
{"v":1,"event":"corrected","event_id":"corrected:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:a9b8c7d6-e5f4-4a3b-9c2d-1e0f9a8b7c6d","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","at":"2026-12-17T20:40:19Z","by":"coordinator:COORD-IronClaude","corrects":"answered:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:e1f2a3b4-c5d6-4e7f-8a9b-0c1d2e3f4a5b","status":"answered","answer":"no, keep the branch","channel":"chat","match":"bound_code","evidence_at":"2026-12-17T20:40:00Z","payload_hash":"5b3dc59c880234758e5b459199fce8bfc79b8666ec82120309f42c27c254d882","evidence":{"record_uuid":"a9b8c7d6-e5f4-4a3b-9c2d-1e0f9a8b7c6d","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
{"v":1,"event":"classified","event_id":"classified:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:example-only/1","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:12:00Z","by":"engine:asks","category":"plan-approval","complexity":"small","taxonomy_version":"example-only/1"}
{"v":1,"event":"decided","event_id":"decided:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:quick:q1:a1","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:12:30Z","by":"decide:q1","pipeline":"quick","config":"q1","attempt":"a1","answer":"approve","status":"succeeded","tokens":18234,"seconds":95.2,"result_ref":null}
{"v":1,"event":"human_option","event_id":"human_option:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:22:00Z","by":"decide:shadow","option":"o1"}
{"v":1,"event":"repaired","event_id":"repaired:issue-989.jsonl:2026-12-17T21:15:00Z","ask_id":null,"at":"2026-12-17T21:15:00Z","by":"repair","source":"issue-989.jsonl","evidence_copy":"/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/decisions/issue-989.jsonl.evidence-2026-12-17T21:15:00Z","valid_bytes":40960}
{"v":1,"event":"source_retired","event_id":"source_retired:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:issue-989.jsonl","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-18T09:00:00Z","by":"retire","source":"issue-989.jsonl","retired_at":"2026-12-18T09:00:00Z"}
```

One example per written flag reason, including `torn_tail`:

```jsonl
{"v":1,"event":"flagged","event_id":"flagged:ambiguous_reply:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:b2c3d4e5-f6a7-4b8c-9d0e-1f2a3b4c5d6e","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","at":"2026-12-17T20:10:05Z","by":"engine:asks","reason":"ambiguous_reply","candidates":["ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1"],"words":"go with the second one","evidence":{"record_uuid":"b2c3d4e5-f6a7-4b8c-9d0e-1f2a3b4c5d6e","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:unverified_source:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:c3d4e5f6-a7b8-4c9d-8e0f-1a2b3c4d5e6f","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:15:05Z","by":"engine:asks","reason":"unverified_source","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":"yes, approve it","evidence":{"record_uuid":"c3d4e5f6-a7b8-4c9d-8e0f-1a2b3c4d5e6f","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:hash_mismatch:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:21:03Z","by":"coordinator:COORD-IronClaude","reason":"hash_mismatch","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":"approved","evidence":{"record_uuid":"d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:selection_not_answered:ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC:tu:toolu_01Hk8vQm2xYzA3bC","ask_id":"ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC","at":"2026-12-17T19:10:05Z","by":"engine:asks","reason":"selection_not_answered","candidates":["ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC"],"words":"The user declined to answer.","evidence":{"tool_use_id":"toolu_01Hk8vQm2xYzA3bC","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:machine_record:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:e5f6a7b8-c9d0-4e1f-8a2b-3c4d5e6f7a8b","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:15:05Z","by":"engine:asks","reason":"machine_record","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":"[ASK-RELAY] ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0\nq-ff6c8d\n\nApprove the plan at .dev/tasks/to-do/x/x.md?","evidence":{"record_uuid":"e5f6a7b8-c9d0-4e1f-8a2b-3c4d5e6f7a8b","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:context_request:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:f6a7b8c9-d0e1-4f2a-8b3c-4d5e6f7a8b9c","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:18:44Z","by":"coordinator:COORD-IronClaude","reason":"context_request","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":"q-ff6c8d: which plan?","evidence":{"record_uuid":"f6a7b8c9-d0e1-4f2a-8b3c-4d5e6f7a8b9c","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:unresolved_worktree:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:10:05Z","by":"engine:asks","reason":"unresolved_worktree","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":null,"evidence":{"record_uuid":"9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
{"v":1,"event":"flagged","event_id":"flagged:torn_tail:issue-989.jsonl:40960","ask_id":null,"at":"2026-12-17T21:02:11Z","by":"engine:asks","reason":"torn_tail","candidates":[],"words":null,"evidence":null,"offset":40960}
{"v":1,"event":"flagged","event_id":"flagged:event_conflict:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:25:10Z","by":"coordinator:COORD-IronClaude","reason":"event_conflict","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":null,"evidence":null,"refused":{"v":1,"event":"answered","event_id":"answered:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:25:10Z","by":"coordinator:COORD-IronClaude","answer":"approved with changes","channel":"chat","evidence_at":"2026-12-17T19:20:41Z","match":"bound_code","payload_hash":"51ebd1cfba8d2ba0174b71483bae04900cb845ba6af55f628c2fed16f0658ffd","evidence":{"record_uuid":"d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}}
{"v":1,"event":"flagged","event_id":"flagged:payload_conflict:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:258d6e25fed6e2374ac3632de73c9108e464be2424039c622a8562c3dfbe8a1c","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:15:05Z","by":"engine:asks","reason":"payload_conflict","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":null,"evidence":null,"refused":{"v":1,"event":"asked","event_id":"asked:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:15:05Z","by":"engine:asks","code":"q-ff6c8d","worktree":"issue-989","session":"6f1c2d40","run":null,"dispatch":null,"kind":"marker","question":"Approve the revised plan at .dev/tasks/to-do/x/x.md?","options":[],"payload_hash":"258d6e25fed6e2374ac3632de73c9108e464be2424039c622a8562c3dfbe8a1c","asked_at":"2026-12-17T19:06:41Z"}}
{"v":1,"event":"flagged","event_id":"flagged:ambiguous_code:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:0a1b2c3d-4e5f-4a6b-8c7d-9e0f1a2b3c4d","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","at":"2026-12-17T20:12:40Z","by":"coordinator:COORD-IronClaude","reason":"ambiguous_code","candidates":["ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1"],"words":"q-045c5a: yes","evidence":{"record_uuid":"0a1b2c3d-4e5f-4a6b-8c7d-9e0f1a2b3c4d","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
```
