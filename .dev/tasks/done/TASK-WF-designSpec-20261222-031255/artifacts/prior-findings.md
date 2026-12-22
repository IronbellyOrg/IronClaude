review: 2 of 4

# Re-review 2 of 4: TASK-WF-designSpec-20261222-030712 against its baseline

Persisted by the coordinator from the reflect-reviewer reply (the reviewer has no write tool). The Step 1 evidence block of the reply (five diff hunks copied verbatim) is not repeated here; the same `diff -w` output is saved verbatim at /tmp/ironclaude-reflect-1101/rereview-plan.diff and in `artifacts/plan.diff` of the placed package.

All three prior blockers are resolved against the AFTER text. No new blocking finding.

## Prior blockers, re-checked against the AFTER text

- R1-F1: resolved. Task 11 now edits `tests/skills/test_issue_protocol.py` and updates `PROPOSED_SENTENCE` (lines 2880-2884) byte for byte; the trailing full stop stays in both `create.md` and the pin; the only users of the pin (`create_ref_wording_problems` at :2903, the tests at :2911 and :2914-2921) work with the new sentence.
- R1-F2: resolved. Line 108 of `refs/claim.md` is untouched; the new text sits in a separate indented line, which does not begin with `2. Write` or `1. Without`; the acceptance bullet states line 108 is pinned whole and byte-unchanged.
- R2-F1: resolved. `route_floor.py:199-204` returns False for any bug today; the new guard keeps `("not-applicable", "bug")` at `test_route_floor.py:210-212`, and an unreadable type, or a feature with an unreadable complexity, still falls through to the floor (`test_route_floor.py:196-207`).

## Findings on the changed hunks

N1 (Task 2 grid wording), Medium (MINOR in the block), origin=changed, non-blocking. The grid is defined as "the default row of `chains.md` for the same type and complexity" and "never returns `violated`"; the new clause adds unreadable-type and unreadable-complexity cases that have no row of that kind in `chains.md`. `claim.md:110` says to use the Feature complex row when the type or complexity cannot be read, but Task 2 does not say so. An implementer who picks a `/sc:workflow`-first chain for those cases would see `violated`. The existing tests at `test_route_floor.py:196-207` show the right choice (the Feature complex default row gives `held`).

N2 (start-rule table not amended for an unreadable complexity), Medium, origin=changed, non-blocking. `artifacts/revision-log.md` says R14 and R15 were amended in `source.md`, but the placed snapshot still has R14 as "bug, complex" and R15 as "type unreadable" (`source.md:107-108`) and `source.md:75` has the old wording. Task 3 (unchanged) writes the 15-row table "verbatim in substance" from `source.md` section 4, so the guide table has no row for a bug or feature whose complexity is unreadable. Tasks 1 and 2 carry the behaviour in explicit text, and `test_route_floor.py` fails a wrong implementation, so no check breaks. The earlier merged verdict named this as the non-blocking condition INV-014.

## Follow-up candidates

N1 and N2 above.

## Coverage

The five diff hunks; the three prior blockers against the real files `tests/skills/test_issue_protocol.py:2540-2689` and `:2880-2929`, `tests/issue_pipeline/test_route_floor.py:190-238`, `src/superclaude/cli/issue_pipeline/route_floor.py:195-205`, `src/superclaude/skills/sc-issue-protocol/refs/claim.md:104-115`; plan Tasks 1 to 5, 11 and 12 for consistency; `source.md` and `revision-log.md`. R1-F3, R2-F2, R1-F4, R1-F5 and R2-F3 were not re-graded, as instructed.

scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn (R1-F3 and R2-F2, both non-blocking MAJOR from review 1 and out of scope for repair)

## Findings block

```findings-v1
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the grid also covers an unreadable type and a feature or bug with an unreadable complexity (R2-F1)", "refs": ["R2-F1"], "claim": "The Task 2 grid names no chain for the unreadable-type and unreadable-complexity cases, so an implementer could pick a chain that makes 'never violated' fail."}
{"id": "N2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "the rule table of 15 rows R1 to R15 with the 8 columns", "refs": ["R2-F1"], "claim": "Task 3 still writes R14 and R15 without covering an unreadable complexity, although the revision log says those cells were amended, so the guide table does not state the rule Task 1 implements."}
{"prior": "R1-F1", "status": "resolved"}
{"prior": "R1-F2", "status": "resolved"}
{"prior": "R2-F1", "status": "resolved"}
```
