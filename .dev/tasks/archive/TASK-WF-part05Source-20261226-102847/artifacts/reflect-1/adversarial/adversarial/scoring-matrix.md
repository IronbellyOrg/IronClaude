## Scoring Matrix

"Plan" means `.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`; "source" means `source.md` beside it; "installer" means `src/superclaude/cli/install_mcp.py`.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L1 | Variant 2 (layout), no finding | 75% | Variant 1 has no card header and no "In plain words" section. Both advocates: about the cards only, no finding on the plan. |
| C-001 | L2 | Both (same finding) | 97% | Blocking (Decision). Plan line 166 requires a search for `prompt_for_api_key` over `src/` and `tests/` to print nothing, and plan line 137 requires a test under `tests/` that names it. Raised by both cards; blind calibration 0.90 and 0.80. Repair: search `src/` only. |
| C-002 | L3 | Variant 1 | 93% | Blocking (Decision). The stand-in servers of Task 1 write a file named after themselves (plan line 42) and nothing clears the files between the two runs, so plan line 49 can be satisfied by files of the first run; the result decides whether Task 5 is built (plan line 22). Only Variant 1; conceded by the Variant 2 advocate; blind calibration 0.96. |
| C-003 | L3 | Variant 1, grade lowered | 90% | Medium, lowered from Blocking by both advocates: the message "the stored key was replaced by a reference to `NAME`" is stated at plan line 152, so nothing required is missing; no test checks it and the plan does not say to read the old entry before the removal. |
| C-004 | L3 | Variant 1 | 88% | Medium. Plan line 152 prints the message for any replaced entry; source line 68 limits it to an entry with a typed key. An old entry may hold no key (installer lines 702-706) or sit in project or local settings. Wording of the repair: the Variant 2 advocate's three-answer form (typed key, no typed key, unknown), which the Variant 1 advocate has not seen; the judge takes it because it keeps the source's words for an entry the installer cannot read. |
| C-005 | L3 | Variant 1, repair changed | 85% | Medium. The proof covers a server in the user's settings only (plan lines 43-49) while Task 5 sends the reference for every `--scope`. Both advocates in Round 2: no third stand-in server (source line 54 chose the user's settings on purpose); the pull request says what was not proven. |
| C-006 | L2 | Variant 2 | 88% | Medium. Source line 128 requires the folder-wide run `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q` to pass; plan line 28 sends it to the coordinator and no task records its result. Only Variant 2; accepted by the Variant 1 advocate. |
| C-007 | L1 | No finding | 90% | Variant 2's F3 concerns rows of this review's own coverage record; the plan carries both obligations. Conceded by the Variant 2 advocate. Blind calibration 0.10. |
| C-008 | L2 | Neither card (first-pass card, refined in the debate) | 85% | Medium. The fresh-install dry run of plan line 140 never checks the new "is not set" text, and the dry-run cases of the key-leak test pass on today's code (installer lines 1188-1193 and 1282-1292), so "the others failing" at plan line 164 holds only per test function. |
| C-009 | L3 | Neither card (first-pass card) | 80% | Medium. The gateway comparison of Task 2 assumes a stored entry with `type: sse` and `url`; no real entry was read (`artifacts/codegraph-grounding.md` line 71) and the planned tests write the same guess. A wrong guess fails loudly on a rerun and loses nothing. Repair: Task 1 also records a stored entry. |
| X-001 | L1 | Variant 1 on the count of defects, corrected | 92% | Two blocking findings after the debate (C-001, C-002), not three (Variant 1) and not one (Variant 2). Both FAIL verdicts stand. |
| A-001 | L2 | QUALIFY (both) | 88% | The findings on Task 5 matter only when the proof succeeds; the plan is repaired now, and the proof, test-run and gateway findings apply either way. |
| A-002 | L3 | QUALIFY (both) | 85% | The stored shape of a gateway entry is a working guess, not a fact: same as C-009. |

Points outside the diff list, raised in the debate and agreed by both advocates in Round 2:

| Point | Level | Grade | Evidence Summary |
|-------|-------|-------|------------------|
| Temporary home for `tests/cli/test_install_mcp_tavily.py` | L3 | Medium | Source line 162 requires a temporary home in every test. After the key change two or three re-register tests (test file lines 197, 262, 321) read the user's settings file; the prefix of plan line 25 covers runs on this machine only. Repair: one autouse fixture. |
| "Without a shell" | L1 | Note | Plan lines 15 and 205 say it for every system; plan line 111 keeps `cmd /c` on Windows. |
| "15 call sites" | L1 | Note | Plan line 103: 15 today, 14 once Task 3 is done; no acceptance check uses the number. |
| Unused `import pytest` | L1 | Note (judge) | Plan line 177 removes only `os`. Raised by the Variant 2 advocate as Medium; with the fixture of the first row built, `pytest` stays in use, so the judge grades it a Note and folds it into the wording of plan line 177. |
| `tests/recommend/test_plugin_eval.py` | L2 | No finding | It reaches the changed check without a fake (test file lines 24-36), already starts the real program today, and the full run before the commit covers it. |

## Convergence Assessment

- Points resolved: 13 of 13 by agreement of both advocates on every grade
- Alignment: 100% on grades (13 of 13). Five repair texts (for C-004, C-005, C-008, C-009 and the Task 2 dependency line) were corrected by the Variant 2 advocate after the Variant 1 advocate's last turn; the judge takes the corrected texts
- Threshold: 80%
- Taxonomy coverage: L1 3 points, L2 4 points, L3 6 points, all covered
