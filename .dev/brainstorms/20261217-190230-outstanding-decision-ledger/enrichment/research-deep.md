# Research (deep route) for the outstanding-decision ledger (quality_tier: primary)

Run: `/sc:research` (attended form, `--depth deep`), Tavily search (6 queries, 1 page extract). Topic: durable human-decision ledgers in multi-agent orchestration. Confidence tags are mine; every claim has a URL. Nothing here was run against this repository.

## 1. File format: JSONL, not CSV, unless the file is flat and read in a spreadsheet

- JSON Lines is the common choice for append-only logs: one record per line, a bad line does not break the rest, schema can grow (https://superjson.ai/blog/2025-09-07-jsonl-vs-json-data-processing).
- CSV fits flat tables only. Free text with commas, quotes and newlines needs RFC 4180 quoting; "if the export carries long free text, nested fields ... require Parquet or JSON Lines instead" (https://sourcex.si/ai-data/delivery/csv-delivery-specification). Any nested value (options list, Decide results per pipeline) forces flattening rules that must then be maintained (https://webcrawlerapi.com/blog/json-vs-csv-choosing-the-right-format-for-llm-prompts).
- Consequence: the ledger records carry the ask text and options verbatim and an optional per-pipeline Decide list, so JSONL wins. A CSV can be a generated export for a spreadsheet. Confidence: high.

## 2. Appending safely from several processes

- `O_APPEND` makes seek-to-end plus write one step, so writers do not overwrite each other. Cross-process non-interleaving of a single `write()` is dependable only up to `PIPE_BUF` (4096 bytes on Linux), and NFS older than v5 breaks append atomicity (https://polariscode.net/articles/o-append-and-the-concurrent-write-that-lies, https://phpboyscout.uk/two-events-one-mangled-line, https://stackoverflow.com/questions/1154446/is-file-append-atomic-in-unix).
- A record over 4096 bytes (a long ask with many options, a Decide result) loses that guarantee; the fix named in the sources is one serialized line, written in one `write()`, under a lock. Read-then-append conditions ("append only if no answer exists yet") need a lock because another writer can slip in between (polariscode).
- A tolerant reader is part of the pattern: a torn last line (no trailing newline) is skipped or repaired by prefixing a newline on the next append (https://github.com/garrytan/gstack/pull/5095/commits/fec08a085c5fcb3b08127a29738662005421ad27).
- Consequence: reuse `engine.state.locked` (flock) around each append and keep each record on one line; do not rely on `O_APPEND` alone, because the answer record can exceed 4 KiB. Confidence: high.

## 3. Status as events, not as a mutable flag

- Event sourcing: store immutable past-tense facts, derive current state by folding them; a mistake is fixed by a new compensating event; use it when the history itself has value (audit, compliance). For plain CRUD "a mutable table plus an audit log is far simpler" (https://backendroadmap.com/system-design/10-messaging/13-event-sourcing-explained, https://alivedise.github.io/backend-engineering-essentials/messaging/event-sourcing, https://www.formance.com/blog/financial-operations/event-sourcing-vs-event-driven-architecture).
- Here the history has value (the owner asked for resolved history kept apart; time to answer is scored). A minimal version fits: events `asked`, `answered`, `withdrawn` (and later `decided` for a Decide result), keyed by ask id with a per-ask sequence; status is a fold; the outstanding view is a projection that can be rebuilt.
- Cost named by the sources: indirect queries (needs a projection) and schema versioning of immutable events. Confidence: medium-high; the "minimal" choice (events plus a rebuildable projection, no snapshots, no replay engine) is my inference.

## 4. Matching an answer to the right question

- LangGraph gave each `interrupt()` its own id and added a "strict resume mode that refuses stale interrupt answers", because a human's Approve could be applied to a different question; the approval record stores what was asked (hash of the question) beside the decision, who decided and when, and "mismatch means stop, not improvise" (https://dev.to/dhrubojyoti/the-human-clicked-approve-the-agent-applied-it-to-a-different-question-204b, https://www.jahanzaib.ai/blog/langgraph-human-in-the-loop). With several interrupts pending, the resume is a map of interrupt id to answer.
- Email threading: trust the explicit pointer (`In-Reply-To`), then the newest `References` entry; use the subject only to flag, never to match; an orphan reply is classified and sent to review, not guessed (https://www.agentmail.to/blog/how-email-threading-works-for-agents, https://deadsimple.email/blog/agent-email-threading-message-id-in-reply-to.html).
- Consequence for this issue: (a) the ask id is the question's identity (the `ask1:<session>:rec|tu:` scheme already is one); (b) the answer record stores the question hash (`payload_hash` exists) and the evidence that links the answer to the ask (transcript record uuid, message id); (c) when a free-text human reply follows several open asks of one session and no explicit pointer exists, the entry stays open and is flagged, and a person or the answering session confirms which; this matches the contract rule that "a reply observed" never equals "approved". Confidence: high for (a) and (b), medium for (c) (an inference from two analogous systems, not a tested rule).

## 5. Change-only presentation

- Alertmanager separates grouping (in memory) from deduplication (stateful notification log). A send happens when the group never notified, when firing items changed, when resolved items changed and resolutions are sent, or when `repeat_interval` has elapsed; otherwise it is suppressed. The notification log is updated only after a successful send (https://deepwiki.com/grafana/prometheus-alertmanager/2.2-grouping-and-deduplication, https://prometheus.io/docs/alerting/latest/high_availability, https://github.com/prometheus/alertmanager/blob/main/docs/high_availability.md).
- A known failure: if the dedup state is lost or the receiver cannot dedup (email), the same group is re-sent after a reload (https://github.com/prometheus/alertmanager/issues/2492). Lesson: the "last shown" fingerprint must be durable and live next to the records.
- Consequence: the outstanding view needs (i) a fingerprint of the outstanding set (ids plus statuses), (ii) a stored "last shown" fingerprint with a time, (iii) show when the fingerprint changed, when the owner asks, or after an optional repeat interval. `coord_watch` already implements the same logic for sweep rows; the ledger should expose its set to it instead of a second notifier. Confidence: high.

## Gaps (not found or not checked)

- No source was found for a human-decision ledger specific to coding-agent orchestrators; the closest systems are LangGraph approvals, Alertmanager and email threading, used here by analogy.
- No sources on git-based roll-ups (copy-at-closeout versus read-time merge); that choice is an in-repo decision.
- Search snippets were read, not whole pages, except the dev.to page (extracted). Dates in those articles were not verified.
