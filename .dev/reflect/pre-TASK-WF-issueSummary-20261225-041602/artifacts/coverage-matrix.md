# Coverage matrix (UC-1)

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/source.md`. Tasklist: the plan in the same package. Matching: exact id for parsed rows, containment (0.6) for inferred rows.

| Requirement | Source | Spec line | Matched tasks | Method |
|---|---|---|---|---|
| REQ-1442001 | parsed | 54 | Task 1 | exact |
| REQ-1442002 | parsed | 55 | Task 1 | exact |
| REQ-1442003 | parsed | 56 | Task 2 | exact |
| REQ-1442004 | parsed | 57 | Task 1 | exact |
| REQ-1442005 | parsed | 58 | Task 2 | exact |
| REQ-1442006 | parsed | 59 | Task 6 | exact |
| REQ-1442007 | parsed | 60 | Task 3 | exact |
| REQ-1442008 | parsed | 61 | Task 4 | exact |
| REQ-1442009 | parsed | 62 | Task 4 | exact |
| REQ-1442010 | parsed | 63 | Task 3 | exact |
| REQ-1442011 | parsed | 64 | Task 3 | exact |
| REQ-1442012 | parsed | 65 | Task 5 | exact |
| REQ-1442013 | parsed | 66 | Task 15 | exact |
| REQ-1442014 | parsed | 67 | Task 15 | exact |
| REQ-1442015 | parsed | 68 | Task 13 | exact |
| REQ-1442016 | parsed | 69 | Task 9 | exact |
| REQ-1442017 | parsed | 70 | Task 14 | exact |
| REQ-1442018 | parsed | 71 | Task 12 | exact |
| REQ-1442019 | parsed | 72 | Task 16 | exact |
| INF-001 | inferred | 28 | none (best: Task 12 at 0.545) | none |
| INF-002 | inferred | 28 | none (best: Task 6 at 0.500) | none |
| INF-003 | inferred | 28 | Task 2 (0.818) | containment |
| INF-004 | inferred | 20 | none (best: Task 1 at 0.250) | none |
| INF-005 | inferred | 81 | Task 8 (0.708) | containment |
| INF-006 | inferred | 82 | Task 8 (0.600) | containment |
| INF-007 | inferred | 83 | Task 8 (0.619) | containment |
| INF-008 | inferred | 84 | none (best: Task 12 at 0.567) | none |
| INF-009 | inferred | 85 | none (best: Task 9 at 0.524) | none |
| INF-010 | inferred | 86 | none (best: Task 5 at 0.533) | none |
| INF-011 | inferred | 87 | none (best: Task 14 at 0.542) | none |
| INF-012 | inferred | 88 | Task 13 (0.706) | containment |
| INF-013 | inferred | 89 | Task 8 (0.667) | containment |
| INF-014 | inferred | 90 | none (best: Task 15 at 0.500) | none |
| INF-015 | inferred | 94 | none (best: Task 4 at 0.462) | none |
| INF-016 | inferred | 95 | Task 11 (0.643) | containment |
| INF-017 | inferred | 96 | Task 10 (0.846) | containment |
| INF-018 | inferred | 100 | none (best: Task 2 at 0.286) | none |

## Inferred requirements (Pass 2)

| Id | Quote | Citation | Match |
|---|---|---|---|
| INF-001 | "Give each project's `.dev` folder its own GitHub repository, mounted into the project as a submodule (a separate repository shown as a folder), starting with this one." | source.md:28 | none by the string rule |
| INF-002 | "Add repeatable workflows that pack old `.dev` data into single files that can still be searched and read, and remove the originals only after checking the archive." | source.md:28 | none by the string rule |
| INF-003 | "First answer whether `.zip` allows reading one file without unpacking the rest; if yes, use `.zip`." | source.md:28 | Task 2 |
| INF-004 | "These must be fixed and tested before anything is moved." | source.md:20 | none by the string rule |
| INF-005 | "Unsaved work inside a `.dev` submodule can be lost at worktree removal. Nothing checks commits made inside `.dev` but not pushed (outside the Decide results), and nothing saves ignored files inside `.dev`, although today's backup includes them." | source.md:81 | Task 8 |
| INF-006 | "A new worktree does not fetch submodules, so `.dev` is an empty folder that workers write plain files into. No task checked or saved those files before removal." | source.md:82 | Task 8 |
| INF-007 | "A worktree with `.dev` fetched holds a `.git` file, so the cleanup script keeps it as "holds another checkout" for ever, and git may refuse to remove a worktree with submodules unless forced. No task changed either." | source.md:83 | Task 8 |
| INF-008 | "The scratch worktree test could not fail: a local scratch clone is kept as "not our repo" whatever the fix does, and archive and retire need a merged pull request. The repair must be designed together with M3, and it must say who records the layout answer after the test (a conditional answer recorded before the test must not open the move by itself)." | source.md:84 | none by the string rule |
| INF-009 | "The plan gate also reads each package as committed, so that an uncommitted delete cannot hide a failed review. That read sees nothing inside a submodule, and the only planned test used an untracked package." | source.md:85 | none by the string rule |
| INF-010 | "The large-file test ran the hook on an unstaged file, which the hook does not check, so it would always report "no change needed". An acceptance check that cannot fail is blocking." | source.md:86 | none by the string rule |
| INF-011 | "The staging rule task updated one pinning test, while other tests pin the same sentences, and its acceptance check ("no installed primitive still states the old rule") contradicted a test that requires the old words. Name the files;" | source.md:87 | none by the string rule |
| INF-012 | "A test that runs an ignore check on a path under `.dev/` would fail once `.dev` is a submodule; the search for tests that need `.dev` missed it, and the only check that would expose it ran after the move." | source.md:88 | Task 13 |
| INF-013 | "The move had no step for untracked and ignored local files already in `.dev` in existing checkouts, nor for committed `.dev` work on open branches." | source.md:89 | Task 8 |
| INF-014 | "`restore` wrote files without a write flag, although the criteria say a flag is needed to write or remove anything." | source.md:90 | none by the string rule |
| INF-015 | "Converting the old archives without updating the index and the restore instructions leaves lookup and restore pointing at removed files." | source.md:94 | none by the string rule |
| INF-016 | "The sweep task's acceptance check asked for detection (a monitor setting, a filter no tracked file selects) that its design did not add." | source.md:95 | Task 11 |
| INF-017 | "The template workflow for the new repository did not make the evidence rules file available, so the check would stop with a missing-policy error." | source.md:96 | Task 10 |
| INF-018 | "Six statements rest on knowledge of the tools and must be observed, not assumed." | source.md:100 | none by the string rule |

Summary: parsed 19 of 19 (coverage_pct 1.0000); union 27 of 37 (coverage_pct_union 0.7297); unmapped_requirements: none; unmapped_requirements_union: INF-001, INF-002, INF-004, INF-008, INF-009, INF-010, INF-011, INF-014, INF-015, INF-018; inferred 18, parsed 19, so the parse-density guard does not fire; S_dev_density 0.270.
