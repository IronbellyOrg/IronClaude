# T2 contracts: who writes, reshapes and reads a relay (issue 1628)

Line numbers are in the checkout at the end of Task 2 (`src/superclaude/cli/...`). A relay line names a question; the fit of the owner's words is judged against the ledger row, never against transcript text.

## Producers

| Producer | Where | What it writes |
|---|---|---|
| `format_body(row, code)` | `asks/relay.py:424` | The relay body: id line `[ASK-RELAY] <ask id>` (line 435), the `Kind:` line with `Code: <q-code>` when a code exists (436-437), an optional `File:` line, a blank line, the question word for word, numbered options, `Quality:`, `Repair of:` and the copy note. |
| the relay send call | `asks/relay.py:617` (`format_body(stored, decision_ingest.asked_code(stored, sources))`), `orca_send` at `asks/relay.py:458` | Sends that body as one status message to the Run's coordinator with the free-text sender `ask-relay` (line 472), so any peer can send the same text: the relay line is a name, never proof of who spoke. |
| the host transcript writer (Claude Code, not in this repository) | `~/.claude/projects/<folder>/<session id>.jsonl` | Writes the delivered message as a `tool_result` of the coordinator's check call (the string form packs several messages separated by `\n---`, the block form is a list of `text` blocks), writes the coordinator's own replies as `assistant` records with `text` blocks, and writes the owner's typed words, the Orca notice and `<task-notification>` as `user` records with string content. |

## Transformers

| Transformer | Where | What it does |
|---|---|---|
| `_relays_before` (reader) | `asks/decision_commands.py:687` | One forward pass over the validated transcript: byte filter, 4 MiB line skip, window bounds, boundary scan, relay extraction, uuid-exactly-once check. Returns a `RelayWindow`. |
| `_walk`, `_Window.take`, `_relay_lines`, `_relay_texts`, `_is_summary` | `asks/decision_commands.py` (776 and above) | Skip sidechain and other-session records; cut the window at a person's typed record or a summary; read only `tool_result` content and assistant `text` blocks; apply the relay grammar outside code fences and `>` quotes; drop a relay with a wrong `Code:` or (tool_result only) a question that is not a contiguous run of its region. |
| `parse_option_labels`, `ask_labels`, `words_fit`, `is_bare_affirmation`, `relay_target` | `asks/decision_match.py:242-363` | Pure rule over the ledger row: option labels from `options` or the flattened question, whole-token numbers of 3 or more digits, R2 to R8 and the candidate list. |
| `dm.refuse_machine_record`, `dm.MACHINE_PREFIXES` | `asks/decision_match.py:32-38, 109` | The one machine-text test; `<task-notification>` is a member since Task 1. |

## Consumers

| Consumer | Where | How it reads the relay or the machine text |
|---|---|---|
| `_answer` (the no-code branch) | `asks/decision_commands.py` (the gate that Task 3 replaces) | Calls `_relays_before` and `dm.relay_target` after `_owner_record`; the stored closing line is unchanged. |
| `_answer` machine check | `asks/decision_commands.py:930, 952` | `_is_human_reply` and `dm.refuse_machine_record`: a `<task-notification>` record is refused `machine_record` as the owner's record. |
| `_settle` (tick path) | `asks/decision_ingest.py:586` (calls at 635, 645, 661) | `_is_human_reply` is true for a `<task-notification>` record (the sweep tuple is unchanged), `refuse_machine_record` is now true: it flags `machine_record` for its candidates, never closes, and does not advance the candidate boundary. |
| sweep detector | `sweep/asks.py:108, 497, 578, 684, 722, 765` and `asks/decision_ingest.py:764, 856, 876` | `_is_human_reply` with the sweep tuple `sweep/asks.py:39-46`, unchanged: a `<task-notification>` record still counts as a typed reply there (specification, "Out of scope"). |
| the Decide harvester | `review/decide/eval/harvest.py:255, 427` | Its own private prefix tuple; not read from `dm`. Unchanged. |
