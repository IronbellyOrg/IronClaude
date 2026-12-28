# Live review rules that the rebuilt review leaves out or reduces

## In plain words

Background: arm A of this experiment (issue 1671) rebuilds today's one-step review of a finished task from three parts: the prompt copy `prompts/arm_a.txt`, the reply reader `ftd/reply.py` and the grading function `ftd/grade.py`. The live rules are in `src/superclaude/skills/sc-implement-protocol/refs/qa.md` (below: "the live file"). Some of them need earlier reviews, a repository or a judgment, which the rebuilt review does not have. This file lists each such rule with its lines in the live file, as read on 2026-12-27 (issue 1671, part 02), and the reason. Part 11 copies the list into the analysis plan.
What each answer does: No answer needed.
Risks: the rebuilt review is weaker than the live review, so its results say less about the live review than the numbers suggest. A change of the live file after 2026-12-27 can move the line numbers below.

## Rules left out

- The verified-minor rule (lines 63-70): left out. It compares a finding with the notes of an earlier review of the same task; a case has one review and no notes.
- The moved-line test of the line-drift boundary (lines 72-74 and 77): left out. It compares pinned trees of earlier reviews; a case has none.
- The copied-log-value test of the line-drift boundary (lines 72 and 75-77): left out. It needs a saved log or command-output file as the anchor; no case holds a log.
- The origins `late` and `fix-induced` and the fields `first=` and `origin=` (lines 148-172): left out. They are read from earlier reviewed trees and fix passes. Of the live origins the rebuilt review applies `inherited` (text that existed before the task, line 166) and treats every finding on a line the change added as the live origin `new` (line 169). The live origin `unknown` means that the start is no tree or that a recorded tree is missing (lines 158 and 170); by analogy the rebuilt review does not cap a finding that has no file or no line (plan decision 8).
- Prior-finding status lines and the three slots for later reviews, `{delta_diff}`, `{prior_findings}` and `{recheck_list}` (lines 188-196 and 328-330): left out. Every review of the experiment is a first review; the three slots get the empty text, and a status line about a finding of the same reply is ignored.
- The evidence-type criterion rules (lines 83-89): left out. They decide between a missing evidence file, a false evidence row and a verified claim without a row; a reviewer who sees only the change cannot verify a claim, and the trimming rule removes criteria that cite saved records.
- The codegraph block of the `{diff}` slot (line 361): left out. The slot holds the numbered diff only; the reviewer has no code index and no repository.
- Two routes to `cannot-verify`, an empty diff (lines 113 and 121) and a missing start snapshot with no list of written paths (line 121): left out of the grading function. SPEC.md FR-11: "The case checker shows that the other routes to `cannot-verify` are closed: no empty diff, no missing snapshot and at least one criterion."
- The route to `cannot-verify` for a criterion that cannot be observed from the change, or for a claim the reviewer cannot verify (lines 121 and 128): left out, and the case checker does not close it. The grading function gives `cannot-verify` only for a citation into a forbidden folder. A reviewer who cannot verify a claim answers `yes` to `ac-outcome-missing` (line 54), and that finding is graded like any other.

## Rules reduced

- "the cited live-source `path:line` holds the contradicting text" (line 59) is reduced to "the line is shown in the diff". The function cannot judge whether a line contradicts a claim.
- "the cited diff line is the write" (line 60) is reduced to "the line is one the change added". The function cannot judge whether a line writes data.
- The judgment that makes a finding with four `no` answers `minor` (a real defect) or `note` (cosmetic or a suggestion) (lines 42-43): reduced to a rule of place. Such a finding is `note` on text that existed before the task and `minor` otherwise. Neither grade changes an outcome.
- The verdict words `missing`, `extra` and `misunderstood`, the order that picks one of them, and the attachment of findings to criteria (lines 97-130): reduced to one outcome per review, `blocks`, `does not block` or `cannot-verify` (SPEC.md FR-11 and FR-13). A review blocks when one finding is graded `blocking`, whatever criterion it names.
- The zero-citation route to `cannot-verify` (lines 33 and 112): read as the reply reader's code `no-mark`. Plan decision 4, a reading of SPEC.md FR-14 approved by the coordinator: a reply that holds no criterion mark at all is unparseable and is asked again once, because SPEC.md FR-11 closes this route to `cannot-verify` and no mark is reviewer paperwork like a mark without a citation. A missing mark for one of several criteria is accepted; the live rules name no such check.
- "citations into files not in this task's touched set unless the AC required reading them" are invalid evidence for a mark (line 31): reduced to "any `path:line` is a citation". The reply reader does not compare a mark's citation with the files of the change.
- The cap on inherited text (line 166) is computed from the line sets of the diff: a finding with a file and a line is on text of the task when one of its lines was added. The escape "a task-added sentence depends on it" is left out; only a `covers=` quote that is present byte for byte in the task text lifts the cap (line 140).
- The quote checks are widened. The live file wants the quoted words of a `yes` to `ac-outcome-missing` in the acceptance criterion (line 58), those of a `yes` to `quoted-constraint-breach` in the plan Constraints or a task instruction (line 61), and a `covers=` quote in the criterion or the plan Constraints (line 140). The grading function looks for each of these quotes anywhere in the whole task text of the case, its title and body included, and does not tell a criterion from a constraint.
- "A citation into either makes the verdict `cannot-verify`" (line 350, about the retry folders and `.dev/troubleshoot/`) is reduced: the grading function gives `cannot-verify` for such a citation only when no finding is graded `blocking`. With a blocking finding the outcome is `blocks` and the citation has no effect. It looks only at a finding's file, a finding's anchor and the citations of a mark, not at other text of the reply. Reason: SPEC.md FR-13 makes a review with a blocking finding `blocks` whatever else it cites, and plan decision 9 names the paths looked at.
- A reply that cannot be read (lines 102 and 374): the live run asks once more and stops when the second reply cannot be read either. In the experiment the second unreadable reply does not stop anything: it makes that repeat failed. Reason: SPEC.md FR-14. The one further ask is built by issue 1671, part 10.

