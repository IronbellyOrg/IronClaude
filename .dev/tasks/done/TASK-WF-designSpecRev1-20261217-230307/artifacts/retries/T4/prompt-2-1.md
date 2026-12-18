0ab185b70c03b9a84da94b016e944f7207d6759a
Review one task for spec compliance.

Task brief: ## Task 4: Write the format reference document and the example-records test

Depends on: Task 1

Create `docs/reference/decision-ledger.md`: the record format reference (envelope, events, flag reasons, event ids, versioning) with the example records of requirements section 5.6 in fenced `jsonl` blocks, one complete valid single-line example per event type including `corrected`, `flagged` and `torn_tail`. Create `tests/asks/test_spec_examples.py`, which parses every JSON line inside the `jsonl` blocks of that document, validates it with `validate_line` from `decision_record.py`, recomputes every `asked` line's `payload_hash` (as `store.payload_hash` at `src/superclaude/cli/asks/store.py:63`) and `code`, recomputes every line's `event_id`, and fails on an ellipsis or a placeholder hash value. The document is the durable home of the examples (design section 13, decision D-3).

Covers: REQ-989001

Acceptance criteria:
- `uv run pytest tests/asks/test_spec_examples.py -v` passes and fails when an example line is edited to contain `...` or a wrong hash.
- Every event name of the closed and the open set has at least one example in `docs/reference/decision-ledger.md`, and the document states that the sources hold question text and owner answers verbatim and are private (modes 0600 and 0700).
- `make lint` accepts the new document (markdown lint rules of the repository).
- Package gate (package 1, Tasks 1 to 4): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

