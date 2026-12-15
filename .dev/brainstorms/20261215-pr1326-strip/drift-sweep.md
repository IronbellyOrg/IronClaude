Status: complete

# Drift sweep: independent read of the ref text against this branch's code

Method (plan constraint, Tasks 13 to 16): for each ref a fresh `reflect-reviewer` agent that did not write the text reads every table row, cell and sentence against the whole function it names and lists each disagreement. `matters` = the reader's Blocking or Medium (a condition, outcome, code, wave, exit or refusal that a person or script acts on); `note` = wording only. The writer of the ref fixes every `matters` item in the text (never in the code), and a new fresh reader reads again; a ref stops at a read with `matters` 0 or after 3 reads. A reader is never told the earlier counts. Raw replies are saved in `.dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/` as `t<task>-<ref>-read<n>.md`.

## Questions for the design owner

Each is a place where the code, not the text, may be wrong against the design. The code is kept, the text states what the code does, and nothing says the code is right.

1. Engine review cap (found in Task 1, merge with `origin/integration`): the shared review engine now defaults to 4 reviews (`new_ledger(doc, cap=4)`, `merge --cap` default 4); this skill's text says "at most three rounds", so `refs/review.md` step 5 and the test helper pass `--cap 3`. Keep 3, or adopt 4 (then the text, the tests and the `qa.CAP` fallback change).
2. `person` ruling (Task 7): `select` reads it in rule 15, but `data/vocabulary.json` `ruling_kinds_by_wave` lists it under wave 6, so a new `person` ruling marks wave 6 stale and not wave 5. Is the wave 5 hash meant to cover it?
3. MAP-19 (Task 13, map read 3): it drops every problem text that contains the letters `dash` (meant to leave wide dashes to MAP-18), so a bare number next to a word such as "dashboard" is not reported by MAP-19. Status: `stopped` (code kept, the text states what the code does).
4. `assignee-remove` ruling (Task 13, map read 3): `ruling add` accepts a login that `ongoing.tsv` or the newest live read shows, but the map's write intents read only the logins of `issues.tsv`; a ruling for a login added after the snapshot is recorded and then does nothing, with no message. Status: `stopped` (code kept, the text states what the code does).
5. `E-ITER-CYCLE` (Task 8): `data/error-codes.json` lists waves "3, 7"; the text of the code occurs only in a wave 3 problem line. The cycle failures of wave 7 (`build map`) carry no code.
6. `E-ITER-ROUTE-MISSING` (Task 8): raised by no script of this skill; the code stays in the table.
7. Accepted at the cap is never recorded (Task 14, review read 1): `review.record_acceptance` has no caller, although its docstring says `ruling approve` calls it, so no verb writes "accepted at the cap" to `record.md`; only `status` shows it. Status: `stopped` (code kept, `refs/review.md` says what the code does).
8. Links Decision row at the cap (Task 14, review read 1): such a row can be accepted only through the approval line of wave 10 (`accept-findings`), yet `select` (wave 5) needs wave 4 to have ended, which at the cap needs the rows deferred. The line of `refuse_while_blocking` ("fix with rulings and a rebuild, then run a new review round") cannot work at the cap, because a ruling does not start a new ledger. Status: `stopped` (code kept, text states what the code does).
9. `ends_4` and the dry run (Task 14, links read 1): `state.ends_4` takes the latest `apply links` record as passed, and that record can be one of a `--dry-run`. Status: `stopped`.
10. Self-wait reports a cycle (Task 14, themes read 1): a story that waits for itself through an ordering kind in `## Dependencies` gives both the self-wait problem and `E-ITER-CYCLE` (the self-wait has no code of its own), and the result's `code=` shows only the first coded problem. Status: `stopped`.
11. `live` scope (Task 14, dependencies read 1): an issue opened since the snapshot is reported by every later `live` until a new `pull`, because `keys.tsv` is never updated by `live`; a hard prerequisite in a repository that is not in the team file (an external blocker key) is written `closed`, and one in a team-file repository that is not in scope is read as open. Status: `stopped`.
12. Empty wave 2 (Task 14, cards read 1): with no open in-scope issue `prepare` exits 0 and writes no `manifest.tsv`, so `check cards` fails and wave 2 cannot end. Status: `stopped`.
13. Replacement worker (Task 14, cards read 1): every refusal of `worker --id ... --stub ...` (a bad id, a stub not in the wave snapshot, a first line that is not `Status: incomplete`, a reused prompt name) exits 2 with `E-ITER-RUN-NOT-FOUND`, and the first-line test runs before the stub is restored from the backup, so a stub whose first line a failed worker set cannot be replaced. Status: `stopped`.
14. Same key twice (Task 14, cards read 1 and links read 1): `overlap-candidates` may name the card's own key, and `add-overlap A A` and `same-owner A A` pass `check links`; only `add-dependency` is tested for the same key twice. Status: `stopped`.
15. Light rule over a theme-owner ruling (Task 14, assign read 2): rule 7 can move a story whose theme owner a `theme-owner` ruling named to a light person, so the light rule overrides the approver's own choice. Status: `stopped`.
16. Rebuild and the install baseline (Task 14, cards read 2): `prepare --rebuild` drops the wave start record but not the install baseline, so after any installed file changed since the earlier wave start `prepare` marks the run stopped (`E-ITER-OVERWRITE-REFUSED`) and a rebuild cannot take a fresh baseline. Status: `stopped`.
17. `apply links` skips the quiet step (Task 14, links read 2): it runs the report checks but not the flip test, so a report whose `Status: complete` line a worker typed itself, or one edited after the flip, passes `apply links`. Status: `stopped`.
18. Later `after-state` lines (Task 14, dependencies read 2): wave 7 merges edges by story, prerequisite and kind, so a story keeps only its first `after-state` line, with no message. Status: `stopped`.
19. `no-pairs` after an earlier run with pairs (Task 14, links read 2 and 3): the rerun empties `pairs.tsv` but leaves `slices.tsv` and the stubs, so `no-pairs` does not end the wave, and `check links` and `apply links` refuse every old report because `pairs.tsv` no longer lists their pairs; no verb can finish that state until `pairs` finds pairs again. Status: `stopped`.
20. A replaced worker blocks every restart (Task 14, cards read 3 and themes read 3): `reset_wave` abandons only `started` and `filled` rows, so a stub that once had a worker marked `replaced` can never get another one; `prepare --rebuild`, `prepare merge --rebuild` and a restart after `worker --take-over` then stop with `E-ITER-WORKER-STALLED` after they have already rewritten the stub and the prompt. Status: `stopped`.
21. The review gate trusts the ledger alone (Task 14, review read 3): a hand `superclaude review ledger defer` of the last open Decision rows rewrites the verdict to PASS and gives `accepted-at-cap` at any round, with no check of the round count, of `approvals.tsv` or of an accept token. Status: `stopped`.
22. Where a prerequisite is `closed` and where it is not (Task 14, dependencies read 3): `live` writes a prerequisite of a repository that is not in the team file as `closed` in `hard_prereqs`, while wave 6 counts the same key (no state) as not closed. Status: `stopped`.
23. Run root errors (Task 15, intake read 3): a `run_root` that cannot be created or written, a root that is an existing file, or a `~user` of an unknown user raises `OSError` or `RuntimeError`, which the driver does not know, so `intake` ends with a Python error, exit 1, and no `ITERPLAN` line. Status: `stopped`.
24. `intake --run --iteration` (Task 15, intake read 3): a given `--iteration` on `--run` silently replaces the target in `facts.json`; nothing compares it with the recorded title, no ruling is added and no wave is marked stale. Status: `stopped`.
25. `intake --run` error paths (Task 15, intake reads 1 to 3): a damaged `rulings.tsv` prints `code=E-ITER-USAGE` with exit 1 (a `TablesError` has no code); an error inside `--amend` after the rulings start is logged with an `error` receipt although a failed call is meant to write none; a config refusal prints a `message=` that does not name the key path. Status: `stopped`.
26. Whitespace-only edit of the team file (Task 15, intake read 2): plain `intake --run` compares bytes and refuses ("use intake --amend"), while `--amend` compares parsed values and records nothing, so a run whose file differs only in white space or key order cannot be continued until the original bytes are restored. Status: `stopped`.
27. `pull` writes then refuses (Task 15, snapshot reads 2 and 3): the tab and line-break check of the TSV rows runs while writing, so earlier files are already replaced when it refuses; and a pull request is matched to an issue only inside the same repository, so a pull request in another repository that closes the issue sets no `needs_route`. Status: `stopped`.
28. First `live` baseline (Task 15, approve read 3): the baseline of the first `live` is built from the wave 1 files for every key, so a key that is open now reads as `state was closed and is open` when wave 1 stored no state for it. Status: `stopped`.
29. `status` after a stop and after a close (Task 15, return-contract reads 1 to 3): a closed run that is also stopped answers every verb but `worker --take-over` with `E-ITER-RUN-LOCKED`, never with the stop code; `status --run <dir> --final --stop <wait or no-block code>` closes nothing and writes nothing; and a `config.lock.json` that reads as JSON but fails the check ends `status --final` with `E-ITER-CONFIG-INVALID` after the run is already closed. Status: `stopped`.
30. Not-built record lines (Task 15, return-contract read 3): a run with a missing `wave 8 not built in this version` line has wave 8 as its first unended wave, skips it, never lists waves 9 and 10, and can report `complete` while the approval wave is open. Status: `stopped`.
31. Exceptions that `status` does not catch (Task 15, return-contract reads 2 and 3): an `OSError`, `ValueError` or `KeyError` from an end check, and the render error of a bare number or wide dash in the block text, end as an unhandled Python error, exit 1, with no `ITERPLAN` line. Status: `stopped`.
32. Publish is not gated on an answer (Task 15, publish read 1): the text of the design asks whether the session should publish, but no code checks an answer; only `no-publish` in the approval line is read. Status: `stopped`.
33. The review round empties a folder (Task 14 review reads and Task 16 hunk H42): `qa.run_reads` deletes every file in `qa/live/<target>/` before it writes, while the design (section 11) says the skill deletes nothing in the run folder. Status: `stopped` (code kept, `refs/review.md` says the folder is emptied).
34. `status --final` and another session's lock (Task 16, part B read 1, hunk H9): `--final` writes the first `result.md` before `close` can refuse with `E-ITER-RUN-LOCKED`, so a refused close leaves a result file for a run that was not closed. Status: `stopped`.
35. `E-ITER-REVIEW-CAP` in wave 10 (Task 16, part C read 1): `brief` and `ruling approve` raise it, exit 5, while any Missing, Safety or Data-loss row stands at any round, and the wait line says such a row can never be accepted at the cap; the `when` and `effect` cells ("the ledger holds 3 rounds with rows still blocking", "wait for the approver") do not say that, and the plan's stop rule keeps the `when` and `effect` of an exit 5 code as they are, because the driver prints them in the wait line of `status --stop`. Only the wave cell changed (to 4, 9, 10). Status: `stopped`.
36. `E-ITER-ROLE-UNRESOLVED` cell (Task 16, part C read 1): the code resolves a role from the config `branches` map when the repository has no identity file, but the `when` cell says only "no identity file entry and no ruling"; held as is under the same exit 5 rule. Status: `stopped`.
37. `E-ITER-NOT-A-PERSON-SESSION` (Task 16, part C read 1): no script detects a worker session; only `status --stop` accepts the code (exit 2). Is the check meant to live in the driver, and is the exit meant to be 2? Status: `stopped`.
38. `E-ITER-GH-READ` exit (Task 16, part C read 1): `pull` and `live` catch the snapshot error for a board item whose field values are cut off and return exit 1 with this code, while the code table says exit 3. Status: `stopped`.
39. Default skill names (Task 16, part A read 1): `config.validate` fills `publish_skill` and `clickup_skill` with a default skill name when the team file omits them, while the rules say the skill fixes no other skill or command. Status: `stopped` (the text says the loader fills a default and `none` turns it off).
40. Wave 1 end check (Task 16, part A read 1): `ends_1` reads the three files and the latest `pull` receipt only, so a failed `carryover` or `ongoing` (exit 1) that still left its file does not keep wave 1 from ending. Status: `stopped`.
41. The `E-ITER-CYCLE` wave (Task 16, part C read 1, also question 5): the cell now says wave 3, because only `check buckets` prints the code; the cross-owner and in-lane cycles of `build map` (wave 7) are plain problem lines with no code. Status: `stopped`.
42. Wave input tables with no receipt (Task 16, part A read 2): `state.WAVE_INPUTS` has entries for waves 8, 9, 11, 12 and 13, but a receipt carries a wave only for a verb registered to one, and `prepare qa`, `check qa`, `worker` and `status` are registered to none, so wave 9 is never hash-checked for staleness through a receipt (it goes stale through `review.loop_state`). Is `prepare qa` meant to write wave 9 receipts? Status: `stopped`.
43. `live` moves its own baseline (Task 16, part C read 2): `live.write` rewrites `live/plan-facts.tsv` on the same call that reports drift, so a plain rerun compares against the new file and passes with no change to the plan; the "opened since the snapshot" lines repeat on every run because `pull --refresh` is not built. Is the drift meant to show once? Status: `stopped`.
44. Wave 7 end check (Task 16, part A read 3): `ends_7` takes the latest `check map` receipt with status ok whenever it ran, and the wave 7 input hash covers the inputs, not `plan/map.json`, so after a ruling a `build map` alone rewrites the map and the wave holds again on the old `check map` pass. Should `ends_7` compare the receipt's `plan/map.json` and `PLAN.md` hashes with the files now? Status: `stopped`.

