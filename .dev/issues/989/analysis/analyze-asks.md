# Code analysis for issue 989: asks, sweep, coord_watch (deep)

Target: `src/superclaude/cli/asks/` (main path), with `src/superclaude/cli/sweep/`, `src/superclaude/cli/coord_watch/`, `src/superclaude/cli/observe/`, `src/superclaude/cli/issue_pipeline/`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/output-styles/pragmatic.md`. Depth: deep (complex issue). Focus: architecture. Commit: aa218cd15 on `origin/integration`.

Codegraph: not used; degraded: graph:unchecked. Method: `git show` and `git grep` on `origin/integration`, Read, and the survey `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/989/ask-format-survey.md` (written 2026-12-17 by a read-only agent; its file:line facts were spot-checked, not all re-read).

## Findings

| # | Severity | Finding | Evidence |
|---|---|---|---|
| 1 | High (design) | An ask ledger already exists and is the natural base: `$XDG_STATE_HOME/superclaude/asks.json`, version 1, own lock `asks.lock`, rows keyed by ask id, with delivery and resolution states. A second store would duplicate it, which the 2026-12-17 comment forbids. | `src/superclaude/cli/asks/store.py:1-46,108-122` |
| 2 | High (gap) | The ask ledger never stores the answer. The resolution `reply_observed` means only that the ask left a complete scan. There is no field for the answer text, the channel (chat, worker session, dashboard), the answerer or the answer time. Acceptance criteria 3 and 4 need these. | `store.py:12-16,108-122` |
| 3 | High (gap) | The ledger is global per user and project (`project_key`, `run_id`), not per worktree. The comment asks for one file per worktree plus a roll-up in the `Coordinator` branch. These are different places: `asks.json` is outside any repo, the requested files are inside worktrees. The design must decide whether `asks.json` stays the machine index and the per-worktree file is a derived, owner-readable record, or the reverse. | `store.py:39-46`; comment point 4 |
| 4 | Medium | Detection is done and shipped: marker (`DECISION NEEDED:`), `AskUserQuestion` selection and Bash `orchestration ask`, read from the last 4 MiB of top-level `*.jsonl` transcripts. Known gaps: file-only questions, subagent transcripts, a strict marker match, and one human reply settling every earlier marker ask. A ledger that closes entries from "a later human record" inherits the last gap, so matching a typed answer to its question is a real design item, not a detail. | `src/superclaude/cli/sweep/asks.py:105,120,152-219`; `probes.py:121,951,2357-2395`; survey section 5 |
| 5 | Medium | Change-only delivery already exists for sweep rows (`coord_watch`: `new_decision`, first-tick bootstrap of outstanding decisions, state `watch.json`). Its notion of a decision is a sweep row that waits on someone and is not a terminal ask. A ledger view must not create a second, competing "what changed" mechanism; it should feed the watcher or be read by it. | `src/superclaude/cli/coord_watch/observation.py` (`Row.decision`), `changes.py:14,259,299`, `pending.py:248-268` |
| 6 | Medium | Answer authority is already defined in the worker contract: WC-3 allows three channels (the person's own chat message, a dashboard answer row, a coordinator relay quoting the person's words) and lists what never counts; S14 says only the person's own answer settles a terminal ask. The issue's "authorized closers" question is largely answered by these rules. The open part is mechanical: how code tells a person's reply from an injected or automated record. `sweep/asks.py` already filters injected prefixes and bare nudges. | `src/superclaude/core/WORKER-CONTRACT.md:55-67,144-164`; `sweep/asks.py:35-44` |
| 7 | Medium | The dashboard has no answer path. The observer reads sweep `latest.json` and Orca question payloads (400-character cap); WC-3's "dashboard answer row" has no code. Dashboard issues #727 (two-way) and #726 (vote) are open, so the ledger must define the answer record format now and let the dashboard write to it later, or the design is coupled to unbuilt work. | `src/superclaude/cli/observe/parse.py:475-508`; `observe/commands.py:65-70` |
| 8 | Medium | Decide (#917) is not on integration: no `decide-request/1`, `decide-card/1` or `decide-result/1` in source or tests. The ledger's optional "Decide results" field is a forward reference; keep it optional and versioned, and take the field list from the 917 spec only after it merges. | `git grep` on `origin/integration`: no match |
| 9 | Low | The output style requires a DONE / NEXT table on every response; the only exemption is the final reply of `/sc:sweep` under a coordinator assignment, and it says "There is no general exemption for coordinators". The criterion "no repetitive DONE/NEXT tables" therefore needs a second narrow exemption (a loaded-instruction contract like the first) or checks that produce no chat reply at all. A static test pins the current exception. | `src/superclaude/output-styles/pragmatic.md:41-46`; `tests/commands/test_sweep_command.py` (drift guards for the exception) |
| 10 | Low | Concurrency and safety patterns exist and should be reused: `engine.state.locked` and `write_atomic`, ask policies with checked runners, and a payload hash that quarantines the same id with a different payload. Per-worktree files written by several sessions need the same locking. | `store.py:19-33,63`; `src/superclaude/cli/engine/state.py`; `src/superclaude/cli/asks/policy.py` |
| 11 | Low | The body's path `~/.local/state/superclaude/issue-pipeline/` is not a literal in `src`; the folder comes from config. Treat it as unverified. Approval records (`approval_record.py`) are a usable pattern: one JSON per row, evidence list with channel, id, actor and time. | `src/superclaude/cli/issue_pipeline/approval_record.py:126-153`; accuracy-check row 6 |

## Recommendations

1. Brainstorm before planning, and start from the existing `asks.json`. Decide first whether the per-worktree file is the source of truth or a projection of `asks.json`; every other choice follows from it.
2. Define the answer record once: ask id, answer text verbatim, channel, answerer, answered_at, plus the match evidence (record uuid or message id). Reuse the ask id scheme from WC-20 (`ask1:<session>:rec:<uuid>#<n>`).
3. Make closing explicit and conservative: only a record from a human user turn (or a WC-3 channel) closes an entry, and an ambiguous match leaves the entry open and flagged, not closed.
4. Keep detection out of scope: consume what `sweep/asks.py` and `asks/relay.py` already produce, and leave the file-question detector to #917 Track C.
5. Put change-only presentation in the existing watcher path (`coord_watch`) rather than a new notifier, and settle the DONE / NEXT question with the owner as a separate, small style decision.
6. Treat the dashboard and Decide fields as optional, versioned extensions until #727 and #917 land.

## Not checked

- No tests were run. `plugins/` copies were not inspected.
- The wake-handling text of the contract (line 390) was read only in part; its full "logs each message before acknowledgment" sentence was not re-read.
- The live dashboard was not exercised.
