# Diff Analysis: reviewer card comparison (plan review before execution)

## Metadata
- Generated: 2026-12-27
- Variants compared: 2 (variant-1 = reviewer-1-card.yaml, analyzer, claude-sonnet-5-6; variant-2 = reviewer-2-card.yaml, qa, claude-haiku-5-5, reply cut off, rows recovered from its deviation table)
- Total diff points: 7
- Categories: structural (1), content (2), contradictions (2), unique (2, the same items as C-001 and C-002), shared assumptions (2)
- Focus: correctness, coverage, deviation-classification

## Shared finding (not a diff point)
Both cards: plan line 56 says backup_if_differs is called only inside install_keep.py; src/superclaude/cli/install_hooks.py:307 also calls it and the plan forbids editing that file. The orchestrator re-checked with a search of src/superclaude/cli: confirmed.

## Structural Differences
| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Card completeness | 4 findings, includes minor ones | 3 findings, all major; reply truncated | Low |

## Content Differences
| # | Topic | Variant 1 | Variant 2 | Severity |
|---|-------|-----------|-----------|----------|
| C-001 | tests/cli/test_install_failures.py is missing from the Task 2 test run (plan line 57) | minor finding | silent | Medium |
| C-002 | The planned shared function does not say what happens when _copy_tree has backups=None (plan line 49) | minor finding | silent | Low |

## Contradictions
| # | Point of Conflict | Variant 1 | Variant 2 | Impact |
|---|-------------------|-----------|-----------|--------|
| X-001 | The plan never requires `make test` to pass before the change is recorded (source.md line 48; plan line 24) | minor, not blocking | major, blocking | High |
| X-002 | The plan drops the pull request wording "Refs ...#1766 (part 11)", no closing word (source.md line 48) | minor, not blocking | major, blocking | Medium |

## Unique Contributions
| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | variant-1 | test_install_failures.py forces copy errors in four of the changed installers but is not in the Task 2 run | Medium |
| U-002 | variant-1 | None handling for the saved-copy list | Low |

## Shared Assumptions
| # | Source agreement | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | Both report one unsatisfiable check only | Every other acceptance check in the plan (guard-goes-red run line 58, diffstat line 59, ruff line 60, make lint and sync line 72, the commands row line 37) can pass | UNSTATED | yes |
| A-002 | Neither objects to plan line 51 | Keeping parent-folder creation in the caller while one shared function does skip, save and copy keeps behaviour unchanged, although the folder creation must then run before the call (also for kept files, and before the save) | UNSTATED | yes |

## Grading rule used (from the coordinator)
Blocking only if a decision, required step or acceptance check would change, or data or safety is at risk. A full test run that the constraints already place in the coordinator's hands, and pull request wording that the launch order already fixes, are graded honestly by that rule. Grades: "Blocking (Decision|Missing|Safety)", "Medium", "Note".
