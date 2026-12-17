sha256 of the file the reader was given: cc25e0e3ac7bc4f10a52378790caef560b0f14c8698274653488c2771cf2c617
reader prompt: ./artifacts/reader-prompts/final-intake-read-6.md

(The "what held" list is shortened; disagreements, notes and not-verified lists are verbatim.)

Reader: no A-level disagreements and one O-level omission.

## Disagreements (A and O)

**O-1. A condition that changes which stop code prints (step 7, the paragraph on reads that accept a 404, and the Stops paragraph on `E-ITER-REPO-REFUSED`). Not COMPLETE-CLAIMING.**
- Text, step 7: "A read that accepts a 404 as an answer (the organization's issue fields, the identity file and the branch it is read from, the approvers folder and the trigger label) is not wrapped".
- Code: `intake.py:392-396` reads each approvers list file with `api_json_optional`, which accepts a 404. That read is wrapped in `except ghmod.GhError: continue`.
- What is wrong: the general sentence is false for the list-file reads. The text does cover them elsewhere, as "a list that cannot be read is skipped, not a stop" and in the Stops paragraph. So the parenthetical set is closed and correct, but the lead-in claim is broader than the set.
- The reader's own words: nothing else wrong that changes an action; "if you grade by 'would a reader act differently', this is closer to N than O."

## Notes (N)

- N-1. Order of two stops (steps 4, 5 and 7). `gather` calls `read_org_fields` at `intake.py:471`, then `resolve_release` at 472, then `check_review_engine` at 473. If both the issue-fields read and the review engine fail, `E-ITER-GH-READ` prints first. Step 4 is consistent: `pick_iteration` (470) runs before the issue-fields read.
- N-2. Step 8 lists what the run folder holds but leaves out four subfolders (`state.py:137`: `receipts`, `tmp`, `backup`, `guard`). "Ends when" says "four files above", which matches `ends_0` (`state.py:775-779`).
- N-3. "none is `E-ITER-NO-ITERATION`" in step 4: the code raises it for a `--iteration` title not on the board (`intake.py:215`) and for no iteration starting after today (`intake.py:221`). "none" covers both loosely.
- N-4. The code's own message for `E-ITER-GH-AUTH` mentions a scope (`intake.py:57`). The text's "no token scope is checked here" is correct. A code wording issue, not a text defect.

## What held (shortened)

Opening paragraph; step 1 (every refusal and the "not complete" examples, codes, no key path); steps 2 to 8; result line; Waits and changes (wait line, `ruling add` flags and quote span with `E-ITER-RULING-INVALID` exit 4, every `--amend` rule, facts rewrite, a stop before the run is taken in prints no `run=` or `dir=`, a not-built verb prints only `message=`, `worker --take-over`, session order, run root default); Ends when; Stops (every code and meaning; `E-ITER-USAGE` and `E-ITER-ROLE-UNRESOLVED` print no block; the `gh.py` refusal list; the encoding claims for the default branch, daily branch and trigger label; the login and list-path refusals are caught (`intake.py:437`, `:395`); the repository read turns any `GhError` into `E-ITER-REPO-UNREADABLE` exit 3).

## Not verified

- `--resume <run-id>` (no `--resume` in `iterplan.py`; only the `--run` path through `open_run` is verified).
- "gate G1": no code in the named files defines it.
- Whether `templates/record.md` has the placeholders `record_stub` fills.
- The shape of `refs/return-contract.md`, and whether `closeout.render_block` produces what the text says.
