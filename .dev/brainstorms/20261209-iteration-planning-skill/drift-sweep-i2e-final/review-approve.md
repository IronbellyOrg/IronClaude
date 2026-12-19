# Task 11 final reads: review-approve (review.md, approve.md)

Reader reports: `drift-sweep-i2e-reads/final-review-read-1.md` to `final-review-read-4.md` and `final-approve-read-1.md`. Reader prompts: `.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts/final-review-read-1.md` to `-4.md` and `final-approve-read-1.md` (the four review prompts are identical: the file and the code list did not change between reads). Pins to apply: `/tmp/i2e/pins-review-approve.md`. The entry sha256 of `review.md` matched the ledger (`331cbd6e...`), and `approve.md` matched too (`a3ca991b...`).

## Final read: review.md

Text: `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md`.

Code read (whole functions): `scripts/iterplan.py` (`_prepare_qa`, `_qa_round`, `_check_qa`, `_brief`, `_ruling_approve`, `_approve`, `_worker` `--end-check`, `_main`), `scripts/lib/workers.py` (`start_wave`, `register_worker`, `end_check`, `failed_jobs_stall`, `abandon_started`, `reset_wave`, `worker_ids_for`), `scripts/lib/state.py` (`check_overwrite`, `worker_started`, `install_hashes`, `check_install`, `refuse_if_stopped`), `scripts/lib/qa.py`, `scripts/lib/review.py`, `scripts/lib/brief.py` (token parsing), `src/superclaude/cli/review/ledger_cmd.py` (`EXIT_BY_DECISION`, the verdict verb), `ledger.py` (`defer`, `strictest` inputs, `apply_revision`), `merge_cmd.py`. The review engine code (`W/src/superclaude/cli/review/`) was on the reader code list this round (it was missing in the earlier reads); `S/scripts/lib/ledger.py` does not exist.

Carried leads:
- Task 7 note, `prepare qa` reset and the link slice workers' rows: HOLDS as an omission. `_qa_round` (`iterplan.py:1963-1964`) calls `reset_wave` for every `prepare qa` whenever the wave has any worker row (not only a rerun of the same round), `reset_wave` (`workers.py:619-633`) abandons every `started` or `filled` row of wave 4 (the link slice workers' rows included, `iterplan.py:1353-1355`), removes the wave's pointers and drops its start record, and `start_wave` records it again (`workers.py:253-275`). The text said the reset happens only as part of "`prepare qa` run again for the same round". Changed (edit f1).
- Earlier-read statements on `resolved_check`, `defer` without a category check, `accept-findings`, the cap and the ledger states, now read against the engine code: HOLD as written (`ledger.py:363-371, 385-395`; read 1 to 4 compared them and reported no disagreement).

Events in order:
- edit f1 (sha256 c57db48a2145144eaeea9b467ebf7999d66a15126936eaa4f6bbb55868deee58): the lead above.
- final read 1: file sha256 c57db48a..., reported 2 (A=0, O=2, N=2), held 2, changed: 
  - O1 text line 11 "Exit 0 is PASS."; code `ledger_cmd.py:13, 109` (`EXIT_BY_DECISION` PASS 0, REVISE 10, ESCALATE 11). The text named only exit 0. Changed: says exit 10 is REVISE and exit 11 is ESCALATE.
  - O2 text line 13 "counts a row at the strictest category among its members' reports"; code `review.py:261-263` (a row with no members counts at its own stored category, `other` when it has none). Changed: the clause is stated.
- edit f2 (sha256 67a55391c985ba64437e6be557080afc1ec1a6665f3497e87e57807b34d35dce)
- final read 2: file sha256 67a55391..., reported 1 (A=0, O=1, N=3), held 1, changed:
  - O1 text step 1 (the ordered refusals of `prepare qa`; step 3 gave the installed-file cause only to `worker --end-check`); code `iterplan.py:1963-1965`, `workers.py:253-275` (`start_wave`), `state.py:687-705` (`check_install`, `install_hashes` at 663-678): when `prepare qa` records the wave's start it compares the installed scripts, data, templates, agent copy, guard script and config with the run's recorded baseline; a difference writes the run's stop, raises `E-ITER-OVERWRITE-REFUSED` (exit 4) and every later verb refuses (`state.py:716-723`). The text said nothing. Changed: a sentence after "registers one reviewer".
- edit f3 (sha256 6137ab3fc58d378000c41c680bf56eacc2e3288b80b0ca320589d8b84bbaf695)
- final read 3: file sha256 6137ab3f..., reported 1 (A=0, O=1, N=3), held 1, changed:
  - O1 the new sentence says the compare is made; code `state.py:689-691` (`check_install` returns without comparing when `state.json` holds no install baseline) and `workers.py:253-255` (no compare when the wave already has a start record; the sentence already says "when it records the wave's start"). Changed: "(the compare is skipped when the run has recorded none)".
