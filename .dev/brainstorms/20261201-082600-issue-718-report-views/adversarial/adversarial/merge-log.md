# Merge Log

## Metadata

- Base: `blind/variant-A.md` (Variant A), plan `refactor-plan.md` (CH-01 to CH-22).
- Executor: merge-executor.
- Changes applied: 22 of 22 (plus one executor fix-up, see "Executor fix-up").
- Status: complete, with notes (see Post-Merge Validation and Fact Spot Check).
- Timestamp: 2026-12-01.
- Merged document: `/home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/adversarial/merged-output.md`
- Path note: the inputs were found under `adversarial/adversarial/` (blind/variant-A.md, refactor-plan.md), one level below the base dir named in the task. They were read from there. The merged document was written at the path given in the task (`adversarial/merged-output.md`).
- Format note: the provenance comment is the first line, as asked, so it sits above the `---` front matter. A strict front-matter parser will not see the front matter; move the comment below the closing `---` if that matters.

## Changes Applied

| Change | Result | Target | Provenance tag |
|---|---|---|---|
| CH-01 | APPLIED | Scope and Status, new paragraph after the verified-facts list | Variant B, point U-005, probe INV-016 |
| CH-02 | APPLIED | Scope and Status, appended to the "Architectural stance" paragraph | probe INV-015, point X-002 (inside the paragraph tag) |
| CH-03 | APPLIED | R-D1-2 replaced | Variant C, R-D1-1, probe INV-009, INV-011 |
| CH-04 | APPLIED | R-D1-5 replaced; sentence appended to R-D1-4 | Variant C R-D1-3 and Variant A R-D1-5, probe INV-010, INV-012, INV-013 |
| CH-05 | APPLIED | R-D1-8 inserted after R-D1-7 | Variant C, R-D1-5 and AT-2, probe INV-001 |
| CH-06 | APPLIED | R-D2-6 replaced | Variant C, R-D2-4, probe INV-002 |
| CH-07 | APPLIED | sentence appended to R-D2-3 | Variant C |
| CH-08 | APPLIED | R-D2-5 replaced | Variant B, R-D2-4, probe INV-005 |
| CH-09 | APPLIED | R-D2-7 replaced | Variant B, R-D2-7, probe INV-007 |
| CH-10 | APPLIED | R-D2-8 replaced | Variant A conceded flaw, probe INV-003, INV-004 |
| CH-11 | APPLIED | R-D2-13 inserted after R-D2-12 | Variant C, R-D2-3 and R-D2-7, probe INV-006 |
| CH-12 | APPLIED | R-D2-12 replaced | Variant B build order, probe INV-016 |
| CH-13 | APPLIED | two sentences appended to R-D3-2 | Variant B, R-D3-4 |
| CH-14 | APPLIED | R-D4-3 replaced | Variant C, R-D4-3 |
| CH-15 | APPLIED | gate G9 row added; sentence added to "Gates per item" | probe INV-016 |
| CH-16 | APPLIED | AT-D1-4 to AT-D1-8 inserted after AT-D1-3; AT-D2-2 replaced; AT-D2-8 to AT-D2-10 inserted after AT-D2-6 (so before AT-D2-7, as the plan said) | Variant C AT-1, AT-2, AT-5, probe INV-001, INV-006, INV-007, INV-010, INV-012 |
| CH-17 | APPLIED | Owner Decisions opening paragraph replaced; sentence added to Decision 3 context | Variant C ordering rule |
| CH-18 | APPLIED | old Decisions 4 and 5 removed; new Decision 4 (fields and limits) inserted; old Decision 6 renumbered Decision 5; "Deferred findings" paragraph added after the last decision | Variant C, points C-009, X-003, C-007, probe INV-005 |
| CH-19 | APPLIED | RK-9 to RK-12 appended | probe INV-001, INV-002, INV-003, INV-006 |
| CH-20 | APPLIED | front matter, H1, "Architectural stance of this variant" shortened, both other "this variant" replaced by "this spec" | Variant A (title) |
| CH-21 | APPLIED | Out of Scope bullet appended | Variant B, Variant C, probe INV-005 |
| CH-22 | APPLIED | `## Open Items` with four bullets appended | probe |

