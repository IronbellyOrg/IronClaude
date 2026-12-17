# Round 1 statement, advocate 1 (variant 1, analyzer)

## Position summary
Variant 1 is the most honest map of what the changeset does against the plan: it tags every unread row [INFERRED], it checks the R36 removal by searching for the dead names, and it is the only card that found the stale R11 row and the old ledger path in requirements.md. It also rightly catches the T9 warning suppression. Its weakness is depth: it read about 17 of 28 tasks live, never read test bodies, and called T23 and T26 "met". Reading the live files, V1 loses X-001, X-002, X-007, C-002 and C-003 outright. The honest result of this round is that V1 wins only X-003, X-005, X-006 and the verdict-calibration point (0.6 self-reported), while the merged report should take V2's dispatcher defects and V3's runbook regression.

## Steelman
### Variant 2 (qa)
V2 is the only reviewer that tried to break the dispatcher with counterexamples instead of confirming it. Its three dispatcher findings are source-grounded. dispatch.py:398 checks the cap once per repo before `ensure_config`, `first_run` and `_precheck` (dispatch.py:404-435), and line 439 starts the child with no second check, so a child can start after 270 s and then run 255 s (dispatch.py:316). runner.py:122-129 returns the real return code with `timed_out=False`, and dispatch.py:318 is the only place `killed` is set, so a signal-killed child with no `launched:`/`attempted:` line skips the store check at dispatch.py:449. It also ties each finding to a test that only covers the timeout case (test_dispatch.py:225-276) and to the test that accepts a 300 s sweep (test_dispatch.py:288). A FAIL verdict with four blocking items is defensible given the plan's own wording at TASK-...md:331.

### Variant 3 (refactorer)
V3 ran the one check that matters for operators: it looked at what the docs still tell a human to do after R35. It found that the loader now rejects any `labels.approval` other than the pseudo label (cycle.py:248-254), while docs/designs/issue-watcher-setup.md still gives the example config `"approval": "issue-watch:approved"` (setup.md:77), the table row (setup.md:94, issue-watcher.md:138), and the `gh label create` and `--add-label` steps (setup.md:137, 161, 163, 182), and then says at setup.md:721 that those sections "remain valid as a fallback". It also did a whole-tree safety scan (subprocess only in runner.py, writers only in complete.py and repo_init.py) and flagged the host-config risk. Calling the cap a Medium drift rather than a High regression is well judged, because the loop lock and `flock -n` stop a doubled sweep.

## Per-point findings
| point | level | winner | confidence | evidence |
|---|---|---|---|---|
| X-001 T23 cap met? | L3 | V2/V3 (not met in full); V1 wrong | 85 | dispatch.py:398 (check only before setup), :404-439 (no recheck), :316 and :53 (255 s per child); TASK-...md:331 says "total loop cap 270 seconds" |
| X-002 T26 docs met? | L2 | V3 | 90 | setup.md:77, 94, 137, 163, 182, 721 against cycle.py:251-254; issue-watcher.md:138 vs :962 |
| X-003 T9 warning always printed? | L3 | V1 | 75 | cli.py:220-224 prints only if `owner_account_id not in approval_excluded_ids`; V2/V3 "met" are wrong on the literal text, though the comment at cli.py:214-215 shows the exclusion was the intent, so Note only |
| X-004 T11 spec-judgment test | L2 | V2 literally, V1/V3 on severity | 60 | test_brief.py:88-94 passes the route in; :97-106 pins the instruction text. The judgment is made by the claim worker, "not decided by code" (test_brief.py:98), so a code-level judgment test cannot exist. At most a Note, not a MEDIUM regression |
| X-005 T28 record complete? | L1 | V1 | 85 | requirements.md:42 (R11 still "built", two labels), :70 (ledger path still `.dev/tasks/to-do/...`); V2/V3 missed it |
| X-006 run-all exit 1 | L1 | V1 (it is real, but a Note) | 70 | cli.py:36-37 `_EXIT_UNHEALTHY = 1` already exists; plan lists only 0, 2, 75; harmless |
| X-007 severity of the 270 s finding | L3 | V3 (Medium drift) | 70 | docstring dispatch.py:14 says "stops starting children"; loop lock and `flock -n` catch overlap; retries/T23/notes.md records the overrun. V2's HIGH is too high, V1's "not a defect" is too low |
| C-002 dispatcher runtime defects | L3 | V2 | 85 | dispatch.py:318, :449, :229; runner.py:122-129 |
| C-003 doc state | L2 | V3 | 90 | see X-002 |
| U-001 signal-killed child bypass | L3 | V2 | 85 | runner.py:122-129 (`timed_out=False`, negative returncode kept); dispatch.py:318-321 sets `killed` only on `timed_out`; dispatch.py:447-450 |
| U-002 fractional-second brake | L3 | V2 technically, but narrow | 65 | dispatch.py:359 `since = now()` keeps microseconds (:141-142); record.py:292 and predicates.py:57 store whole seconds; the miss needs the entry written in the same wall second as the sweep start, rare for a child killed after 255 s. Low to Medium, not HIGH |
| U-003 host config may not load | L3 | V3, unverified | 55 | cycle.py:251-254 would reject `labels.approval`; I did not read the host file, and an absent key defaults and passes |
| U-004 complete.py ignores file `outcome:` | L3 | V3, but low | 70 | complete.py:150 checks only the key names; the verb takes `--outcome` as the closed word and the plan's design has the caller decide |
| U-005 unvalidated repo name, no O_NOFOLLOW | L3 | V3, Low | 60 | dispatch.py:251-252 opens without O_NOFOLLOW; user's own Orca registry bounds the risk |
| U-006 unrelated untracked files, stale header | L1 | V1 and V3 | 75 | V1 deviation 4, V3 deviations 4 and 5; not re-read, taken from the cards |

## Shared assumption responses
- A-001: ACCEPT. The amendment brief states the R36 removal as the intended end state, and the grep for the dead names agrees.
- A-002: QUALIFY. The working tree is a fine review target only while no other session writes to it, and the untracked files from other sessions (U-006) show that it is not isolated.
- A-003: QUALIFY. Ledger evidence can support a "met" for text or documentation rows, but not for runtime behavior, and V1 and V3 each used it where the live file would have caught a defect (T23 for V1, T26 for V1).

## Concessions
- V1 read no test bodies and no dispatcher edge path beyond the happy structure. It missed the signal-killed child, the missing deadline check after setup, and the stale operator runbook. Those are real, and V1's "No regressions found" is wrong.
- V1 marked T26 "met [INFERRED]" without reading setup.md at all; that is the single most costly gap, since the doc contradicts the loader.
- V1's 0.6 confidence was the right level of doubt, and the merged output should not inherit its "no regressions" line.
- Where V1 is right (T9 suppression, R11 and the ledger path), the findings are Notes, not blockers.