- edit f4 (sha256 b9b588728518cc1d35fb18050a9bb945af19f91079df6292f72897eb3c861423)
- final read 4: file sha256 b9b58872..., reported 0 (A=0, O=0, N=4), held 0, changed: nothing. Notes (not changed, no condition a reader would act on): a claim that is not a string or is whitespace only is also refused (`review.py:126-131`); the `prior` check is an overlap of anchor spans (`review.py:184-196`); the candidate hash is compared with the candidate file on disk (`review.py:214`); the candidate parts check also covers the `Status: complete` rule, which the text states in the same step. Not verified by the reader: `refs/cards.md`, `refs/approve.md`, `refs/links.md`, `vocabulary.json`, the templates.

LAST READ: final read 4, 0 disagreements that hold. Order: last edit (f4), then last read (final read 4), no edit after it. Final sha256 b9b588728518cc1d35fb18050a9bb945af19f91079df6292f72897eb3c861423.

LEFT: none for the text. Observed, not claimed in the text: the `review.py` docstrings (lines 6 and 400) name `publish-prep` as a caller of `refuse_while_blocking`, but the code calls it only from `brief`, `ruling approve` and `apply.check_approved` (`apply.py:85`). Pins to add are in `/tmp/i2e/pins-review-approve.md`; no existing review pin was broken by these edits (a test run showed many failing review.md pins at the time, from other workers' edits and stale pins; not mine to fix here).

## Final read: approve.md

Text: `src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md`.

Code read (whole functions): `scripts/lib/live.py`, `writeplan.py`, `brief.py`, `rulings.py`, `review.py`, `qa.py`, `state.py`, `tables.py`, `keys.py`, `gh.py`, `data/error-codes.json`, `data/vocabulary.json`, `scripts/iterplan.py` (`_live`, `_plan_writes`, `_brief`, `_ruling_approve`, `_approve`, `_apply` for its `check_approved` call, `_main`, `_error_result`), `scripts/lib/apply.py` (`_time`, `check_approved`), `src/superclaude/cli/review/ledger.py`.

Carried leads:
- `--at` uses `datetime.fromisoformat` (not strict ISO 8601): HOLDS, and it changes what a reader would do. `_approve` (`iterplan.py:2261-2266`) accepts whatever `datetime.fromisoformat` accepts after `Z` becomes `+00:00`, so a date alone and a time with no zone pass. The time is stored as given (`iterplan.py:2328`). `apply --approved` (`apply.py:74-79`, `_time` at 41-42) compares the newest live read's `read_at` (always written with a trailing `Z`, `state.py:74-75`, `live.py:370`) with the approval time; a time with no zone cannot be compared with one that has a zone, so Python raises `TypeError`. `_apply` catches only `BriefError` and `QaRefused` (`iterplan.py:2392`) and `_main` catches `UsageError` and `KNOWN_ERRORS` (which has no `TypeError`), so the failure has no error code. The text said only "an ISO 8601 time". Changed (edit f1): a sentence at the end of step 5 states the check, and says to give `--at` with `Z` or an offset because of the later comparison. The reader of final read 1 read `apply.py:41-42, 74-84` and found the sentence equal to the code. Open code question for the owner below.
- Line 54 list does not name a switched-off `approved` kind: does not hold as a change of what a reader would do. `writeplan.py:466` (`elif on("approved")`) plans no row when `approved` is switched off and adds no "start left to a person" line; the text states the switched-off rule for every kind in the write plan section ("A kind switched off in the config is not planned"). Nothing changed; the read of this round did not report it either.

Events in order:
- edit f1 (sha256 9bae6bf021c786ed582c74ab74fd9e6bc745a35dd1704791bf0c4b927b46f23a): the `--at` sentence.
- final read 1: file sha256 9bae6bf0..., reported 0 (A=0, O=0, N=3), held 0, changed: nothing. Notes (not changed): "blocking row" in the approval line paragraph means the strict rows (step 4 spells the categories out); the list of recorded fields in step 5 does not name the row id and the line (the line is named as recorded); "already approved" is any value in the Approved field (`writeplan.py:359-366`, `live.py:208-217`). Not verified by the reader: `refs/review.md`, `apply.py` beyond the time comparison, `datetime.fromisoformat` on a date alone (not run).

LAST READ: final read 1, 0 disagreements that hold. Order: last edit (f1), then last read (final read 1), no edit after it. Final sha256 9bae6bf021c786ed582c74ab74fd9e6bc745a35dd1704791bf0c4b927b46f23a.

LEFT: none for the text.

OPEN CODE QUESTION (for the owner, text states what the code does): text step 5 of `refs/approve.md` ("`--at <ISO time>`"); code `iterplan.py:2261-2266` (`ruling approve` accepts any string `datetime.fromisoformat` accepts, including a date alone and a time with no zone) against `apply.py:74-79` (`apply --approved` compares the approval time with the newest live read's time, which has a zone). A time with no zone passes the first check and then raises an uncaught `TypeError` at `apply --approved`, after the earlier checks passed. Decision for the owner: make `ruling approve` refuse a time with no zone (or read it as UTC), or catch the error in `apply`; until then the text tells the reader to give `Z` or an offset.
