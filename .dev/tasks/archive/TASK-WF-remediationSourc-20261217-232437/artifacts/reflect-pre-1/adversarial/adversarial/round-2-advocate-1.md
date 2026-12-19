# Round 2 advocate: Variant 1 (sonnet:analyzer)

Written: stub 2026-12-17T23:54:09Z, filled 2026-12-17T23:57:18Z. Round 2 rebuttal; I read all three Round 1 statements first (V2 and V3 had no Round 2 file yet when I started).

## Responses to criticisms of my variant
Abbreviations: P = the plan (TASK-WF-remediationSourc-20261217-232437.md in PKG, the package folder), S = the spec (source.md in PKG). Line numbers are the ones I Read in this round.

**1. The hedge inside A1 (X-003; raised by V2 and V3). Conceded as wording, rejected as a grade change.** The text "downgrade this to Medium" (variant-1-original.md:33-34) should not be in a finding that says Blocking. I withdraw it. There is one more thing the panel should weigh, and I owe it to the record because it is the strongest counter to my own Blocking:
- S:19 calls the test_classify.py pin "optional" ("for an optional pin of the lifecycle values"), and the P:66 fallback is written conditionally ("If a real settled Orca row cannot be run through `to_json` ...").
- Why Blocking still stands: S:30 (Acceptance) carries no "optional" or "if possible" qualifier, and Acceptance outranks the Files list. P:60 and P:62 never prescribe a `to_json` call at all, and P:67 says completion is "passes", which both tests satisfy without it (P:65 even requires both tests to pass on unfixed code). The only mention of `to_json` is in the escape clause, so the plan presupposes a step it never writes.
- The conditional wording does hint that an executor should try first. F1 shows the try succeeds with existing helpers, so the escape clause's condition is false in this repo, and the clause only gives cover for skipping.

**2. A4 (Task 4 grep line) under-graded (V3 weakness 1). Partly conceded: Medium, not Note.** My Round 1 said "wording only" and then conceded the literal clash. Under the grading rule a check that cannot be run on the plan's own code is not "wording on a true statement". Details in the final table, C-002. I still reject Blocking.

**3. A2 (scan() has no way to set a rule) under-graded (V3 weakness 3). Conceded: Medium.** I wrote "No design change" and graded Note. That mixed up two questions: does the fix change a design (no) and is the instruction complete (no). New evidence below shows the plan's closed list leaves the executor without a house pattern for `terminal_ask` or `fallback` inside test_module.py.

**4. Missed C-005 and C-007 (V2).** Conceded in Round 1; C-007 I now grade Medium (V2 found it, I did not).

**5. "V1 ran nothing" (all cards, A-004).** True. In this round I re-read code and counted rows only; I ran no test, no replay, no type checker (a type-checker run writes a cache folder, and this task is read-only).

## Updated assessment of the other variants
**Variant 2 (qa, haiku).**
- Q1 is right on the grade. I now also accept its point that a pull-request note (P:66) does not replace the test S:30 names. Its weakness stays: no mechanism, so the fix is not actionable without V1's route (F1).
- Q3 stays a Note (see C-005).
- Its type-check flag (C-007) was a true catch that V1 and V3's Round 1 handled unevenly; with F8 it earns Medium, not Note, in my table.
- Its A-005 QUALIFY is fair. I accepted A-005 in Round 1 as written, but the sentence says the design cannot make a row "read" that the sweep "truly could not read". The plan does exactly that for two narrow classes on purpose (settled row with the gone-contract text; settled row with only the exit note; S:9, P:79). The honest form: the design reads nothing else. I move A-005 from ACCEPT to QUALIFY on that basis; the "no Blocking in Tasks 4 and 6" conclusion is unchanged because every other trigger stays (observation.py:187-198).

**Variant 3 (refactorer, opus).**
- R2 is a genuine catch and I credit it: P:85's grep line cannot be run as worded on the code P:79 and P:106 prescribe. I keep it at Medium, not Blocking. My reasons, using the grading rule literally:
  - Decision clause: "correcting the text would change a named decision, recommendation, behaviour, acceptance check or quoted number the plan rests on". Correcting P:85 changes the wording of one bullet. It changes no behaviour, no test, no number and no other bullet. What the bullet is meant to check is already stated by P:20 ("exact equality" for the lifecycle value, the two note strings and the reason text), and P:20 itself keeps `startswith(UNREAD_NOTES)` ("stays as it is"), which exists today at observation.py:190.
  - P:20's own list of things an exemption compares is: lifecycle value, note strings, reason text. A dispatch id is not on that list, so `dispatch in gone_only` (P:79) and `row_id in cleaned` (P:106) are outside the ban's own enumeration. The clash is confined to the unqualified word `in` in P:85, which also matches the loop `for n in row["notes"]` that P:79 prescribes.
  - V3's own closing note calls the fix "a one-line rewording" (variant-3-original.md:54), and V3's Round 1 concession 3 accepts a Medium floor.
