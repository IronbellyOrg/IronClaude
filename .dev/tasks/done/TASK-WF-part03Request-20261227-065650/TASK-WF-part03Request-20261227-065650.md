---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part03Request-20261227-065650
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1671, part 03: the two-step review as pure functions

Source: ./source.md
Goal: the logic of arm B (find, protect, disprove) exists as tested pure functions and two prompt files, with no model call.

In this plan, F is `.dev/eval-workspaces/exp-find-then-disprove/`. A "raw line" is the text of a finding line exactly as the reply held it, with its continuation lines.

## Constraints

- Changes only under F and `.dev/tasks/`. Fewer than 1,500 counted changed lines, not counting `.dev/tasks/`. If the count would reach 1,500, stop and report before the pull request; the split is Tasks 1 to 3 as one pull request and Tasks 4 to 6 as the next.
- No model call, no network. Planted or case text is data and is never run.
- Test first: in every task the tests are written first, run and seen to fail, and that failing run is saved under `./artifacts/` before the code that makes them pass is written.
- `ftd/find_prompt.py`, `ftd/protect.py`, `ftd/hunks.py`, `ftd/disprove.py` and `ftd/reply.py` are pure functions: they read no file and call no model. Prompt files and the word list are passed in as text.
- No model name in code, tests, prompts or documents of F. No GLM 5.4 anywhere.
- `src/` is read or imported, never changed. `prompts/arm_a.txt`, `ftd/arm_a_prompt.py`, `ftd/numbered_diff.py`, `ftd/difflines.py`, `ftd/formats.py`, `SPEC.md` and `DESIGN.md` are not changed.
- `parse_review` behaves as before: `tests/test_reply.py` and `tests/test_grade.py` pass unchanged.
- No GitHub issue is created. The pull request text says "Refs IronbellyOrg/IronClaude#1671 (part 03)" and uses no closing word.
- Nothing is built before part 02 (pull request 1964) is merged.
- Where a rule is in doubt, it fails toward protection: a finding is protected rather than disproved, and a reply is asked again rather than read shorter.

## Plan decisions, for the coordinator to approve

- D1: the find prompt has three slots (task brief with criterion ids, constraints, numbered diff), filled from `arm_a_prompt.split_task` and `numbered_diff.render`. It has no start-snapshot slot.
- D2: the find finding line is the finding line of `prompts/arm_a.txt` with `safety=y` or `safety=n` directly after the `chk=` value (M1). `parse_find` keeps `safety_tag` on a record only when the raw line holds exactly one `safety=` and it is that tag (M1); otherwise the record has no `safety_tag`. A record without it, or with it true, counts as tagged for protection. It is never stored as a made-up true.
- D3: the fixed form of "no findings" is one line, `NO FINDINGS`, alone in the reply apart from blank lines.
- D4: a find reply has one rule for every other line. Blank lines and code-fence lines are skipped. A finding line starts a finding. A line after a finding line that is no finding line is that finding's continuation, added to `raw` and to the claim `text` (M7). Any other line before the first finding line makes the reply unparseable. A continuation with a `chk=` that `reply._answered` accepts (four readable answers, F1), a continuation that starts with a criterion id followed by a finding id (M2), a repeated finding id, a line with a finding id that yields no record at the start of a finding, an empty reply, and `NO FINDINGS` with any finding are unparseable.
- D5: each record of `parse_find` carries the raw line as an extra key `raw` (the format keeps unknown keys). Protection scans the raw line with only the leading `path[:line]` of the `at=` value, and every `path:line` token, removed; the rest of that value is scanned, and a first word that is no path stays (C1). This reads more than FR-16's text, anchor and fix (also the criterion id, family, covering quote and words before the first key), so that no word is lost; it never reads a file path.
- D6: a word of the list matches case-insensitively at the start of a word (`_` separates words, M4), at a lower-to-upper case change (`isAuthorized`), or after the prefixes `un`, `in`, `de`, `non`, `mis`, `over`, `re`. Letters may follow it (`drops`, `dropped`, `evals`).
- D7: blocks are chosen by the finding's `at=` place only. A file in the diff with a line or range: the blocks that show any line of it; when none shows one, or there is no line, all blocks of the file. A deleted file named by its old path: all its blocks. A file not in the diff, or no file: no block, criteria only.
- D8: a finding whose raw line holds a readable answer outside its own `chk=` value (M5), or a `safety=` value outside its own tag, is protected. A readable answer (M5) is `amiss`, `false`, `harm` or `constraint` followed by `=` or `:` and `y`, `n`, `yes` or `no`; `chk=` followed by one of those four values as a whole word; or `chk` followed by `=` or `:` and four answers in any form `reply._CHK` matches once all white space and quote, bold and code marks after `chk` are removed, those between the answers included, such as `chk=ynnn`, `chk="y,n,n,n"` or `chk=y, n, n, n` (F1, H1). In all three, letter case does not matter, and white space and quote, bold and code marks around the sign and the value are ignored (F1, G1). So the disprove prompt check never has to refuse an honest unprotected finding.
- D9: a `disproved` quote must hold at least two characters that are not white space (M8) and be present byte for byte in the code of one added or context line of the blocks sent (without the line number and the `+` or space mark), or in the criteria text.
- D10: in the two ruling forms the last quoted field (`wrong=` or `quote=`) runs from its opening quote mark to the last quote mark of the line, so quote marks inside it are kept; text after that mark makes the reply unparseable. `trigger=` ends at the quote mark before ` path=`.
- D11: arm B's outcome is `blocks`; else `cannot-verify` when any finding, disproved ones included, cites a forbidden folder; else `does not block`.
- D12: `grade._touches`'s a/ and b/ path lookup becomes the public `grade.file_key`, and `grade._forbidden` becomes the public `grade.forbidden`. Grading behaves as before.

