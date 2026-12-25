# Coverage matrix (UC-1)

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md`. Tasklist: the plan in the same package. Matching: exact id for parsed rows, containment (0.6) for inferred rows.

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
| REQ-1442013 | parsed | 66 | Task 14 | exact |
| REQ-1442014 | parsed | 67 | Task 14 | exact |
| REQ-1442015 | parsed | 68 | Task 12 | exact |
| REQ-1442016 | parsed | 69 | Task 8 | exact |
| REQ-1442017 | parsed | 70 | Task 13 | exact |
| REQ-1442018 | parsed | 71 | Task 11 | exact |
| REQ-1442019 | parsed | 72 | Task 15 | exact |
| INF-001 | inferred | 28 | none (best: Task 11 at 0.583) | none |
| INF-002 | inferred | 28 | Task 4 (0.600) | containment |
| INF-003 | inferred | 28 | Task 2 (0.833) | containment |
| INF-004 | inferred | 20 | none (best: Task 1 at 0.250) | none |

## Inferred requirements (Pass 2)

| Id | Quote | Citation | Match |
|---|---|---|---|
| INF-001 | "Give each project's `.dev` folder its own GitHub repository, mounted into the project as a submodule (a separate repository shown as a folder), starting with this one." | source.md:28 | none by the string rule |
| INF-002 | "Add repeatable workflows that pack old `.dev` data into single files that can still be searched and read, and remove the originals only after checking the archive." | source.md:28 | Task 4 |
| INF-003 | "First answer whether `.zip` allows reading one file without unpacking the rest; if yes, use `.zip`." | source.md:28 | Task 2 |
| INF-004 | "These must be fixed and tested before anything is moved." | source.md:20 | none by the string rule |

Summary: parsed 19 of 19 (coverage_pct 1.0000); union 21 of 23 (coverage_pct_union 0.9130); unmapped_requirements: none; unmapped_requirements_union: INF-001, INF-004; inferred 4, parsed 19, so the parse-density guard does not fire; S_dev_density 0.087.