- R3 I now agree is a Medium.
- R5 is half right. See New evidence 1: the "0 of 23" figure is implied by `complete = True`, so the "no named way" claim is too strong. The second half (candidate pop is in `detect`, not in `diff_fields`) is true and a Note.
- R1: its "stop and ask" idea is worth keeping, but as a fallback under the concrete test, not instead of it (see C-001 fix). Its fixture route is the weaker one, as V3 itself concedes.
- V3's verified_ok list (dependency order, no pinned wording changed, defaulted `cleaned`) adds checks I did not make. I found no claim in it that I can show false.

## New evidence
1. **The "0 of 23" clause (P:84) is implied, not unmeasurable (C-006).** `observe` returns `complete=not unread and not gap` (observation.py:273). Task 4's replay bullet already requires `complete = True`, and the replay prints exactly that (replay_tick.py:13). So `complete = True` entails an empty unread set; the extra clause restates it. The row count is right: I counted 23 `"row_id"` lines in /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/artifacts/live-payload-reduced.json. This weakens V3's R5 and keeps C-006 at Note.
2. **scan() in test_module.py is narrower than "add a convenience" (C-003, X-002).** Lines 41-61: rows come in as 3-tuples `(row_id, cls, kind)` (line 59), `sources` is hardcoded `[]` (line 47), `rule` is hardcoded `"running"` (line 53). A grep of tests/coord_watch/test_module.py for `terminal_ask|fallback` finds nothing, so the file has no existing model for those two rules; the only in-file precedent is the after-the-call dict edit at :328 (F3). `rule` is part of the fingerprint (observation.py:55 lists it in `FINGERPRINT_FIELDS`; `fields()` includes it at :89), and changes.py:207 reads it (`rule != TERMINAL_ASK`) to decide whether a waiting row is a decision. So the rule is not decoration. Unchecked by me: whether a first scan with a `waiting` kind-`a` row under rule `running` would behave differently in `pending.tick`; I did not trace it. That is why I say Medium and not Note: P:49's closed list does not give the executor the control the cases at P:51 and P:96 need.
3. **P:20's enumeration (C-002).** The things an exemption "compares by exact equality" are the lifecycle value, the two note strings and the reason text. A dispatch id is not one of them, and `startswith(UNREAD_NOTES)` is protected by the same sentence. Only the unqualified `in` in P:85 clashes.
4. **Type checking is a configured, checkable property (C-007).** pyproject.toml:210-218 sets `[tool.mypy]` with `check_untyped_defs = true` (line 215), `no_implicit_optional`, `warn_return_any`. My grep of the Makefile, pyproject.toml, pre-commit file, .github folder, tests and scripts for "mypy" finds only the dev dependency (pyproject.toml:55), the config section (:210) and cache-folder names; nothing runs it. Task 6 changes `_unread_rows` from returning `set[str]` (observation.py:170-172) to returning two sets, and adds a dataclass field, which are the kind of edit a type checker looks at. `_unread_rows` and `_parse_row` have no test callers (grep of tests/: no match), and the one production call is observation.py:248, so the runtime risk is small; the baseline number of existing type errors is unchecked by me.
5. **A card claim I can now show is too strong:** V3 R5 "has no named way to be obtained" (see 1). I found no claim that is outright false in V1, V2 or V3. One further check of V1's own A3: tests/coord_watch/test_observation.py does build rows through `row()` and `as_row()` (test_observation.py:42-43 shows `rule="running"` as a parameter), consistent with F7.
6. **No new Blocking finding.** I looked again for a hole in the Part B guard (does a suppressed diff leave the stored baseline stuck at `finished` so a later tick wakes?). I could not construct one: `diff_fields` returns `[]` for a cleaned row against a `finished` baseline on every tick, and Task 5's end-to-end case runs more than `STUCK_TICKS` scans (P:96). I did not open `fold` past line 289 in this round, so that is unchecked.

## Final grade table
Grading rule applied literally (Decision / Missing / Safety are Blocking; Medium is a real defect nothing named rests on; Note is wording, label, citation or line number on a true statement).