## Ledger

| ref | round | matters | notes | fixed | left |
|---|---|---|---|---|---|
| select.md | 1 | 6 | 5 | 11 | 0 |
| select.md | 2 | 1 | 3 | 4 | 0 |
| select.md | 3 | 0 | 2 | 2 | 0 |
| map.md | 1 | 4 | 11 | 15 | 0 |
| map.md | 2 | 3 | 8 | 11 | 0 |
| map.md | 3 | 3 | 1 | 4 | `stopped`: the MAP-19 `dash` filter and the `assignee-remove` intent source (questions 3 and 4, code kept). The 3 `matters` fixes of read 3 (MAP-10 pattern, MAP-19 `dash` filter, `assignee-remove` intent source) were written from the reader's own account and checked by me against the code, but no fourth read exists (cap of 3 reads) |
<!-- rows of Tasks 14 to 16 are added below this line -->
| assign.md | 1 | 3 | 6 | 9 | 0 |
| dependencies.md | 1 | 7 | 8 | 15 | 0 |
| themes.md | 1 | 8 | 9 | 16 | 1 (the after-state field rule is stated in `refs/dependencies.md`, which `themes.md` points to) |
| links.md | 1 | 7 | 6 | 13 | 0 |
| review.md | 1 | 15 | 4 | 19 | 0 (three items are code questions 7, 8 and `stopped`; the text states what the code does) |
| cards.md | 1 | 15 | 12 | 27 | 0 (code question 13 `stopped`) |
| assign.md | 2 | 2 | 9 | 10 | 1 (the dead candidate check of `ruling add` needs no text) |
| dependencies.md | 2 | 5 | 7 | 12 | 0 (one reading of read 1 was wrong against the code and is corrected: `live` reads open issues of every repository of the team file) |
| themes.md | 2 | 7 | 9 | 16 | 0 |
| links.md | 2 | 5 | 14 | 19 | 0 (code questions 17 and 19 `stopped`) |
| review.md | 2 | 6 | 13 | 19 | 0 |
| cards.md | 2 | 8 | 14 | 22 | 0 (code question 16 `stopped`) |
| assign.md | 3 | 4 | 10 | 14 | all fixed in the text after read 3; no fourth read exists (cap of 3 reads), so the fixes were checked by me against the code and not read again |
| dependencies.md | 3 | 2 | 13 | 15 | as above |
| themes.md | 3 | 6 | 10 | 16 | as above (the rebuild after a replacement is code question 20, `stopped`) |
| links.md | 3 | 7 | 5 | 12 | as above |
| review.md | 3 | 4 | 16 | 20 | as above (the hand `ledger defer` is code question 21, `stopped`) |
| cards.md | 3 | 4 | 11 | 15 | as above (code question 20) |
| intake.md | 1 | 15 | 9 | 15 (the `matters`; notes only where a fix covered them) | 0 |
| snapshot.md | 1 | 8 | 8 | 8 (as above) | 0 |
| apply.md | 1 | 2 | 3 | 2 (as above) | 0 |
| approve.md | 1 | 8 | 10 | 8 (as above) | 0 |
| publish.md | 1 | 2 | 5 | 2 (as above) | 0 (code question 32 `stopped`) |
| refresh.md | 1 | 5 | 5 | 5 (as above) | 0 |
| handoffs.md | 1 | 3 | 2 | 3 (as above) | 0 |
| return-contract.md | 1 | 9 | 6 | 9 (as above) | 0 |
| intake.md | 2 | 8 | 14 | 8 (as above) | 0 |
| snapshot.md | 2 | 8 | 6 | 8 (as above) | 0 (code question 27 `stopped`) |
| apply.md | 2 | 5 | 3 | 5 (as above) | 0 |
| approve.md | 2 | 9 | 11 | 9 (as above) | 0 |
| publish.md | 2 | 1 | 5 | 1 (as above) | 0 |
| refresh.md | 2 | 4 | 3 | 4 (as above) | 0 |
| handoffs.md | 2 | 1 | 5 | 1 (as above) | 0 |
| return-contract.md | 2 | 6 | 7 | 6 (as above) | 0 (code question 31 `stopped`) |
| intake.md | 3 | 6 | 11 | 6 (as above) | all `matters` fixed in the text after read 3; no fourth read exists (cap of 3 reads), so the fixes were checked by me against the code and not read again (code questions 23 to 26 `stopped`) |
| snapshot.md | 3 | 4 | 7 | 4 (as above) | as above |
| apply.md | 3 | 2 | 5 | 2 (as above) | as above |
| approve.md | 3 | 5 | 8 | 5 (as above) | as above (code question 28 `stopped`) |
| publish.md | 3 | 2 | 4 | 2 (as above) | as above |
| refresh.md | 3 | 3 | 4 | 3 (as above) | as above |
| handoffs.md | 3 | 1 | 5 | 1 (as above) | as above |
| return-contract.md | 3 | 7 | 7 | 7 (as above) | as above (code questions 29 to 31 `stopped`) |
| SKILL.md part A (Inputs, Term, Rules, Waves, waits) | 1 | 15 | 7 | 15 (the `matters`; notes where a fix covered them) | 0 |
| SKILL.md part B (Return contract) | 1 | 3 | 3 | 3 (as above) | 0 (code question 34 `stopped`) |
| SKILL.md part C (Error handling rows) | 1 | 34 | 2 | 34 (as above) | 0 (code questions 35 to 38 and 41 `stopped`; the two exit-5 rows are held by the stop rule) |
| SKILL.md part A | 2 | 3 | 2 | 3 (as above) | 0 (code question 42 `stopped`) |
| SKILL.md part B | 2 | 1 | 3 | 1 (as above) | 0 |
| SKILL.md part C | 2 | 4 | 8 | 4 (as above) | 0 (code question 43 `stopped`) |
| SKILL.md part A | 3 | 2 | 6 | 2 (as above) | all `matters` fixed in the text after read 3; no fourth read exists (cap of 3 reads), so the fixes were checked by me against the code and not read again (code question 44 `stopped`) |
| SKILL.md part B | 3 | 2 | 6 | 2 (as above) | as above |
| SKILL.md part C | 3 | 5 | 4 | 5 (as above) | as above |

