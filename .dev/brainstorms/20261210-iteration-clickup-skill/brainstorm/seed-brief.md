---
topic: "Design the iteration ClickUp skill (nested skill that builds ClickUp items from the iteration planning output and reviews against the previous iteration)"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-10T22:30:00Z
---

# Seed Brief: iteration-clickup-skill

The full written brief is `.dev/brainstorms/20261210-iteration-clickup-skill/seed-brief.md` (the owner's ask, the fixed decisions, the eight questions the design must answer and the facts already gathered). Unattended run: no dialogue; the best available context is that brief and the enrichment below.

## Problem Statement

The iteration planning skill (design `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, revision 3) ends with a plan: features (theme groups), tasks (one person's stories in one feature), stories (GitHub issues). The people who track time use ClickUp, where Iteration 4 was entered by hand-built throwaway scripts on 10 December 2026 (5 feature items, 12 task items, 17 in all). A new skill, proposed name `iteration-clickup`, must build and push those ClickUp items from the planning output, and must also review the new plan against the previous iteration (Iteration 3: ClickUp parent `1dfj1yrxh1d` with Leandro's subtask `1dfj1yrxh1e` and William's subtask `1dfj1yrxh1f`, plus placeholders William made by hand), then close or reassign the matching ClickUp tasks. It is nested: the planning skill calls it at the end of its run through a shared skill parameter whose default value is `iteration-clickup`; it can also be run alone as `/sc:iteration-clickup`.

## Known Context

- ClickUp shape (fixed): two levels, flat. One feature item per theme group (no assignee, no time), one subtask per person under it (one assignee, time logged there). GitHub keeps the full detail; ClickUp text is short plain English (format in the written brief). Iteration 4 values: list `901715162567` ("Sprint 4 (7/13 - 7/31)"), workspace `14226392`, folder `90174360968`, Department custom field `43bdc469-92f0-47b0-b4e0-b6f436734609` option AI `38f311fa-5331-415d-9839-e8028198f19b`, priority 2, tags `ai`, `internal`, `story` or `subtask`, due date in milliseconds, people with ClickUp user ids.
- The Iteration 4 push was done by throwaway scripts (`/tmp/it4-clickup-build.py`: plain-English text written by hand per feature and task, regex mapping of themes to features, hard-coded user ids; `/tmp/it4-clickup-push.py`: refuses to run when a receipt exists, writes the receipt in a `finally` block, so a half-finished push cannot be resumed by the script). Receipts exist for Iteration 3 (ids, names, assignees, issue numbers) and Iteration 4 (adds url, parent, `Owner/Repo#N`).
- IronClaude already has one kept ClickUp script, `sc-issue-protocol/scripts/clickup_claim.py` (stdlib only, environment-only configuration, token only in a header, one JSON object out, statuses, one retry on 429, no traceback; its task listing leaves closed tasks out unless asked), see `enrichment/codebase-context.md`.
- The planning design's own safety model: scripts decide and write after a read; model agents write files (never text-only returns), under a guard; one exact approval line recorded in a file with the plan hash; an approval never outlives a changed plan; the skill writes nothing outward before the approval; a failed run resumes from files. The planning skill itself writes nothing to ClickUp (D20); this nested skill is the only ClickUp writer, under its own approval lines and receipt.
- Never delete a ClickUp task: time already logged must survive. Closing = set a closed status plus a comment that says why. Tasks people made by hand (not in the mapping file) are listed and never changed without a named approval.
- The owner reads a plain-English file before anything is created, closed, moved or reassigned. The token is only in `CLICKUP_API_TOKEN`.

## Constraints

- Design only: no skill files, no ClickUp calls, no push, no GitHub writes.
- The call from the planning skill goes through a skill parameter (config field `clickup_skill`, default `iteration-clickup`, `none` skips); no fixed name in the planning skill's steps.
- It is a skill (not a script alone), lives next to the planning skill in IronClaude, and is invoked as `/sc:iteration-clickup` or from the planning skill's last step. The IronClaude rules apply: thin command, protocol skill, scripts run with `uv run --no-project python`, installed-path references only, workers write files.
- Re-runs create no duplicates; a half-finished push resumes from the mapping file.
- Plain English, no em or en dashes, every item named with repo, number and a few words.

## Success Criteria

- The design answers the eight questions of the written brief: steps (scripts versus model) and every file written; no duplicates and how a half-finished push resumes; the rollover rule per story (done, cancelled, rolled over unchanged, rolled over to a different person, dropped) and the ClickUp action for each; hand-made tasks; approval points as a plain-English file; failure handling (failed call, rate limit, item changed by hand since the preview); how the planning skill calls it and what it does if skipped; increments.
- The shape derives the Iteration 4 push (5 features, 12 tasks, 17 items) and an Iteration 3 to 4 rollover example (Iteration 3 items: parent `1dfj1yrxh1d`, subtasks `1dfj1yrxh1e` and `1dfj1yrxh1f`, the placeholders).
- Passes an independent review with no blocking finding (the grading rules of the planning design reviews).

## Open Questions

- Where does the previous iteration's story state come from (GitHub live state, the previous handoff folder, the old mapping file, ClickUp status), and which wins when they disagree?
- How does the skill read live ClickUp safely (closed tasks, subtasks, custom fields, paging) and what does it do when it cannot read it?
- How is "handled in some other way" (an issue closed as a duplicate, moved, replaced by another issue) decided without a score?
- Which approvals are separate lines (preview, push, rollover changes, hand-made tasks) and what exactly does each one quote?
- What are the kept scripts and the one shared helper, and does the Python call helper reuse `clickup_claim.py`'s request function?
- Does the mapping file hold only issue to ClickUp item, or also the text hash so a hand edit since the preview is detected?

## Enrichment Context

Codebase scan (primary tier) found one existing ClickUp script, `clickup_claim.py`, with tested conventions for environment-only configuration, token handling, retry and statuses; ClickUp appears nowhere else in IronClaude's installed primitives except the issue skill's refs and agents. Details in `enrichment/codebase-context.md`.
