sha256 of the file the reader was given: c0eec552acb57b7baa3e564e186f4e8c2d7c064b2ab82b8c7784f83c6dd468a4
reader prompt: ./artifacts/reader-prompts/final-intake-read-5.md

(The "what held" list is shortened; disagreements, notes and not-verified lists are verbatim.)

Reader: no A-class disagreement; one O (an incomplete list stated as complete) and a few N items.

## Disagreements (A and O)

**O-1 (COMPLETE-CLAIMING). The set of values that can hold refused text (Stops paragraph, last section, line 28).**
- Text: "In intake the values that can hold such text are the default branch of an in-scope repository and, for a watched repository, its daily branch and its trigger label."
- The list reads as the whole set, but two more values reach the same guard:
  - Person login. It goes into the path `repos/<repo>/collaborators/<login>/permission` with no percent-encoding (`lib/intake.py:427`). `RE_LOGIN` (`lib/config.py:37`) lets a login contain the letters "orca" or the string "--hostname". `Gh.validate` refuses such a call with `E-ITER-REPO-REFUSED` (`lib/gh.py:116-127`). `people_access` catches every `GhError` and records the person's access as `unknown` (`lib/intake.py:437-438`).
  - Approvers-folder file path. `entry['path']` comes from the live listing and is not encoded (`lib/intake.py:393`). A path holding such text is refused, and the `except GhError: continue` at `lib/intake.py:395-396` skips that list. That list then counts as unread, so the rule can become `unknown` instead of `no` (`lib/intake.py:407`).
- Neither value stops the run, so the stop codes the text gives stay right. What is wrong is the claimed completeness.

## Notes (N)

- N-1 (order). Text: step 7 puts the organization's issue-fields read after the review-engine check (step 5) and the identity and branch-role reads (step 6). Code: `gather` reads the organization fields at `lib/intake.py:471`, before `check_review_engine` (`:473`) and the identity and roles loop (`:475-497`). If that read and a later step both fail, the code reports `E-ITER-GH-READ` first. The text makes no explicit order claim for these steps.
- N-2 (edge). Text: "a source without such a span is refused with `E-ITER-RULING-INVALID` (exit 4)". Code: an empty or blank `--source` is refused earlier with exit 2, "a ruling needs a source" (`lib/rulings.py:243-245`). Only a non-empty source with no quoted span gets exit 4 (`:253-254`).
- N-3. Step 8 lists what the run folder holds, but `create_run` also makes `receipts/`, `tmp/`, `backup/` and `guard/` (`lib/state.py:137-138`).
- N-4. The opening signature leaves out `--amend`, `--run` and `--session`. All three are covered later or in `iterplan.py:533-549`.
- N-5. Step 3 says it reads "full name, node id, default branch". The code also records `private`, `fork`, `fork_parent` and `push` (`lib/intake.py:121-130`).

## What held (shortened)

Opening paragraph; step 1 (every refusal and the "not complete" list); steps 2 to 8; result line; Waits and changes (wait line, `ruling add`, the quote span, every `--amend` rule, `dir=` and `run=`, `worker --take-over`, session order); Ends when; Stops (every code listed, the guard list, percent-encoding leaves only `orca`, `--hostname` and `GH_HOST`, the repository read turning every refusal into `E-ITER-REPO-UNREADABLE` exit 3).

## Not verified

- The `--resume` paragraph (line 20): not in the code named; `iterplan.py` has no `--resume` handling. The run-root default and the relative-path rule hold for a new run (`lib/intake.py:633`).
- The shipped example refused "as it stands" (depends on the example file's content).
- "gate G1: config, access and branch roles": the label G1 does not appear in the scripts. Only the `ends_0` conditions are verified.
- `refs/return-contract.md` as the block source.
- Live gh behaviour (what `gh api graphql` returns for a Project that does not exist; what `gh auth status` itself verifies).
