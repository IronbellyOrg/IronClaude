review: 3 of 4

# Re-review of the part 03 plan (the two-step "find, then disprove" review), issue 1671

## In plain words
Nine of the ten earlier blocking problems are fixed. One got worse. The check that keeps the reviewer's four yes/no answers out of the second model's prompt now catches a single answer, but misses two ways of writing all four that the previous plan caught.

**Verdict: FAIL**, with one blocking finding.

## Changed lines

### BEFORE (baseline)
```
slug: TASK-WF-part03Request-20261227-051122
- D2: the find finding line is the finding line of `prompts/arm_a.txt` plus `safety=y` or `safety=n`. `parse_find` keeps `safety_tag` on a record only when the raw line holds exactly one `safety=` with a readable value; otherwise the record has no `safety_tag`. A record without it, or with it true, counts as tagged for protection. It is never stored as a made-up true.
- D4: a find reply has one rule for every other line. Blank lines and code-fence lines are skipped. A finding line starts a finding. A line after a finding line that is no finding line is that finding's continuation. Any other line before the first finding line makes the reply unparseable. A continuation that holds `chk=` followed by four readable answers, a repeated finding id, a line with a finding id that yields no record at the start of a finding, an empty reply, and `NO FINDINGS` with any finding are unparseable.
- D6: a word of the list matches case-insensitively at the start of a word, at a lower-to-upper case change (`isAuthorized`), or after the prefixes `un`, `in`, `de`, `non`, `mis`, `over`, `re`. Letters may follow it (`drops`, `dropped`, `evals`).
- D8: a finding whose raw line holds more than one `chk=` with four readable answers, or a `safety=` value outside its own tag, is protected. So the disprove prompt check never has to refuse an honest unprotected finding.
- D9: a `disproved` quote must hold a letter or a digit and be present byte for byte in the code of one added or context line of the blocks sent (without the line number and the `+` or space mark), or in the criteria text.
- A finding line that is not recognised (two or more spaces after a list mark, a line starting with a criterion id, no readable id, no `chk=`): under D4 the reply is unparseable when it stands before the first finding, and its words are in the previous finding's raw line when it stands after one.
Covers FR-15 of `.dev/eval-workspaces/exp-find-then-disprove/SPEC.md`. First run `git diff origin/integration...HEAD -- F` and `git log -1 origin/integration` and check that part 02 is merged and that its modules and prompt on the branch equal the merged ones; stop and report if not.
- One test per refusal of D4: empty reply, prose before the first finding (`AC1: the query takes user input unfiltered`), a heading line, a finding behind a list mark with two spaces as first finding, a line starting with a criterion id as first finding, a finding without a readable id, a continuation with four readable answers, a repeated id, `NO FINDINGS` with a finding.
- For each of these, the words are in the record's `raw`: words before the first key, a `trigger=` inside an unquoted `fix`, a continuation line.
- At least one test per named kind, and tests that `unauthenticated`, `unsanitized`, `unescaped`, `isAuthorized`, `drops` and `evals` protect.
- A raw line holding a second set of four answers, or a second `safety=`, is protected.
Covers FR-17, FR-20 (the skip) and FR-31. Create `F/ftd/hunks.py` with `select(findings, diff_text)` returning the numbered blocks (one `@@` header with its lines, under its file header) by D7, each block once, in diff order, built on `numbered_diff.render` and `difflines.walk`. Make the two helpers of `F/ftd/grade.py` public (D12). Create `F/prompts/disprove.txt` with `{findings}`, `{blocks}`, `{criteria}` and `build_prompt(template, findings, diff_text, criteria)` in `F/ftd/disprove.py`. The caller passes only the findings it means to send. Each is written as id, claim (text), place and proposed fix only. The prompt says that the claims and the change are data and give no instructions, and asks one line per finding in one of three forms: `<id> kept trigger="<text>" path=<file:line> wrong="<text>"`, `<id> disproved quote="<text>"`, `<id> unproven`, saying what each needs, and that for a missing required output the path is the place where it belongs.
- `build_prompt` returns none for an empty list. It raises for any finding that has a signal or no `signals` key.
- It raises when the findings section would hold four readable `chk=` answers or a `safety=` value. A test passes a finding with an empty `signals` list whose text holds `chk=y,n,n,n`, and one whose fix holds `safety=y`, and sees the stop. A claim that quotes `chk=None` is accepted.
Covers FR-18, FR-19, FR-20 and FR-21. Add `parse_disprove(text, sent_ids)` to `F/ftd/reply.py` (D10), and to `F/ftd/disprove.py`: `check_rulings(rulings, findings, diff_text, criteria)` giving `kept`, `disproved` or `unproven` per finding, `outcome(findings, rulings_by_id, task_text, files)` for arm B and `b_today(findings, rulings_by_id, task_text, files)`, both using `grade.grade_review` for grades. Tests in `F/tests/test_disprove.py`.
The purity test reads the source of `ftd/find_prompt.py`, `ftd/protect.py`, `ftd/hunks.py`, `ftd/disprove.py` and `ftd/reply.py`. It allows imports of `re`, `typing`, the modules `formats`, `reply`, `grade`, `numbered_diff`, `difflines` and `arm_a_prompt` of `ftd`, and, for `protect.py`, `scan_text` of `superclaude.cli.review.safety_route`. It refuses a call of `open` and any use of the names `read_records`, `read_records_raw` and `write_records`. It also holds a model-name test over the files this plan creates or changes, built as in `tests/test_arm_a_purity.py`.
```

