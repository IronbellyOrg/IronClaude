# Codebase context (Wave 2A, quality_tier: primary)

Tool: `mcp__litellm__augment_code-augment_code_search`, repo IronbellyOrg/IronClaude, branch `integration` (pushed code only). Two queries, plus the analysis already on disk in `.dev/issues/989/` (analysis/analyze-asks.md, ask-format-survey.md, accuracy-check.md, issue comment of 2026-12-17). Local worktree HEAD is aa218cd15, equal to `origin/integration` at claim time.

## Query 1: what exists for asks, answers and change-only wakes

| Fact | Where | Consequence for the design |
|---|---|---|
| Ask ledger: one JSON file `$XDG_STATE_HOME/superclaude/asks.json`, sidecar lock `asks.lock`, `{"version":1,"asks":{<ask_id>:row}}`. `read_store` returns an EMPTY ledger when the file is missing, not JSON or not version 1. `payload_hash` over kind, question, options: the same id with a different payload is a `conflict`. `begin_relay` takes the one send of an ask (open, relaying, uncertain, delivered). | `src/superclaude/cli/asks/store.py:1-228` | The delivery side exists. No answer field. Recovery from a corrupt file is "empty": a ledger that holds the owner's answers must be stricter (issue 757 brainstorm made the same point). |
| `_scan` calls `store.observe(ledger_file, own_project_asks(payload), now, coverage_complete, run_id, excluded, scanned_keys)`: a row missing from a complete scan becomes `reply_observed`. | `src/superclaude/cli/asks/relay.py:379-399` | `observe` is the one place every ask enters; an `open` entry can be created there. `reply_observed` is a disappearance, not an answer. |
| Detection: `detect_asks(parsed, session_id, parse_time)` returns `AskEvidence` for marker (`rec:<uuid>#n`), selection and dispatch (`tu:<tool use id>`) asks; a marker that repeats a Bash ask in the same exchange is one ask. | `src/superclaude/cli/sweep/asks.py:1-349` | Already de-duplicates inside one exchange. The human record that settles an ask is seen here, but its text is never kept. |
| Engine: modules are frozen `ModuleSpec` (name, module, trigger, cadence_s, timeout_s, allowlist, needs) listed in `engine/registry.py MODULES` = sweep, asks, coord_watch; `validate` checks tick budget 240 s. Engine state under `$XDG_STATE_HOME/superclaude/engine/<root-key>/<module>/state.json`, written by `write_atomic` while `tick.lock` is held. | `src/superclaude/cli/engine/{registry,contract,state}.py`, `docs/developer-guide/sweep-engine.md` | A ledger writer can be a module or a function called by the asks module; the tick lock already serializes. A new module needs a place in `MODULES`. |
| `locked(path, lock_name)` is an `fcntl.flock` with a 10 s default wait; `write_atomic` writes a temp file, `fsync`, `os.replace`; `private_umask` gives 0600/0700. | `src/superclaude/cli/engine/state.py:36-215` | Reuse for the roll-up and any per-worktree file. Atomic replace is not append: JSONL append needs its own short lock. |
| Change-only: `coord_watch` sends `[SWEEP-CHANGE]` wakes for `new_decision`, seeds silently, sends one capped bootstrap of outstanding decisions on the first tick; baseline `coord-watch.json` with `coord-watch.lock`, env override `SUPERCLAUDE_COORD_WATCH_STATE`. | `src/superclaude/cli/coord_watch/{observation,changes,pending,state}.py`, issue 757 brainstorm | The change detector exists; it reads sweep rows, not the ledger. The ledger view should feed it or be fed by it. |
| Observer (dashboard reader) reads sweep `latest.json` and, with `--questions`, Orca question payloads capped at 400 characters; no write path. | `src/superclaude/cli/observe/{parse,commands,collector}.py` | The dashboard needs a read format now and an answer path later (issues 727, 726). |
| Approval records: one JSON per row, `evidence[{channel,id,actor,time}]`, states recorded/instructed/acked/revoked. | `src/superclaude/cli/issue_pipeline/approval_record.py:126-153` | Pattern for answer evidence (channel, id, actor, time). Its channel vocabulary (label, comment, reply) differs from WC-3 (chat, dashboard, relay). |

## Query 2: patterns and conventions

- State outside the repo, JSON, flock sidecar lock, atomic replace, env override per file (`SUPERCLAUDE_ASK_LEDGER`, `SUPERCLAUDE_RUN_LEDGER`, `SUPERCLAUDE_COORD_WATCH_STATE`). Every writer owns one file (single-writer table in `docs/developer-guide/sweep-engine.md`).
- The `/sc:implement` ledger and the `sc-review-ledger` skill keep append-style ledgers with `seq`, `history[]` and atomic writes; `review_ledger.py` `cmd_answer` appends answer records with a sequence number: prior art for "answer as a history entry".
- Prior art in this repo for the same shape: issue 757 brainstorm (`.dev/brainstorms/20261204-issue-757-sweep-outside-session/`) chose "durable delivery ledger, reuse ask ids and receipts, never a competing ask ledger".
- Files inside a worktree under `.dev/` are tracked by git when staged: `.dev/tasks/` must be staged (project rule); other `.dev/` folders are ordinary files. A per-worktree decisions file placed under `.dev/` is visible to `git status` and can be committed or left untracked; the project rule forbids gitignoring `.dev/tasks/` only.
- No code reads or writes `decide-*` formats, `.dev/decide`, `owner-decisions.md` or dashboard answer rows on integration (negative evidence in `.dev/issues/989/ask-format-survey.md` section 3).

## Not found / not checked

- Auggie returned no hit for a per-worktree decisions file or a `Coordinator`-branch roll-up writer: neither exists.
- `plugins/` copies and tests were not read. No test was run.
