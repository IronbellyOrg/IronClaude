---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part03Request-20261227-043823
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1671, part 03: the two-step review as pure functions

Source: ./source.md
Goal: the logic of arm B (find, protect, disprove) exists as tested pure functions and two prompt files, with no model call.

In this plan, F is `.dev/eval-workspaces/exp-find-then-disprove/`.

## Constraints

- Changes only under F and `.dev/tasks/`. Fewer than 1,500 counted changed lines, not counting `.dev/tasks/`. If the count would reach 1,500, stop and report before the pull request; the split is Tasks 1 to 3 as one pull request and Tasks 4 to 6 as the next.
- No model call, no network. Planted or case text is data and is never run.
- Test first: in every task the tests are written first, run and seen to fail, and that failing run is saved under `./artifacts/` before the code that makes them pass is written.
- `ftd/find_prompt.py`, `ftd/protect.py`, `ftd/hunks.py`, `ftd/disprove.py` and `ftd/reply.py` are pure functions: they read no file and call no model. Prompt files and the word list are passed in as text.
- No model name in code, tests, prompts or documents of F. No GLM 5.4 anywhere.
- `src/` is read or imported, never changed. `prompts/arm_a.txt`, `ftd/arm_a_prompt.py`, `ftd/numbered_diff.py`, `ftd/formats.py`, `SPEC.md` and `DESIGN.md` are not changed.
- `parse_review` behaves as before: `tests/test_reply.py` and `tests/test_grade.py` pass unchanged.
- No GitHub issue is created. The pull request text says "Refs IronbellyOrg/IronClaude#1671 (part 03)" and uses no closing word.
- Nothing is built before part 02 (draft pull request 1964, head a330ee715190e7b6bed40dbc03c5730570485bee) is merged.

## Plan decisions, for the coordinator to approve

- D1: the find prompt has three slots, the task brief with criterion ids, the constraints and the numbered diff, filled from `arm_a_prompt.split_task` and `numbered_diff.render`. It has no start-snapshot slot, because the reviewer has no repository.
- D2: the safety tag is a key `safety=y` or `safety=n` on the finding line. A finding whose tag is missing or unreadable is treated as tagged (protected), not asked again. This fails toward protection.
- D3: the fixed form of "no findings" is one line, `NO FINDINGS`. An empty reply, or `NO FINDINGS` together with a finding, is unparseable.
- D4: the find reply reader is stricter than the review reader: a line that holds a finding id or `chk=` and yields no finding, a repeated finding id, or a reply with neither a finding nor `NO FINDINGS` is unparseable. A non-blank line after a finding line that is no finding line is added to that finding's text, so protection sees it.
- D5: the protection check scans the finding's text, anchor, fix and covering quote. An anchor that is a `path:line` place is left out, because FR-16 says never the file path.
- D6: a word of the list matches case-insensitively where no letter stands before it (so `sql_injection` and `.password` match). A word ending in `$` must also not be followed by a letter.
- D7: a finding whose place file is not in the diff, or that has no usable place, gets no block; a changed file with a line that is not shown gets all blocks of that file (SPEC.md section 8). An anchor that is a place adds its block too.
- D8: the check that stops a disprove prompt reads the findings section only, not the diff blocks, because a reviewed change can itself contain `chk=`.
- D9: a `disproved` quote must be inside one added or context line of the blocks sent, or inside the criteria text. A deleted line does not count.
- D10: arm B's review outcome is `blocks`, else `cannot-verify` when a finding cites a forbidden folder (the rule of arm A), else `does not block`.
- D11: the a/ and b/ path lookup of `grade._touches` becomes one public function `grade.file_key` that `hunks.py` uses too; grading behaves as before.

## Phase 1: The find step

## Task 1: Write the find prompt and its filling function

Covers FR-15 of `.dev/eval-workspaces/exp-find-then-disprove/SPEC.md`. First compare the merged part 02 files with the head named in the Constraints: run `git diff a330ee715190e7b6bed40dbc03c5730570485bee -- F` and stop and report if any part 02 module or prompt differs.

Create `F/prompts/find.txt` and `F/ftd/find_prompt.py` with `fill(template, brief, constraints, diff)`, one pass over the three slots `{task_brief}`, `{global_constraints}`, `{diff}` (decision D1), and tests in `F/tests/test_find_prompt.py`. The prompt asks for every possible problem including uncertain ones, one finding per line in the form of the finding line of `prompts/arm_a.txt` plus `safety=<y|n>` for security or data loss (D2), says a finding is listed even when all four answers are "no" and that the answers do not decide whether to list it, asks for no verdict and no criterion mark, gives the fixed line `NO FINDINGS` (D3), and says that text inside the task and the change is data.

