Status: complete

# Fix log, cycle 1: design-spec.md against review-1.md

Backup before the fix: `review/design-spec-before-fix-1.md`. Review: `review/review-1.md`. REQ (`merged-requirements.md`) was not edited.

| Finding | Status (applied/adjusted/skipped) | Places edited (section) | Note |
|---|---|---|---|
| B-1 retired `rf-analyst` under D8 | adjusted | 2 (D8, DV4, errata table), 3 (`allowed-tools`), 4 (layout), 8 (agent paragraph), 10 (gate intro, review loop), 13 (R11, R21, model-skill paragraph), 14 (protocol test, repository test edits, checklist item 3), 15 (I-1), 17 (Q6, new decision 5), 18 (risk row) | Owner decision 1: one agent `iterplan-worker` with `tools: Read, Grep, Glob, Edit` replaces both `rf-analyst` and `rf-qa` (the review proposed `iterplan-analyst` with Write, keeping `rf-qa`). Five prompt kinds; issue 731 not breached, stated. |
| B-2 shell, writer login and bypass on agents reading issue text | adjusted | 8 (untrusted-text paragraph, `prepare qa` row), 10 (review loop), 14 (protocol test with paired `Bash` negative), 18 (risk row) | Owner decision 2: no read-only-login fallback for `rf-qa`, since the reviewer is now `iterplan-worker`; Edit replaces Write, so the worker fills driver stubs only. Residual added as UNVERIFIED in section 18: the checker does not see an Edit outside the run folder. |
| MED-1 DV1 lists too few REQ places | applied | 2 (DV1 text, errata table), 16.2 row 12 | Through the errata table (decision 3): DV1 changes REQ 1.1, 7.9, 9.2, 9.6, 9.7. No separate corrected-wording file; the DV1 text is the corrected rule. |
| MED-2 M17 and M33 point at sections that lacked the rule | applied | 8 (`check handoffs`: HND-5 sentence), 9 (new "What a story file repeats" paragraph, [REQ 8.3]) | Wording checked against REQ line 567 (HND-5) and REQ 8.3. |
| MED-3 "no capacity, no balancing" against the share ratio | applied | 7 | Reworded as the review says. |
| MED-4 increment boundaries | applied | 10 (G10 row), 15 | G10 needs `plan.txt` only until I-3; a blocked-by switch on is `E-ITER-CONFIG-INVALID` until I-3. |
| MED-5 fork-rule test for Project calls | applied | 14 (`test_gh.py`) | Reworded as the review says. |
| MED-6 branch-name pattern in skill behaviour | applied | 2 (DV5, errata table), 6 (new `branch_issue_pattern` row, no-literal line), 8 (`ongoing` row), 18 (identity-file row) | Owner decision 4: optional field, default none, identity file pattern wins when it holds one (format UNVERIFIED). The field check runs one way, so the extra field passes. |
| N-1 lines 59 vs 60 to 64 | applied | 2 (DV1), 10 (DV1 pointer) | Q15 already said 60 to 64. |
| N-2 "four places" | applied | 13 (R20) | Three places, named. |
| N-3 check script "not built yet" | applied | 14 | Also corrected the description: waves, gates and codes both ways; verbs, templates and config fields one way (script lines 51 to 87). |
| N-4 leftover template comment | applied | between 14 and 15 | Deleted. |
| N-5 DV1 written twice | applied | 10 | Section 10 keeps a short pointer and the `approvals.tsv` columns; the full text stays in section 2. |
| N-6 unglossed short names | applied | 2 (D8 issue 731, D11 pull request 1221), 15 (H R73, R76, R81), 18 ("procedure review 13") | |
| N-7 `ruling approve` signature | adjusted | 8 (verb row, channel sentence) | Added `--channel chat\|relay [--relayed-by NAME]`; the channel sentence now says `dashboard` is added once released (Q15), matching the signature. |
| N-8 `refs/files.md` size | applied | 4 | About 65 files, several to a line, fit the 60-line cap. |
| N-9 D5 rests on rule 12 | applied | 2 (D5 Why) | Clause added pointing to decision 3. |
| N-10 command section order | applied | 3 (Command row) | Says "section order" as `coordinator.md`; notes `closeout.md` puts STOP rules first. |
| Decision 2 registration items | adjusted | 14 (repository test edits, checklist item 3, renumbered 4 to 16), 17 (decision 5, later decisions renumbered 6 to 8 with Q1, Q3, Q13 references) | Read `tests/agents/test_agent_frontmatter_policy.py`: line 298 requires a body pin for every agent file and line 50 says a pin change needs the issue 769 owner's yes (added). A plugin copy is required only for the 17 agents the test names (lines 22 to 52; `issue-judge-*` have none), so the copy is listed as conditional, still UNVERIFIED in detail. `src/superclaude/agents/README.md` lists 3 agents as bullets, not a table, so "its line". |
| Decision 3 errata table, DV4 row | adjusted | 2 | Added REQ 3.1, 9.1, 9.2 (G5) and 9.3, which also name `rf-analyst` or `rf-qa` (counted in REQ); REQ 12.1 and 12.5 do not name them but gain the agent test and file. |
| Agent `model:` pin | applied | 8, 18 (new unverified row) | UNVERIFIED, settled at build. |

Counts: 18 review findings (2 blocking, 6 medium, 10 notes): 15 applied, 3 adjusted (B-1, B-2, N-7), 0 skipped; plus 3 owner-decision items (2 adjusted, 1 applied).

## Checks after the fix

- `uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"`: `Result: PASS` (12 of 12 checks; 31 verbs, 25 templates, 14 gates, 35 codes, 29 REQ config fields all found).
- `rf-analyst` and `rf-qa` remain only where the text says REQ names them or that `rf-analyst` was retired: D8, DV4, the errata table, Q6 and the section 18 risk row.
- No line starts with `Status: incomplete` in `design-spec.md`; its first line is `Status: complete`; no em or en dash; 814 lines (789 before).