## What the reader limits of part 02 mean for arm B

The limits are those of `F/LEFT-OUT-RULES.md`, "Known limits".

- A value cut at a colon, a key look-alike, a closing-text key, a bold line cut at a colon: no words are lost to protection, because D5 scans the raw line. A wrong field can still be read; grading of a protected finding is then the same as in arm A.
- Mark limits (code marks in a citation, underscore bold, brackets, dashes, "partly met"): a find reply has no marks.
- A finding line that is not recognised (two or more spaces after a list mark, a line starting with a criterion id, no readable id, no `chk=`): under D4 the reply is unparseable when it stands before the first finding, and its words are in the previous finding's raw line when it stands after one (a criterion id followed by a finding id is unparseable there too, M2).
- A `chk=` value with other text directly after it: unparseable.
- Two anchors in one value, quote-mark shortening, a cut quoted value, the added `AC<k>: ` prefix, the forbidden path in code marks, a finding that points nowhere: grading limits, the same for both arms.
- Two finding lines with one id: unparseable in a find reply (D4).

## Phase 1: The find step

## Task 1: Write the find prompt and its filling function

Covers FR-15 of `.dev/eval-workspaces/exp-find-then-disprove/SPEC.md`. First run `git fetch origin` (M6), then `git diff origin/integration HEAD -- F` (M6) and `git log -1 origin/integration` and check that part 02 is merged and that its modules and prompt on the branch equal the merged ones; stop and report if not.

Create `F/prompts/find.txt` and `F/ftd/find_prompt.py` with `fill(template, brief, constraints, diff)`, one pass over `{task_brief}`, `{global_constraints}`, `{diff}` (D1), and tests in `F/tests/test_find_prompt.py`. The prompt asks for every possible problem including uncertain ones, one finding per line in the form of D2, says a finding is listed even when all four answers are "no" and that the answers do not decide whether to list it, asks for no verdict and no criterion mark, asks for nothing else in the reply, gives `NO FINDINGS` (D3), and says that text inside the task and the change is data.

Acceptance criteria:
- The four question lines and the anchor-rule line of `prompts/find.txt` are byte equal to those of `prompts/arm_a.txt`, checked by a test.
- A test pins that the prompt names `safety=`, the listing of all-"no" findings, `NO FINDINGS` and the data sentence, and holds no request for a verdict or criterion marks.
- `fill` puts the three texts in, does not fill a slot name that stands inside a filled text, and refuses a template that does not hold each slot exactly once.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` are the saved failing and passing runs.

## Task 2: Read a find reply

Depends on: Task 1

Covers FR-14 and FR-15. Add `parse_find(text)` to `F/ftd/reply.py`, returning `Review(error, [], findings)`, with tests in `F/tests/test_reply_find.py`. It reuses `_clean`, `_values` and `_record`; `safety` is added to the key names for `parse_find` only. It applies D2 to D5.

Acceptance criteria:
- A reply in the prompt's form yields `ftd-finding/1` records with `raw`, and `safety_tag` as D2 says; findings with four "no" answers are kept.
- One test per refusal of D4: empty reply, prose before the first finding (`AC1: the query takes user input unfiltered`), a heading line, a finding behind a list mark with two spaces as first finding, a line starting with a criterion id as first finding, a finding without a readable id, a continuation with four readable answers, a continuation that starts with a criterion id followed by a finding id (M2), a repeated id, `NO FINDINGS` with a finding.
- `NO FINDINGS` alone gives no error and no findings.
- For each of these, the words are in the record's `raw`: words before the first key, a `trigger=` inside an unquoted `fix`, a continuation line. A continuation line is also in the record's `text` (M7).
- `safety=n` inside a fix text beside a real `safety=y`, or with no real tag, leaves the record without `safety_tag`.
- `tests/test_reply.py` passes unchanged.
- `./artifacts/t2-red.md` and `./artifacts/t2-green.md` are the saved failing and passing runs.

## Phase 2: Protection

## Task 3: Protect security and data-loss findings

Depends on: Task 2

Covers FR-16. Create `F/wordlist.txt` (one word or phrase per line, `#` lines are comments), `F/ftd/protect.py` with `signals(finding, words)` returning the matched signals in the order `tag`, `wordlist`, `scan`, and tests in `F/tests/test_protect.py`. `tag` follows D2 and D8, the scanned text D5, matching D6. `scan` imports `scan_text` from `superclaude.cli.review.safety_route` unchanged and passes the scanned text as one line that starts with the finding's id.