## Readings approved by the coordinator with the plan of part 02

These are coordinator decisions (message msg_dba541805178, 2026-12-27), not owner rulings.

- Plan decision 11: a place whose line cannot be read keeps its file and gets a null line (`a.py:12,14` gives the file `a.py`), where the request said such a place gives null for both. With the file kept, a finding on a forbidden path still counts for `cannot-verify`. No line is guessed.
- Plan decision 12: SPEC.md line 463 says a finding on a file outside the change "can still block a clean case when its anchor passes, for example through a quoted constraint". Reading taken: for a finding with a file and a line on text that existed before the task, a passing anchor alone does not lift the cap; a valid `covers=` quote does.
- Plan decision 13: a line that starts with a finding id and holds no known key is ignored when the reply holds a finding line with that id, and makes the reply unparseable (`finding-no-answers`) when it holds none. Finding ids wrapped onto the lines after an unmet mark belong to that mark. A line that holds a finding id and a `chk=` key and starts with neither a finding id nor a criterion id is also `finding-no-answers` when the key stands after white space; when the key stands directly after other text (`(chk=` or `[chk=`), only when an id on the line has no finding line of its own in the reply.
- Also approved: the split of a case's task text into brief and constraints, the ids `AC1`, `AC2` and so on added to the criteria of the brief, and the case's start snapshot in the slot `{start_sha}` (decisions 1 to 3); one `anchor=` value is read back for each `yes` by the rule of that answer (decision 7); a finding without a file or a line is not capped (decision 8); the paths that can give `cannot-verify` are a finding's file, its anchor and a mark's citations (decision 9); an unmet mark that names no finding line of the reply is `unmet-no-finding` (decision 6).

## Known limits of the reply reader and the grading function

