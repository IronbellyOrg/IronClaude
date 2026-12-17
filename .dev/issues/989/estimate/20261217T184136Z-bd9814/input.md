# [FEATURE] Outstanding-decision ledger: keep the owner's unresolved questions on disk and show only those

## Issue body

<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. -->

## Feature Summary

Build an on-disk outstanding-decision ledger so the coordinator retains and surfaces unresolved owner questions until the owner actually answers.

## Problem Statement

Questions tracked in chat and memory can be lost, repeated, or remain listed after an answer in a worker session. Routine orchestration checks should surface only outstanding owner decisions, not repetitive DONE/NEXT tables or empty-decision notices.

## User Story

As the owner, I want unresolved questions kept visible and closed only when I answer, so that asks are neither lost nor repeatedly presented after I have answered.

## Proposed Solution

Design the format and location, including whether to use one append-only file per Run or project. Record asks from Orca question messages, sweeps and terminal asks found by #980, with their source, when shown, and the owner's answer and where it was given. Support answers in chat, a worker session or a dashboard; keep resolved history separately. Present the outstanding list only when it changes or is requested. Decide who may close an entry and how a typed worker-session answer is matched to its question.

## Acceptance Criteria

- [ ] Unresolved questions persist on disk with source and presentation information and remain visible in the outstanding view when decisions are presented.
- [ ] Orca questions, sweep discoveries and terminal asks detected by #980 can create entries; repeated observations do not cause repeated asks.
- [ ] An actual owner answer in chat, a worker session or the dashboard closes the matched entry and records the answer and its location in separate resolved history.
- [ ] Automated messages, worker completion and other automated events never count as an answer or consent.
- [ ] Automatic orchestration checks show only outstanding decisions, on change or request, without repetitive DONE/NEXT tables or empty-decision notices.
- [ ] The design resolves authorized closers and reliable matching of worker-session answers before implementation.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/core/WORKER-CONTRACT.md`: wake handling logs each message before acknowledgment; questions are answered or forwarded, and a sweep follows wakes or timeouts.
- `src/superclaude/cli/sweep/` and `.dev/sweeps/`: probes collect read-only observations; the sweep classifies and publishes a report and JSON output. Its separate Run ledger tracks Runs, not owner decisions.
- `src/superclaude/cli/issue_pipeline/` and `~/.local/state/superclaude/issue-pipeline/`: inspect existing pipeline state and approval patterns when choosing a durable ledger location; the ledger's location remains a design decision.
- `src/superclaude/output-styles/pragmatic.md`: ordinary replies require DONE/NEXT; its existing narrow sweep-summary exception does not generally exempt coordinator messages. Design the requested automated-check behavior without weakening unrelated replies.

Quick analysis used Glob, Grep and Read because codegraph MCP and Auggie were unavailable. Codegraph: index_state=fresh, checked_at=2026-12-01T07:09:30Z; access=cli, degraded: graph:unlisted. The state-folder contents were not inspected.

## Related Issues/PRs

- #468 — source issue; the outstanding-decision item was split out.
- #980 — detection of terminal asks without Orca Dispatch supplies an input.
- #409 — orchestration dashboard context.
- #727 — two-way dashboard responses are a possible answer source.
- #726 — dashboard voting is related human-intervention work.
- #793 — coordinator playbook for answering worker questions.
- #757 — running sweep outside the session and waking on change.
- #716 — coordinator umbrella.
- #590 — sweep classification and unread-contract follow-up, a possible overlap from the scout.
- #755 — Run selection, relevant to choosing a per-Run or per-project ledger.
- #534 — existing read-only sweep follow-ups, a possible overlap.

## Priority

Medium: planned feature to preserve and surface outstanding owner decisions.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:brainstorm`, `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.

Steps, in order:

1. Use `/sc:brainstorm` to settle ledger scope, file format and placement, authorized closers, answer matching and delivery deduplication; inspect `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/`, `src/superclaude/cli/issue_pipeline/` and their existing state conventions. Do not treat automated events as consent.
2. Use `/sc:workflow` to plan storage, source ingestion, answer evidence, separate history and change-only presentation, including the narrow automated-check formatting rule in `src/superclaude/output-styles/pragmatic.md` and integration with #980 and dashboard response work.
3. Use `/sc:implement` to execute the agreed plan and update the relevant contract, sweep, pipeline and style components and their tests; preserve existing sweep inspection and report behavior unless the approved design explicitly changes it.
4. Run the regression gate and use `/sc:pr-submit --monitor 3` for a pull request to `IronbellyOrg/IronClaude`, base `integration`.

Assumption: the precise ledger implementation and integration boundaries will be chosen during the design rather than presupposing an existing state format.

## Test plan

- Tests to add or change: add ledger persistence, duplicate observation, distinct ask, restart, authorized answer and unmatched or ambiguous answer tests; cover each supported input and answer source, retained resolved history, automated-event rejection and change-only presentation. Extend `tests/commands/test_sweep_command.py` and the relevant issue-pipeline and output-style tests as the design identifies integration points.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync`.
- How a reviewer verifies: have a worker ask, observe the entry persist and appear once, then answer in coordinator chat; repeat with an answer typed in a worker session and verify the matching entry closes only after that answer and remains in resolved history. Exercise a dashboard response when its integration is available; confirm automated events and worker completion never close an entry and routine unchanged checks produce no repetitive table or empty notice.

