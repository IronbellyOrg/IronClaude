---
topic: "TUI dashboard and report views for issue 718 (items D1 to D4) @.dev/issues/718/issue-summary.md"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-01T08:26:00Z
---

# Seed Brief: issue-718-report-views

## Problem Statement

Issue 718 (IronbellyOrg/IronClaude) collects four report-view features that the closed design in issue 655 wanted and the current plan does not cover: D1 (the daily report skips issues that already have a living-report entry), D2 (each entry shows the human assignee and links to the coordinator and worker sessions, or "no live session" with a reason), D3 (the owner picks where the report session and its state live) and D4 (keep the IronFlow copy of the report skill in step). Nothing is built. The report skill (`agent-work-report`) was removed from the default branch by PR 700 and exists only under the archive tag `archive/pr-684-agent-work-report`. The owner's comment of 2026-11-22 parks the work-report tool: D1 and D2 are on hold with it, D3 and D4 are not pursued, nothing is closed. The brainstorm must decide what a useful, honest spec for this held issue looks like: what to specify now, what to leave gated, and which questions only the owner can answer.

## Known Context

- Owner status (2026-11-22, issue comment): report tool parked; D1 and D2 on hold; D3 and D4 not pursued; restore plan in issue 720, page-server safety fix in issue 719. Backlog review (2026-11-24): still relevant, Medium/M, P3; D3 and D4 stay unpursued unless the owner changes scope; the later explicit decision wins over the older request in 720.
- Accuracy check (`.dev/issues/718/accuracy-check.md`): verdict out_of_date on status only; "nothing is built" still true. #444, #450, #665, #698, #699, #655 are closed; #716, #717, #719, #720, #409, #706 are open. PR 861 (pointer in an owner comment) is closed, not merged.
- `superclaude orchestrator report-entry` does not exist. `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037` probes it and escalates `surface_absent`; `refs/settle.md:99` (U1) says so.
- Observer code exists in `src/superclaude/cli/observe/` (view.py, render.py, sanitize.py, commands.py; questions and a question-to-session link are built behind two passed gates). It already sanitizes text and shows sessions; it has no report-entry display.
- Plan: `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`: stage S16 (observability glue) extends FR-44 to FR-47; FR-46 removes person-specific config (`"person": "clayphi"`), per-user state path, only `session_id` in entry files; FR-48 makes `report-entry` the only writer of an entry file; FR-80 shows observer entry fields only from an owner-named allowlist (never `recommend`/`suggested`), through `sanitize()`, length-capped, titles and links only while `report-entry` is absent. Appendix B.3 action 1 asks the owner whether to restore the skill (still open).
- Dependencies named by the issue and its review: restore of the report skill (#720); server safety (#719: the daily run starts `python -m http.server 8765 --bind 127.0.0.1 --directory <.dev/coordinator>` that serves the whole state folder); #716 items C14 (report-entry content) and C8 (integration): D2 must display that single record, not create a second writer or format.
- Click-to-open does not exist today; which Orca link scheme is supported must be rechecked before claiming it works (techref lines drifted; line numbers quoted in the issue are unreliable).
- Retiring the daily report is NOT approved: the issue warns it removes the surface that re-lists a waiting owner decision (OA-25a); a retirement needs a separate owner decision.
- IronFlow copy: UNVERIFIED which repo/files; never read; touching it needs an owner go; nothing may touch SuperClaude-Org.

## Constraints

- No source code, no commit, push or PR; leave changes in the working tree only; stage nothing; do not touch GitHub issues, labels or Projects (coordinator only).
- Owner decisions are asked in chat, never recorded by asking the owner to write a file.
- Do not start an item before the plan stage it extends has landed (S16 after S5 and S12; C14 first).
- One writer per entry file (`report-entry`); the display only reads.
- Security: never serve a whole state folder; no person-specific ids in shipped config; model-written fields (`recommend`, `suggested`) never shown.
- `src/superclaude/` paths must not be hardcoded in installed primitives; the spec is a design document, not an installed primitive.

## Success Criteria

- A merged requirements document that, for each of D1 to D4, states: current status (held, not pursued), what would be built if un-parked, the acceptance test (from the issue), its hard dependencies, and its restart trigger.
- The requirements separate (a) what can be specified and tested today without the restored skill (D2 display contract against the #716 C14 record, observer-side rendering rules, a fixture-based test) from (b) what is gated (D1, the D3 config change, the D4 diff).
- Every owner decision needed is listed once, each with a recommended answer and what each answer would do.
- No requirement contradicts the owner's 2026-11-22 decision (nothing restores the tool, nothing revives D3/D4).

## Open Questions

- Should the spec for D2 live in the observer (display of the #716 C14 record, buildable now against fixtures) or in the restored report skill (built only after the restore)?
- Does D1 stay a requirement at all, given the plan already says the living report supersedes the daily run (owner ruling 1 is UNVERIFIED as to who ruled)?
- Is D3 fully subsumed by FR-46 and issue 719, so it can be recorded as "closed by reference" rather than "not pursued"?
- Is D4 meaningful at all while the skill is absent; should it be recorded as dropped pending an owner answer on what "IronFlow copy" means?
- Which Orca link scheme is supported for "open session" (orca://session/<id> or other)?
- Whether to recommend the owner narrow or split issue 718 (keep D1/D2 held, retire D3/D4 explicitly) so the issue can stop being open-ended.

## Enrichment Context

- codebase (quality_tier: primary, augment search + Grep): the observer package exists and sanitizes text but never reads report entries; `report-entry` and the report skill are absent from `src/`; only closeout probes `report-entry`. Detail: `enrichment/codebase-context.md`.
- research: skipped (no external framework in the topic; quality_tier: skipped).