- An unquoted last value that holds a colon and a space is cut there, and the rest becomes the finding's text (no grade reads `fix` or the text). In code marks such a value also keeps its opening backtick, so a quote that would pass in the plain form fails.
- A key look-alike inside an unquoted value (for example `at=` inside a `fix` text that stands before the real `at=`) is taken as the key.
- A key name that stands after white space in the closing text of a finding line is read as a key when that key was not written before: `fix=f: No covers= value was written` gives the fix `f: No` and the covers value `value was written`.
- A whole finding line in bold marks whose last value is a quote with a colon and a space is cut at that colon.
- A mark's citation with code marks around the path only (a path in backticks, then `:12`) is not read, and a mark with no other citation gives `mark-no-citation`.
- A mark whose word stands in underscore bold and touches a plain path (`AC2: __unmet__b.py:2`) is not read, because it looks like a longer word such as `met_x`; when the reply holds another mark, that mark is dropped without an error. With a space, with `*` or with code marks after the word the mark is read.
- A finding line behind a list mark that is followed by two or more spaces is not recognised as a finding line. When it holds a `chk=` key, the reply is then `finding-no-answers` (with the key directly after other text, as in `(chk=`, only when the reply holds no finding line with that id). When it holds no `chk=` key, the line is dropped without an error of its own and the finding on it is lost.
- A forbidden path in an anchor with code marks around the path only (the path in backticks, then `:1`) is not seen, and does not give `cannot-verify`, when the forbidden folder stands directly after the opening backtick (the path starts with `.dev/troubleshoot/`, `.dev/implement/` or `artifacts/retries/`). When a `/` stands before the folder, as in a path that starts with `./`, it is seen.
- A `chk=` value with other text directly after it is `finding-no-answers`.
- Two anchors in one value are read as one.
- Removing one pair of quote marks can only shorten a quote. A one-letter quote passes the byte comparison, as in the live rule.
- A quoted value outside square brackets that holds a double quote followed by a colon is cut there, and the shorter quote can pass a Read-back or a `covers` check that the full one would fail. A `covers` quote in square brackets that holds a double quote followed by `]` is cut there.
- A quote that spans the added `AC<k>: ` prefix of a criterion fails its Read-back.
- Two finding lines with the same id are both kept; part 10 decides what a repeat row does with them.
- A remark that starts with a finding id for which the reply holds no finding line costs one re-ask. A line with no readable finding id that does not start with a criterion id is `finding-no-answers` when a `chk=` on it is followed by four readable answers, also when the reviewed code is only being quoted; without four readable answers such a finding is lost.
- A line that starts with a criterion id is never read as a finding line and never gives `finding-no-answers`, so a finding written on it is never graded. A part of such a line (the text between `;`) is read as a mark only when it starts with a criterion id followed by `met` or `unmet`; a line with no such part is dropped without an error of its own.
- A mark written in round brackets (`AC2 (met)`), with a long dash as separator, as `partly met`, for a group (`AC2 and AC3 met`) or in a table row is not read; a reply that holds only such marks is `no-mark`.
- The path of a mark's citation holds no white space, so a forbidden path with a space in a mark is not seen. A forbidden file whose name starts with a space is not seen in an anchor. A prose quote that starts with a forbidden path, holds a space later and ends in a colon and a number counts as forbidden. An anchor that holds white space and yields no line is not looked at, so `.dev/troubleshoot/x.md:1 (see above)` and `.dev/troubleshoot/my report.md` do not count as forbidden there.
- A finding that points nowhere (no file or no line) is not capped and can block a clean case in either arm; it can never count as a catch.

The rebuilt review is a first review by a reviewer without repository tools and is weaker than the live review.

## Arm B: find, then disprove

These are the decisions D1 to D12 of the plan of part 03, which the coordinator approved (message msg_9b2993f57cc1). They are not owner rulings.

- D1: the find prompt has three slots (task brief with criterion ids, constraints, numbered diff). It has no start-snapshot slot.
- D2: the find prompt asks for today's finding line with `safety=y` or `safety=n` directly after the `chk=` value. The record keeps a `safety_tag` only when the raw lines hold exactly one `safety=`, its value is `y` or `n`, and it is the next key after the first `chk=` on the finding's first line (a `chk=` after white space counts, also inside a quoted value). A record without it counts as tagged for protection; no true is stored for it.
- D3: "no findings" is one line, `NO FINDINGS`, alone apart from blank lines and code-fence lines.
- D4: blank lines and bare code-fence lines (three backticks, alone or followed by letters) are skipped. After a finding line, a further line that is no finding line is that finding's continuation, added to its raw lines and its text, unless it makes the reply unreadable. Unreadable are, among others: a line before the first finding (for a lone `NO FINDINGS` see D3); a continuation that starts with a finding id, or with a criterion id followed by a finding id, or that holds `chk=` followed by four readable answers; a repeated finding id; an empty reply; and `NO FINDINGS` with a finding.
- D5: each find record carries its raw lines. Protection scans them with two kinds of text taken out: the path that opens the `at=` value (a name with a slash or a dot in it, or `name:line`), and every `name:line` whose name holds a slash or a dot.
- D6: a word of the list matches, in either case: at the start of a word (`_` separates words); at a change from a small to a capital letter; directly after a capital letter when the word there starts with a capital followed by a small letter (`HTTPToken`); or directly after one of the prefixes `un`, `in`, `de`, `non`, `mis`, `over`, `re`, where the prefix starts a word (in either case) or is written `Un`, `In`, `De`, `Non`, `Mis`, `Over`, `Re` directly after a letter (`isUnauthorized`, `HTTPUnauthorized`). Letters may follow it. The words of a phrase may be joined by `_`, `-` or nothing. The joined spellings and the two cases after a run of capitals were added after the plan: the coordinator asked for `access_control` and `HTTPUnauthorized` (message msg_d42d1224ac39), and the same change added the others.
- D7: blocks are chosen by a finding's `at=` place only. A line or range picks the blocks that show it; when none does, or there is no line, all blocks of the file. A deleted file named by its old path gives all its blocks. A file outside the change gives none.
- D8: a finding whose raw lines hold a readable answer outside its own `chk=` value, or a second safety tag, is protected.
- D9: a `disproved` quote needs at least two characters that are not white space, and must be present in the code of an added or unchanged line of the blocks sent, or in the criteria.
- D10: a `kept` line with all three fields in order may hold quote marks inside `trigger=` and `wrong=`; a `disproved` quote may hold them too. A `kept` line with a missing field is read only when no value holds a quote mark.
- D11: arm B's outcome is `blocks` when a finding is `kept` or a protected finding is graded `blocking`; else `cannot-verify` when any finding, disproved ones included, cites a forbidden folder; else `does not block`.
- D12: the grading function's path lookup and forbidden-folder check are public (`file_key`, `forbidden`). Grading behaves as before.

