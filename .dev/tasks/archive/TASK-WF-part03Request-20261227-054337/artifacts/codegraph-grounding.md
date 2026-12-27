# Codegraph grounding

## Run state
index_state: stale (graph:stale). The plan and its reviews were grounded with Read and Grep.

## Resolved symbols
ftd/reply.py (_answered, _CHK, parse_review), ftd/grade.py (grade_review, _touches, _forbidden), ftd/difflines.py (walk), ftd/numbered_diff.py (render), ftd/arm_a_prompt.py (split_task).

## Dependents
parse_review and grading behaviour are pinned by tests/test_reply.py and tests/test_grade.py, which the plan keeps unchanged.

## Pre-check
Not run as a separate step for this package; the reviews read the named files.