| point id | final grade and reason class | one-line evidence |
|---|---|---|
| C-001 | **Blocking, Missing** (confirmed) | S:30 names a settled Orca row run through `to_json`; Task 3 (P:60, P:62) has no such step and P:65-67 let Task 3 pass without it; F1 shows it is buildable with existing helpers; report.py:887 writes `lifecycle` into `detail.dimensions` |
| C-002 / X-001 | **Medium** (real defect in substance, nothing named rests on it); Blocking rejected, Note rejected | P:85's grep cannot be run literally on P:79/P:106; correcting it rewords one bullet and changes no behaviour, test, number or other bullet; intent already fixed by P:20 |
| C-003 / X-002 | **Medium** (real defect in substance, nothing named rests on it) | P:49's closed list lacks a rule control; test_module.py:41-61 hardcodes `"rule": "running"`; no `terminal_ask` or `fallback` in that file; workaround at :328 exists (F3) |
| C-004 | Note | The Row(...) pointer at P:94 is to a spot that uses `as_row()`; real sites are test_changes.py:38 and test_pending.py:41 (F7); a wrong citation on a sound instruction |
| C-005 | Note | F6: the REQ-id gate applies only with an `sc:issue:criteria` block, none exists; all five requirements are covered in content (P:32-36, P:51, P:94-96, deferral recorded at P:22) |
| C-006 | Note | `complete = True` (replay_tick.py:13) already implies zero unread (observation.py:273); the pop is in `detect`, wording only |
| C-007 | **Medium** (real defect in substance, nothing named rests on it); Blocking-Missing rejected | S:33 names "no new type errors"; P:86 and P:111 run only lint; mypy is configured (pyproject.toml:210-218, F8) but the repo's lint gate does not run it (Makefile:48-50, F5) |
| C-008 | verified_ok, no grade | HYSTERESIS_S = 240 (F4), scans 300 s apart (P:96) |
| C-009 | verified_ok, no grade | S:10 and S:28 require Part B; changes.py stays unedited (P:110) |
| X-003 | Blocking, Missing with no downgrade path (hedge withdrawn) | S:30 acceptance, S:45 scope guard says stop and ask; F1 makes the fallback's condition false |
| A-002 | ACCEPT | F1, test_classify.py:26 and probe-lifecycle.py:9-22 |
| A-003 | QUALIFY | Missing rests on the absent step (P:60, P:62, P:65-67), not on the fallback clause alone; fallback is conditional (P:66) and S:19 says "optional" for the classify file, both noted above |
| A-004 | QUALIFY | Citations I re-read are true; no card ran tests or the replay; F1 is the only run |
| A-005 | QUALIFY (moved from ACCEPT) | The design deliberately reads two narrow classes of settled rows (S:9, P:79) and nothing else; "cannot read a row the sweep could not read" is too loose as worded |

**C-001 fix I want in the merged verdict.** In tests/sweep/test_classify.py, in the lifecycle test that P:62 already asks for (same file, same helpers), assert through the producer instead of on `row.lifecycle`:
- `ctx = make_ctx(now)`, then `data = report_module.to_json(run(sweep_input(now, orca_rows=[orca(outcome=o)]), ctx), ctx, "")` (the file already imports `report as report_module` at test_classify.py:26; the shape is the one in probe-lifecycle.py:16-21).
- Assert `[r["detail"]["dimensions"]["lifecycle"] for r in data["rows"]] == ["settled"]` for `o` in `succeeded`, `partial`, `failed`; `["unknown"]` for no outcome; `["running"]` for `in_progress` (F1 printed exactly these).
- Keep the contract test in test_watch_contract.py as the local field-presence pin.
- Replace P:66 with: "If this route cannot be built with the existing helpers, stop and ask before dropping it (S:45)." That keeps V3's "stop and ask" and removes the silent downgrade. The fix is a rewrite of one test and one bullet, so no new test is needed.

**C-007 fix I want.** Add to Task 6's acceptance one line: `uv run mypy src/superclaude/cli/coord_watch/observation.py` gives no more errors than the same command on the unfixed file (run it before Task 4 starts and record the count in ./artifacts/).

## Remaining disagreements
1. **C-002 / X-001: Medium (mine) against Blocking (V3's R2).** The disagreement is whether rewording an acceptance bullet whose intent is already stated in P:20 "changes a named acceptance check the plan rests on". I say no: nothing in Task 4's pass or fail changes (the pytest run, the replay and the unchanged-field bullets decide it). V3's own concession (Medium floor, "one-line rewording") narrows the gap to one grade. Where V2 and I said Note in Round 1, I now say Medium.
2. **C-001 / A-003: whether a conditional fallback that presupposes an unwritten step counts as "absent in substance".** I hold yes, for the reasons in response 1. If the panel reads P:66 as an implied duty to try, the floor I could defend is Medium, never Note, because P:65-67 still lets Task 3 finish without the test and S:30 has no "optional". I state this as a disagreement, not as a hedge in the grade: my grade is Blocking.
3. **C-007: Medium (mine and V3's) against "no grade" (V2's table) and Blocking-Missing (not argued by anyone).** I reject Blocking because S:33 is a property of the diff, the repo's own gate (S:31, `make lint`) does not check types, and the baseline error count is unchecked.
4. **C-003 / X-002:** after my concession I agree with V3 (Medium); V2 still says Note. The remaining gap is only how much a missing helper control weighs.
5. **Unchecked by me:** whether `pending.tick` behaves differently for a waiting row under a rule other than `terminal_ask` on a first scan; `fold` past observation.py:289; the mypy baseline; any test run.