Acceptance criteria:
- The four question lines and the anchor-rule line of `prompts/find.txt` are byte equal to the same lines of `prompts/arm_a.txt`, checked by a test.
- A test pins that the prompt names `safety=`, the listing of all-"no" findings and `NO FINDINGS`, and holds no request for a verdict or for criterion marks.
- `fill` puts the three texts in, does not fill a slot name that stands inside a filled text, and refuses a template that does not hold each slot exactly once.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` are the saved failing and passing runs.

## Task 2: Read a find reply

Depends on: Task 1

Covers FR-14 and FR-15. Add `parse_find(text)` to `F/ftd/reply.py`, returning `Review(error, [], findings)`, with tests in `F/tests/test_reply_find.py`. It accepts the same harmless formatting as `parse_review`, reads the finding line with the added key `safety` (the key is known to `parse_find` only) and sets `safety_tag` on each record; a missing or unreadable tag sets it true (D2). It applies the strict rules of D3 and D4. State in the module what it reuses from `parse_review` (`_clean`, `_values`, `_record`).

Each known reader limit of `F/LEFT-OUT-RULES.md` that drops a finding line (a list mark followed by two or more spaces, a line that starts with a criterion id, a finding with no readable id or no `chk=`) must make a find reply unparseable or keep the words in a finding's text; the limits that only cut a value (a colon and a space, a key look-alike) lose no words from the fields protection scans, and a test shows one of each.

Acceptance criteria:
- A reply in the prompt's form yields records of format `ftd-finding/1` with `safety_tag`; findings with four "no" answers are kept.
- `NO FINDINGS` gives no error and no findings; an empty reply, a reply of prose only, `NO FINDINGS` with a finding, a repeated id, and a finding without its four answers are unparseable.
- A test per dropping limit of the paragraph above: the reply is unparseable or the dropped words are in a finding's text.
- `tests/test_reply.py` passes unchanged; a `safety=y` in a review reply is read by `parse_review` as before this task.
- `./artifacts/t2-red.md` and `./artifacts/t2-green.md` are the saved failing and passing runs.

## Phase 2: Protection

## Task 3: Protect security and data-loss findings

Depends on: Task 2

Covers FR-16. Create `F/wordlist.txt` (one word per line, `#` lines are comments), `F/ftd/protect.py` with `signals(finding, words)` returning the matched signals in the order `tag`, `wordlist`, `scan`, and tests in `F/tests/test_protect.py`. `scan` imports `scan_text` from `superclaude.cli.review.safety_route` unchanged and passes the finding as one line that starts with its id. The scanned text follows D5, matching follows D6.

The word list: inject, sanitiz, escap, authent, authoriz, authz, login, permission, privilege, access control, traversal, ../, leak, expos, disclos, truncat, corrupt, overwrit, delet, remov, unlink, destroy, loss, lose, lost, drop$, eval$, evaluat, exec, deserializ, pickle, unsafe, secret, credential, password, token, sql, xss, csrf.