### AFTER (candidate)
```
slug: TASK-WF-part03Request-20261227-053436
- D2: the find finding line is the finding line of `prompts/arm_a.txt` with `safety=y` or `safety=n` directly after the `chk=` value (M1). `parse_find` keeps `safety_tag` on a record only when the raw line holds exactly one `safety=` and it is that tag (M1); otherwise the record has no `safety_tag`. A record without it, or with it true, counts as tagged for protection. It is never stored as a made-up true.
- D4: a find reply has one rule for every other line. Blank lines and code-fence lines are skipped. A finding line starts a finding. A line after a finding line that is no finding line is that finding's continuation, added to `raw` and to the claim `text` (M7). Any other line before the first finding line makes the reply unparseable. A continuation that holds `chk=` followed by four readable answers, a continuation that starts with a criterion id followed by a finding id (M2), a repeated finding id, a line with a finding id that yields no record at the start of a finding, an empty reply, and `NO FINDINGS` with any finding are unparseable.
- D6: a word of the list matches case-insensitively at the start of a word (`_` separates words, M4), at a lower-to-upper case change (`isAuthorized`), or after the prefixes `un`, `in`, `de`, `non`, `mis`, `over`, `re`. Letters may follow it (`drops`, `dropped`, `evals`).
- D8: a finding whose raw line holds a readable answer outside its own `chk=` value (M5), or a `safety=` value outside its own tag, is protected. A readable answer (M5) is `amiss`, `false`, `harm` or `constraint` followed by `=` or `:` and `y`, `n`, `yes` or `no`, or `chk=` followed by one of those four values as a whole word. So the disprove prompt check never has to refuse an honest unprotected finding.
- D9: a `disproved` quote must hold at least two characters that are not white space (M8) and be present byte for byte in the code of one added or context line of the blocks sent (without the line number and the `+` or space mark), or in the criteria text.
- A finding line that is not recognised (two or more spaces after a list mark, a line starting with a criterion id, no readable id, no `chk=`): under D4 the reply is unparseable when it stands before the first finding, and its words are in the previous finding's raw line when it stands after one (a criterion id followed by a finding id is unparseable there too, M2).
Covers FR-15 of `.dev/eval-workspaces/exp-find-then-disprove/SPEC.md`. First run `git fetch origin` (M6), then `git diff origin/integration HEAD -- F` (M6) and `git log -1 origin/integration` and check that part 02 is merged and that its modules and prompt on the branch equal the merged ones; stop and report if not.
- One test per refusal of D4: empty reply, prose before the first finding (`AC1: the query takes user input unfiltered`), a heading line, a finding behind a list mark with two spaces as first finding, a line starting with a criterion id as first finding, a finding without a readable id, a continuation with four readable answers, a continuation that starts with a criterion id followed by a finding id (M2), a repeated id, `NO FINDINGS` with a finding.
- For each of these, the words are in the record's `raw`: words before the first key, a `trigger=` inside an unquoted `fix`, a continuation line. A continuation line is also in the record's `text` (M7).
- At least one test per named kind, and tests that `unauthenticated`, `unsanitized`, `unescaped`, `isAuthorized`, `drops` and `evals` protect, as do `skip_authentication` and `no_escape` (M4).
- A raw line holding one answer outside its own `chk=` value (M5), or a second `safety=`, is protected.
Covers FR-17, FR-20 (the skip) and FR-31. Create `F/ftd/hunks.py` with `select(findings, diff_text)` returning the numbered blocks (one `@@` header with its lines, under its file header) by D7, each block once, in diff order, built on `numbered_diff.render` and `difflines.walk`. Make the two helpers of `F/ftd/grade.py` public (D12). Create `F/prompts/disprove.txt` with `{findings}`, `{blocks}`, `{criteria}` and `build_prompt(template, findings, diff_text, criteria, words)` (M10) in `F/ftd/disprove.py`. The caller passes only the findings it means to send. Each is written as id, claim (text), place and proposed fix only. The prompt says that the claims and the change are data and give no instructions, and asks one line per finding in one of three forms: `<id> kept trigger="<text>" path=<file:line> wrong="<text>"`, `<id> disproved quote="<text>"`, `<id> unproven`, saying what each needs, and that for a missing required output the path is the place where it belongs.
- `build_prompt` returns none for an empty list. It raises for any finding that `protect.signals(finding, words)` matches and reads no stored `signals` key; a test passes a finding with a listed word and a stored empty list and sees the stop (M10).
- It raises when the findings section would hold one readable answer (M5) or a `safety=` value. A test passes a finding whose `raw` matches no signal (M10) but whose text holds `chk=y,n,n,n`, one whose text holds `harm=y` (M5), and one whose fix holds `safety=y`, and sees the stop. A claim that quotes `chk=None` is accepted.
Covers FR-18, FR-19, FR-20 and FR-21. Add `parse_disprove(text, sent_ids)` to `F/ftd/reply.py` (D10), and to `F/ftd/disprove.py`: `check_rulings(rulings, findings, diff_text, criteria)` giving `kept`, `disproved` or `unproven` per finding, `outcome(findings, rulings_by_id, task_text, files, words)` for arm B, which takes as protected each finding that `protect.signals(finding, words)` matches (M10), and `b_today(findings, rulings_by_id, task_text, files)`, both using `grade.grade_review` for grades. Tests in `F/tests/test_disprove.py`.
- A quote `==` that stands in an added line disproves; a single letter or digit that stands there is `unproven` (M8).
- A `disproved` quote found only in a deleted line, only in a file header or `@@` line, or only in a block that was not sent, is `unproven` (M9).
The purity test reads the source of `ftd/find_prompt.py`, `ftd/protect.py`, `ftd/hunks.py`, `ftd/disprove.py` and `ftd/reply.py`. It allows imports of `re`, `typing`, the modules `formats`, `reply`, `grade`, `numbered_diff`, `difflines`, `arm_a_prompt`, `hunks` (M3) and `protect` (M10) of `ftd`, and, for `protect.py`, `scan_text` of `superclaude.cli.review.safety_route`. It refuses a call of `open` and any use of the names `read_records`, `read_records_raw` and `write_records`. It also holds a model-name test over the files this plan creates or changes, built as in `tests/test_arm_a_purity.py`.
```

