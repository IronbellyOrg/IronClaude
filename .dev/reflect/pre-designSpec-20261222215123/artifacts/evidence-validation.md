# Evidence validation (Wave 5, evidence-validator agents, full re-read)

Input: `.dev/reflect/pre-designSpec-20261222215123/artifacts/citations-to-validate.md` (39 finding citations of `adversarial/merged-output.md` and 32 inferred-requirement rows of `artifacts/coverage-matrix.yaml`), plus 8 extra citations that the draft REPORT.md adds (the last section). The agents have no Write tool; the orchestrator saved their returned results here.

## Totals

- citations_total: 79 (39 finding citations, 32 inferred rows, 8 extra report citations)
- citations_revalidated: 79 (full_reread)
- citations_dropped: 1 (the extra citation 2: `source.md:104` was cited for "the pin test pins only the retry and halt forms"; the line says the pin test reads the `ledger-grammar-block` fenced text and does not name those two forms. The claim was removed from REPORT.md and from `adversarial/adversarial/refactor-plan.md`; the Medium grade of D-010 rests on the wording of Task 2 and is unchanged); line-off: 0
- Validator remark on row 3 of the finding table: the quote shows a slash where the code has a pipe; the table cell could not hold the pipe, so the quote is the same text (not a drop).
- Not checked by the validators: whether the claim of each finding is true beyond the cited lines (the debate did that); the probe notes of D-014 are labelled UNCONFIRMED in the report.

## Finding citations

| # | Finding | Verdict | What you saw | Correct range if LINE-OFF |
|---|---|---|---|---|
| 1 | F1 | KEEP | Task file line 153 builds the document in `to_json`, and line 158 says the 48 existing callers "pass unchanged". | |
| 2 | F1 | KEEP | `tests/sweep/test_cli_contract.py` line 1115 asserts the exact key set, and line 1132 reads `assert len(payload) == 15`. | |
| 3 | F1 | KEEP | `tests/sweep/test_report.py` line 2044 reads `assert set(payload) == set(PRE_706_TOP) \| {"ask_coverage"}`. The `/` in the quote stands for a `|` that was swapped out to fit the table, and the meaning is the same. | |
| 4 | F1 | KEEP | `report.py` lines 1070-1141 return the fixed top-level dict, with the `worktrees` block starting at line 1119. | |
| 5 | F2 | KEEP | `source.md` line 205 gives step (2): "shrink the existing `worktrees[].packages` lists". | |
| 6 | F2 | KEEP | Task file line 90 says `fit_budget` drops worktree rows from the display order and never mentions packages lists. | |
| 7 | F2 | KEEP | Task file line 158 says "only the new `progress` key differs", which rules out step 2's shrinking. | |
| 8 | F3 | KEEP | `source.md` line 306 says "one measured sweep on this checkout stays inside the 90 s budget". | |
| 9 | F3 | KEEP | Task file line 153 times `read_progress_inputs` on a synthetic fixture, and line 161 says "a design check, not a guarantee". | |
| 10 | F4 | KEEP | Task file line 106 hooks the call "right after `_worktree_state` has the status (line 1429)" and mentions no failure path. | |
| 11 | F4 | KEEP | `probes.py` has `_failed_worktree` returns at lines 1411, 1416, 1421 and 1427, and `_worktree_state` at line 1429. | |
| 12 | F5 | KEEP | `source.md` line 167 contains the quote "or a bound spec run whose four milestones are not all present". | |
| 13 | F5 | KEEP | Task file line 121 defines "bound" through packages only and says nothing about spec runs. | |
| 14 | F5 | KEEP | Task 10 (lines 170-176) adds no activity clause for a brainstorm-bound worktree. | |
| 15 | F6 | KEEP | `source.md` line 138 has the locator reading the first five lines of `P/source.md` and the contract status for every to-do package. | |
| 16 | F6 | KEEP | Task file line 121 has the locator reading `source.md` and `return-contract.yaml` of to-do packages. | |
| 17 | F6 | KEEP | Task file lines 137 and 143 allow only reads "of a bound package", and the wrapped-`open` test fails any path off that list. | |
| 18 | F7 | KEEP | `source.md` line 185 takes `total` from the plan's task headings, so a task with no ledger record still counts toward the total. | |
| 19 | F7 | KEEP | Task file line 45 has `parse_ledger(text)` taking only text, and line 50 expects two complete, one blocked, one untouched to give "open 2". | |
| 20 | F7 | KEEP | Task file line 60 takes task ids from the plan via `plan_task_ids`, not from the ledger. | |
| 21 | F8 | KEEP | Task file line 45 says "The module imports only the standard library". | |
| 22 | F8 | KEEP | Task file line 90 says `validate_document` applies the schema file with the installed `jsonschema` package. | |
| 23 | F8 | KEEP | `source.md` line 76 headlines 3.1 as "new, pure, no I/O, no process, no git". | |
| 24 | F9 | KEEP | Task file line 243 says "`tests/observe/test_render.py:2421` registers it". | |
| 25 | F9 | KEEP | `test_render.py` line 2421 is `test_the_ledger_panes_are_built_from_the_allowed_fields_only`, and line 2428 reads `assert used <= {` with 15 names. | |
| 26 | F9 | KEEP | Task file line 222 says `tests/observe` passes "with no edit to an existing assertion", which clashes with the guard. | |
| 27 | F10 | KEEP | Task file line 45 reads blocks after the markers, and line 53 says the pin test fails when one pattern drifts. `ledger.md` has only two markers, at lines 92 and 100. | |
| 28 | F10 | KEEP | `ledger.md` has marker 1 at line 92 (record forms) and marker 2 at line 100 (the retry and halt regexes only). | |
| 29 | F10 | KEEP | `archive_workspace.py` lines 44-67 define the header, plan, start, verdict, ruling, retry, halt, final and archive patterns, so the nine forms are real. | |
| 30 | F11 | KEEP | Task file line 97 says `make lint-architecture` passes because the constants are defined once in `progress.py`. | |
| 31 | F11 | KEEP | Makefile lines 519-522 run Check 11 with `--check-contracts src/superclaude/contracts/__init__.py --scan-paths src/superclaude/cli/`. | |
| 32 | F12 | KEEP | `merged-requirements.md` line 211 (Consumer rule 8) holds both rules: the older `observedAt` and the 30 s clock error. | |
| 33 | F12 | KEEP | Task 11 (lines 186-193) has no check for either reader time rule, and a search of the task folder found neither rule. | |
| 34 | F12 | KEEP | Task 13 (lines 214-222) has no check for either reader time rule. | |
| 35 | F13 | KEEP | Task file line 121 asks for "a per-collect memo ... shared across worktrees ... (no module-level mutable state)". | |
| 36 | F13 | KEEP | `probes.py` line 1402 is `_read_worktree(path, budget)` and has no memo parameter. | |
| 37 | F14 | KEEP | Task file line 153 lists the `to_json` inputs and names no source for `projectKey`, `worktreeKey`, `discovered` or `unreadable`. | |
| 38 | F14 | KEEP | Task file line 214 says the snapshot holds "the same document unchanged", which is the "same document unchanged" claim in the full F14 text from `merged-verdict.yaml`. | |
| 39 | F14 | KEEP | `source.md` line 200 defines `revision` and line 205 sets the 1.75 MiB budget, so the cited range backs both probe notes. | |