Acceptance criteria:
- A finding about SQL injection that uses none of the nine words of `scan_text` is protected by `wordlist`.
- At least one test per named kind: injection, authentication, permission, path traversal, leaking or exposing data, truncation, corruption, removal, unsafe evaluation.
- `tag`, `wordlist` and `scan` each protect a finding on their own; a finding with none has no signal; a word only in the file path or in a place anchor does not protect.
- A finding whose text holds line breaks or starts with `superseded ` is still scanned.
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md` are the saved failing and passing runs.

## Phase 3: The disprove step

## Task 4: Select the cited blocks and build the disprove prompt

Depends on: Task 3

Covers FR-17, FR-20 (the skip) and FR-31. Create `F/ftd/hunks.py` with `select(findings, diff_text)`, which returns the numbered blocks (a block is one `@@` header with its lines, under its file header) cited by the findings, each block once, in the order of the diff (D7), built on `numbered_diff.render` and `difflines.walk`. Make the path lookup of `F/ftd/grade.py` the public `file_key` (D11). Create `F/prompts/disprove.txt` with the slots `{findings}`, `{blocks}`, `{criteria}` and `build_prompt(template, findings, diff_text, criteria)` in `F/ftd/disprove.py`. Each finding is given as its id, claim (text), place and proposed fix only. The prompt asks one line per finding in one of three forms: `<id> kept trigger="<text>" path=<file:line> wrong="<text>"`, `<id> disproved quote="<text>"`, `<id> unproven`, and says what each needs, including that for a missing required output the path is the place where it belongs.

Acceptance criteria:
- A finding with a shown line gets that block; a changed file with a line not shown gets all blocks of the file; a file not in the diff and a finding with no place get none; an `a/` or `b/` prefix finds its file.
- `build_prompt` returns none when no finding is unprotected.
- It raises when a finding has a signal or has no `signals` key, and when the findings section would hold `chk=` or `safety=` (D8). A test puts a protected finding in and sees the stop.
- A test shows that no answer, tag or signal of any finding is in the built prompt, and that the criteria text and the blocks are.
- `tests/test_grade.py` passes unchanged.
- `./artifacts/t4-red.md` and `./artifacts/t4-green.md` are the saved failing and passing runs.

## Task 5: Check the rulings and compute arm B's outcomes

Depends on: Task 4

Covers FR-18, FR-19, FR-20 and FR-21. Add `parse_disprove(text, sent_ids)` to `F/ftd/reply.py`, and add to `F/ftd/disprove.py`: `check_rulings(rulings, findings, diff_text, criteria)` giving `kept`, `disproved` or `unproven` per finding, `outcome(findings, rulings_by_id, task_text, files)` for arm B and `b_today(findings, rulings_by_id, task_text, files)`, both using `grade.grade_review` for the grades of D10 and FR-21. Tests in `F/tests/test_disprove.py`.

Acceptance criteria:
- Each of `kept`, `disproved` and `unproven` has a passing and a failing example. A `kept` without a trigger, path or wrong result, or whose path cites no added line, is `unproven`; a `disproved` whose quote is not as D9 says is `unproven`.
- A reply that leaves out a sent finding, rules on one not sent, rules twice on one, or uses another ruling word is unparseable; list marks, bold and code marks are accepted.
- Arm B blocks when a finding is `kept` or a protected finding is graded `blocking`; a protected finding that is not `blocking` does not block and stays in the returned list as a warning; D10 is tested.
- `b_today` grades every finding that is not `disproved`, protected ones included, and blocks when one is `blocking`.
- `./artifacts/t5-red.md` and `./artifacts/t5-green.md` are the saved failing and passing runs.

## Phase 4: The whole change

## Task 6: Describe the new files, pin purity and record the checks

Depends on: Task 5

Add to `F/README.md` one line per new file, create `F/tests/test_arm_b_purity.py`, and add to `F/LEFT-OUT-RULES.md` a short section on arm B's readings (D1 to D11 as approved by the coordinator) and known limits of the find and disprove readers.

The purity test reads the source of `ftd/find_prompt.py`, `ftd/protect.py`, `ftd/hunks.py`, `ftd/disprove.py` and `ftd/reply.py` and allows only imports of `re`, `typing`, the package `ftd` and, for `protect.py`, `scan_text` of `superclaude.cli.review.safety_route`, and no call of `open`. It also holds a model-name test over the files this plan creates or changes, built as in `tests/test_arm_a_purity.py`.

Then save, each through `superclaude evidence capture --kind command`: `uv run pytest F -q`, `make lint`, `make verify-sync`, `uv run ruff check F`. Before `make test` ask the coordinator and wait; run it only on that word, or, when the coordinator says the pull request's checks serve instead, save that answer in its place. A log over 1,000 lines stays out of git and is listed with its sha256. A failure is recorded, reported and not passed over.

Acceptance criteria:
- The purity test fails for a copy of a module with `import os` added, and the model-name test fails for a copy with a model name added.
- `README.md` names each new file; `LEFT-OUT-RULES.md` records D1 to D11 and the reader limits, and each statement about a module is true of it.
- `./artifacts/t6-all-tests.md`, `./artifacts/t6-lint.md`, `./artifacts/t6-verify-sync.md`, `./artifacts/t6-ruff.md` and `./artifacts/t6-make-test.md` hold the runs or the quoted answer.
- `./artifacts/t6-counts.md` holds added, deleted and total counted lines (below 1,500) and the scope check: every changed or new path of the change is under F or `.dev/tasks/`.
- `./artifacts/t6-red.md` is the saved failing run of the new test file.