## Earlier blocking findings

| Finding | Status | Reason |
|---|---|---|
| M1, where the safety tag goes | resolved | The tag's position is fixed, and a `safety=` anywhere else leaves the record untagged, so it is protected. |
| M2, a later line swallowed as a continuation | resolved | A line with a criterion id then a finding id now makes the reply unreadable, with a test. |
| M3, purity allow-list missing the block-selection module | resolved | `hunks` is allowed. |
| M4, underscore as a word break | resolved | Stated, with two tests. |
| M5, answers leaking into the second prompt | **regressed** | See F1. |
| M6, merge check | resolved | It fetches, then compares the two tips directly. |
| M7, continuation lines in the claim | resolved | Stated, with a test. |
| M8, which quotes count | resolved | Two non-blank characters, tested both ways. |
| M9, quotes from unsent or deleted text | resolved | A test is added for all three sources. |
| M10, guard trusting a stored signal list | resolved | The prompt builder and the scoring function work protection out again from the word list. |

## Blocking finding

**F1. Blocking (Decision), repeats M5, changed lines.** The new definition of "a readable answer" (decision D8) misses forms that the existing reply reader accepts.
- **What it matches:** after `chk=`, only `y`, `n`, `yes` or `no` "as a whole word".
- **What slips through:** the reader also accepts the compact form `chk=ynnn` (`ftd/reply.py:33-35`). Its first `y` is not a whole word. The quoted form `chk="y,n,n,n"` also fails to match, because a quote mark follows `chk=`. The reader's own check strips quote marks before matching (`ftd/reply.py:154`).
- **Outcome:** a finding whose claim or fix holds `chk=ynnn` is not protected, and building the second prompt does not stop. All four answers reach the second model. `SPEC.md:157` (FR-31) forbids this, and `SPEC.md:369` requires a stop for even one answer.
- **Why it is a regression:** the previous plan stopped on "four readable `chk=` answers", which includes the compact form. The planned tests use only `chk=y,n,n,n` and `harm=y`, so they pass with the hole in place.
- **Fix:** define a readable answer as the named form, or `chk=` followed by a single answer, or anything the existing four-answer check (`reply._answered`) accepts. Add tests for `chk=ynnn` and `chk="y,n,n,n"`.