## select.md

Reads 1 to 3 are in `artifacts/t13-select-read1.md` to `read3.md`. Table B and U items: B4 (rule 3 skips rules 4 to 14), B6 (the approver's quoted words are also required when the approver records exclude, gate, card, person or umbrella-real-work) and MS-D13 (the guarantees about `no-writer` and `behind-left-out` hold only for issues still in) hold on this branch and are fixed in the text.

Read 1, matters: the `no-writer` and `behind-left-out` guarantees (R1, R2), the ruled card read by every rule (R3), the overlay's reach to other issues (R4), who may record which ruling (R5), the values of a `dependency` ruling that count (R6). Read 2, matters: rules 15 and 16 run in the text order of the key, so `IC-10` comes before `IC-9`, which decides which prerequisite a detail names (R1). Read 3: none. Notes fixed: the several-prerequisite detail, the state and milestone overlay reach, the latest ruling in force, the facts list, the loop order, the stops with exit codes and `E-ITER-USAGE`.

## map.md

Reads 1 to 3 are in `artifacts/t13-map-read1.md` to `read3.md`. Table B and U items: B5 (MAP-10 is tested for a story whose gate is not none only), MS-D1 (the runner turns an error inside a check into a failure of that check), MS-D2 (MAP-7 tests every `PLAN.md` line that holds the story's reference) hold on this branch and are fixed; MS-D5 does not hold on this branch as stated: MAP-22 is a whole-name test (`mapcheck.py:476-479`), the row says so, and the row now also says an overview has no allowed place and which characters break a name.

Read 1, matters: MAP-19 and the wide dash (R1), MAP-6 as a plain substring test over the whole start text (R3), the runner's "could not read the map" outcome (R4), the merge ruling that must match the proposal (R5). Read 2, matters: a login with a ruled removal blocks no start (R1), the real MAP-10 pattern (R2), the sources of the edges (R3). Read 3, matters: the MAP-10 gap rule and word endings (R1), the `dash` substring filter of MAP-19 (R2), the `assignee-remove` ruling for a login that `issues.tsv` does not hold (R4). The last two are also recorded as questions 3 and 4 and are marked `stopped`. Left: see the ledger row of read 3.

## assign.md, dependencies.md, themes.md, links.md, review.md, cards.md (Task 14)

Raw replies: `artifacts/t14-<ref>-read<n>.md` (n = 1 to 3) of the plan package; the per-read counts and what was fixed are in `artifacts/t14-reads.md`. Every ref had 3 reads, and none ended on a read with `matters` 0: the fixes made after read 3 were checked by me against the code and not read again. Table B and U items: B7, B8, B9, B10, B11, AL-D2 to AL-D4, AL-D9, AL-D10, AL-D13, AL-D14, AL-D16 to AL-D21 and AL-D25 to AL-D27 all hold on this branch and are fixed (see `artifacts/t14-reads.md`); B8 is the check named in the task: `E-ITER-NO-REVIEW-ENGINE` is raised only at intake (wave 0). The code questions of Task 14 are questions 7 to 22 above, each marked `stopped`. One reading of read 1 was wrong against the code and is corrected (the `open` rule of `live`, dependencies read 2).

## intake.md, snapshot.md, apply.md, approve.md, publish.md, refresh.md, handoffs.md, return-contract.md (Task 15)

Raw replies: `artifacts/t15-<ref>-read<n>.md` (n = 1 to 3) of the plan package; the per-read counts and what was fixed are in `artifacts/t15-reads.md`. Every ref had 3 reads, and none ended on a read with `matters` 0: the fixes made after read 3 were checked by me against the code and not read again. Table B and U items: B1, B2, B14, B15, B16 and IA-D25 to IA-D32 and IA-D36 to IA-D40 hold on this branch and are fixed; B3 and IA-D33 to IA-D35 are I-2 only (the board write does not exist here); B1 holds here for the three escalation kinds `closeout.py` lists and does not hold for the write, watcher-skip and board-count kinds (`closeout.py:171-197`); B13 does not hold as cited (no such sentence in this branch's `SKILL.md` or command), and the Status-over-`Backlog` case is stated in `approve.md:21`. The rows that carry the escalation-kind and unreadable-row criterion are named in `artifacts/t15-reads.md`; they were fixed after read 3 and not read again. The one finding that reads the command file, not the code (intake read 3 R17: `--config` is refused with `--resume`), holds. The code questions of Task 15 are questions 23 to 32 above, each marked `stopped`; the `ruling approve` that never records the accepted-at-the-cap line is question 7 of Task 14.

## SKILL.md code statements, the error table rows, and the code-diff hunk ledger (Task 16)

### Code-diff hunk ledger

Source: `.dev/brainstorms/20261215-pr1326-strip/i1-vs-i2-code.diff` (`-` lines are this branch, `+` lines are I-2). One row per hunk, in diff order; `Checked` names the task and read that compared the text with this branch's code, or says `I-2 only, no text affected`. The two counts (hunks in the diff, rows here) are in `artifacts/t16-hunks.log`.

| Hunk | File and place | What differs | Text touched | Checked |
|---|---|---|---|---|
| H1 | iterplan.py imports | I-2 imports `apply` | none | I-2 only, no text affected |
| H2 | iterplan.py imports | I-2 imports `readycheck` | none | I-2 only, no text affected |
| H3 | iterplan.py `NOT_BUILT_WAVE` | this branch also lists `apply` and `ready-check` as not-built verbs of wave 11 | `refs/apply.md`, the Waves table | Task 15 apply reads 1 to 3 (the not-built lines) |
| H4 | iterplan.py `ruling_context` | this branch lets the newest live read name the logins an `assignee-remove` ruling may use | `refs/map.md`, `refs/select.md` (the ruling) | Task 13 map read 3 (question 4) |
| H5 | iterplan.py `_intake` | this branch prints the iteration title cut and fenced (`render.fenced`, `TITLE_CAP`) | `refs/intake.md` (result line) | Task 15 intake reads 1 to 3 |
| H6 | iterplan.py `_live` | I-2 passes the moved keys to `live.drift` | none | I-2 only, no text affected |
| H7 | iterplan.py `_approve` | same freshness check, variable renamed and comment changed in I-2; no behaviour change | none | Task 15 approve reads 1 to 3 (the stale refusal of `ruling approve`) |
| H8 | iterplan.py wave 11 verbs | I-2 adds `apply` and `ready-check` | none | I-2 only, no text affected |
| H9 | iterplan.py `_status` | I-2 refuses `--final` for another session's lock before `result.md` is written; this branch writes the first `result.md` first | `refs/return-contract.md` (close), `SKILL.md` return contract | Task 15 return-contract reads 1 and 3; Task 16 part B read 1 (code question 34) |
| H10 | branches.py imports | this branch imports `render` | none | no text affected (code only) |
| H11 | branches.py `wait_text` | this branch fences the live default branch in the wait line | `refs/intake.md` (the wait) | Task 15 intake read 1 |
| H12 | brief.py `OPENING` | this branch says approval records the go and nothing is written until a later increment | `refs/approve.md` (`check_brief`) | Task 15 approve read 3 |
| H13 | brief.py `what_yes_writes` | this branch says a `move` ruling moves nothing on the board | `refs/approve.md` (the brief) | Task 15 approve reads 2 and 3 |
| H14 | brief.py `left_alone_section` | this branch writes the assigned login as untrusted text | `refs/approve.md` (left alone) | Task 15 approve read 3 (fenced values) |
| H15 | brief.py `build` | this branch fences the iteration title and cuts it (`TITLE_CAP`) | `refs/approve.md` | Task 15 approve read 3 (fenced values) |
| H16 | brief.py `build` / `check_brief` docstring | I-2 wording of the brief docstring | none | I-2 only, no text affected |
| H17 | brief.py `check_brief` | this branch's message names the I-2 increment sentence | `refs/approve.md` (`check_brief`) | Task 15 approve read 3 |
| H18 | closeout.py imports | I-2 imports `journal`, `rulings`, `selection` | none | I-2 only, no text affected |
| H19 | closeout.py `PROJECT_KINDS` | I-2 only (the writes that need Project access) | none | I-2 only, no text affected |
| H20 | closeout.py `board_counts` | this branch counts the state column of `apply-journal.tsv` directly; I-2 uses the last state of each action | `refs/return-contract.md` (the `board` row) | Task 15 return-contract reads 1 and 2 (B1) |
| H21 | closeout.py `skipped_by_the_watcher`, `write_items` | I-2 lists failed, interrupted, drifted and restricted writes and watcher skips | none (B1 does not hold on this branch) | I-2 only, no text affected; Task 15 table B1 |
| H22 | closeout.py `escalations` | I-2 adds the write items to the escalations | `refs/return-contract.md` (the escalation list) | Task 15 return-contract reads 1 to 3 (B1: three kinds on this branch) |
| H23 | closeout.py `live_text` | I-2 passes the moved keys to `live.drift` | none | I-2 only, no text affected |
| H24 | closeout.py `close` / `check_lock` | I-2 splits out `check_lock` | `refs/return-contract.md` (close) | Task 15 return-contract reads 1 and 3 |
| H25 | config.py `validate` | this branch tracks repositories seen, case-insensitively | `refs/intake.md` (refusals) | Task 15 intake reads 1 and 2 |
| H26 | config.py `validate` | this branch refuses a repository listed twice in another letter case | `refs/intake.md` (refusals) | Task 15 intake reads 1 and 2 |
| H27 | intake.py `read_repositories` | this branch fences the live name in the `E-ITER-REPO-RENAMED` message | `refs/intake.md` (step 3), `SKILL.md` error row | Task 15 intake read 1; Task 16 part C |
| H28 | intake.py `record_stub` | this branch fences and cuts the iteration title in the record | `refs/intake.md` | Task 15 intake reads 1 to 3 |
| H29 | live.py imports | I-2 imports `selection`, not `render` | none | I-2 only, no text affected |
| H30 | live.py `planned_keys` | I-2 adds the keys of effective `move` rulings | none | I-2 only, no text affected |
| H31 | live.py `drift` | this branch shows each drift value fenced (`_shown`) | `refs/approve.md` (the drift lines) | Task 15 approve reads 1 to 3; Task 14 dependencies read 1 |
| H32 | live.py `read` | I-2 reads the moved keys | none | I-2 only, no text affected |
| H33 | live.py `read` | I-2 keeps a moved story out of the watcher route | none | I-2 only, no text affected |
| H34 | live.py `write` | I-2 keeps the last row of a key that left the plan in `plan-facts.tsv`; this branch writes only this read's rows | `refs/approve.md`, `refs/dependencies.md` (`plan-facts.tsv`) | Task 15 approve read 2; Task 14 dependencies reads 1 to 3 |
| H35 | mapcheck.py `map_2` | this branch lets a story whose selection reason is `owner-added` sit in another iteration; I-2 reads the latest of exclude, move and include | `refs/map.md` (MAP-2) | Task 13 map reads 1 to 3 |
| H36 | mapcheck.py `map_12` | this branch fences the login in the removal problem | `refs/map.md` (MAP-12) | Task 13 map reads |
| H37 | mapcheck.py `map_12` | this branch fences the login in the stays-on problem | `refs/map.md` (MAP-12) | Task 13 map reads |
| H38 | mapcheck.py `map_22` | this branch tests a whole name (not a part of a longer word); I-2 tests a substring | `refs/map.md` (MAP-22) | Task 13 map reads (MS-D5 does not hold as stated) |
| H39 | planrecord.py `plan_text` | this branch fences the iteration title and cuts it | `refs/map.md` (plan record) | Task 13 map reads |
| H40 | planrecord.py `overview_text` | this branch fences the iteration title and cuts it | `refs/map.md` (overviews) | Task 13 map reads |
| H41 | qa.py `_blocked_by` | this branch names a blocker of an unconfigured repository as `repo#number` and sorts with the link order; I-2 marks an unnameable blocker `unknown` | none: `refs/review.md` line 15 names the `blocked-by` read and no ref says how a blocker of a repository outside the team file is written | left: the Task 14 readers read `review.py` and the `check qa` verbs, not `qa._blocked_by`; the detail sits in a live-read file of the review round and no person or script acts on the difference |
| H42 | qa.py `run_reads` | this branch empties `qa/live/<target>/` before it writes; I-2 deletes nothing (design section 11) | `refs/review.md` (`prepare qa`) | Task 14 review reads 1 to 3 (code question 33) |
| H43 | selection.py `iteration_moves` | I-2 only (the `move` ruling write) | none | I-2 only, no text affected |
| H44 | selection.py `_overlay_live`, `_snapshot_values`, `live_delta` | this branch lays the live projection over the snapshot values and hashes the delta for wave 5 | `refs/select.md` (the overlay), `SKILL.md` | Task 13 select reads 1 to 3 |
| H45 | selection.py `load_inputs` | this branch calls the overlay | `refs/select.md` | Task 13 select reads 1 to 3 |
| H46 | selection.py `load_inputs` | this branch takes the issue rows from the overlay | `refs/select.md` | Task 13 select reads 1 to 3 |
| H47 | snapshot.py queries | I-2 adds the single-item read (`ITEM_QUERY`) for the board write read-back | none | I-2 only, no text affected |
| H48 | state.py `WAVE_INPUTS` wave 5 | this branch reads the `@live-overlay` input; I-2 reads `live/plan-facts.tsv` | `refs/select.md` (what makes wave 5 stale) | Task 13 select read 3; Task 7 |
| H49 | state.py `WAVE_INPUTS` wave 11 | I-2 gives wave 11 its inputs | none | I-2 only, no text affected |
| H50 | state.py `wave_input_hash` | this branch computes the `@live-overlay` input | `refs/select.md` | Task 13 select reads |
| H51 | state.py `ends_11` | I-2 only (the end check of the board write) | none | I-2 only, no text affected |
| H52 | workers.py `GUARD_SHA256` | this branch holds the hash of the shipped guard | `refs/cards.md` (preflight causes) | Task 14 cards reads 1 to 3 |
| H53 | workers.py `preflight` | this branch refuses an installed guard whose bytes differ | `refs/cards.md` (preflight causes) | Task 14 cards reads 1 to 3 |
| H54 | workmap.py `build` | this branch checks a cycle through two owners over the whole graph | `refs/dependencies.md`, `refs/map.md` | Task 14 dependencies reads; Task 13 map reads |
| H55 | writeplan.py `story_rows` | comment wording only (I-2 names the `move` exception) | none | no text affected (comment) |
| H56 | writeplan.py `move_rows` | I-2 only (the `move` ruling rows) | none | I-2 only, no text affected |
| H57 | writeplan.py `build` | I-2 plans the `move` rows and leaves a moved story out | none | I-2 only, no text affected |

Hunks H5, H11, H14, H15, H27, H28, H31, H36, H37, H39 and H40 differ only in whether a value written on GitHub is shown between `<<` and `>>` (`render.fenced`, which cleans the text, cuts it and adds the markers; this branch) or only cleaned and cut (`render.untrusted_title`; I-2). The text that covers them all is the rule in `SKILL.md` Rules about text between `<<` and `>>` (`render.py:58-80`), and the Task 15 approve read 3 fixes on fenced values; no ref says which of the two a given message uses. Hunk H41 is `left` for the reason in its row.

### Reads of SKILL.md and the error rows

Raw replies: `artifacts/t16-<part>-read<n>.md` (part A, B or C; n = 1 to 3) of the plan package; the per-read counts and what was fixed are in `artifacts/t16-reads.md`, and the counts per read are in the Ledger table above. Part A is the Inputs and Term tables, the Rules, the Waves table and the four waits; part B is the Return contract paragraph; part C is every row of the Error handling table, which was fixed together with the same cell of `data/error-codes.json` (`artifacts/t16-errors.log`: 38 codes, 0 cell differences). Every part had 3 reads and none ended on a read with `matters` 0; the fixes made after read 3 were checked by me against the code and not read again. Table B and U items: B12, B16, IA-D2 and IA-D11 to IA-D23 hold and are fixed; B13 and IA-D4 and IA-D7 do not hold on this branch (no such sentence in this branch's text); the `apply --approved` parts are I-2 only (`artifacts/t16-reads.md`). The raise sites of the five codes named in the task are in `artifacts/t16-raises.md`. The questions of Task 16 are 33 to 44 above, each marked `stopped`; the stop rule kept every exit cell and the `when` and `effect` of `E-ITER-REVIEW-CAP` and `E-ITER-ROLE-UNRESOLVED` as they were (questions 35 and 36), and the only change to those two rows is the wave cell of `E-ITER-REVIEW-CAP` (4, 9, 10). The additions to the design page `docs/designs/sc-iteration-plan.md` (DV15) list the differences between the requirements or the design and the code that the reads of Tasks 13 to 16 found.
