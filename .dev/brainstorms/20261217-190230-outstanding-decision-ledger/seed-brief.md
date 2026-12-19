---
topic: "outstanding-decision ledger: keep the owner's unresolved questions on disk with the owner's verbatim answer and where it was given, one file per worktree plus a Coordinator roll-up, one shared format for the coordinator view, the dashboard and the Decide scoring table, show only outstanding decisions on change @.dev/issues/989/issue-summary.md"
domain: architecture
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-12-17T19:05:00Z
---

# Seed Brief: outstanding-decision-ledger

Dialogue mode: non-interactive (no `--interactive`). The Socratic batches were answered from the issue text, the 2026-12-17 owner comment, the accuracy check, the code analysis and the ask-format survey in `.dev/issues/989/`. Domain taxonomy: cross-component scope ("across", more than three components), so `architecture`.

## Problem Statement

The owner's unresolved questions live in chat, memory and worker terminals. They can be lost, shown twice, or stay listed after the owner answered inside a worker session. Today `asks.json` (src/superclaude/cli/asks/store.py) records each ask and its delivery, but never the owner's answer, where it was given, or when. The coordinator also re-prints DONE / NEXT tables and "no decisions" notices on every automated check. The owner (2026-12-17) wants one decisions-and-answers file per worktree, a roll-up on the `Coordinator` branch, and one record format that the coordinator view, the dashboard and the Decide scoring table all read, so nothing is built twice.

## Known Context

- Detection is built and not in scope: `src/superclaude/cli/sweep/asks.py` (marker `DECISION NEEDED:`, `AskUserQuestion` selection, Bash `orchestration ask`), `src/superclaude/cli/asks/relay.py` and `module.py` (engine module, every 300 s, one relay per ask id).
- `asks.json` (`$XDG_STATE_HOME/superclaude/asks.json`, lock `asks.lock`, version 1, row keyed by ask id, fields delivery and resolution, payload_hash, run_id, project_key). Resolution `reply_observed` only means the ask left a complete scan. It is outside any repo and global to the user and project.
- Answer authority is already written in `src/superclaude/core/WORKER-CONTRACT.md`: WC-3 (three confirmation channels: the person's chat message, a dashboard answer row, a coordinator relay quoting the person's words; a list of what never counts) and S14 (only the person's own answer settles a terminal ask).
- `sweep/asks.py` settles a marker ask on any later human record, filtering injected prefixes and bare nudges; one human reply settles every earlier marker ask (survey gap 4).
- Change-only delivery exists for sweep rows: `src/superclaude/cli/coord_watch/` (`new_decision`, first-tick bootstrap of outstanding decisions, `watch.json`).
- The dashboard observer (`src/superclaude/cli/observe/`) reads sweep `latest.json` and Orca question payloads; no answer-write path exists. Issues 727 and 726 (open) would add one; WC-3's "dashboard answer row" has no code.
- Decide (issue 917, open, not on integration): formats `decide-request/1`, `decide-card/1`, `decide-result/1` exist only in the 917 worktree. A deployment week runs two Decide pipelines per ask next to the human and scores answers, cost and time (human: time from ask to answer).
- Locking and atomic write patterns exist: `engine.state.locked`, `write_atomic`; approval records in `issue_pipeline/approval_record.py` show an evidence list of channel, id, actor and time.
- Output style `src/superclaude/output-styles/pragmatic.md` requires DONE / NEXT on every reply; the only exemption is the final reply of `/sc:sweep` under a coordinator assignment. A static test pins it (`tests/commands/test_sweep_command.py`).

## Constraints

- Do not duplicate: reuse `asks.json` or the ask id scheme (`ask1:<session>:rec:<uuid>#<n>`); no second store for Decide or for the dashboard; no second change-only wake beside `coord_watch`.
- Only the owner's own answer (WC-3 channels) closes an owner decision. Automated messages, worker completion and Decide output never close or count as consent; Decide output is recorded beside the human answer.
- Minimal frontmatter and syntax (owner's words); one file per worktree and a roll-up in the `Coordinator` branch; JSONL, or CSV with a stated reason.
- Per-worktree files are written by several sessions: needs locking and atomic append; an ambiguous match must leave the entry open and flagged, never close it.
- Detection of file-only questions is issue 917 Track C; the ledger records what detectors find.
- Decide and dashboard fields are optional and versioned until 917 and 727 land. No push to master/main; `.claude/` mirrors are never staged.
- The design must settle authorized closers and worker-session answer matching before any implementation (REQ-989006).

## Success Criteria

- A worker's ask creates one outstanding entry that survives restart, and repeated observations never create a second entry or a second relay (REQ-989001, 989002).
- An owner answer typed in chat, in a worker session or on the dashboard closes exactly the matched entry; the verbatim answer, channel, time and match evidence are in separate resolved history (REQ-989003).
- Automated events, worker completion and Decide output never close an entry (REQ-989004).
- An automatic check prints only the outstanding decisions, only when the list changed or was asked for, without a DONE / NEXT table or an empty-decision notice (REQ-989005).
- The human's time to answer is computable from one record; the coordinator view, dashboard and Decide table read the same file (shared format).
- The design states the closers, the matching rule and the dashboard fields and answer path (REQ-989006).

## Open Questions

- Source of truth: is the per-worktree JSONL the truth and `asks.json` a delivery index, is `asks.json` the truth with per-worktree files as projections, or are they two linked layers?
- File format: JSONL append-only (events: open, answered, withdrawn) or one JSON record per ask, or CSV?
- How does a worktree's file reach the `Coordinator` branch: copy at closeout, coordinator writes both, or a read-time roll-up that never writes the branch?
- How is a typed worker-session answer matched to its question when one human reply follows several asks? What happens on ambiguity?
- Who may write the closing record (coordinator relay of the owner's words, the observing session, a dashboard login), and how is "human record, not injected" decided in code?
- Where does the change-only view live: inside `coord_watch`, a new `ledger` module, or the coordinator's own check?
- How is the DONE / NEXT exemption for automated checks written, narrowly, without weakening ordinary replies?
- Which Decide fields and which dashboard fields are in version 1 of the record?

## Enrichment Context

Full artifacts: `enrichment/codebase-context.md` (Auggie, primary) and `enrichment/research-deep.md` (Tavily, primary).

- Codebase: `asks.json` with `locked` + `write_atomic` is the reusable delivery store; `read_store` returns an EMPTY ledger on a bad file (too weak for a store that holds owner answers). Engine modules (`engine/registry.py MODULES`) can host a writer. `coord_watch` already does change-only wakes on sweep rows. No per-worktree file, roll-up writer, `decide-*` reader or dashboard answer row exists. Issue 757's brainstorm already ruled "reuse ask ids and receipts, never a competing ask ledger".
- Research: JSONL beats CSV for verbatim text and nested options; `O_APPEND` is atomic only up to 4096 bytes so appends need the flock; status is best a fold of past-tense events (`asked`, `answered`, `withdrawn`) with a rebuildable projection; answers are matched by the question's own id plus a stored question hash, and a mismatch stops instead of guessing (LangGraph strict resume); change-only delivery needs a durable "last shown" fingerprint (Alertmanager notification log).
- Degraded: none. Research-deep ran attended (not `--unattended`).