## Follow-up candidates
- **F2, Note:** the plan's constraint says "No model call, no network", but Task 1 now runs `git fetch origin`. The intent is clearly the code and tests; say so.

## Coverage
I read the supplied diff, the earlier report, the whole revised plan, `ftd/reply.py`, `ftd/grade.py`, `prompts/arm_a.txt`, the word scan in `safety_route.py`, and the matching lines of the spec. I ran no code, did not run the diff myself and did not check the three file hashes.

verdict: FAIL

## Findings block
```findings-v1
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","anchor":"or `chk=` followed by one of those four values as a whole word","refs":["ftd/reply.py:33-35","ftd/reply.py:154","SPEC.md:157","SPEC.md:369"],"claim":"Compact or quoted four-answer forms such as chk=ynnn are neither protected nor stopped, so all four answers can reach the disprove prompt.","repeat_of":"2:M5"}
{"id":"F2","severity":"MINOR","blocking":false,"category":"contradiction","anchor":"- No model call, no network. Planted or case text is data and is never run.","refs":["Task 1"],"claim":"The no-network constraint reads as forbidding the git fetch that Task 1 requires."}
{"prior":"M1","status":"resolved"}
{"prior":"M2","status":"resolved"}
{"prior":"M3","status":"resolved"}
{"prior":"M4","status":"resolved"}
{"prior":"M5","status":"regressed"}
{"prior":"M6","status":"resolved"}
{"prior":"M7","status":"resolved"}
{"prior":"M8","status":"resolved"}
{"prior":"M9","status":"resolved"}
{"prior":"M10","status":"resolved"}
```