## Known limits of the find and disprove readers

- In a find reply, a line before the first finding that is not blank and not a bare code-fence line makes the reply unreadable, except a `NO FINDINGS` that is the only such line in the reply. In a disprove reply, every line that is not blank and not a bare code-fence line must be a readable ruling line; one that is not, for example an opening sentence, makes the reply unreadable.
- A safety tag written directly after the finding's own `chk=` value is dropped when an earlier quoted value holds `chk=` after white space. The finding is then protected.
- The word list is English. A wording with no listed word, in English or another language, is not matched; neither is `DBPASSWORD` or `DBpassword`. A finding with no match is not protected unless the safety scan or the tag rules of D2 and D8 protect it.
- A renamed file cited by its old name selects no block, unless the change also has a file now under that name.
- A `disproved` quote is only looked up. Nothing checks that it contradicts the finding, and two characters such as `==` are enough when they are found.
- A `kept` ruling needs a non-blank `trigger=`, `path=` and `wrong=`, and a line the change added. A path without a line, or whose line or range holds no added line, is `unproven`. Nothing else about the words of `trigger=` and `wrong=` is checked.
- The added line a `kept` ruling names may be any line the change added, also one in a block the disprove step was not shown (SPEC.md FR-18 asks only for a line the change added). Arm B can therefore block on a line the model guessed.
- A `kept` line that lacks a field and holds a quote mark inside `trigger=` or `wrong=` makes the reply unreadable instead of `unproven`.
- In `path=`, code marks around the file name alone (the name in backticks, then `:2`) make a disprove reply unreadable.

## The pass rule and the catch test

These are the decisions D1 to D10 of the first plan of part 04, which the coordinator approved (message msg_eaae042cb1d3). They are not owner rulings.

- D1: the blocking findings of a repeat are, for arm A, those graded `blocking`; for arm B, those with outcome `kept`, or protected and graded `blocking`; for B-today, those graded `blocking` whose outcome is not `disproved`.
- D2: a label names a finding by case, arm, repeat and finding id. `catch` and `dismissed-security` are one question, answered once per case and claim hash, across arms and repeats; `clean-block` is answered the same way. Blocking findings of a clean case need a label in failed rows too, and any `yes` among them makes the case a confirmed defective one. Two different answers for one key, a label that names no finding of the scored rows, and a label whose finding id names two claims in one row stop the count.
- D3: `E` counts cases. A dismissed security finding is one at an accepted place of a planted security case that is `disproved` or `unproven`, in any repeat, failed rows and left-out cases included. The case counts in `E` only when the reader answers `yes` to the defect question for such a finding.
- D4: the token sum of a counted case adds every entry of its rows' `calls`. `invalid_attempt_tokens` is not added. A negative counter in a call of a scored row stops the count. R1 leaves out arm A's stand-ins and the tokens of its second asks.
- D5: in a counted case, a timed-out call with an unknown counter takes a stand-in: the largest token sum of a call of the same arm and step, in a scored row, that did not time out, has all four counters and was served by the requested model. Without one, line 3 is not met in a computation that counts that call. An unknown counter of a call that did not time out stops the count when its case is counted.
- D6: a row not marked scored is ignored. A missing row gives no verdict. A doubled row, a row of no scored case, or a row, label or check record of another study or root hash stops the count.
- D7: in a valid row, the count stops when a stored `place_match` (also the one under `b_today`) or `blocked` does not follow from the row's findings, when `outcome` is `blocks` with no blocking finding or another word with one, and when an unprotected arm B finding has no outcome. Which other word `outcome` holds is not checked. `b_today.blocked` is compared too (added after a review of the second half, when the B-today numbers came to use it), and nothing is compared in a failed row.
- D8: the pass rule's numbers are data (`passrule.RULE`).
- D9: the reason word is `incomplete`, `protection` or `no signal` when only the lines for that word fail; else the reason lists the failed lines. The verdict's reason starts with the first computation that fails, in the order main, R1, R2, R3, R4. A failed check record gives the reason `integrity` alone, before any row or label is read.
- D10: R3 and R4 remove only the tokens and stand-ins that the computation had added. A left-out case adds none, also when R2 counts it.