Assumption: use controlled fixtures for automated coverage of dashboard responses if the live dashboard integration is not yet available.

[masked line]

## Comments

### Comment 1

## Context from issue 917 (Decide) and the dashboard: what this ledger must also serve

Added 2026-12-17 by the coordinator (COORD-IronClaude) at the owner's request. The owner's words, verbatim (chat, 2026-12-17 18:33 UTC):

> -- Each worktree should have a decisions/answers csv or json that is updated with each decisin/question and their answers
>  --- 989 This requirement is part of this issue https://github.com/IronbellyOrg/IronClaude/issues/989 . Update this issue with context and instructions relevant to our discussion and needs around the decide command and that what we produce in this doc is inline with the needs of the dashboard we are making so we are no duplicating work or systems

### What changed since this issue was written

- **Issue 917 (`/sc:decide`, the Decide skill)** is being designed now (owner direction of 2026-12-17). Decide takes an open question or decision, runs a review-panel pipeline at a depth (quick, standard, deep) and returns a recommendation; it never settles a question that is the owner's. Its request and result formats are `decide-request/1`, `decide-card/1` and `decide-result/1` (issue 917 worktree, `.dev/issues/917/spec/contract.md`).
- **The owner set a deployment and testing phase for Decide:** for at least a week, Decide runs on every ask in parallel with the person, two pipelines per ask (standard and quick, or deep and quick, by the ask's complexity), while the person still answers and the answer unblocks the worker at once. Every decision is saved in the coordinator's branch with the human's answer, and a scoring table compares the answers and the cost and time of quick, standard, deep and the human (for the human: time from ask to answer).
- **The owner decided (Track C, OD-1: "917 - Yes")** that the coordinator takes on the Decide duties: it shows each relayed ask to the owner first, classifies it, starts Decide for real decisions, reads open-question files a finished worker lists, and keeps reporting unanswered asks.

### What this issue now needs to deliver (instructions for the claim and the brainstorm)

1. **One ledger, one format, shared by three consumers.** The per-worktree decisions and answers file the owner asked for *is* this ledger's per-worktree part. Design it once so that (a) the coordinator's outstanding-decision view, (b) the dashboard (issues 409, 718, 727), and (c) Decide's deployment phase and scoring table all read the same records. No second store for Decide and no second store for the dashboard.
2. **Format: JSON or CSV, one file per worktree, plus a project roll-up.** Pick one (JSONL is the natural fit for append-only records; say why if CSV wins). Each record: ask id (the sweep's ask id where one exists), source (worktree, session, Dispatch id), when asked, the ask text and its options verbatim, category and complexity (as issue 1298 defines them), status (open, answered, withdrawn), the human answer verbatim, where it was given (chat, worker session, dashboard), when answered, and optional Decide results (per pipeline: config, answer, tokens, time). The human's time-to-answer must be computable from the record.
3. **Minimal frontmatter and syntax** (owner's words: "They should have minimal frontmatter to them and syntax"): only the fields a consumer reads; no free-form blocks.
4. **Where records live:** the per-worktree file in each worktree, and the decisions plus human answers collected into the coordinator's branch (`Coordinator`), which is where the owner asked Decide's records to be saved. Settle how a worktree's file reaches the coordinator branch (copy at closeout, or the coordinator writes both).
5. **Inputs to the ledger:** the sweep's ask detection (`src/superclaude/cli/sweep/asks.py`) and the ask relay (`src/superclaude/cli/asks/relay.py`, `module.py`) already find asks and send each once to the coordinator; Track C of issue 917 adds a detector for questions written into files. The ledger records what they find; it does not detect on its own.
6. **Do not duplicate the dashboard.** Read the dashboard issues (409, 718, 727, 726) before designing, and state in the design which fields the dashboard shows and which answer path it writes back through.
7. **Answer authority stays as written above:** only the owner's own answer closes an owner decision; automated events never do. Decide's output is a recommendation, recorded beside the human answer, never in its place.

### Related

- #917: Decide skill (consumer: deployment phase, scoring table).
- #1298: the ask template, categories and minimal thresholds this ledger's records carry.
- #531: Shadow Run Module (the owner asked it be investigated for Decide's parallel runs).
- #409, #718, #727, #726: dashboard work that must read these records.

## Merged pull requests

(none)

## Commits

- 16fee9048 | src/superclaude/cli/asks/relay.py
