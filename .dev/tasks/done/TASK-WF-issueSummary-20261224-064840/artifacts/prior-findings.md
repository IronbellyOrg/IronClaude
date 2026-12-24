```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.76
citations_total: 14
citations_revalidated: 14
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: null
```

## In plain words

Background: a review of the plan for issue 1691 (the test comparison accepting a renamed test whose result changed), before any code is written.
What each answer does: No answer needed.
Risks: the plan as written would still pass a renamed test that moved into a file skipped as a whole. It needs that one repair before it is implemented.

## Coverage

The five numbered criteria each map to a task (parsed coverage 1.00): plan lines 49, 69 and 87 carry their ids. `coverage_pct_union` is 0.60 by the word-matching rule. By reading, the four unmatched inferred rows are covered by Task 1, Task 3 and the plan's Constraints.

## Findings

### F1 (Blocking: a required behaviour and its acceptance check)

A file skipped as a whole records no test ids: `tests/ci_support/record.py:136-141` only lists the file, and the comparison reads outcomes from the records (`scripts/ci_selection.py:1093-1132`), never that list. A passed test renamed into such a file, with both names listed plainly, gets an "expected" note and exit 0. This is the outcome the first criterion forbids (`source.md:53`).

Repair: an expected entry is a problem when its file (for a rename line, the new id's file) is in the skipped-file list of any candidate record, whatever the ledger says and whether or not the rename pair applies. Add one test with plain lines and one with a rename line plus a ledger row.

### F2 (Medium)

The new-test rule is judged per lane or lane group, so a skipped test that only moved lanes is refused even with a `move` ledger row. The plan states this limit (plan line 24).

### F3 (Note)

Task 1 does not say where to split a rename line whose test names hold ` -> ` (plan line 30), and no check covers it.

## Grounding Gaps

One citation was dropped by the final check: F3 first cited plan line 32, which only says where the tests go. The claim holds; line 30 is the line that describes the split.

## Known limit (follow-up candidate, not part of this issue)

A new or renamed file that skips as a whole and is not listed makes no difference in the comparison. The job-phase check also excuses skipped files (`scripts/ci_selection.py:803`).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | "Add explicit old-name to new-name pairs to the expected-differences file, with an optional reason after a tab, and compare each pair's results." | source.md:29 | containment, Task 2 |
| INF-002 | "A new test that did not pass must fail even when its name, its whole file, or an approved-change row would otherwise excuse it, unless a declared rename pairs it with an old test with the same result." | source.md:29 | none by word rule (0.58) |
| INF-003 | "Existing approved changes must keep working outside that rule." | source.md:13 | none by word rule |
| INF-004 | "no ledger edit is requested" | source.md:42 | none by word rule |
| INF-005 | "preserving optional tab-separated reasons and existing plain entries" | source.md:18 | none by word rule |

## How the review ran

Two reviewers (design lens and coverage lens) and a two-round debate; convergence 0.83. The coverage reviewer named a different model family than requested, so no claim of independently verified models is made. The rebuttals and the invariant probe came from one helper. The code index was stale, so reviewers used direct reads. No tests were run.