Formatting choices (no wording change): table rows use the base column layout, so the "(fixture)" marker of AT-D2-8 to AT-D2-10 sits in the Kind column and the first letter of the new AT test texts is capitalised; the new Decision 4 uses the base layout (bold question with Context and Risk, then "Recommended answer", then option bullets). Provenance comments for table changes sit directly after the table, because a comment inside a table breaks it. A blank line was added before the Risks-to-Out-of-Scope boundary.

### Executor fix-up (not in the plan)

- R-D3-4 said "(decision 4)". After CH-18, Decision 4 is the fields question and the D3 record question became the "Deferred findings" paragraph. The reference now reads "(Deferred findings, Owner Decisions)". This follows the task's instruction to fix references broken by the removal of Decisions 4 and 5. It is a retarget, not a pure renumber, so the orchestrator should confirm it.

## Post-Merge Validation

### Structure

- H1 plus the ten base H2 sections in the same order (Scope and Status, Requirements D1, D2, D3, D4, Dependencies and Gates, Acceptance Tests, Owner Decisions, Risks, Out of Scope) plus `## Open Items`. No H3 or deeper headings, so no level gaps.
- Tables stay well formed (no comments inside tables).
- No model names in the document (the only grep hits are `superclaude`).

### References

- R-D1-1 to R-D1-8, R-D2-1 to R-D2-13, R-D3-1 to R-D3-4, R-D4-1 to R-D4-4: every referenced id is defined.
- AT-D1-1 to AT-D1-8, AT-D2-1 to AT-D2-10, AT-D3-1, AT-D4-1: every referenced id is defined. Order note: AT-D2-8 to AT-D2-10 sit before AT-D2-7 because the plan said to insert after AT-D2-6 and keep existing order.
- RK-1 to RK-12 and G1 to G9: defined and referenced consistently.
- Decision references: decision 1 (Placement), decision 2 (Scope and Status, Gates, RK-2), decision 3 (R-D1-7, RK-6) all still point at the same questions. "Decision 6" no longer appears except in a provenance comment. Decision 2's "AT-D2-1 to AT-D2-6" and "gates G3, G4 and G5" still resolve.
- Broken reference found and fixed: R-D3-4 "(decision 4)" (see Executor fix-up).
- No other broken references.

### Contradictions

No new hard contradiction. Notes for the orchestrator:

1. Scope table row D2 still says links or "no live session" with a reason. R-D2-6 now has four cases ("session availability unknown" and "reason not recorded" as well). The row is a summary, not a requirement; not edited (not in the plan).
2. AT-D1-2 (base row, not in the plan) says the run shows "could not read entries" and "excludes nothing". R-D1-5 now says the run "says so", "excludes nothing from the unreadable part" and still processes valid entries. Slight wording drift; not edited.
3. AT-D2-4 still says the field "is clipped to the column" while R-D2-5 now says the column cut is `terminal.clip` and the FR-80 cap is a separate owner number. AT-D2-4 matches the column cut only; the cap itself is not tested by any row.
4. R-D1-5 says "the three states of FR-44 plus one" and then lists four states. The FR-44 states are empty folder, zero rows, could not read. Text kept verbatim from the plan.
5. R-D2-8 is silent on G9 beyond R-D2-12; consistent with CH-15 and CH-12.
6. Checked and clean: no "no live session: unknown", no "file shape" or "presence of entry files", no Decisions 4 or 5 about D3 or D4 as questions, no 256 or 1,024, no "this variant".

## Fact Spot Check

Repo root `/home/coder/workspaces/worktrees/IronClaude/issue-718`.

