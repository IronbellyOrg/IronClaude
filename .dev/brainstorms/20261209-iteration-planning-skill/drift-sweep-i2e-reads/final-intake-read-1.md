sha256 of the file the reader was given: 39e121690f31b1fc3f82289ecc1c9606f6a1d135d460843174bc41b1f0cef96f
reader prompt: ./artifacts/reader-prompts/final-intake-read-1.md

(The "what held" list is shortened; disagreements, notes and not-verified lists are verbatim.)

Result: one disagreement of type A, two of type O, and several notes.

## Disagreements (A and O)

**A1. "Every built verb that has a run prints the absolute run folder as `dir=`" (text line 20)**
- Text line 20 reads as a rule for every built verb.
- Code: `iterplan.py:556` starts `_intake` with `run = None`. The error handler at `iterplan.py:610-613` returns `res.run = run`, which is still `None` for a stop on `intake --run` or `intake --amend`.
- In `_main`, `intake` has `needs_run=False` (`iterplan.py:643`), so `run` stays `None`. `dir` and `run` are only added when `run` is set (`iterplan.py:411-415`).
- So a stop of `intake --run <existing run>` prints only `code=` and `message=`, with no `run=` or `dir=`, even though the run exists.
- Other verbs set `run` in `_main` at `iterplan.py:393` before they can fail, so they do print `dir=` on a stop.
- Line 28 of the text says an `intake` stop prints only `code=` and `message=`, so it agrees with the code and conflicts with line 20.
- Label: A. The claim is complete-claiming ("Every").

**O1. How "another session" is decided is missing**
- The text uses "held by another session" (line 28) and "A second session adds `worker --take-over`" (line 20). The `intake` signature (line 3) omits `--session`.
- Code: `session_id` takes `--session`, else the `ITERPLAN_SESSION` variable, else the plain word `session` (`iterplan.py:240-242`, `iterplan.py:252`).
- `intake --run` calls `state.hold(existing, ctx.session)` (`iterplan.py:563`). `hold` refuses with `E-ITER-RUN-LOCKED` (exit 4) when the lock's session differs (`state.py:179-192`).
- Label: O. A reader who resumes from a shell with a different session id gets `E-ITER-RUN-LOCKED`, and the text never says why.

**O2. Default team file for `--run` with no `--config` (text line 3)**
- The text says it "is the file recorded in the run".
- Code: the recorded file comes from `facts.json`. If the run has no `facts.json`, `recorded` is `None` and `path` becomes `None`. `config.load(None)` then loads the install default (`iterplan.py:564-575`, `config.py:128`).
- A run folder without `facts.json` can exist, because `write_new_run` writes `facts.json` last (`intake.py:635-639`) after `create_run` has made `state.json` and the lock.
- Label: O, in a rare state.

## Notes (N)

- N1. Step order of reads (text lines 5-11). Code order is `gather` at `intake.py:465-473`: auth, writer, repositories, Project and iteration, then `read_org_fields` (`intake.py:471`) and `resolve_release` (`intake.py:472`), then `check_review_engine` (`intake.py:473`), then identity files (`intake.py:475-497`). The text numbers the review engine (step 5) and roles (step 6) before the organization field read (step 7). If the organization issue-fields read fails with `E-ITER-GH-READ` and the engine is also missing, the read failure comes first. The text claims an order only inside steps 3 and 7.
- N2. Step 4. A Project whose Iteration field is missing altogether is also `E-ITER-PROJECT-FIELD` ("does not exist", `intake.py:186-193`). The text says only "not an iteration field".
- N3. Step 6. The `E-ITER-CONFIG-INVALID` refusal for an identity file is raised for any file that is not valid JSON, is not an object, or lacks a `branch_roles` object (`branches.py:57-68`). The text names only "without a `branch_roles` object".
- N4. Step 7, the 404 list (text line 11). The approver list files accept a 404 (`api_json_optional`, `intake.py:392-394`) but are wrapped, so a failure there is skipped (`intake.py:395-396`). The list of 404-accepting reads that are not wrapped leaves them out, which is correct.
- N5. Result line. Order of the printed keys is `iteration`, `repositories`, `watcher_ready`, `approver_rule`, `project_write`, `review_engine`, then `config_changes` or `unresolved_roles`, then `run` and `dir` last (`iterplan.py:615-640`, `iterplan.py:410-415`). The text names `run=` and `dir=` before `config_changes`. It does not claim an order.
- N6. Step 2 wording. The printed `E-ITER-GH-AUTH` message at `intake.py:57` says "or lacks a scope this skill needs". The code runs only `gh auth status` (`gh.py:353-358`), so the text's "no token scope is checked here" matches what the code does.

## What held (shortened)

Intro (flags, default paths, `--config` precedence, `--session-model`, nothing written before the stopping reads); step 1 (all refusals and the "not complete" list, checked against `validate`); steps 2 to 8 (auth, writer, repository order and exit codes, iteration choice, review engine, branch roles, approver rule order, run folder, umask); result line keys; Waits and changes (exit 5, `ruling add` flags, `--amend` behaviour, refused keys, node-id re-check); Ends when; Stops (codes, exit codes, `E-ITER-USAGE` exit 1 for a table error, no block for an intake stop).

## Not verified, not read

- Not verified: the `--resume` flag and its "`--config` is refused with `--resume`" rule and the lookup of `<run root>/<run-id>` (not in the driver files given); "The shipped example refused as it stands"; the claim that `record.md` is "a stub that lists the unbuilt waves" (`templates/record.md` not read); "Gate G1"; the block shape in `refs/return-contract.md` that `status --stop` prints.
- Not read: `scripts/lib/keys.py` (the `branch-role` path never calls it), `closeout.py` outside lines 30-89, `error-codes.json` outside a keyword search.
