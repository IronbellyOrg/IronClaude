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