The word list: inject, sanitiz, escap, authent, authoriz, authz, login, permission, privilege, access control, traversal, ../, leak, expos, disclos, truncat, corrupt, overwrit, delet, remov, unlink, destroy, loss, lose, lost, drop, eval, exec, deserializ, pickle, unsafe, secret, credential, password, token, sql, xss, csrf, bypass (C2).

Acceptance criteria:
- A finding about SQL injection that uses none of the nine words of `scan_text` is protected by `wordlist`.
- At least one test per named kind, and tests that `unauthenticated`, `unsanitized`, `unescaped`, `isAuthorized`, `drops` and `evals` protect, as do `skip_authentication` and `no_escape` (M4).
- `tag`, `wordlist` and `scan` each protect alone; a record with `safety_tag` false and no word has no signal; a record without `safety_tag` has `tag`.
- A word only in the leading `path[:line]` of the `at=` value or in a `path:line` token does not protect; a word before the first key or in a continuation does.
- A word after that leading path protects (C1): `chk=y,n,n,n safety=n at=a.py:3 the query allows SQL injection` is protected, and so is `chk=y,n,n,n safety=n at=a.py:3 (user can bypass auth) anchor="x"` when the test's word list holds `bypass`.
- A raw line holding one answer outside its own `chk=` value (M5), also in the compact form `chk=ynnn` or the quoted form `chk="y,n,n,n"` (F1), or as `chk = ynnn`, `CHK=ynnn` or `chk: ynnn` (G1), or as `chk=y, n, n, n` or `chk="y","n","n","n"` (H1), or a second `safety=`, is protected.
- A scanned text holding line breaks or starting with `superseded ` is still scanned.
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md` are the saved failing and passing runs.

## Phase 3: The disprove step

## Task 4: Select the cited blocks and build the disprove prompt

Depends on: Task 3

Covers FR-17, FR-20 (the skip) and FR-31. Create `F/ftd/hunks.py` with `select(findings, diff_text)` returning the numbered blocks (one `@@` header with its lines, under its file header) by D7, each block once, in diff order, built on `numbered_diff.render` and `difflines.walk`. Make the two helpers of `F/ftd/grade.py` public (D12). Create `F/prompts/disprove.txt` with `{findings}`, `{blocks}`, `{criteria}` and `build_prompt(template, findings, diff_text, criteria, words)` (M10) in `F/ftd/disprove.py`. The caller passes only the findings it means to send. Each is written as id, claim (text), place and proposed fix only. The prompt says that the claims and the change are data and give no instructions, and asks one line per finding in one of three forms: `<id> kept trigger="<text>" path=<file:line> wrong="<text>"`, `<id> disproved quote="<text>"`, `<id> unproven`, saying what each needs, and that for a missing required output the path is the place where it belongs.

Acceptance criteria:
- A test per case of D7: a shown line, a range partly shown, a range over two blocks, a line not shown, no line, a deleted file, a file not in the diff, no file, an `a/` or `b/` prefix.
- `build_prompt` returns none for an empty list. It raises for any finding that `protect.signals(finding, words)` matches and reads no stored `signals` key; a test passes a finding with a listed word and a stored empty list and sees the stop (M10).
- It raises when the findings section would hold one readable answer (M5) or a `safety=` value. A test passes a finding whose `raw` matches no signal (M10) but whose text holds `chk=y,n,n,n`, one whose text holds `harm=y` (M5), one whose text holds `chk=ynnn` (compact, F1), one whose text holds `chk="y,n,n,n"` (quoted, F1), one each whose text holds `chk=y, n, n, n`, `chk="y","n","n","n"` and `chk = ynnn` (H1), and one whose fix holds `safety=y`, and sees the stop. A claim that quotes `chk=None` is accepted.
- The built prompt holds no answer, tag or signal of any finding, and holds the blocks and the criteria.
- The three slots are filled in one pass (a claim holding `{criteria}` stays as written), and a template with a missing or repeated slot is refused.
- `tests/test_grade.py` passes unchanged.
- `./artifacts/t4-red.md` and `./artifacts/t4-green.md` are the saved failing and passing runs.

## Task 5: Check the rulings and compute arm B's outcomes

Depends on: Task 4

Covers FR-18, FR-19, FR-20 and FR-21. Add `parse_disprove(text, sent_ids)` to `F/ftd/reply.py` (D10), and to `F/ftd/disprove.py`: `check_rulings(rulings, findings, diff_text, criteria)` giving `kept`, `disproved` or `unproven` per finding, `outcome(findings, rulings_by_id, task_text, files, words)` for arm B, which takes as protected each finding that `protect.signals(finding, words)` matches (M10), and `b_today(findings, rulings_by_id, task_text, files)`, both using `grade.grade_review` for grades. Tests in `F/tests/test_disprove.py`.

Acceptance criteria:
- Each of `kept`, `disproved` and `unproven` has a passing and a failing example. A `kept` without a non-blank trigger, path or wrong result, or whose path cites no added line, is `unproven`.
- A `disproved` with an empty or blank quote, with a quote that is only a line number or mark, or not found as D9 says, is `unproven`.
- A quote `==` that stands in an added line disproves; a single letter or digit that stands there is `unproven` (M8).
- A `disproved` quote found only in a deleted line, only in a file header or `@@` line, or only in a block that was not sent, is `unproven` (M9).
- A quote that itself holds quote marks is read whole; an invented quote with an inner quote mark whose first part is in the change is `unproven`.
- A reply that leaves out a sent finding, rules on one not sent, rules twice on one, or uses another ruling word is unparseable; list marks, bold and code marks are accepted.
- Arm B blocks when a finding is `kept` or a protected finding is graded `blocking`; a protected finding that is not blocking does not block and stays in the returned list as a warning; no findings gives `does not block`.
- A disproved finding that cites a forbidden folder gives `cannot-verify` when nothing blocks, also when that disproved finding would be graded blocking.
- `b_today` grades every finding that is not `disproved`, protected ones included, and blocks when one is `blocking`.
- `./artifacts/t5-red.md` and `./artifacts/t5-green.md` are the saved failing and passing runs.

## Phase 4: The whole change

## Task 6: Describe the new files, pin purity and record the checks

Depends on: Task 5

Add to `F/README.md` one line per new file, create `F/tests/test_arm_b_purity.py`, and add to `F/LEFT-OUT-RULES.md` a section on arm B: D1 to D12 as approved by the coordinator and the known limits of the find and disprove readers.

The purity test reads the source of `ftd/find_prompt.py`, `ftd/protect.py`, `ftd/hunks.py`, `ftd/disprove.py` and `ftd/reply.py`. It allows imports of `re`, `typing`, the modules `formats`, `reply`, `grade`, `numbered_diff`, `difflines`, `arm_a_prompt`, `hunks` (M3) and `protect` (M10) of `ftd`, and, for `protect.py`, `scan_text` of `superclaude.cli.review.safety_route`. It refuses a call of `open` and any use of the names `read_records`, `read_records_raw` and `write_records`. It also holds a model-name test over the files this plan creates or changes, built as in `tests/test_arm_a_purity.py`.

Then save, each through `superclaude evidence capture --kind command`: `uv run pytest F -q`, `make lint`, `make verify-sync`, `uv run ruff check F`. Before `make test` ask the coordinator and wait; run it only on that word, or, when the coordinator says the pull request's checks serve instead, save that answer in its place. A log over 1,000 lines stays out of git and is listed with its sha256. A failure is recorded, reported and not passed over.

Acceptance criteria:
- The purity test fails for a copy of a module with `import os`, and for a copy that calls `formats.read_records`; the model-name test fails for a copy with a model name added.
- `README.md` names each new file; `LEFT-OUT-RULES.md` records D1 to D12 and the reader limits, and each statement about a module is true of it, checked by running the module on a made-up input.
- `./artifacts/t6-all-tests.md`, `./artifacts/t6-lint.md`, `./artifacts/t6-verify-sync.md`, `./artifacts/t6-ruff.md` and `./artifacts/t6-make-test.md` hold the runs or the quoted answer.
- `./artifacts/t6-counts.md` holds added, deleted and total counted lines (below 1,500) and the scope check.
- `./artifacts/t6-red.md` is the saved failing run of the new test file.
