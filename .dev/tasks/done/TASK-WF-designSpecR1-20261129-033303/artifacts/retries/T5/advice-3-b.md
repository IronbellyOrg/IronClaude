model: opus family: claude rung: top launch: opus family-fallback: no GPT T1 model is launchable on this install (GPT spawn path: none verified)
outcome: ready

F2.1 holds up against the stored data. Issue #289 was created at 2026-10-23T18:05:26Z (`.dev/estimation/dataset/pending/raw/IronbellyOrg__IronClaude/issues/issues-p006.json:1707`). Its only `issue_field_added` events are at 2026-11-23T23:40:24Z (`.../timeline/timeline-289-p001.json:1573-1574` and `:1605-1606`), and those events carry no field name or value (`timeline-289-p001.json:1571-1579`). The review marks all three acceptance criteria as met (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/retries/T5/review-2.md:2`), so the only blocker is the scope finding about the create-time Complexity field.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | Not missed: the review marks it met (`review-2.md:2`). The F2.1 defect sits next to these tests. The attempt filled `create_time_complexity` with the value read at acquisition (`attempt-2.diff:292-296`, `:307`, docstring `:326-327`). Its tests only check that this value is copied, with or without one `issue_field_changed` event (`attempt-2.diff:659-671`), so all 115 tests passed (`extras-2.log:15`) while 7 real records were wrong (`review-2.md:3`). | Keep every existing AC1 test. Rewrite the three complexity tests (`attempt-2.diff:652-676`) for the new rule and add the cases listed in step 4. |
| T5.AC2 | Not missed (`review-2.md:2`; the sum check is at `attempt-2.diff:204-206`). The new rule must not move a record into the ledger. | Setting the value to null and adding a flag keeps the record included. Do not add a rejection reason for this. The `len(records) + len(ledger)` check stays as it is. |
| T5.AC3 | Not missed (`review-2.md:2`; `attempt-2.diff:626-644`). | `create_time_complexity` stays in `FIELDS` (`attempt-2.diff:62`) and may be null. Add no new field, so the schema tests stay unchanged. |

differs-by: report the Complexity value as the create-time value only when the timeline proves no issue field was set, changed or removed after creation. In every other case the value is null and a flag is added. The failed attempt always kept the acquisition-time value and only added flags.

Why this rule works without knowing which field an event belongs to:
- **When a field is set at creation, its event comes within seconds.** #687 was created at 00:27:44 (`issues/issues-p002-s02.json:1313`) and its field event is at 00:27:50 (`timeline/timeline-687-p001.json:161`). #326 shows a 1-second gap (`issues/issues-p005.json:9232` against `timeline/timeline-326-p001.json:26`). #624 shows 12 seconds (`issues/issues-p003.json:1927` against `timeline/timeline-624-p001.json:161`).
- **Not knowing the field name is harmless here.** If no field event of any kind falls after that window, the current value of every field equals its value at creation.
- **#326 is caught.** It has 3 field values but 2 add events at creation and 1 add a month later (`timeline-326-p001.json:2519`), so it fails the rule.
- **#517 is caught.** Its remove and re-add (`timeline/timeline-517-p001.json:1120-1121`, `:1152-1153`) fall after the window, so it fails.
- **Changes to other fields also send the value to null.** #599 has a change event 54 minutes after creation (`timeline/timeline-599-p001.json:193-194`). The event does not say which field changed, so the value cannot be proven.

steps:
1. In `.dev/estimation/tools/records.py`, keep the acquire.py change (`attempt-2.diff:5-20`) and the rest of A2 as they were. Add a module constant `CREATE_FIELD_WINDOW_SECONDS = 60`, next to the `CLOSING_REFERENCE_WINDOW_SECONDS` pattern (`attempt-2.diff:70`). Give it a one-line comment saying observed gaps at creation are 1 to 12 seconds. This window is not one of Clay's owner values (`/tmp/impl721/brief-T5.txt:22`).
2. Replace `complexity_field` and its two flags (`attempt-2.diff:292-296`, `:323-332`) with `create_time_complexity(issue, timeline)`, which returns `(value or None, flag or None)`:
   - `stored` is the lower-cased Complexity option from `issue_field_values`. If there is none, return `(None, None)`.
   - `field_events` is every timeline event whose `event` starts with `issue_field_`.
   - The value is proven when `field_events` is non-empty, every event in it is `issue_field_added`, every one has `0 <= created_at - issue.created_at <= window`, and `len(field_events) >= len(issue_field_values)`.
   - If proven, return `(stored, None)`. Otherwise return `(None, "complexity-field-not-create-time")`.
3. In `build_record`, use that result for `create_time_complexity` and add the flag when one is returned. Drop `complexity-field-at-acquisition` and `complexity-field-changed`. Do not touch `claim_complexity`.
4. In `.dev/estimation/tools/test_records.py`, replace the tests at `attempt-2.diff:652-676`. Field events must carry `created_at`; the issue's `created` default is `2026-01-01T00:00:00Z`. Cover these cases:
   - (a) one field value plus one add at +6 s: value kept, no flag.
   - (b) the #289 shape, a single add 30 days later: null plus the flag.
   - (c) the #517 shape, an add at creation, then a later remove and re-add: null plus the flag.
   - (d) the #326 shape, two field values (Priority and Complexity) but one add at creation and one later: null plus the flag.
   - (e) a field value with no field events at all: null plus the flag.
   - (f) no Complexity value: null, no flag.
5. Run `uv run pytest .dev/estimation/tools -q` and the same lint as `extras-2.log:16`.
6. Check against the real data with a one-off `uv run python -c` (write no file). Run `records.build` on `.dev/estimation/dataset/pending/raw/IronbellyOrg__IronClaude` and confirm #289, #290, #352, #393, #571, #676, #698 and #517 now have `create_time_complexity` null with the flag, and #687 keeps "complex".
7. Change nothing outside `.dev/estimation/` and the plan package.

I did not open the issue-object field lists for all 33 records; the expected outcomes in step 6 come from the review and from the timelines I read. #331 adds its field about 7.5 minutes after creation (`issues/issues-p005.json:8536` against `timeline/timeline-331-p001.json:161`), so the 60-second window will set its value to null on purpose. That is the cautious result, not a bug.
