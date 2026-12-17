# Citation review of design-report.md, review 1 of at most 3

- Reviewer: an independent `evidence-validator` agent (it did not write the design). It had Read, Grep and Glob only, so it could not write this file; the worker session saved its returned report here, unchanged in substance, and added the "Resolution" column.
- Document reviewed: `.dev/issues/816/worker-spec-design/design-report.md` as of 398 lines.
- Verdict: **FAIL** (2 blocking findings). Citations checked: 67. WRONG: 2. BLOCKING: 2. NOTE: 8. Unverifiable claims: 3 (the codegraph "4 symbols" figure, "the analysis file's line 706", and the two `issue-watcher.md` lines the document itself marks UNVERIFIED).
- The reviewer did not execute anything and did not check the codegraph results.

## High-risk checks (reviewer's results)

| Check | Result |
|---|---|
| (a) G-6 `cycle_id` is a required key of cycle, decision and warning lines; `stderr_fallback` lacks it | CONFIRMED (also the reset lines at `cli.py:348` carry one) |
| (b) G-1 the two exact-text tests; the placement after `day cap used` is safe | CONFIRMED |
| (c) Exit-by-reason behaviour vs `resolve_exit` and `_cycle_reason` | Matches, with flaw B1 |
| (d) Contiguity rule and race table | Sound, with notes N4 and N5 |
| (e) `stderr_fallback` key set is exactly `kind, ts, host, exit, reason` | CONFIRMED |
| (f) `gh_calls` required; `record.py:741`; `cycle.py:50` | CONFIRMED |
| (g) Exit truth table vs `cli.py:197` | CONFIRMED |

## Blocking findings

| ID | Finding (reviewer's evidence) | Resolution in the document |
|---|---|---|
| B1 | No exit-1 `cycle` line is ever written to `audit.jsonl`: `cli.py:134` is `audit.stderr_fallback("cycle_crashed", ...)`, `resolve_exit` never returns 1, the only `cycle_line` call is `cycle.py:1437`. The "(or 1)" in switch S-2 would have no effect, and rule 5's 1 is unreachable for audit lines | Verified by the worker (`cli.py:131-135`; `audit.py:57`). Section 6.1 now states it and names the age rule as the only guard; switch S-2 says adding 1 changes nothing; section 14 lists a run of crashes as invisible to W8 |
| B2 | The reader counted its own budget cut as a damaged line (section 5.2 step 4), so `skipped_lines` would be at least 1 on every log over 256 KiB, breaking the meaning of `skipped_lines` and the switch point of OQ-I4 (b) | Accepted. The partial first line of a budget cut is dropped and not counted (new decision DD-13, amendment A-8, reader test cases assert it); the budget cut stays visible through `exhausted` and the `limited` evidence code |

## Notes

| ID | Finding | Resolution |
|---|---|---|
| N1 | G-6 row: `:389-412` read as `cycle.py`; it is `audit.py` | Fixed |
| N2 | `cycle.py:733-737` is the cycle runner's `run`, not `once` | Fixed (wording) |
| N3 | `record.rearm` (`record.py:758-775`, called at `cycle.py:1061`) also changes entries, so `reset_entry` is not the only remover | Fixed in section 11.2 |
| N4 | "A torn line can only be the last line" is too strong (a short write plus a later append glues one mid-file, `audit.py:146-147`) | Fixed in section 4.3 |
| N5 | Contiguity wording did not cover a missing current file | Fixed in section 5.2 step 7 |
| N6 | UNVERIFIED marks on `:468` and `:672` although both lines were confirmed | Marks removed |
| N7 | DD-1's "design section 5.3" is the watcher design's section, not this document's | Fixed |
| N8 | `cli.py:182` and `test_cli.py:995/:1023` are `def` lines, not call sites; `test_slo_helper.py` has six call sites | Fixed |

# Review 2 of at most 3 (re-review of the fixes)

- Reviewer: a second fresh `evidence-validator` agent (it had Read, Grep and Glob only; the worker session saved its report here).
- Verdict: **PASS**. New BLOCKING findings: 0. New NOTEs: 2.
- B1: FIXED. The reviewer re-read `cli.py:128-136` (the crash path calls `stderr_fallback` and exits 1), `audit.py:389-412` (stderr only), `cycle.py:493-504` (`resolve_exit` never returns 1), the single `cycle_line(` call site at `cycle.py:1437`, and `cycle.py:1395-1396` (the stamp needs `stop_reason is None and exit == 0`; the document says "written only on exit 0", which is a true necessary condition).
- B2: FIXED. Every passage that mentions `skipped` was read; none still counts the partial first line; DD-13, A-8, the reader row of section 5.1, section 6.4 and the test list agree.
- N1 to N8: all FIXED (evidence per item in the reviewer's report: `record.py:741` and `:758`, `cycle.py:1061`, `audit.py:146-147`, `cycle.py:733-737`, `test_slo_helper.py` six call sites).
- Id inventory: DD-1 to DD-13, A-1 to A-8, G-1 to G-7, S-1 to S-3 and DC-1 are each defined once and every reference resolves; table column counts intact.
- New NOTE 1: section 5.4 pointed to section 13 for the FIFO ceiling; it is in section 14. Fixed by the author.
- New NOTE 2: section 6.3 cited `test_cli.py:1023` (a `def` line) as a `None` call; the call is at `:1031`. Fixed by the author.
- Not re-checked by either reviewer: the codegraph "4 symbols" figure, the `issue-watcher*.md` line numbers marked UNVERIFIED in section 14, and the requirements file.