AC ids (source order): T4.AC1; T4.AC2; T4.AC3; T4.AC4
T4.AC1 = `uv run pytest tests/asks/test_spec_examples.py -v` passes and fails when an example line is edited to contain `...` or a wrong hash.
T4.AC2 = Every event name of the closed and the open set has at least one example in `docs/reference/decision-ledger.md`, and the document states that the sources hold question text and owner answers verbatim and are private (modes 0600 and 0700).
T4.AC3 = `make lint` accepts the new document (markdown lint rules of the repository).
T4.AC4 = Package gate (package 1, Tasks 1 to 4): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 0ab185b70c03b9a84da94b016e944f7207d6759a
Diff against the start snapshot: diff --git a/docs/reference/decision-ledger.md b/docs/reference/decision-ledger.md
new file mode 100644
index 000000000..2da98db51
--- /dev/null
+++ b/docs/reference/decision-ledger.md
@@ -0,0 +1,136 @@
+# Decision ledger record format
+
+This page defines the record format (version 1) of the outstanding-decision ledger: the append-only files that keep the owner's unresolved questions and, separately, the owner's verbatim answers. The code that reads and writes the format is in `src/superclaude/cli/asks/decision_record.py` and `src/superclaude/cli/asks/decision_store.py`. The example records at the end of this page are parsed and checked by `tests/asks/test_spec_examples.py`, so an example that stops being true fails a test.
+
+## Privacy
+
+The sources hold question text and owner answers verbatim: the words are stored exactly as written, with no redaction. They are therefore private. Every source and mirror file is created with mode 0600 and every folder that holds them with mode 0700, and a writer refuses a symbolic link as a source. Display code cleans the text before it is shown; the file never does.
+
+## Files
+
+- A source file, `<worktree root>/.dev/decisions/<worktree-name>.jsonl`, holds the events of one worktree.
+- The Coordinator source, `<Coordinator root>/.dev/decisions/Coordinator.jsonl`, holds the events written by the coordinator and the events of asks that match no registered worktree.
+- A mirror, `<Coordinator root>/.dev/decisions/<worktree-name>.jsonl`, is a byte copy of a worktree source.
+- `decisions.lock` beside the files serializes the writers of one folder.
+
+Files only ever grow: an existing byte is never rewritten. One JSON object is one line, encoded as UTF-8 and ended by LF. Times are UTC, `YYYY-MM-DDTHH:MM:SSZ`. Hash fields hold 64 lowercase hexadecimal characters. A line is at most 262144 bytes without its LF, a source at most 67108864 bytes and a decisions folder at most 268435456 bytes. There is no header block: the `v` key on each line is the whole version marker.
+
+## Envelope
+
+Every line carries these six keys and no others at the envelope level. The fields of each event are flat beside them, with no nested `data` object.
+
+| Key | Type | Meaning |
+|---|---|---|
+| `v` | integer, always 1 | The record format version |
+| `event` | string | The event name |
+| `event_id` | string | The deterministic id built by the patterns below |
+| `ask_id` | string, or null | The detector's ask id. It is null only on `repaired` lines and on `flagged` lines with reason `torn_tail`, because those concern a file rather than one ask |
+| `at` | string, UTC time | When the line was written |
+| `by` | string | The writer: `engine:asks`, `coordinator:<name>`, `dashboard:<login>` (reserved, refused in version 1), `decide:<config>`, `retire` or `repair` |
+
+## Events
+
+Status events are a closed set: `asked`, `answered`, `withdrawn` and `corrected`. Adding or changing one bumps `v` and needs a fold change plus a test.
+
+Annotations are an open set: `flagged`, `classified`, `decided`, `repaired` and `source_retired`. They never change status. An unknown event name is kept and ignored by the fold.
+
+In the tables below "optional" means the key may be absent. Every other listed key is required, and is null only where the type says so.
+
+| Event | Fields after the envelope |
+|---|---|
+| `asked` | `code` (string, the short code); `worktree` (string or null); `session` (string); `run` (string or null); `dispatch` (string or null); `kind` (one of `marker`, `selection`, `dispatch`; `file` is reserved); `question` (string, verbatim); `options` (ordered list of objects with `label` and `description`, verbatim); `payload_hash` (string, the hash that `store.payload_hash` gives for the kind, question and options); `asked_at` (string or null, the time of the ask record, never the scan time) |
+| `answered` | `answer` (string, the verbatim bound span or the selected labels); `channel` (one of `selection` or `chat`; `worker_session`, `relay` and `dashboard` are reserved and refused in version 1); `evidence_at` (string or null); `match` (one of `tool_result`, `bound_code`, `named_by_cli`, `confirmed`); `payload_hash` (string, equal to the `asked` value); `evidence` (an object with `record_uuid` or `tool_use_id`, plus `transcript`); optional `selected_options` (list of zero-based option indexes); optional `shared_span` (true when one span answered several codes) |
+| `withdrawn` | The `answered` fields, except that `channel` is always `chat` and `match` is never `tool_result`, plus `reason` (string, the owner's verbatim record text) |
+| `corrected` | `corrects` (string, the `event_id` being corrected); `status` (one of `open`, `answered`, `withdrawn`); `answer` (string or null, the owner's verbatim words); `channel` (always `chat`); `match` (one of `bound_code`, `named_by_cli`); `evidence_at`; `payload_hash`; `evidence` |
+| `flagged` | `reason` (see the flag reasons below); `candidates` (list of ask ids, may be empty); `words` (string or null, verbatim text); `evidence` (object or null); optional `offset` (integer byte offset, required for `torn_tail`); optional `refused` (object, the refused event body, for `event_conflict` and `payload_conflict`) |
+| `classified` | `category`, `complexity` and `taxonomy_version` (strings). It changes neither the question text nor who may close an ask. Version 1 writes none; the example is labelled example-only |
+| `decided` | `pipeline` (one of `quick`, `standard`, `deep`); `config`; `attempt`; `answer` (string or null); optional `status` (one of `succeeded`, `failed`, `cancelled`, `timed_out`); `tokens` (integer or null); `seconds` (number or null); `result_ref` (string or null). The fields are provisional until issue 917 merges, and a missing value is null, never zero |
+| `repaired` | `source` (the source file name); `evidence_copy` (the path of the preserved original); `valid_bytes` (the length of the validated prefix that was kept) |
+| `source_retired` | `source` (the source file name); `retired_at` (UTC time of the retire step) |
+
+Unknown keys are accepted, kept by every copy and ignored by the fold.
+
+## Flag reasons
+
+Each written flag reason is a `flagged` line.
+
+| Reason | Meaning |
+|---|---|
+| `ambiguous_reply` | A reply had more than one candidate and no bound code. Nothing writes it in version 1 |
+| `unverified_source` | Worker-session free text that might answer the candidates; it closes nothing |
+| `hash_mismatch` | The answer points at a `payload_hash` that differs from the `asked` value |
+| `selection_not_answered` | A selection result that is an error, a rejection or an interrupt, or names no listed label |
+| `machine_record` | A cited record refused because it starts with or contains a machine marker |
+| `context_request` | A bound span that is empty, a nudge, or ends with a question mark |
+| `unresolved_worktree` | No registered worktree resolves for the ask, so its events go to `Coordinator.jsonl` |
+| `torn_tail` | The source did not end with LF; `offset` names the byte offset of the torn fragment |
+| `event_conflict` | The same `event_id` came with a different body; `refused` holds the refused body |
+| `payload_conflict` | A changed `payload_hash` under an ask id that already has `asked`; `refused` holds the refused `asked` body |
+| `ambiguous_code` | A code that matches two open asks |
+
+## Event ids
+
+The `event_id` is built from the parts below and never from an observation time, so a repeated scan, a mirror copy or a retry produces the same id and writes no second line.
+
+| Event | Pattern |
+|---|---|
+| `asked` | `asked:<ask_id>` |
+| `answered` | `answered:<ask_id>:<evidence ref>`, where the evidence ref is the cited record uuid, or `tu:<tool use id>` for a selection result |
+| `withdrawn` | `withdrawn:<ask_id>:<record uuid>` |
+| `corrected` | `corrected:<ask_id>:<record uuid>` |
+| `flagged` | `flagged:<reason>:<ask_id>:<evidence ref or byte offset>`; when `ask_id` is null the source file name stands in its place; for `payload_conflict` the last part is the refused `payload_hash` |
+| `classified` | `classified:<ask_id>:<taxonomy_version>` |
+| `decided` | `decided:<ask_id>:<pipeline>:<config>:<attempt>` |
+| `repaired` | `repaired:<source name>:<UTC time>` |
+| `source_retired` | `source_retired:<ask_id>:<source name>` |
+
+Under the lock the writer looks for the `event_id` in the file. The same id with the same body, ignoring `at`, writes nothing. The same id with a different body is refused and recorded as `flagged event_conflict`; for an `asked` event it is recorded as `flagged payload_conflict`, because a changed question under one ask id is a conflict and never an overwrite.
+
+## Versioning
+
+A reader handles `v` up to the highest it knows. A line with a higher `v` is not valid: it is skipped and counted as a `newer_version` problem, it makes the view incomplete, and writers refuse to append to a source that holds one. Adding an annotation event or an optional key does not bump `v`. Adding or changing a status event, or changing the meaning of a key, does.
+
+## Examples
+
+Each line is a standalone example, not one consistent history. The hashes and short codes are real: `payload_hash` was computed with `superclaude.cli.asks.store.payload_hash` over each example's kind, question and options, and each code is `q-` plus the first 6 hexadecimal characters of the SHA-256 of its ask id. The example asks are:
+
+| Ask | `ask_id` | `code` | `payload_hash` |
+|---|---|---|---|
+| marker ask 1 | `ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0` | `q-ff6c8d` | `51ebd1cfba8d2ba0174b71483bae04900cb845ba6af55f628c2fed16f0658ffd` |
+| selection ask 2 | `ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC` | `q-64835c` | `6e38f83b7bb7784ed76e2e3eed8bc0747a61e6ed046581011278a57f8ed3ad46` |
+| marker ask 3 | `ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0` | `q-045c5a` | `5b3dc59c880234758e5b459199fce8bfc79b8666ec82120309f42c27c254d882` |
+| marker ask 4 | `ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1` | `q-3ed68e` | `60679489f28e03f6e11c7183bd15a956de68f505a18639842f6594f44ec52bde` |
+
+The shape of a successful selection result is not yet captured from a live transcript. The selection examples show only the ledger lines, and the `words` of the `selection_not_answered` example is an illustrative result text, not a captured one. The two candidates of the `ambiguous_code` example do not really share a code; the test fixture that exercises this flag forces the collision.
+
+One example per event, including `corrected`:
+
+```jsonl
+{"v":1,"event":"asked","event_id":"asked:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:10:05Z","by":"engine:asks","code":"q-ff6c8d","worktree":"issue-989","session":"6f1c2d40","run":null,"dispatch":null,"kind":"marker","question":"Approve the plan at .dev/tasks/to-do/x/x.md?","options":[],"payload_hash":"51ebd1cfba8d2ba0174b71483bae04900cb845ba6af55f628c2fed16f0658ffd","asked_at":"2026-12-17T19:06:41Z"}
+{"v":1,"event":"asked","event_id":"asked:ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC","ask_id":"ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC","at":"2026-12-17T19:10:05Z","by":"engine:asks","code":"q-64835c","worktree":"issue-989","session":"6f1c2d40","run":null,"dispatch":null,"kind":"selection","question":"Which branch should the fix target?","options":[{"label":"integration","description":"the testing branch"},{"label":"master","description":"the production branch"}],"payload_hash":"6e38f83b7bb7784ed76e2e3eed8bc0747a61e6ed046581011278a57f8ed3ad46","asked_at":"2026-12-17T19:07:30Z"}
+{"v":1,"event":"answered","event_id":"answered:ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC:tu:toolu_01Hk8vQm2xYzA3bC","ask_id":"ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC","at":"2026-12-17T19:10:05Z","by":"engine:asks","answer":"integration","channel":"selection","evidence_at":"2026-12-17T19:08:02Z","match":"tool_result","payload_hash":"6e38f83b7bb7784ed76e2e3eed8bc0747a61e6ed046581011278a57f8ed3ad46","evidence":{"tool_use_id":"toolu_01Hk8vQm2xYzA3bC","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"},"selected_options":[0]}
+{"v":1,"event":"answered","event_id":"answered:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:21:03Z","by":"coordinator:COORD-IronClaude","answer":"approved","channel":"chat","evidence_at":"2026-12-17T19:20:41Z","match":"bound_code","payload_hash":"51ebd1cfba8d2ba0174b71483bae04900cb845ba6af55f628c2fed16f0658ffd","evidence":{"record_uuid":"d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
+{"v":1,"event":"answered","event_id":"answered:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:e1f2a3b4-c5d6-4e7f-8a9b-0c1d2e3f4a5b","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","at":"2026-12-17T20:05:30Z","by":"coordinator:COORD-IronClaude","answer":"approved","channel":"chat","evidence_at":"2026-12-17T20:05:12Z","match":"bound_code","payload_hash":"5b3dc59c880234758e5b459199fce8bfc79b8666ec82120309f42c27c254d882","evidence":{"record_uuid":"e1f2a3b4-c5d6-4e7f-8a9b-0c1d2e3f4a5b","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"},"shared_span":true}
+{"v":1,"event":"withdrawn","event_id":"withdrawn:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1:f0e1d2c3-b4a5-4968-8776-5a4b3c2d1e0f","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1","at":"2026-12-17T20:30:22Z","by":"coordinator:COORD-IronClaude","answer":"drop it, not needed now","channel":"chat","evidence_at":"2026-12-17T20:30:00Z","match":"bound_code","payload_hash":"60679489f28e03f6e11c7183bd15a956de68f505a18639842f6594f44ec52bde","evidence":{"record_uuid":"f0e1d2c3-b4a5-4968-8776-5a4b3c2d1e0f","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"},"reason":"q-3ed68e: drop it, not needed now"}
+{"v":1,"event":"corrected","event_id":"corrected:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:a9b8c7d6-e5f4-4a3b-9c2d-1e0f9a8b7c6d","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","at":"2026-12-17T20:40:19Z","by":"coordinator:COORD-IronClaude","corrects":"answered:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:e1f2a3b4-c5d6-4e7f-8a9b-0c1d2e3f4a5b","status":"answered","answer":"no, keep the branch","channel":"chat","match":"bound_code","evidence_at":"2026-12-17T20:40:00Z","payload_hash":"5b3dc59c880234758e5b459199fce8bfc79b8666ec82120309f42c27c254d882","evidence":{"record_uuid":"a9b8c7d6-e5f4-4a3b-9c2d-1e0f9a8b7c6d","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
+{"v":1,"event":"classified","event_id":"classified:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:example-only/1","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:12:00Z","by":"engine:asks","category":"plan-approval","complexity":"small","taxonomy_version":"example-only/1"}
+{"v":1,"event":"decided","event_id":"decided:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:quick:q1:a1","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:12:30Z","by":"decide:q1","pipeline":"quick","config":"q1","attempt":"a1","answer":"approve","status":"succeeded","tokens":18234,"seconds":95.2,"result_ref":null}
+{"v":1,"event":"repaired","event_id":"repaired:issue-989.jsonl:2026-12-17T21:15:00Z","ask_id":null,"at":"2026-12-17T21:15:00Z","by":"repair","source":"issue-989.jsonl","evidence_copy":"/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/decisions/issue-989.jsonl.evidence-2026-12-17T21:15:00Z","valid_bytes":40960}
+{"v":1,"event":"source_retired","event_id":"source_retired:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:issue-989.jsonl","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-18T09:00:00Z","by":"retire","source":"issue-989.jsonl","retired_at":"2026-12-18T09:00:00Z"}
+```
+
+One example per written flag reason, including `torn_tail`:
+
+```jsonl
+{"v":1,"event":"flagged","event_id":"flagged:ambiguous_reply:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:b2c3d4e5-f6a7-4b8c-9d0e-1f2a3b4c5d6e","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","at":"2026-12-17T20:10:05Z","by":"engine:asks","reason":"ambiguous_reply","candidates":["ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1"],"words":"go with the second one","evidence":{"record_uuid":"b2c3d4e5-f6a7-4b8c-9d0e-1f2a3b4c5d6e","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
+{"v":1,"event":"flagged","event_id":"flagged:unverified_source:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:c3d4e5f6-a7b8-4c9d-8e0f-1a2b3c4d5e6f","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:15:05Z","by":"engine:asks","reason":"unverified_source","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":"yes, approve it","evidence":{"record_uuid":"c3d4e5f6-a7b8-4c9d-8e0f-1a2b3c4d5e6f","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
+{"v":1,"event":"flagged","event_id":"flagged:hash_mismatch:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:21:03Z","by":"coordinator:COORD-IronClaude","reason":"hash_mismatch","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":"approved","evidence":{"record_uuid":"d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
+{"v":1,"event":"flagged","event_id":"flagged:selection_not_answered:ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC:tu:toolu_01Hk8vQm2xYzA3bC","ask_id":"ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC","at":"2026-12-17T19:10:05Z","by":"engine:asks","reason":"selection_not_answered","candidates":["ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC"],"words":"The user declined to answer.","evidence":{"tool_use_id":"toolu_01Hk8vQm2xYzA3bC","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
+{"v":1,"event":"flagged","event_id":"flagged:machine_record:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:e5f6a7b8-c9d0-4e1f-8a2b-3c4d5e6f7a8b","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:15:05Z","by":"engine:asks","reason":"machine_record","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":"[ASK-RELAY] ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0\nq-ff6c8d\n\nApprove the plan at .dev/tasks/to-do/x/x.md?","evidence":{"record_uuid":"e5f6a7b8-c9d0-4e1f-8a2b-3c4d5e6f7a8b","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
+{"v":1,"event":"flagged","event_id":"flagged:context_request:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:f6a7b8c9-d0e1-4f2a-8b3c-4d5e6f7a8b9c","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:18:44Z","by":"coordinator:COORD-IronClaude","reason":"context_request","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":"q-ff6c8d: which plan?","evidence":{"record_uuid":"f6a7b8c9-d0e1-4f2a-8b3c-4d5e6f7a8b9c","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
+{"v":1,"event":"flagged","event_id":"flagged:unresolved_worktree:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:10:05Z","by":"engine:asks","reason":"unresolved_worktree","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":null,"evidence":{"record_uuid":"9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-989/6f1c2d40.jsonl"}}
+{"v":1,"event":"flagged","event_id":"flagged:torn_tail:issue-989.jsonl:40960","ask_id":null,"at":"2026-12-17T21:02:11Z","by":"engine:asks","reason":"torn_tail","candidates":[],"words":null,"evidence":null,"offset":40960}
+{"v":1,"event":"flagged","event_id":"flagged:event_conflict:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:25:10Z","by":"coordinator:COORD-IronClaude","reason":"event_conflict","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":null,"evidence":null,"refused":{"v":1,"event":"answered","event_id":"answered:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:25:10Z","by":"coordinator:COORD-IronClaude","answer":"approved with changes","channel":"chat","evidence_at":"2026-12-17T19:20:41Z","match":"bound_code","payload_hash":"51ebd1cfba8d2ba0174b71483bae04900cb845ba6af55f628c2fed16f0658ffd","evidence":{"record_uuid":"d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}}
+{"v":1,"event":"flagged","event_id":"flagged:payload_conflict:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0:258d6e25fed6e2374ac3632de73c9108e464be2424039c622a8562c3dfbe8a1c","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:15:05Z","by":"engine:asks","reason":"payload_conflict","candidates":["ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"],"words":null,"evidence":null,"refused":{"v":1,"event":"asked","event_id":"asked:ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","ask_id":"ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0","at":"2026-12-17T19:15:05Z","by":"engine:asks","code":"q-ff6c8d","worktree":"issue-989","session":"6f1c2d40","run":null,"dispatch":null,"kind":"marker","question":"Approve the revised plan at .dev/tasks/to-do/x/x.md?","options":[],"payload_hash":"258d6e25fed6e2374ac3632de73c9108e464be2424039c622a8562c3dfbe8a1c","asked_at":"2026-12-17T19:06:41Z"}}
+{"v":1,"event":"flagged","event_id":"flagged:ambiguous_code:ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0:0a1b2c3d-4e5f-4a6b-8c7d-9e0f1a2b3c4d","ask_id":"ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","at":"2026-12-17T20:12:40Z","by":"coordinator:COORD-IronClaude","reason":"ambiguous_code","candidates":["ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#0","ask1:6f1c2d40:rec:c7d8e9f0-1a2b-4c3d-8e4f-5a6b7c8d9e01#1"],"words":"q-045c5a: yes","evidence":{"record_uuid":"0a1b2c3d-4e5f-4a6b-8c7d-9e0f1a2b3c4d","transcript":"/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/0b7e3a91.jsonl"}}
+```
diff --git a/tests/asks/test_spec_examples.py b/tests/asks/test_spec_examples.py
new file mode 100644
index 000000000..99c733291
--- /dev/null
+++ b/tests/asks/test_spec_examples.py
@@ -0,0 +1,275 @@
+"""The example records of docs/reference/decision-ledger.md are real, valid lines (issue 989).
+
+Every JSON line inside a ``jsonl`` block of the document is parsed, validated with
+``validate_line``, and has its ``payload_hash``, ``code`` and ``event_id`` recomputed. A line
+with an ellipsis or a placeholder hash fails. The document is the durable home of the examples
+(design section 13, decision D-3).
+"""
+
+from __future__ import annotations
+
+import hashlib
+import json
+import re
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.asks import decision_record as rec
+from superclaude.cli.asks.decision_record import (
+    Problem,
+    build_event_id,
+    evidence_ref,
+    validate_line,
+)
+from superclaude.cli.asks.store import payload_hash
+
+DOC = Path(__file__).resolve().parents[2] / "docs" / "reference" / "decision-ledger.md"
+ELLIPSES = ("...", "\u2026")
+
+
+def jsonl_lines(text: str) -> list[tuple[int, str]]:
+    """(line number, text) of every non-blank line inside a fenced ``jsonl`` block."""
+    found: list[tuple[int, str]] = []
+    inside = False
+    for number, line in enumerate(text.splitlines(), start=1):
+        stripped = line.strip()
+        if not inside:
+            inside = stripped == "```jsonl"
+        elif stripped.startswith("```"):
+            inside = False
+        elif stripped:
+            found.append((number, line))
+    return found
+
+
+def expected_code(ask_id: str) -> str:
+    return "q-" + hashlib.sha256(ask_id.encode("utf-8")).hexdigest()[:6]
+
+
+ASK_ROW = re.compile(
+    r"^\|[^|]*\|\s*`(?P<ask_id>[^`]+)`\s*\|\s*`(?P<code>q-[0-9a-f]+)`\s*\|"
+    r"\s*`(?P<hash>[0-9a-f]{64})`\s*\|\s*$"
+)
+
+
+def ask_table(text: str) -> dict[str, tuple[str, str]]:
+    """ask_id -> (code, payload_hash) of the example asks table of the document."""
+    rows = (ASK_ROW.match(line) for line in text.splitlines())
+    return {m["ask_id"]: (m["code"], m["hash"]) for m in rows if m}
+
+
+ASK_TABLE = ask_table(DOC.read_text(encoding="utf-8")) if DOC.exists() else {}
+
+
+def expected_event_id(ev: dict) -> str | None:
+    """The id the patterns of requirements section 5.5 give ``ev``; None for an unknown event."""
+    name, ask_id = ev["event"], ev["ask_id"]
+    if name == "asked":
+        return build_event_id(name, ask_id=ask_id)
+    if name == "answered":
+        return build_event_id(name, ask_id=ask_id, ref=evidence_ref(ev["evidence"]))
+    if name in ("withdrawn", "corrected"):
+        return build_event_id(
+            name, ask_id=ask_id, record_uuid=ev["evidence"]["record_uuid"]
+        )
+    if name == "flagged":
+        reason = ev["reason"]
+        if reason == "torn_tail":
+            ref = ev["offset"]
+        elif reason == "payload_conflict":
+            ref = ev["refused"]["payload_hash"]
+        elif ev["evidence"] is not None:
+            ref = evidence_ref(ev["evidence"])
+        else:  # event_conflict: the evidence is in the refused body
+            ref = evidence_ref(ev["refused"]["evidence"])
+        if ask_id is None:
+            # The line holds no source name; the id itself carries it as its third part.
+            source = ev["event_id"].split(":")[2]
+            return build_event_id(name, reason=reason, source=source, ref=ref)
+        return build_event_id(name, reason=reason, ask_id=ask_id, ref=ref)
+    if name == "classified":
+        return build_event_id(
+            name, ask_id=ask_id, taxonomy_version=ev["taxonomy_version"]
+        )
+    if name == "decided":
+        return build_event_id(
+            name,
+            ask_id=ask_id,
+            pipeline=ev["pipeline"],
+            config=ev["config"],
+            attempt=ev["attempt"],
+        )
+    if name == "repaired":
+        return build_event_id(name, source=ev["source"], time=ev["at"])
+    if name == "source_retired":
+        return build_event_id(name, ask_id=ask_id, source=ev["source"])
+    return None
+
+
+def check_event(ev: dict, label: str) -> list[str]:
+    """What is wrong with one event (a line, or the ``refused`` body inside a flag)."""
+    wrong: list[str] = []
+    expected = expected_event_id(ev)
+    if expected is not None and ev["event_id"] != expected:
+        wrong.append(f"{label}: event_id {ev['event_id']!r}, expected {expected!r}")
+    row = ASK_TABLE.get(ev["ask_id"])
+    # An ``asked`` body recomputes its own hash below (a refused ``asked`` body of a
+    # payload_conflict carries a different hash on purpose); every other event names its ask's hash.
+    if (
+        row is not None
+        and ev["event"] != "asked"
+        and "payload_hash" in ev
+        and ev["payload_hash"] != row[1]
+    ):
+        # every closing line and refused body names the hash of its ask (review F1.2)
+        wrong.append(
+            f"{label}: payload_hash differs from the hash of its ask in the table"
+        )
+    if ev["event"] == "asked":
+        body = {
+            "kind": ev["kind"],
+            "question": ev["question"],
+            "options": ev["options"],
+        }
+        if ev["payload_hash"] != payload_hash(body):
+            wrong.append(
+                f"{label}: payload_hash is not the hash of kind, question, options"
+            )
+        if ev["code"] != expected_code(ev["ask_id"]):
+            wrong.append(f"{label}: code is not q- plus 6 hex of the ask id hash")
+    return wrong
+
+
+def check_line(text: str) -> list[str]:
+    """Every reason one example line fails; empty when the line is a true example."""
+    if any(mark in text for mark in ELLIPSES):
+        return ["ellipsis in the line"]
+    checked = validate_line(text.encode("utf-8"))
+    if isinstance(checked, Problem):
+        return [f"validate_line: {checked.reason}"]
+    wrong = check_event(checked, "line")
+    refused = checked.get("refused")
+    if refused is not None:
+        inner = validate_line(json.dumps(refused).encode("utf-8"))
+        if isinstance(inner, Problem):
+            wrong.append(f"refused body: {inner.reason}")
+        else:
+            wrong += check_event(inner, "refused body")
+    return wrong
+
+
+EXAMPLES = jsonl_lines(DOC.read_text(encoding="utf-8")) if DOC.exists() else []
+
+
+def test_document_holds_examples() -> None:
+    assert DOC.exists(), f"missing {DOC}"
+    assert len(EXAMPLES) >= 9
+
+
+@pytest.mark.parametrize(
+    "number,text", EXAMPLES, ids=[f"line{number}" for number, _ in EXAMPLES]
+)
+def test_example_line_is_true(number: int, text: str) -> None:
+    assert check_line(text) == []
+
+
+def test_every_event_name_has_an_example() -> None:
+    names = {json.loads(text)["event"] for _, text in EXAMPLES}
+    assert names >= set(rec.STATUS_EVENTS) | set(rec.ANNOTATIONS)
+
+
+def test_every_written_flag_reason_has_an_example() -> None:
+    reasons = {
+        json.loads(text)["reason"]
+        for _, text in EXAMPLES
+        if json.loads(text)["event"] == "flagged"
+    }
+    assert reasons >= set(rec.FLAG_REASONS)
+
+
+def test_document_states_the_privacy_rule() -> None:
+    text = DOC.read_text(encoding="utf-8")
+    assert "verbatim" in text and "private" in text
+    assert "0600" in text and "0700" in text
+
+
+def first(name: str) -> str:
+    return next(t for _, t in EXAMPLES if json.loads(t)["event"] == name)
+
+
+def test_a_clean_example_passes_the_check() -> None:
+    assert check_line(first("asked")) == []
+
+
+@pytest.mark.parametrize("mark", ELLIPSES)
+def test_an_ellipsis_fails(mark: str) -> None:
+    line = first("asked").replace("Approve the plan", f"Approve {mark} the plan")
+    assert check_line(line) == ["ellipsis in the line"]
+
+
+def test_a_wrong_hash_fails() -> None:
+    event = json.loads(first("asked"))
+    event["payload_hash"] = "0" * 64
+    wrong = check_line(json.dumps(event))
+    assert any("payload_hash" in reason for reason in wrong)
+
+
+def test_a_placeholder_hash_fails() -> None:
+    event = json.loads(first("asked"))
+    event["payload_hash"] = "H"
+    assert check_line(json.dumps(event)) == ["validate_line: bad_field:payload_hash"]
+
+
+def test_an_edited_question_fails() -> None:
+    event = json.loads(first("asked"))
+    event["question"] += " now"
+    wrong = check_line(json.dumps(event))
+    assert any("payload_hash" in reason for reason in wrong)
+
+
+def test_a_wrong_code_fails() -> None:
+    event = json.loads(first("asked"))
+    event["code"] = "q-000000"
+    assert any("code" in reason for reason in check_line(json.dumps(event)))
+
+
+def test_a_wrong_event_id_fails() -> None:
+    event = json.loads(first("answered"))
+    event["event_id"] += "x"
+    assert any("event_id" in reason for reason in check_line(json.dumps(event)))
+
+
+@pytest.mark.parametrize("name", ["answered", "withdrawn", "corrected"])
+def test_a_wrong_but_well_formed_hash_on_a_closing_line_fails(name: str) -> None:
+    event = json.loads(first(name))
+    event["payload_hash"] = "0" * 64  # well formed, so validate_line accepts it
+    wrong = check_line(json.dumps(event))
+    assert any("payload_hash" in reason for reason in wrong)
+
+
+def test_a_wrong_but_well_formed_hash_in_an_event_conflict_body_fails() -> None:
+    event = json.loads(next(t for _, t in EXAMPLES if '"reason":"event_conflict"' in t))
+    event["refused"]["payload_hash"] = "0" * 64
+    wrong = check_line(json.dumps(event))
+    assert any(
+        "refused body" in reason and "payload_hash" in reason for reason in wrong
+    )
+
+
+def test_the_ask_table_is_true() -> None:
+    assert len(ASK_TABLE) == 4
+    for ask_id, (code, digest) in ASK_TABLE.items():
+        assert code == expected_code(ask_id), ask_id
+    for _, text in EXAMPLES:
+        ev = json.loads(text)
+        if ev["event"] == "asked":
+            assert ASK_TABLE[ev["ask_id"]] == (ev["code"], ev["payload_hash"])
+
+
+def test_a_wrong_hash_in_a_refused_body_fails() -> None:
+    event = json.loads(
+        next(t for _, t in EXAMPLES if '"reason":"payload_conflict"' in t)
+    )
+    event["refused"]["question"] += " now"
+    assert any("refused body" in reason for reason in check_line(json.dumps(event)))


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Orchestrator evidence pointers for the package 1 gate (T4.AC4), context only: ./artifacts/t4-gate-rerun.log holds the re-run on the final tree after make sync-dev and make install: make test rc=0 at line 303 (41198 passed, 86 skipped, 8 xfailed at line 302), make lint rc=0 at line 335, make sync-dev rc=0 at line 345, make verify-sync rc=0 at line 377. make test ran with XDG_CONFIG_HOME pointing at an empty folder because the machine-wide ignore file of the user's home folder ignores the claude folder's local settings file, which makes test_ws_tracked_settings_file_is_not_modified (tests/skills) fail in its own temporary repository, with or without this work; the first gate run is ./artifacts/t4-gate.log and ./artifacts/t4-gate-followup.log. The fix-pass test log is ./artifacts/t4-fix-test.log (40 passed at line 53, ruff clean at lines 56-58).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/asks/test_spec_examples.py b/tests/asks/test_spec_examples.py
index 9f64b9fe6..99c733291 100644
--- a/tests/asks/test_spec_examples.py
+++ b/tests/asks/test_spec_examples.py
@@ -10,6 +10,7 @@ from __future__ import annotations
 
 import hashlib
 import json
+import re
 from pathlib import Path
 
 import pytest
@@ -46,6 +47,21 @@ def expected_code(ask_id: str) -> str:
     return "q-" + hashlib.sha256(ask_id.encode("utf-8")).hexdigest()[:6]
 
 
+ASK_ROW = re.compile(
+    r"^\|[^|]*\|\s*`(?P<ask_id>[^`]+)`\s*\|\s*`(?P<code>q-[0-9a-f]+)`\s*\|"
+    r"\s*`(?P<hash>[0-9a-f]{64})`\s*\|\s*$"
+)
+
+
+def ask_table(text: str) -> dict[str, tuple[str, str]]:
+    """ask_id -> (code, payload_hash) of the example asks table of the document."""
+    rows = (ASK_ROW.match(line) for line in text.splitlines())
+    return {m["ask_id"]: (m["code"], m["hash"]) for m in rows if m}
+
+
+ASK_TABLE = ask_table(DOC.read_text(encoding="utf-8")) if DOC.exists() else {}
+
+
 def expected_event_id(ev: dict) -> str | None:
     """The id the patterns of requirements section 5.5 give ``ev``; None for an unknown event."""
     name, ask_id = ev["event"], ev["ask_id"]
@@ -97,6 +113,19 @@ def check_event(ev: dict, label: str) -> list[str]:
     expected = expected_event_id(ev)
     if expected is not None and ev["event_id"] != expected:
         wrong.append(f"{label}: event_id {ev['event_id']!r}, expected {expected!r}")
+    row = ASK_TABLE.get(ev["ask_id"])
+    # An ``asked`` body recomputes its own hash below (a refused ``asked`` body of a
+    # payload_conflict carries a different hash on purpose); every other event names its ask's hash.
+    if (
+        row is not None
+        and ev["event"] != "asked"
+        and "payload_hash" in ev
+        and ev["payload_hash"] != row[1]
+    ):
+        # every closing line and refused body names the hash of its ask (review F1.2)
+        wrong.append(
+            f"{label}: payload_hash differs from the hash of its ask in the table"
+        )
     if ev["event"] == "asked":
         body = {
             "kind": ev["kind"],
@@ -211,6 +240,33 @@ def test_a_wrong_event_id_fails() -> None:
     assert any("event_id" in reason for reason in check_line(json.dumps(event)))
 
 
+@pytest.mark.parametrize("name", ["answered", "withdrawn", "corrected"])
+def test_a_wrong_but_well_formed_hash_on_a_closing_line_fails(name: str) -> None:
+    event = json.loads(first(name))
+    event["payload_hash"] = "0" * 64  # well formed, so validate_line accepts it
+    wrong = check_line(json.dumps(event))
+    assert any("payload_hash" in reason for reason in wrong)
+
+
+def test_a_wrong_but_well_formed_hash_in_an_event_conflict_body_fails() -> None:
+    event = json.loads(next(t for _, t in EXAMPLES if '"reason":"event_conflict"' in t))
+    event["refused"]["payload_hash"] = "0" * 64
+    wrong = check_line(json.dumps(event))
+    assert any(
+        "refused body" in reason and "payload_hash" in reason for reason in wrong
+    )
+
+
+def test_the_ask_table_is_true() -> None:
+    assert len(ASK_TABLE) == 4
+    for ask_id, (code, digest) in ASK_TABLE.items():
+        assert code == expected_code(ask_id), ask_id
+    for _, text in EXAMPLES:
+        ev = json.loads(text)
+        if ev["event"] == "asked":
+            assert ASK_TABLE[ev["ask_id"]] == (ev["code"], ev["payload_hash"])
+
+
 def test_a_wrong_hash_in_a_refused_body_fails() -> None:
     event = json.loads(
         next(t for _, t in EXAMPLES if '"reason":"payload_conflict"' in t)

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T4.AC4 at=./artifacts/t4-gate.log:41951 anchor=`make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass chk=y,n,n,n family=gate-make-test-red fix=run make test in full on a tree where make sync-dev and make install have already run and record that run as a new evidence row; if test_ws_tracked_settings_file_is_not_modified is still red, show its cause covers=all pass first=start origin=new: make test never passed in the logged gate run (rc=2, 18 failed and 11 errors; 3 red after make sync-dev; 1 red after make install); the claim that the remaining failure also fails on the base commit comes from a relay and no log of a base-commit run exists.
F1.2 sev=blocking trigger=B1 ac=T4.AC1 at=tests/asks/test_spec_examples.py:100 anchor=fails when an example line is edited to contain `...` or a wrong hash chk=y,n,n,n family=hash-recompute-scope fix=in check_event compare every payload_hash with the hash of its ask from the table of docs/reference/decision-ledger.md and add tests that a wrong well-formed hash on answered, withdrawn, corrected and refused bodies fails covers=wrong hash first=start origin=new: the only hash recompute is for asked lines (tests/asks/test_spec_examples.py:100-108); validate_line checks only that a hash is 64 lowercase hex, so a wrong well-formed hash on a closing line passes.

Saved-probe re-check hit locations (may be empty): 4:``validate_line``, and has its ``payload_hash``, ``code`` and ``event_id`` recomputed. A line
25:from superclaude.cli.asks.store import payload_hash
57:    """ask_id -> (code, payload_hash) of the example asks table of the document."""
81:            ref = ev["refused"]["payload_hash"]
122:        and "payload_hash" in ev
123:        and ev["payload_hash"] != row[1]
127:            f"{label}: payload_hash differs from the hash of its ask in the table"
135:        if ev["payload_hash"] != payload_hash(body):
137:                f"{label}: payload_hash is not the hash of kind, question, options"
213:    event["payload_hash"] = "0" * 64
215:    assert any("payload_hash" in reason for reason in wrong)
220:    event["payload_hash"] = "H"
221:    assert check_line(json.dumps(event)) == ["validate_line: bad_field:payload_hash"]
228:    assert any("payload_hash" in reason for reason in wrong)
246:    event["payload_hash"] = "0" * 64  # well formed, so validate_line accepts it
248:    assert any("payload_hash" in reason for reason in wrong)
253:    event["refused"]["payload_hash"] = "0" * 64
256:        "refused body" in reason and "payload_hash" in reason for reason in wrong
267:            assert ASK_TABLE[ev["ask_id"]] == (ev["code"], ev["payload_hash"])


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
