# Diff Analysis: reviewer card comparison

## Metadata
- Generated: 2026-12-25T04:02:00Z
- Variants compared: 2 (Variant 1 = reviewer-1 card, analyzer; Variant 2 = reviewer-2 card, qa)
- Total differences found: 18
- Categories: structural (1), content (7), contradictions (2), unique (6), shared assumptions (2)
- Subject of both cards: the plan `.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md` ("the plan") checked against `source.md` in the same folder ("the source").
- Focus areas: correctness, coverage, deviation-classification.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|---|---|---|---|---|
| S-001 | Presentation of findings | Short bullets per finding with a "Consequence" line, a link to the earlier first-pass finding, and a long "Checked and found sound" list | One paragraph per finding with absolute evidence paths, a deviation table that classifies every finding (all six as Drift), and an adherence summary | Low | L1 |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity | Level |
|---|---|---|---|---|---|
| C-001 | Engine lock is named after the wrong folder | F1 blocking (Safety): the update locks the Coordinator checkout's key, the scheduled job locks the folder it scans (`src/superclaude/cli/engine/worker.py:556-562`); the tests hold the same wrong lock | F2 blocking (Decision): same mechanism, same test weakness | Low (agree; reason label differs) | L3 |
| C-002 | The git filter rejects the merge call | F2 blocking (Decision): plan line 62 against line 96; accepting any `-c` would open the closed list | F1 blocking (Decision): same lines; the recording test at line 111 must describe one argument layout | Low (agree) | L3 |
| C-003 | The start check can test a different copy of superclaude | F3 blocking (Decision; flagged safety in its findings block): the calling Python, not the updated checkout | F3 blocking (Decision): same; the injected and patched tests prove exit handling only | Low (agree) | L3 |
| C-004 | The "status writes no git index" check | F5 blocking (Decision): no test makes a file's timestamp stale with unchanged content; `grep -c "index"` proves only the word | F4 blocking (Decision): one occurrence of the word cannot prove every state test asserts it; no metadata-refresh fixture | Low (agree) | L3 |
| C-005 | The "nothing calls it" test searches only `src/superclaude/` | F10 medium | F5 blocking (Decision): a caller under scripts or workflow configuration leaves the acceptance check green | Medium | L2 |
| C-006 | Existing page text that becomes false | F6 medium: interface page line 9, user guide line 119 and its exit-code list at line 129 | F6 medium, consumer-unknown: interface page line 9 only | Low | L1 |
| C-007 | Run-ledger lock wording at plan line 45 | F9 medium: untrue of the `--add` path, which holds the lock for its whole read and write (`src/superclaude/cli/sweep/ledger.py:697`); holding the lock across merge and start check can make `--add` time out | "Checked and found sound": the limitation is disclosed, and no outer job lock is required by the source | Medium | L3 |

## Contradictions

| # | Point of conflict | Variant 1 position | Variant 2 position | Impact |
|---|---|---|---|---|
| X-001 | Grade of the narrow "nothing calls it" test (C-005) | "F10, Medium" | "F5. Blocking (Decision)" | Medium |
| X-002 | Whether the ledger-lock sentence of plan line 45 is sound (C-007) | "the sentence required at plan line 45 is wrong for that job" (F9) | "The ledger-lock limitation is disclosed ... found sound" | Medium |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | 1 | F4 blocking (Safety): the command's own git time limit can kill the merge part way; exit 3 prints nothing, so the previous commit is lost, against source line 75 | High |
| U-002 | 1 | F7 medium: the branch is checked before the locks and not again after the wait | Medium |
| U-003 | 1 | F8 medium: a file deleted locally and not staged may be silently written back by the update (reasoned, not run) | Medium |
| U-004 | 1 | F12 medium: a fetch that times out has two outcomes in the plan (`fetch-failed` at line 64, exit 3 at line 126) | Medium |
| U-005 | 1 | F11 medium: "a fetch updates only the remote-tracking reference" is too narrow (FETCH_HEAD, new objects); F13 note on "no absolute path" against the required install path | Low |
| U-006 | 2 | The deviation table and adherence summary: every finding classified (Drift), counts per class, and the statement that completed-work adherence is not scored before execution | Low |

## Shared Assumptions

| # | Assumption | Source agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | [SHARED-ASSUMPTION] The command can know which folder the scheduled engine job scans, there is exactly one such job, and the state folder it uses is the default one; so "lock the scanned folder's key" is a complete repair of the engine-lock guard (state and guard assumption) | C-001 (both cards name the scanned folder as the right key) | High | UNSTATED, promoted, L3 |
| A-002 | [SHARED-ASSUMPTION] The updated checkout has its own Python environment that loads the checkout's code, so "run the start check with the checkout's interpreter" tests the new code and is the copy the scheduled jobs run (state and boundary assumption) | C-003 (both cards ask for a check of the updated checkout's code) | High | UNSTATED, promoted, L3 |

Stated, not promoted: both cards say no command or test was run; both say the live schedule was not reread (the cron line is the runbook's reading of 2026-12-23, `docs/developer-guide/sweep-engine-runbook.md:38`).

## Summary
- Total structural differences: 1
- Total content differences: 7
- Total contradictions: 2
- Total unique contributions: 6
- Total shared assumptions surfaced: 2 (UNSTATED: 2, STATED: 2 not promoted, CONTRADICTED: 0)
- Highest-severity items: U-001, A-001, A-002
- Debated diff points (denominator): S-001, C-001 to C-007, X-001, X-002, A-001, A-002 = 12
- Taxonomy: L1 S-001, C-006; L2 C-005, X-001; L3 C-001 to C-004, C-007, X-002, A-001, A-002. All three levels have points.
- Similarity check: variants are not substantially identical (6 unique contributions, 2 contradictions); the debate runs.
