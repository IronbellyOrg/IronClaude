# Task 9 notes: the M-12 case (retained undiscovered entry)

Read on 2026-12-02 before writing `test_retained_undiscovered_entry_requires_all_current_guards`.

## What discovery selects

`github.argv_discover` (`src/superclaude/cli/issue_watch/github.py:289`) runs
`gh issue list --state open --label <trigger> --assignee <login> --limit 100`.
An issue that was closed, lost the trigger label or was reassigned is not discovered.
`github.discover` (`github.py:1027`) returns `truncated` at 100 or more results.

## How `seen_status` is pruned

`record.set_seen_status` (`record.py:918`) keeps only the issues in its `discovered`
argument when that argument is given. The cycle passes the discovered numbers from
`_observe` (an examined candidate) and from `_launch`. So the record of an issue that
left discovery is dropped by the first cycle that observes or launches any other issue.

## Order inside a cycle

`_recover_unknown` runs after `_discover` and before `_candidates`. In the first cycle
after an issue leaves discovery the record is still there, so the replay goes through
every current guard (the test `test_a_retained_undiscovered_entry_with_its_status_record_still_replays`
asserts that). In a later cycle, after another issue was examined or launched, the record
is gone. `_revalidate` then gives `implement_source_unknown` for an Implement item
(`predicates.implement_source_check`, `predicates.py:340`). That is a deferral, not a
definite no (M-09): the store is unchanged and the allowance is not spent.
A non-Implement entry has no source check and is not affected.

## What the named test asserts

`test_retained_undiscovered_entry_requires_all_current_guards` runs a real gate-closed
cycle in which issue 10 is launched while issue 9 is undiscovered, shows that
`seen_status[9]` is gone afterwards, opens the gate, and asserts the decision for
issue 9 is exactly `implement_source_unknown`, the entry is byte-for-byte as seeded
(`retry_at` None) and no replay was made. The Implement source skips are also covered by
`test_an_implement_source_skip_defers_without_spending_the_retry` (unknown, invalid).

## Decisions taken in Task 9 that the plan did not spell out

- A transient re-read in `_replay` (`_Transient`) defers with no store write and no
  decision line: no row of `REASON_TABLE` names it, and Task 7 fixed the nine rows.
- A definite no writes one decision line, reason `retry_not_attempted`; a stage change
  writes `retry_stage_changed`. Both close the allowance with T-14 `retry_not_attempted`.
- The definite-no set is `revalidation_failed`, `assigned_other`, `unassigned` and
  `project_mismatch` (`_DEFINITE_NO`); `_revalidate` gives a Project problem as
  `revalidation_failed`, so `project_mismatch` is listed to follow the plan's wording.
- A marker hit calls `_claim` and the pass goes on to the next entry (no halt), so a
  claimed issue that is also discovered gets a second decision line from `_candidates`.
- `_recover_unknown` is called just before `_candidates`, after the dry-run shadow and the
  candidate order are computed.
