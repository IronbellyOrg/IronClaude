pick: advice-3-a.md; runner-up: none; reason: only passing answer
## Task 5: Build dataset records with start candidates, end and link channels

Acceptance criteria:
- T5.AC1: Tests cover: earliest-event start and tie naming; the `pre-claim`, `start=first-commit` and `updatedAt` flags; the three link channels; a close-only issue; an ambiguous link; the wall-clock flag; a claim comment with no parseable hours (rejected with a reason, never silently dropped); the population guard on an empty population, on a listed number that is not among the acquired claimed issues (fails) even when another claimed issue was acquired that is not listed, and on an acquired issue missing from the list (reported, no error) (C-007, N-3), on a non-public repository whose list is read from `survey-local.json`, and on a missing list (named error) (N-2).
- T5.AC2: Included plus excluded records equal the number of closed issues in the in-scope repositories for the run, and the test asserts the sum.
- T5.AC3: The schema test fails on a missing field, an unknown `schema_version` or a duplicate record key.

Steps:
1. In `.dev/estimation/tools/records.py`, keep the `acquire.load_pages` and `page_hashes` exact-page fix from attempt-2.diff:1-20 and attempt-2.diff:133-139. Add the constant `CREATE_FIELD_WINDOW_SECONDS = 60` next to `CLOSING_REFERENCE_WINDOW_SECONDS`, with a one-line comment saying that the field events name no field.
2. Write `create_time_complexity(issue, timeline)`:
   - Read the Complexity value the same way A2's `complexity_field` did. If it is missing, return `(None, None)`.
   - Collect every timeline event whose `event` starts with `issue_field_`.
   - Count it as proven only when all of these hold: every such event is `issue_field_added`; every one falls between `created_at` and `created_at` plus 60 seconds; and there are at least as many of them as there are entries in `issue_field_values`.
   - If proven, return `(value, None)`. Otherwise return `(None, "complexity-field-not-proven-at-create")`.
3. In `build_record`, replace attempt-2.diff:292-296 with one call to the new function, which uses the `timeline` list that is already loaded (attempt-2.diff:237). Remove the `complexity-field-at-acquisition` and `complexity-field-changed` flags. Update the docstring.
4. In `test_records.py`, replace the three field tests with the seven tests listed under T5.AC1 above. Build their timelines with `{"event": "issue_field_added", "created_at": ...}` events. Add the #289 test on the stored data, skipped when the folder is missing.
5. Run `uv run pytest .dev/estimation/tools -q` and `ruff check .dev/estimation/tools`.
6. Run a one-off check (`uv run python`, no stored output). Apply the function to the stored closed, claimed issues and confirm that #289, #290, #352, #393, #571, #676, #698 and #517 come out null with the flag. Record the count of proven against unproven values in the attempt notes as evidence for the reviewer.

differs-by: `create_time_complexity` keeps the stored field value only when the timeline proves the value was there at creation. Every current issue field must have an `issue_field_added` event within 60 seconds of the issue's `created_at`, and no field event may come later. In every other case the value is null and the record carries the flag `complexity-field-not-proven-at-create`. A1 always gave null. A2 always kept the value read at acquisition and added flags (attempt-2.diff:292-296).