Totals: kept 39, dropped 0, line-off 0

I looked hard for a drop and found none. The only blemish is row 3, where the quote shows `/` in place of the code's `|` (a table-escape swap, not a wrong line). The claim column is cut at 200 characters, so for rows 37 and 38 I read the full claim text in `merged-verdict.yaml`.

## Inferred requirement rows

| # | INF id | Verdict (MATCH / DROP / LINE-OFF) | What you saw (one sentence) | Correct line if LINE-OFF |
|---|---|---|---|---|
| 1 | INF-001 | MATCH | Line 28 (D-4) has "The size budget is enforced inside `to_json` too, on the whole serialized document". | n/a |
| 2 | INF-002 | MATCH | Line 29 (D-5) has the quote word for word. | n/a |
| 3 | INF-003 | MATCH | Line 33 has the "Out of scope here" list, OD-1 to OD-5, as quoted. | n/a |
| 4 | INF-004 | MATCH | Line 70 has the "Coupling rule" sentence on `cli/observe`, `cli/sweep` and `contracts.progress`. | n/a |
| 5 | INF-005 | MATCH | Line 120 starts "No percent is stored. Unknown is JSON null plus a `reason` (a deliberate difference from the snapshot's string UNKNOWN)." | n/a |
| 6 | INF-006 | MATCH | Line 140 has "No write, no process, no git call is added (...`probes.py:1423`)". | n/a |
| 7 | INF-007 | MATCH | Line 163 has "Folder presence never binds; `PackageRecord.active` is not the activity rule". | n/a |
| 8 | INF-008 | MATCH | Line 180 has the nonconforming, truncated and `conflict` sentence as quoted. | n/a |
| 9 | INF-009 | MATCH | Line 192 has the `plan`/`implement`/`debug` sentence with `package-unbound`. | n/a |
| 10 | INF-010 | MATCH | Line 196 (step 1 of 4.5) has the quote word for word. | n/a |
| 11 | INF-011 | MATCH | Line 200 (step 5 of 4.5) has the `revision` definition as quoted. | n/a |
| 12 | INF-012 | MATCH | Line 201 has "Order for display: blocked rows first, then stage index, then `worktreeKey`; never by ratio." | n/a |
| 13 | INF-013 | MATCH | Line 205 has the (2) and (3) clauses, including "235-package lists" and "never truncate JSON text". | n/a |
| 14 | INF-014 | MATCH | Line 235 ends with the `View.progress` is None and T30 golden-file clause. | n/a |
| 15 | INF-015 | MATCH | Line 243 has "Budget 0: no band and nothing else changes. Budget 1: project row only." | n/a |
| 16 | INF-016 | MATCH | Line 244 has "No new focus mode and no new key in v1; hidden rows are reachable only through the snapshot export (recorded follow-up)." | n/a |
| 17 | INF-017 | MATCH | Line 248 has the `find_sweep_dir` order, the 4096-byte cap (INV-011) and "it runs no process and no git". | n/a |
| 18 | INF-018 | MATCH | Line 289 (T33) has the "both published files carry an identical `progress`..." clause. | n/a |
| 19 | INF-019 | MATCH | Line 292 (T36) has the same-layout-path, `min(MIN_LEDGER_ROWS, ...)` and one-line clauses. | n/a |
| 20 | INF-020 | MATCH | Line 293 (T37) has the memo bindings and 105-package fixture quote. | n/a |
| 21 | INF-021 | MATCH | Line 294 (T38) has "passes: schema version and bounds are defined once, in `contracts/progress.py`, and imported elsewhere". | n/a |
| 22 | INF-022 | MATCH | Line 295 (T39) has "finds the main checkout's `.dev/sweeps`; parity test against `scope.project_scope` on the same fixture". | n/a |
| 23 | INF-023 | MATCH | Line 305 (WP1 Scope cell) has the quote word for word. | n/a |
| 24 | INF-024 | MATCH | Line 306 (WP2 Scope cell) has the quote word for word. | n/a |
| 25 | INF-025 | MATCH | Line 306 (WP2 "Done when" cell) has "one measured sweep on this checkout stays inside the 90 s budget (measurement recorded, not assumed)". | n/a |
| 26 | INF-026 | MATCH | Line 307 (WP3 Scope cell) has the quote word for word. | n/a |
| 27 | INF-027 | MATCH | Line 308 (WP4 Scope cell) has the quote word for word. | n/a |
| 28 | INF-028 | MATCH | Line 309 (WP5 Scope cell) has the quote word for word. | n/a |
| 29 | INF-029 | MATCH | Line 311 (WP7 "Done when" cell) has the quote word for word. | n/a |
| 30 | INF-030 | MATCH | Line 312 (WP8 "Done when" cell) has the quote word for word. | n/a |
| 31 | INF-031 | MATCH | Line 347 has "It does depend on a host cron line that exists outside this repository (OD-4); the plan must state that dependency and must not install or edit it." | n/a |
| 32 | INF-032 | MATCH | Line 392 has "the plan must keep WP1 first, state the OD-4 dependency, and carry the acceptance block of the issue (`criteria.md` append) unchanged". | n/a |

