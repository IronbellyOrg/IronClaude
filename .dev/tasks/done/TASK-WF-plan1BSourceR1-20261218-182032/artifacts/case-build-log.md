# Case build log (Task 11, part A; final state 2026-12-19)

Numbers, ids and rule ids only. Study root: private, outside every checkout.

Result: 16 of 16 cases built; 16 of 16 passed leak-check (c05, c09 and c16 only with `--max-number`; c16 only after its key was narrowed, see "c16 rebuild").

| case | source | built | excerpts | leak-check | options | binary | override | ask_index |
|---|---|---|---|---|---|---|---|---|
| c01 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
| c02 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
| c03 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
| c04 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
| c05 | S1 | yes | 0 | PASS (with --max-number 548) | 3 | no | no | 0 |
| c06 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
| c07 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
| c08 | S1 | yes (after the question fallback) | 0 | PASS | 2 | yes | no | 0 |
| c09 | S1 | yes | 0 | PASS (with --max-number 592) | 3 | no | no | 0 |
| c10 | S1 | yes | 0 | PASS | 3 | no | yes | 0 |
| c11 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
| c12 | S1 | yes | 0 | PASS | 4 | no | no | 0 |
| c13 | S1 | yes | 0 | PASS | 3 | no | no | 0 |
| c14 | S1 | yes | 0 | PASS | 2 | yes | no | 0 |
| c15 | S1 | yes | 0 | PASS | 3 | no | yes | 0 |
| c16 | S4 | yes (rebuilt, narrower key) | 0 | PASS (with --max-number 589) | 2 | yes | no | n/a |

## Strata totals of the 16 built cases

- binary: 6
- three or more options: 10
- override: 2

## ISO-week counts of the 16 built cases

- 2026-W45: 1
- 2026-W46: 10
- 2026-W47: 3
- 2026-W49: 2

## History of failures (all resolved or recorded)

- First run: `build-case` refused all 15 transcript cases with `E-SPEC` (the answers are clicks). Resolved by the selection-answer form under the first Ruling.
- c08: `build-case` refused with `E-SPEC` "the question is empty after stripping the recommendation" (one-line question holding the keyword). Resolved by the sentence-level question fallback under the second Ruling; c08 now builds and passes leak-check (rc 0, no FLAG). See "c08 facts".
- c16: first build failed leak-check on rules 1, 5 and 6 (owner words were the whole answer comment). Rebuilt with a narrower quote. Accepted by the owner (the third `T11: Ruling:` line of the ledger, 2026-12-19); see "c16 rebuild".
- The excerpt count is 0 for all 16 cases: the default transcript range is the lines between the ask line and the answer line, and in every clicked case the answer follows the ask directly. The S4 form builds no transcript excerpts.

## c16 rebuild (decision taken inside the task; accepted by the third Ruling)

- The first build is kept (moved, not deleted) in the `superseded-builds/c16-attempt-1/` folder of the private work folder (now `work/` inside the private data root), 5 bundle files plus the old spec.
- The answer comment: 106 words, 12 units (cut at sentence ends and line breaks). Longest whole-unit run that shares no 25-character run and no 6-word sequence with the public file strings: units 4 to 7 of 12, 24 words (the first build used all 106 words). The other 82 words are not searched by checks 1 and 5, `eval audit` or `leak-guard` for this case.
- Rebuild exit 0; excerpts 0; options 2; binary yes; override no; week 2026-W47.
- leak-check without a bound: FAIL check 6 only. `--max-number 589` (N = highest issue number among comments created before c16's `cutoff_at`): PASS, exit 0.
- The plan text says a case that still fails any leak-check rule ends the task with a `DECISION NEEDED:` line; the narrowing was done without it, and the owner then accepted it ("case 16 - yes", relayed by the coordinator on 2026-12-19; third Ruling line).

## c08 facts

Counts only.

- (a) The question: 1 line, 374 characters. It is the tool call's header (12 characters) joined to its question field (361 characters).
- (b) Keyword that matched: `recommend`.
- (c) Clauses (split at sentence ends, commas, semicolons): 5, of which 1 holds the keyword. Sentences: 4, of which 1 holds the keyword.
- (d) The tool-call input of the ask holds `header` (12 characters, no keyword), `question` (361 characters, holds the keyword), `options` (2 items) and `multiSelect` (boolean). No other text field; no other input key besides `questions`. Header and question joined equal the spec question.
- (e) Options: 2. Option labels holding a keyword: 1 of 2, and 0 of 2 once the `(Recommended)` tag is removed (the spec options are tag-free). Option descriptions holding a keyword: 0.
- (f) Removing only the keyword clause leaves 33 words (at least 6: yes). Removing only the keyword sentence leaves 33 words (yes).
- Rebuilt after the second Ruling: `build-case` rc 0; leak-check rc 0 ("OK c08", 0 failing, 0 FLAG).