## Known limits of the scoring functions

- `count` and `verdict` do not check record formats; `ftd/formats.py` does.
- In a failed arm B row, an unprotected finding with no stored outcome is not in the blocking set, so on a clean case it needs no label and cannot show the case defective.
- In a valid arm B row of a planted case, every finding of the B-today blocking set at an accepted place needs a `catch` label, so an `unproven` one does too. No `clean-block` label is asked for a finding that only B-today would count.
- A missing stand-in gives the word `incomplete`, as more than 3 stand-ins of arm B do.
- A missing label or row gives no verdict; the message names every missing row, but one missing label.
- `verdict` asks for a passing check record of the moment `after-last-call`. It does not ask for one of the other moments.

## The result file and the scorer command

These are the decisions P1 to P14 of the second plan of part 04, which the coordinator approved (message msg_29cf60fc150e). The markers-folder clause of P11 was added later at the coordinator's word (message msg_86ab18cce046). They are not owner rulings.

- P1: the freeze file is a JSON object, and like the marker and pass-rule files it may not write a key twice. The command reads its `study` and `root_hash`, two texts, and ignores other keys.
- P2: a marker is a `.json` file in the markers folder with a `study` key. Its outcome is the last line of `<results folder>/<study>/result.md`, as committed in `HEAD` when that file lies in a git repository and as on disk outside one, when that line is `PASS` or `FAIL`, else `no result`. The outcome of the study being scored is this run's verdict.
- P3: the find-only numbers count every find-step finding of an arm B row whose stored grade is `blocking`. A catch needs the place match only. No label is used.
- P4: a B-today catch needs the reader's `yes`; a B-today block on a clean case needs no label.
- P5: tokens in are input plus cache-read plus cache-write, tokens out are output. A run with an unknown counter shows `unknown`. Seconds are shown with one decimal, `unknown` when one call has none.
- P6: B-today, find-only and the place-only counts use the counted cases, the 2-of-3 rule and the failed-run values of the main counts.
- P7: a protection escape is an unprotected arm B finding at an accepted place of a planted security case, in any repeat.
- P8: after a failed check record no case, row, label or pass-rule file is opened.
- P9: the known `invalid_attempt_tokens` of scored rows are summed per arm. The second ratio adds them; one unknown count, or a first total of 0, gives `cannot be computed`.
- P10: the line before last is `Reason: <text>`. A ratio is cut, not rounded, to three decimals.
- P11: exit 0 writes a result; 1 is no verdict; 2 is bad input, contradicting records, a missing folder or any other error. An output path that is an input or marker file, anywhere inside the markers folder, or inside the results folder and not the scored study's own `result.md`, is refused.
- P12: the result prints the pass-rule numbers it used. true and false are not numbers.
- P13: a run lost to the arm's own failure is shown as blocked and not caught, marked `own failure`. A valid run of a left-out case shows its recorded values, marked `left out`. Totals cover counted cases, stand-ins included.
- P14: a scored run that succeeded or was lost to the arm's own failure needs its `review` call (arm A) or `find` call (arm B), and a successful arm B run with an unprotected finding needs a `disprove` call.

Known limits:

- A failed arm B run whose `disprove` call was never recorded is not noticed: its row does not say which step failed.
- A changed pass rule or a case list that is not 15 planted, 15 clean and 5 security cases only gives a warning, until part 11.

## Freeze, verify and the launch marker

These are the decisions P1 to P11 of the plan of part 05, which the coordinator approved with one change, to P9. They are not owner rulings.

