# Fix log r1-2: blocking finding B-3 of review-r1-2 (the last fix cycle)

Brief: `review/fix-brief-r1-2.md` (fix cycle 2 of 2). Review: `review/review-r1-2.md`. Editor: the single editor of revision r1.
Backups: `review/design-spec-before-fix-r1-2.md`, `review/added-by-design-before-fix-r1-2.json`. Baseline check before any edit: `Result: PASS`.

## B-3

Finding: condition 6 of DV-R7 trusted `get_task(task_id, subtasks=True)` to show every subtask, and section 19 called the subtask question "moot", but nothing shows that `GET /task/{id}` with `include_subtasks` lists a closed or archived subtask, so the one `DELETE` could still take a closed subtask with its logged time.

- (a) Applied as given. Condition 6 of DV-R7 (section 2) now says the scratch task has no subtask, "open, closed or archived", and that until `data/api-surface.json` marks verified, from a C-0 read, that `GET /task/{id}` with `include_subtasks` lists closed and archived subtasks, condition 6 fails; whenever it fails, the cleanup stops with `E-CLK-DELETE-REFUSED`, sends nothing, and the owner removes the task by hand. DV-R7's closing reason now also names the closed and archived question as UNVERIFIED. The conditions stay six: the new rule is a clause inside condition 6.
- (a), the C-0 read fact. The design has no sentence "records every write fact"; the nearest are DV-R2 ("recorded every read and write fact", section 2) and section 18's C-0 rows. DV-R2 now says the read half records first the one read fact the deletion needs (a read-only read of a parent task the owner names that has a closed and an archived subtask, or the read-only equivalent the owner chooses) and that the deletion stays refused until it is recorded. The C-0 read half's list (section 18) names that read first; the C-0 write half's "Starts after" cell says the delete step stays refused until it is recorded, and its acceptance cell deletes only when the fact is recorded and no subtask, open, closed or archived, shows. Section 18's opening paragraph says the same in one clause.
- (a), `data/api-surface.json`. Its row in section 4's data table and section 14's paragraph on the file now say that the row of `GET /task/{task_id}` with `include_subtasks` carries the status and evidence of this one more fact, UNVERIFIED until C-0's read half records it; section 14's sentence "`test_api_facts.py` holds back no call of the probe itself" now has the one exception (`probe --cleanup` sends its `DELETE` only once that fact is verified). Section 14's paragraph on the Context7 reading adds that the closed and archived part is a separate UNVERIFIED fact.
- (b) Applied as given. Section 19's row on `DELETE` and subtasks now reads "condition 6 of DV-R7 sends the `DELETE` only after a read recorded to list closed and archived subtasks shows none, and no other list, and a read that cannot show them refuses" (the review's words, with the existing "no other list" and "cannot show them" clauses kept). The new UNVERIFIED row is the review's text word for word.
- (c) Applied as given for `test_no_delete_no_time.py`: the paired negative "a scratch task with a closed subtask, and one with an archived subtask, in the fixture, each refused with no `DELETE` sent" is added, and the passing case's fixture marks the fact verified. The review's (c) names only that file; the brief also names `test_api_facts.py`, so its row gets one paired negative: with the fact UNVERIFIED, `probe --cleanup` stops with `E-CLK-DELETE-REFUSED` and sends no `DELETE`, beside the passing case with the fact verified by its C-0 fixture.
- Line 7 (review state): one sentence added that the second review (`review/review-r1-2.md`) found B-1 and B-2 fixed and one more blocking finding, B-3, which a last fix cycle applied (`review/fix-log-r1-2.md`; the text before it `review/design-spec-before-fix-r1-2.md`), and that a third and last review follows.

## Propagation

Every place that states condition 6, the conditions or the sentence the owner approves now says "no subtask, open, closed or archived" and that the deletion is refused until the fact is recorded:

- Section 1, "What it never does".
- Section 2: D8 (the decision and its "no subtask can be taken with it" reason), DV-R2, DV-R7.
- Section 4: the `data/api-surface.json` row of the data table.
- Section 5.4: the `intent` field `read`, `subtasks` is the count of open, closed or archived subtasks.
- Section 7: the idempotency row of the one `DELETE`.
- Section 10.4: the `probe-delete` paragraph. Section 10.5: the probe `results.md` block, the sentence the owner approves. Section 10.6: the "Probe delete" row.
- Section 11: the `E-CLK-DELETE-REFUSED` row of 11.2 and the code row of 11.3.
- Section 14: the `probe --cleanup` row of the verb table, rule 1, rule 2, the paragraph on the Context7 reading, the `data/api-surface.json` paragraph.
- Section 16: `test_no_delete_no_time.py`, `test_live_smoke.py`, `test_api_facts.py`.
- Section 18: the opening paragraph, the C-0 read half row, the C-0 write half row.
- Section 19: Q5's overview, the `DELETE` and subtasks row, the new UNVERIFIED row, risk 2.

Counts: the conditions stay six. The design states no count of UNVERIFIED rows, so none changes. No new code, test file, module, template, journal state, approval kind, flag or config key: `added-by-design.json` is unchanged (32 codes, 44 test files, section 16 rows 26).

## Choices

- Section 10.4 said "The first five are checked before any call". Review r1-2 named this as a loose wording point (condition 2's live list check is made by condition 6's read). Since the sentence was being rewritten, it now says "The first five are checked before any call, except that condition 2's live check of the task's list is made by condition 6's read". No other wording point of the review was applied, except "no request sent" in `test_no_delete_no_time.py`'s paired negatives, which now reads "no `DELETE` sent" as part of (c).
- Order inside the cleanup: section 7 keeps "read first; not found is `deleted-probe` with nothing sent", and the unverified fact is one more reason to refuse after that read. Section 10.4 states the two parts of condition 6 without an order. Either order sends no `DELETE` while the fact is UNVERIFIED.
- If the owner names no parent task with a closed and an archived subtask, the fact stays UNVERIFIED and only the delete step stays refused; the rest of the read half and of the write half can still be accepted. The C-0 read half row says so. This follows the brief ("the delete step stays refused until it is recorded") and keeps C-0 from waiting on a task the owner may not have.
- The review's alternative second read (`list_tasks` of the scratch list with `include_closed=true`) is not added: the review says it does not cover archived subtasks and does not replace (a).
- No new key name is invented for the fact inside `data/api-surface.json`: the design says the row carries "the status and evidence of one more fact", and the build names the field.

## Final check output

`cd D && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"`, after all edits:

```text
| codes: every REQ name is in the design and the design adds none unlisted | PASS | REQ 31 design 32; missing []; unlisted additions [] |
| lib_modules: every REQ name is in the design and the design adds none unlisted | PASS | REQ 11 design 12; missing []; unlisted additions [] |
| test_files: every REQ name is in the design and the design adds none unlisted | PASS | REQ 29 design 44; removed on purpose ['test_worker_preflight_parity']; missing []; unlisted additions [] |
| removed test files: each is a REQ name and none is still a row of section 16's test table | PASS | removed ['test_worker_preflight_parity']; section 16 rows 26; not in REQ []; still a row [] |
| added templates are rows of section 4's template table | PASS | section 4 template rows 12; added ['item-parent.md', 'item-subtask.md', 'probe-results.md']; missing [] |
| every name of added-by-design.json appears in the design | PASS | [] |
| no em or en dash | PASS |  |
| no placeholder marker | PASS |  |

Result: PASS
```

Other checks: em and en dashes in `design-spec.md` 0; the set of `E-CLK-` codes is the same as in `review/design-spec-before-fix-r1-2.md`; `design-spec.md` is 1,439 lines. Only `design-spec.md` and this log changed; `added-by-design.json` and the check script are unchanged. No ClickUp call was made.