| Citation | Result | What the line says |
|---|---|---|
| settle.sh:1025-1028 | OK | requires `--key`, then a `case` that rejects any character outside letters, digits, underscore, dot, hyphen (limited character set) |
| settle.sh:1037 | OK | `if ! superclaude orchestrator report-entry --help ...` (1038-1039 print `why=surface_absent` and exit 1) |
| adapter.py:1-7 | OK | "Only three argv shapes are ever run": worker-list, the binary discovery probe, the one R2 message template |
| sanitize.py:4-5 | MISMATCH (partial) | Lines 4-5 say markup safety is not the module's job and renderers build `rich.text.Text`. They say nothing about validating link targets. The claim "the sanitiser does not validate a target" is an inference, not what the lines state |
| sanitize.py:35-40 | OK | `None` returns "", bytes decoded, any other non-str goes through `str(text)` (the null and repr behaviour R-D2-7 relies on) |
| techref:321 | OK | report entry file `<owner>__<repo>__<number>.json` (and `info/<kind>__<key>.json`) |
| techref:805-806 | OK | 805: entry fields incl. `human_assignee`, written today by nobody, "tests build entries by hand"; 806: `move_to_closed` is the only entry-file writer in the snapshot |
| techref:809 | OK | `exclude.py` removes the issue url, the entry's `pr_url` and each `orca://session/<id>`; unreduced copies for identical rerun; `closed/` and `info/` exclude nothing |
| SPEC.md:180 | OK | row 10 names `<report_state_dir>/<repo-key>__<N>.json` (the plan wrote `<repo-key>__<N>.json`) |
| SPEC.md:255 | OK | FR-44: empty folder, zero rows and "could not read" are three states |
| SPEC.md:257 | OK | FR-46: removes `"person": "clayphi"`, per-user state path, only `session_id` in entry files |
| SPEC.md:262 | OK | FR-79: missing or old file is its own state, never "no sessions"; wrong-root, old, missing each their own state |
| SPEC.md:263 | OK | FR-80: allowlist, never `recommend` or `suggested`, `how` hidden until reviewed, block fields length-capped, titles and links only while `report-entry` is absent; test examples `[bold red]x[/]` and 5,000 characters |
| SPEC.md:499 | OK | S15c includes `report-entry` |
| SPEC.md:500 | OK | S16 depends on S5, S12; owner fills the FR-80 allowlist and cap |
| SPEC.md:559 | OK | owner inputs: allowlist fields, cap value, whether `how` may show, what an "old" sweep file means |
| SPEC.md:786 | OK | Appendix B.3 action 1: restore decision; "No" means FR-45, FR-46 and FR-48 are dropped or rewritten |
| view.py:898-902 | OK | docstring: the join is exact, the question's verified `dispatch_id` against `raw.dispatch_id` of a collected row |

One more observation: the settle.sh citation range 1037-1042 already in the base (Gates section) is also supported (1042 is the `report-entry --key ... --closed` call).

## Summary

- Planned: 22
- Applied: 22
- Failed: 0
- Skipped: 0
- Extra: 1 executor fix-up (R-D3-4 reference), 1 mismatch flagged (sanitize.py:4-5), 6 notes on wording drift.

## Orchestrator edits after the merge executor (2026-12-01)

Applied to `../merged-output.md` after reading the executor's notes; no change to a requirement's meaning:

1. Moved the provenance comment below the closing `---` of the front matter so a front-matter parser sees the front matter first.
2. Scope table row D2: added the fourth session display (R-D2-6).
3. R-D1-5: reworded the lead sentence so it no longer says "three states plus one" and then lists four.
4. AT-D1-2: aligned with R-D1-5 (excludes nothing from the unreadable part and marks the result incomplete).
5. AT-D2-4: added a second case for the owner's cap value (R-D2-5).
6. R-D2-13: replaced the citation `sanitize.py:4-5` for "does not validate a target" (the executor's MISMATCH) with `sanitize.py:1-6, 27-48` and a statement of what those lines say.
7. Confirmed the executor's R-D3-4 retarget ("Deferred findings, Owner Decisions").
Open from the executor's notes and not changed: AT-D2-8 to AT-D2-10 sit before AT-D2-7 in the table (the plan said insert after AT-D2-6).
