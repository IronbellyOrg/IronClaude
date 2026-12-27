# Diff Analysis: reviewer card comparison (plan review of issue 1766, part 13)

## Metadata

- Generated: 2026-12-26T23:35Z
- Variants compared: 2 (variant 1 = reviewer-1-card, persona analyzer; variant 2 = reviewer-2-card, persona qa)
- Total differences found: 14
- Categories: structural (1), content (8), contradictions (1), unique (6), shared assumptions (2 promoted)
- The plan under review: `.dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md` ("plan"). Its source: `source.md` in the same folder ("source"). "Installer" means `src/superclaude/cli/install_user_setup.py`; "test file" means `tests/cli/test_install_user_setup.py`.
- The extra points E-1 to E-6 below come from the first-pass card (`../../reflection-card.yaml`), its blind calibration (`../../artifacts/calibrator-reply.md`) and the cut-off first reply of reviewer 1 (`../../reviewer-briefs/raw-records.md`, which is not a card). Neither reviewer card raises them as a finding; the debate must settle them too.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Card layout | Three opening lines (verdict, relation to the first-pass card, what was not checked), then the findings block only; no prose write-up per finding | Verdict, lens, what was checked, a status table, then the findings block; each claim starts with its grade word | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|---|---|---|---|
| C-001 | Task 1 keeps `test_both_copies_on_prints_how_to_remove_the_unpinned_one` (plan line 45) but requires every test to pass (plan line 53) | F1, blocking: with the plugin out of the defaults the advice still prints, so test file line 944 fails. Fix: remove that test in Task 1 | F1, blocking: Task 1 also removes the constant the test reads (plan line 41, test file line 956). Fix: move the test removal into Task 1 or combine the tasks | Low (same defect, both blocking; variant 2 adds the constant) |
| C-002 | Task 2's check that `_RENAMED_PLUGINS` is "still read at the two places in `apply_settings_defaults`" (plan line 76; also plan line 69, "lines 274 and 276 that read the map stay") | F2, blocking: only installer line 274 reads the map; line 276 reads `current.get`. The saved search cannot show two | Not raised | High |
| C-003 | Start state of the Task 3 keep tests (plan lines 91 to 95, 100) | F3, MINOR: the tests do not say that a shipped pinned plugin must be on (installer line 509). With only `legacy-tool` on, the keep tests pass before the edit. The quiet second run needs install records | F2, MAJOR and not blocking ("Medium"): the same; without a fixture that forces a catalog rewrite the required failing run cannot be produced | Medium (same defect; the labels differ) |
| C-004 | The guide sentence of plan line 115: deleting the key "makes the next install drop the kept catalog entry" | F4, MINOR: untrue when Ponytail and TypeSafe are both off, or `claude` is absent: the catalog is not rewritten | Not raised | Medium |
| C-005 | The reference search of Task 1 (plan line 37) | F5, MINOR: Task 1 never searches for the names it removes, as plan line 23 requires; the hyphen search misses `UNDERSTAND_ANYTHING_SHA` and the test names. Fix: search `understand[-_]anything` | Not raised | Medium |
| C-006 | Source check 2 (source line 22): an install over a held entry "says nothing false about it" | F6, MINOR: the new tests check commands only, never the returned message | Not raised | Medium |
| C-007 | The review's own coverage record | Not raised | F3, MINOR: the coverage matrix has no row for the source's ban on parallel work (source lines 31 to 33) | Low (a defect of the review record, not of the plan) |
| C-008 | The changelog check of the source (source line 23) against the required Unreleased entry (source line 16) | Calls the first-pass card's same point a harmless note | F4, MINOR: read literally the source allows only released changelog lines, yet requires a new Unreleased entry; clarify that the new entry is an allowed search hit | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | How many blocking findings, and how the non-blocking ones are labelled | 2 blocking (F1, F2); the four others `MINOR` | 1 blocking (F1); F2 `MAJOR` not blocking ("Medium"); F3 and F4 `MINOR` ("Note") | Medium: the verdict FAIL agrees; the count of blockers and the label of the Task 3 fixture finding do not |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | The read count in Task 2's acceptance check is wrong (F2) | High |
| U-002 | 1 | The guide sentence on dropping the kept entry is not always true (F4) | Medium |
| U-003 | 1 | Task 1 saves no search for the names it removes (F5) | Medium |
| U-004 | 1 | No test checks the installer's message (F6) | Medium |
| U-005 | 2 | The coverage matrix lacks the parallel-ban row (F3) | Low |
| U-006 | 2 | The source's changelog check contradicts its own deliverable (F4) | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| A-001 | Both cards audit Task 3 as a given part of the plan | Task 3 (keep an on-disk catalog entry while the settings name the plugin) is in scope. The source lists five deliverables and none of them is a change to the catalog writer; plan line 21 calls it an open point "decided by the worker and shown to the coordinator for approval". Neither card says whether its Task 3 findings still matter if the coordinator drops Task 3 | UNSTATED | Yes, [SHARED-ASSUMPTION] A-001 |
| A-002 | Both cards fix C-001 by removing the both-copies test in Task 1 | After that repair the `both_on` block (installer lines 486 to 504) stays in the code with no test until Task 2 removes it, and no other test breaks when Task 1 removes the constant at test file line 173. Neither card checks either | UNSTATED | Yes, [SHARED-ASSUMPTION] A-002 |
| A-003 | Both cards on Task 3 | The Claude Code documentation claim that a plugin its marketplace no longer lists cannot load | STATED (variant 1: "the Claude Code documentation claim behind Task 3 is unverified"; plan line 21: "not checked on a machine") | No |

## Extra points (for the advocates and the fault-finder)

- E-1 (cut-off first reply of reviewer 1): Task 3 keeps any on-disk entry whose id is a key of `enabledPlugins`, and `apply_settings_defaults` adds the key of every shipped default (installer lines 271 to 277). So once a release ships a pinned plugin, a later release can no longer withdraw that pin by dropping the entry: the kept entry stays for every user who has the key, at the old commit. Should plan line 21 state this consequence?
- E-2 (calibration): once the advice line is removed (Task 2), what is a user who has both copies switched on told, and where?
- E-3 (calibration): does Task 3 keep the entry for a key with the value `false` on purpose (plan line 94), and is that right for a user who switched the plugin off?
- E-4 (calibration): mirrors and other documents. Does any file outside the five named at plan line 19 hold the plugin's name in another spelling (underscore, capitals) that the closing search of plan line 140 misses? Plan lines 52 and 102 search `understand` in three files only.
- E-5 (first-pass card, Note): test file line 774 holds `Lum1104` in a fake listing; plan line 44 removes lines 778 and 793 to 802 only.
- E-6 (first-pass card, Note): plan line 24 says changed tests must fail before the product edit, but the `legacy-tool` test of plan line 43 passes before the edit (nothing ships that id).

## Summary

- Total structural differences: 1
- Total content differences: 8
- Total contradictions: 1
- Total unique contributions: 6
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Diff points that count for convergence: S-001, C-001 to C-008, X-001, A-001, A-002 = 12
- Highest-severity items: C-002
- Taxonomy: L1 (wording, labels): S-001, X-001, C-007, C-008. L2 (structure of the plan and its checks): C-001, C-005, C-006, A-001. L3 (state, guards, counts): C-002 (a count of read sites), C-003 (start state and the guard at installer line 509), C-004 (the same guard), A-002 (state left between two tasks).
