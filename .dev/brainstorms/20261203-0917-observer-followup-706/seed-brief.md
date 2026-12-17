---
topic: "Observer follow-up for #706: items 1, 5 and 7 (sweep data source, session navigation, recommendation text) wait on owner decisions; settle the options before the spec"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-03T09:25:00Z
---

# Seed Brief: observer-followup-706

## Problem Statement

The observer dashboard (`superclaude observe`) must show the same facts as the Orchestrator-mode sweep (`superclaude sweep run`), plus per-session summaries, issue and pull request links and named steps. Three choices block the spec: where the observer gets its data (item 1), how a person opens a session from the view (item 5), and whether the view shows recommendation text and watcher state (item 7). The owner ruled on 2026-11-22 (#726) that the dashboard becomes two-way, but nothing may write until the architecture evaluation in #727 is done. Dialogue ran without a person (non-interactive); answers come from the issue text and the code.

## Known Context

- Observer reads Orca only, through three allow-listed commands (`adapter.py:29-50`); it reads no transcripts, contracts or git state.
- Sweep JSON v1 has rows (class, rule, evidence, policy, safe_to_close), worktrees, asks, counts and sources. It lacks the nine #409 dimensions, issue and pull request links, a row-to-worktree join, summaries and steps (`report.py:809-927`, `models.py:237-248`). A new key (`asks`, issue 980) has been added before without a version bump.
- No Orca verb or deep link for opening a session is verified (#409 unverified register).
- Items 2 to 4 depend on item 1's data source. Item 6 (scale tests) and the three guide fixes do not depend on any decision.
- Full detail: `enrichment/codebase-context.md`.

## Constraints

- Observer stays read-only for this issue's work; no approve, dispatch, retry, merge or message path (pick-up note; #727 gates writing).
- Never present synthetic fixture fields as Orca API fields; unknown is shown as unknown, never invented.
- Question text stays on screen only, not in the record or snapshot.
- Render at 160, 116 and 80 columns, with NO_COLOR and ASCII.
- Decisions on items 1, 5 and 7 are the owner's, taken together with #727.

## Success Criteria

- For each of items 1, 5 and 7, a recommended option with its cost, risk and what it unlocks, written so the owner can answer in one line.
- A single chosen data source that lets items 2 to 4 be specified without further owner decisions, or an explicit list of what stays blocked.
- Every claim about Orca capability marked verified or UNVERIFIED.
- The spec route (`/sc:design`) can start from the merged result.

## Open Questions

- Item 1: options (a) sweep JSON v1 plus new keys, (b) sweep JSON v2, (c) parse the report, (d) observer keeps its own collection. Which fits a read-only Orca-only observer and the two-way future?
- Item 5: (a) use a supported Orca mechanism once verified, (b) disclose that the view cannot open sessions. What can be shown today without inventing a mechanism?
- Item 7: (a) navigation only, (b) read-only recommendation text; watcher state (c) show or (d) leave out.
- Does the observer calling the sweep (files and git) conflict with "the observer reads Orca only", and with #727?

## Enrichment Context

Codebase scan done directly (codegraph and Read); see `enrichment/codebase-context.md`. Research skipped: the topic is internal, no external library is in question. Quality tier: primary for the code scan.