Totals: match 32, drop 0, line-off 0

I found no drops. I checked each quote character by character against the live line, not just by topic. I did not check whether the quotes support the claims the rows attach to them.

## Extra citations of the draft report

| # | Verdict | What you saw (one sentence with the line) | Correct range |
|---|---|---|---|
| 1 | KEEP | Line 1315 is `def _package_active(pkg, changed)`, and lines 1317-1319 build the package-folder prefixes and return true if any changed path starts with one. | 1315-1319 |
| 2 | DROP | Line 104 says a pin test (T3) reads the `ledger-grammar-block` fenced text, but it never says the test pins only retry and halt forms. The phrase "retry and halt in the block that starts at :92" only says where those two patterns come from, and the line lists six patterns in all. | none |
| 3 | KEEP | Section 4.1 ("Binding and activity") starts at line 158. Line 163 says "Folder presence never binds", and line 167 has "or a bound spec run whose four milestones are not all present" inside the worktree-activity rule that starts at line 166. | 163-169 |
| 4 | KEEP | Line 176 reads "Header (`# implement ledger — source: ...`), `PLAN: sha256=...` pins, `FINAL:` and archive markers are bookkeeping records", and line 174 says "every record legal". | 176 |
| 5 | KEEP | Line 294 is the T38 row: `make lint-architecture` "passes: schema version and bounds are defined once, in `contracts/progress.py`". | 294 |
| 6 | KEEP | Line 45 says "six compiled patterns" and lists seven names (start, verdict, Ruling, retry, halt, `PLAN:` pin, `FINAL:`). It also says the test reads "the fenced blocks that follow the `ledger-grammar-block` markers", and line 53 says the pin test fails when one pattern is edited to drift. | 45-53 |
| 7 | KEEP | Task 11 (heading at 182, body and criteria at 186-193) and Task 13 (214-222) mention neither an older `observedAt` being shown as newer nor a 30 s clock-ahead error. Task 13 only lists "the age in seconds, the stale flag and the coverage" at line 214. | 186-193 and 214-222 |
| 8 | KEEP | Line 97 reads "`make lint-architecture` passes, because the schema version and the byte bounds are defined once in `src/superclaude/contracts/progress.py` and imported elsewhere." | 97 |

Totals: 8 checked, 7 KEEP, 1 DROP (#2), 0 LINE-OFF.

I did not check item 7 against the rest of the plan. I only confirmed the two rules are absent from the ranges cited.