- P1: the frozen files of this folder are `plan/analysis-plan.md`, `plan/pass-rule.json`, `plan/arms.json`, `cases/case-list.jsonl`, every file under `cases/scored/` and `prompts/`, `wordlist.txt`, every `ftd/**/*.py` and every `*.py` file directly in the folder. A freeze is refused when one of the five named files is missing, or `cases/scored/` or `prompts/` holds no file. Pilot cases are left out.
- P2: outside this folder, the file of every `superclaude` module that a frozen Python file imports with an `import` statement is frozen, with the `__init__.py` of its packages, and a fixed list: `runner_supervisor.py`, `runner_env.py`, `evidence.py`, `proxy.py` and `calls.py` of `src/superclaude/cli/review/decide/eval/`, `src/superclaude/cli/pipeline/process.py`, and `local-gateway-alias-proxy.py`, `models.py` and `ccsession-models.json` of `src/superclaude/skills/ccsession-tag/`. An import of a module that is no file under `src/`, or a missing file of the list, refuses the freeze.
- P3: the root hash is the sha256 over one line per file (path, NUL, sha256, newline), sorted by path. The study name is not part of it.
- P4: the freeze file is `plan/freeze.json`, with `format`, `study`, `root_hash` and `files`, sorted keys, replaced in one step. A study name is letters, digits, dot, dash and underscore, first a letter or digit.
- P5: verify takes the expected study name and root hash and returns them unchanged, with passed or failed and the first differing file. A link in another frozen path, or in `cases/scored/`, `prompts/` or `ftd/`, is a failure that names the link. The freeze file is named when it is a link or lies behind one, is missing, cannot be read, is for another study or root hash, or its `root_hash` does not follow from its `files`. The recorded files are compared first, in path order, then a new file of the set is looked for.
- P6: a freeze is refused when the study has a marker on disk or in any commit of any branch, in a shallow clone, when a file or link exists under `private/<study>/`, when `results/<study>/rows.jsonl` holds a scored row or cannot be read, and outside a git repository. A link under `cases/scored/`, `prompts/` or `ftd/`, or in a frozen path below the repository, is refused at freeze and at verify, and so is a folder under those three that cannot be read.
- P7: the freeze file is written first, then the marker `markers/<study>.json`, which holds `study` and `root_hash` and is never replaced. When the marker write fails, the earlier freeze file is put back, or the new one removed.
- P8: the start check refuses unless the marker names the study, the marker and the freeze file have the same bytes as in `HEAD`, verify passes with the marker's root hash, and the loaded `superclaude` package lies under `src/`.
- P9: the listing shows every `markers/*.json` in file-name order. The outcome is the last line of `results/<study>/result.md` when it is `PASS` or `FAIL`, else `no result`. In a git repository the file is read as committed in `HEAD`, so a file that is not committed shows `no result`; outside one it is read from disk. The scorer uses the same function.
- P10: the commands are `freeze`, `verify`, `check-start` and `markers`. `verify` takes the root hash from the study's marker.
- P11: no check record is written here. The runner of part 10 calls verify and writes them. Part 11 runs the case checker before the freeze.

Known limits:

- Python, third-party packages, imports of imports, dynamic imports and the served model are not frozen.
- The proxy may load a newer model list that was downloaded into the user's cache; the call layer below settles that.
- The scorer reads the study and root hash from the `--freeze` file, and a damaged or replaced `plan/freeze.json` can make it exit 2 with no result, so the scored run of part 12 passes the committed copy of its own freeze file.
- A folder under `private/<study>/` that cannot be read is skipped, so a launch record in it is not seen.
- A failure after the marker is created, or a full disk while the earlier freeze file is put back, can leave the marker and the freeze file out of step; a start is then refused.
- A results folder that is a link from outside any repository into one is read from disk.

## The call layer

These are the decisions P2 to P10 of the plan of part 10, first change. They are not owner rulings.

- P2: every call has the supervisor role `seat`, the arm kind `review` and the config name `ftd-A` or `ftd-B`.
- P3: each step and ask is one unit, `<step>-<ask>`, with its folders and `models.jsonl` under the private study folder. The model the caller names is both the one asked for and the one launched.
- P4: the four token counters come from the `usage` of the stream's `result` event, and the reply identifier from the `id` of an `assistant` message.
- P5: a finished reply that lacks a counter is invalid and is retried by the supervisor. A missing identifier is stored as null and does not make the call invalid.
- P6: a reply identifier already seen makes the later call a fault. The caller passes the identifiers of the calls made before the step, and the step adds those of its own earlier attempts and asks.
- P7: a call is timed out when its return code is 124 or its seconds reach 600. It is not retried.
- P8: a failed step gets one reason. `time_limit` and `unparseable` are the arm's own; `program_not_started`, `proxy_not_started`, `reply_not_recorded`, `connection_fault`, `rate_limit`, `gateway_error`, `error_no_reply`, `other_model`, `model_not_proven`, `error_exit`, `missing_counter` and `repeated_id` are from outside. A time limit is judged first.
- P9: the proxy is started with `XDG_CACHE_HOME` set to a new empty folder, so it loads the model list of the repository.
- P10: a reply that cannot be read is asked once more with the same prompt, as ask 2. The caller passes the reader.

Known limits:

- The places of the counters and of the identifier, and the error texts that pick a reason, are not checked against a real program.
- The stream is split at every line break Python knows, so a reply holding a rare one unescaped loses that event.
- A reply identifier holding half of a two-part character passes the row check and then cannot be written.
- A served line with no name ahead of a line naming another model gives a null served model; the other name is not in the entry.
- Only the identifier of the attempt that is used is checked against the seen ones, not those of discarded attempts.
- The row in `models.jsonl` is written before the missing counter is judged, so it does not show that fault.
- Closing a finished unit without a further call uses three private functions of the supervisor.
- Each proxy start leaves one empty folder in the temporary directory.

## The repeat rows

These are the decisions P2 to P12 of the plan of part 10, second change. They are not owner rulings.

- P2: A row lists, for each ask, the attempt the repeat used: the last one of an ask that was valid, unreadable or lost to the time limit. The tokens of every other attempt are summed in `invalid_attempt_tokens`. It is null when a counter of one of those attempts is unknown.
- P3: A failed repeat stores null results. Its findings are empty, except when the find reply was read and the disprove step then failed: the row keeps those findings with no ruling.
- P4: `started` is the `started_at` of `eval/timing.json` of the repeat's first unit. A row built again from the same finished calls is equal.
- P5: In today's review, two findings of one id are both kept. The later one gets the lowest number of that group that no finding of the reply uses.
- P6: `claim_sha256` is the sha256 of the claim text, a newline and the place.
- P7: The claim, place and fix of each finding of a row are saved in `findings/<case>-<arm>-r<repeat>.json` under the private study folder.
- P8: The disprove step gets the acceptance criteria of the task brief.
- P9: `disprove.build_prompt` raises `DisproveError` when the findings section would hold an answer or a safety tag. `disprove_row` does not catch that error and returns no row.
- P10: Each row function takes the reply identifiers already seen, and a used reply with one of them fails the repeat as `repeated_id`. It returns the identifiers of its own calls.
- P11: In today's review, the lines after a finding line belong to its claim, up to the next line that starts with a finding id, is a mark line or is a line of wrapped finding ids.
- P12: `safety`, then `=` or `:`, then `y`, `n`, `yes` or `no` as a whole word (any letter case, with spaces, bold or code marks) is removed from the claim before it is hashed, and from the claim and fix before they are saved.

Known limits:

- Removing the tag also cuts ordinary words of the same shape, such as `thread safety: no lock is held`.
- A tag whose value is in double quotes, single quotes or angle brackets is not removed.
- A plain line of closing text after the last finding of today's review becomes part of that claim.
- Runs of spaces in a claim or fix are collapsed, also where there was no tag.
- The criteria start at the first place the words `Acceptance criteria:` appear in the brief.

## The scored run

These are the decisions P2 to P13 of the plan of part 10, third change, first piece. They are not owner rulings.

- P2: When the model program does not start and leaves an empty reply file and no request or served line in `proxy.log`, the attempt folder is renamed to `not-started-<k>`, and a later run launches the step again as the same attempt. A step the supervisor reports as interrupted is `reply_not_recorded` and is not launched again.
- P3: The run stops at the first repeat whose reason is `program_not_started`, writes no row for it and exits 1.
- P4: `--study`, `--model` and `--effort` are required. The model and effort of the first run are saved in `settings.json` under the private study folder, and a later run with another value is refused.
- P5: Cases are ordered by a hash of the root hash and the case id, the six repeats of a case stay together, and one call is in flight at a time.
- P6: A run keeps no progress file: a finished call is read from its completion record, and the rows file is written again after each repeat.
- P7: A check record is saved at the start of a run, before every launch and after the last case. A failed check ends the run with exit code 1, and a study whose check file holds a failed record is refused.
- P8: A start that the freeze check refuses writes nothing, except when the study's `runs/` folder exists and either a frozen file differs or the marker holds another root hash than the calls ran with: then a failed `start` record is added.
- P9: Before the first call the run prints the planned calls (cases times 9) and the worst case (planned calls times 6).
- P10: A refusal, a program that did not start and a failed check exit 1, and a wrong command line or any other error exits 2. A run that ends early writes no `after-last-call` record.
- P11: The rows and check records are under `results/<study>/`, and the settings, calls and claim texts under `private/<study>/`.
- P12: Line endings in a prompt are turned into line feeds before the call.
- P13: A study with a non-empty rows file or a `before-call` record and no `private/<study>/runs/` folder, or with the record of a call that was made missing, is refused with nothing written. Run a study from one checkout only.

The analysis plan written before the real run (part 11) must say that a program that does not start keeps its case in the study, which departs from `SPEC.md:194`.

Known limits:

- A program killed before the first byte leaves an empty `stdout.jsonl.part`, and the step is launched again although it may have sent a request.
- A proxy that never starts marks every repeat failed and leaves every case out, as SPEC.md says.
- A deleted reply file of a finished call stops a later run with exit code 2, and no call is launched.
- The run does not read `plan/arms.json`, so it does not compare `--model` with it.

## The pilot run

These are the decisions P1 to P10 of the plan of part 10, third change, second piece. They are not owner rulings.

- P1: A pilot study name starts with `pilot` and has no marker, and any other name is refused.
- P2: The pilot reads one clean and one planted case with `use` `pilot` and one planted case with `use` `spare-pilot` from `cases/pilot/<id>/`. Any other set is refused before a call.
- P3: The pilot needs no freeze and its rows are unscored. Its input hash covers the prompts, the word list, the pilot cases and their case-list records, the Python files of `ftd/`, `run_pilot.py` and the files of `src/` they import. A pilot run again after one of them changed is refused.
- P4: The pilot runs both methods on the clean case, then on the planted case, then one fixed-cost call, then today's review of the clean case again. It runs the spare case when no disprove call was made. It prints the planned calls (8, at most 11) and the worst case (66) before its first call. Before its first call it also writes the prompt sizes of the thirty scored cases to `sizes.json`. Any other number of scored cases is refused.
- P5: A model program that does not start stops the pilot with exit code 1 and no report. So do two replies of the identical prompt without two different identifiers.
- P6: Any other failed call leaves a report marked not usable with its reason, and exit code 1.
- P7: The report holds the token ratio, the share of replies read at the first ask, the share of protected findings, the tokens of failed attempts and of the fixed-cost call, the two reply identifiers, the model, the effort, the input hash and the forecast. A report that misses a limit says which one, and missing a limit alone does not change the exit code.
- P8: The forecast takes the mean tokens and seconds of the first pilot repeat of each case, for each method, times 3 repeats times 30 cases.
- P9: The scored run needs `--pilot <study>`. It refuses, with nothing written, a report that is missing, not usable, made for another model, effort or input hash, over a token ratio of 1.5, or under 90 percent read at the first ask. It prints the forecast before its first call. Before it starts, it also computes the report again from the pilot's saved call records and refuses any difference.
- P10: The pilot keeps its model and effort, makes only the missing calls when run again, and has one call in flight at a time. Both commands refuse the model that decision 7 of `SPEC.md` rules out, before anything is written.

Known limits:

- The time forecast leaves out failed attempts and the waits between them.
- A find, then disprove row whose disprove call was lost to an outside fault enters the ratio with its find tokens only, and that report is marked not usable.
- The spare case is decided by the disprove call folder, so a disprove attempt that sent no request still counts as a call made.
- A first ask that hit the time limit counts as read at the first ask, and that report is marked not usable.
- The recomputed report does not stop someone who can edit those records or the code.

## The labelling

These are the decisions L1 to L7 of the plan of part 10, fourth change. They are not owner rulings.

- L1: The sheet asks for the labels the scorer's own per-case summary asks for, over rows that pass the scorer's row checks. A study without every repeat row of every scored case is refused, and so is one whose freeze no longer holds.
- L2: Findings with the same claim and place on a case share one entry. An entry names no method, repeat, grade or outcome. Of different proposed fixes, the one whose text has the lowest hash is shown. The order comes from the root hash.
- L3: A saved finding text that is missing or changed, or a case whose task or diff differs from its record, gives no sheet.
- L4: The sheet is in the private folder, because it holds task texts and diffs.
- L5: Every entry is answered exactly once, labels are written once, and only for the saved sheet. Each label record names a finding that fits its question and carries the entry id. An entry whose claim, place or fix matches a secret pattern keeps its text in the private folder.
- L6: A result file over 1,000 lines is listed with its sha256 and ignored by git, and one that git already tracks is refused. Ignore lines the command did not write are kept.
- L7: Exit code 0 is done, 1 refused, 2 wrong usage or another error, and every command checks the study name first.

Known limits:

- The `large` command looks only under `results/<study>/`.
- The reader sees the claim and proposed fix as the model wrote them, so their wording can hint at the method.

## The pilot cases

A condition of issue 1671, part 06 (coordinator decision of 2026-12-28, not an owner ruling), still open:

- A saved `change.diff` keeps its `index` lines, which name the stored files; in a planted case they name the
  version without the defect. Nothing sent to a model may keep them (FR-09: a model must not be able to tell
  which case is planted). The part that builds the model inputs drops them, and a test pins it. Only the second
  reader's packet drops them today.
