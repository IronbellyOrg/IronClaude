Consensus verdict FAIL stands. I found one blocking-grade gap in the repairs (INV-013 and INV-014), several unaddressed medium risks, and six plan defects both cards missed. I opened the plan, the spec, the requirements file, both gate files and the code. I changed no file and ran no test or sweep.

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: The plan, spec and code the cards cite are unchanged since the cards read them (A-001), and the live sweep figures are stable.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The plan file was last written at 21:49:39, `source.md` at 21:46:21 and `merged-requirements.md` at 21:36:18. The cards are dated 22:17 or later. I re-opened `probes.py:1402-1443`, `test_cli_contract.py:1110-1132`, `report.py:1063-1142`, `test_render.py:2421-2447`, `quality-gates.md:22,30` and template line 18. All match. The package is untracked, so there is no baseline. The live `latest.json` size changes each tick (1,209,712, 1,215,114 and 1,209,821 bytes in the three measurements). A repair on a copy shifts line numbers, so the repair must anchor on text, not on lines.

ID: INV-002
CATEGORY: guard_conditions
ASSUMPTION: Dropping C-011 (final verification) and C-015 (acceptance block) is right because the plan gate bars both.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `quality-gates.md:22` says "no verification-only task". The only exception needs a start state named by the Source's `## Launch contexts` block. `quality-gates.md:30` says "no block ID appears on any other plan line". Template line 14 says the same, and line 18 repeats the ban on a verify task. A search of `source.md` and `merged-requirements.md` finds no `## Launch contexts`, `sc:launch-contexts` or `LC-` row, so the exception is unavailable. All 16 `REQ-1099` hits in the plan sit on `Covers:` lines (plan lines 33 to 261). The consensus Drops hold.

ID: INV-003
CATEGORY: guard_conditions
ASSUMPTION: C-002 (a whole-sweep timing inside 90 s) can be repaired inside the plan. The same gate that drops C-011 also applies to it.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Spec `source.md:306` wants "one measured sweep on this checkout". Every real sweep publishes under `<root>/.dev/sweeps`. `sweep/commands.py:181-225` rejects an output dir outside that base ("output dir escaped"). So the run changes files outside `./artifacts/`, and the gate exception ("changes no file outside `./artifacts/`", `quality-gates.md:22`) does not cover it even if a Launch contexts block existed. The repair must therefore be an acceptance bullet inside Task 9 (plan lines 153 to 161), not a new task. It also needs a numeric pass line, and the plan's `t9-timing.md` has none. The consensus does not say this.

ID: INV-004
CATEGORY: count_divergence
ASSUMPTION: "48 callers of `to_json`" is a plan fact the repair can keep or ignore (V1 withdrew its "file count" wording in Round 2).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `grep -rl "to_json(" tests src` returns exactly 48 files (195 lines). Only about 25 of those files import the sweep report. The rest are unrelated `to_json` methods in `tests/cli/eval/*`, `tests/asks/*` and others. So V1's original description was right, and its withdrawal was wrong. The plan's "48 existing callers ... (mostly in `tests/sweep/test_report.py` and `tests/sweep/test_terminal_ask.py`)" (plan line 158) is a name count. It misses the tests that pin the key set, because `test_cli_contract.py` has zero `to_json(` calls. The repaired Task 9 should name the files, not "48".

ID: INV-005
CATEGORY: count_divergence
ASSUMPTION: The ledger-pattern denominators in C-008 agree ("2 of 9" in V1 and diff-analysis, "2 of 7" in V2 Round 2, "six compiled patterns" in the plan).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 45 says "six compiled patterns" and lists seven names (start, verdict, Ruling, retry, halt, PLAN, FINAL). `ledger.md:127` lists seven kinds (header, start, verdict, ruling, retry, halt, FINAL). `archive_workspace.py:44-67` holds eleven regexes. Spec line 176 treats header, PLAN, FINAL and ARCHIVE as bookkeeping records. Only the retry and halt regexes (`ledger.md:102-103`) sit under the two markers (lines 92 and 100). The plan's list has no header pattern, so a literal implementation of "a line matching no pattern gives `ledger-nonconforming`" would flag the header line of every real ledger. The C-008 repair must fix one denominator and add the header and ARCHIVE kinds. This also matters for the unresolved C-008 grade.

ID: INV-006
CATEGORY: count_divergence
ASSUMPTION: The finding tallies reconcile.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: 10 findings (V1) plus 8 (V2) map to 15 content rows. 7 Blocking, 1 disputed, 4 Medium, 1 Note and 2 Drop add up to 15. They also add up to 25 debate points, consistent with `diff-analysis.md:10`. No mismatch.

ID: INV-007
CATEGORY: collection_boundaries
ASSUMPTION: The three activity buckets in spec 4.1 step 5 (active, finished-or-idle, unknown) cover every worktree. The C-006 repair adds one clause to them.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Spec `source.md:166-169`, plan line 121 and Task 4's acceptance criteria at lines 81-82 give no bucket to two cases. The first is a worktree with no evidence at all (no bound package, no stage file, no brainstorm; this checkout holds 109 to-do folders, and the main checkout on `master` has no issue number). The second is a worktree whose only evidence is a spec run with all four milestones present and no package. Neither is "ambiguous", "finished" or "stage-file-only". So `active + unknown + finishedOrIdle` can be less than `discovered`, which breaks the "known worktrees over discovered" figure (plan line 221). The C-006 repair edits this same rule and should define both cases.

ID: INV-008
CATEGORY: collection_boundaries
ASSUMPTION: The `progress` key is present or absent in a way that every existing test tolerates. This covers a result with zero worktrees, one worktree, or worktrees whose progress is all None.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 158 says "no progress facts" gives byte-equal output, but it does not say whether an empty worktree list counts as that. `tests/sweep/test_report.py:2036-2044` asserts `set(payload) == set(PRE_706_TOP) | {"ask_coverage"}` on a result built from `WorktreeState` objects with no progress. `detail_result(with_worktree=False)` at line 2022 builds an empty worktree list. If a repair emits an empty document there, the test breaks. The observer's `progress_state` `absent` also cannot tell "old sweep" from "sweep with no worktrees". The plan needs the rule written out: key present only when at least one worktree carries facts.

ID: INV-009
CATEGORY: collection_boundaries
ASSUMPTION: A ledger with no tasks, or a zero-byte ledger, parses to "zero complete".
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Spec 4.2 (`source.md:174`) requires "one terminating newline". Task 2 (plan lines 45-53) tests a cut last line but not empty text. An empty string has no terminating newline, so it could read as `ledger-truncated` instead of zero complete. A missing ledger (spec line 186) is a separate case from an empty one.

ID: INV-010
CATEGORY: interaction_effects
ASSUMPTION: The C-001 repair (add size-fit step 2, shrink `worktrees[].packages`) can be added next to Task 9 and Task 5 as written.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Four conflicts.
- Plan line 158 says "only the new `progress` key differs", and Constraints line 25 says existing keys stay byte for byte. Step 2 changes an existing key.
- `fit_budget(doc, rest_bytes, limit)` (plan line 90, spec line 99) sees only the progress document. Shrinking packages changes `rest_bytes`, so the repair needs a new function or signature in `report.py`.
- If a marker key such as `packages_omitted` is added, `test_cli_contract.py:1006-1013` and `_misfits` (line 1091, exact key set per object) fail. A silent shrink loses information.
- The spec's order (drop progress rows first, shrink packages second) is wrong for the real file. V2 Round 2 measured about 2.6 MB at 100 worktrees before any progress, and `merged-requirements.md:411` (INV-003, HIGH) says "progress dropped first, then packages". Following that order empties every progress row and still leaves the file over the cap.

ID: INV-011
CATEGORY: interaction_effects
ASSUMPTION: The C-004 repair is just "name `test_cli_contract.py` in Task 9".
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Naming the file means editing an existing test (15 keys becomes 16, plus `GOLDEN_V1` at line 1014). That contradicts Constraints line 25 ("every existing test") and Task 9 line 158 ("pass unchanged"). Both must be reworded in the same repair. A second exact-key pin exists that neither card cites: `test_report.py:2036-2044`. It passes only if INV-008's omission rule holds. Earlier additive keys were added by editing the contract test (comments at `test_cli_contract.py:1126-1128`). That is a precedent for the edit, not a conflict.

ID: INV-012
CATEGORY: interaction_effects
ASSUMPTION: The C-005 repair (unread worktrees become "unknown" rows) is independent of Tasks 4 and 9.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Four exits skip the planned hook at `probes.py:1411, 1416, 1421 and 1427`. At those points `changed` is None, so binding by changed path is impossible. Line 1414 shows the budget-spent case. There the new reads must not run, or they would spend more budget. If the repair makes every `_read_worktree` return non-None facts, Task 9's "no progress facts" case never occurs from a real `collect`. If it returns None in a mixed result, `build_document` skips the worktree silently, and the discovered and unknown counts shrink (plan lines 153 and 158). The repair must say how the unknown row reaches the document.

ID: INV-013
CATEGORY: interaction_effects
ASSUMPTION: The C-006 repair (spec-run clause in the activity rule) fits where Task 7 and Task 10 sit.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Brainstorm-folder binding exists only in Task 10 (plan line 170). Task 7 (line 121) defines activity before that, and Tasks 8 and 9 test and publish it in between. The clause must either forward-reference Task 10 or have Task 10 amend Task 7's function. "Several matches or none give unknown" (line 170) can be misread as making a worktree with no brainstorm folder unknown. Task 4's stage rule (line 75) already names "a bound brainstorm run". The repair must keep the three tasks consistent.

ID: INV-014
CATEGORY: interaction_effects
ASSUMPTION: The C-012 repair (widen Task 8's allow-list to the locator reads) is local to Task 8.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Spec 3.3 item 4 (`source.md:138`) reads the first five lines of `source.md` and the contract of every to-do package, about 105 per collect. Task 6 (plan line 106) says "for each bound package". It lists open-flag hardening (`O_NOFOLLOW`, `O_NONBLOCK`, regular file only) for the stage file only. A FIFO named `source.md` in an unbound folder could block the sweep. The repaired allow-list should say these reads are also bounded and regular-file only.

ID: INV-015
CATEGORY: interaction_effects
ASSUMPTION: The C-013 repair does not collide with another task.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Removing the untouched task from Task 2's criterion (plan line 50) is enough. Task 3 (line 68) already holds "four-task plan, two completed gives open 2". No conflict.

ID: INV-016
CATEGORY: sufficiency_challenge
ASSUMPTION: Repairing the seven blocking findings makes the plan pass its next review.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: This is falsified by each of the following.
1. INV-010 and INV-011 (the C-001 and C-004 repairs conflict with Task 9 line 158 and Constraints line 25, and `test_report.py:2044` is a second pin).
2. A defect no card has: the budget limit has no source. Task 5 names 1.75 MiB (line 95), and Task 9 tests only the 2 MiB cap (line 159). Spec 3.1 constants (`source.md:79-81`) lack the budget. Observe's `SWEEP_FILE_MAX_BYTES` (`sweepfile.py:26`) cannot be imported by sweep code (coupling rule, spec line 70). `merged-requirements.md:411` wants a budget below the cap.
3. Task 5's fixture (plan line 95) says "100 worktrees each with a 235-entry package list". Task 9 uses the same words for the sweep's package list. If the Task 5 entries are progress rows, they are far larger than 86 bytes and rows get dropped. If they are not, a document of a few KB per worktree fits inside 1.75 MiB with a 1.2 MB rest, nothing is dropped, and "coverage is partial" fails. The check is ambiguous.
4. C-008 is still disputed (V1 Round 2 said Blocking, V2 said Medium), so a re-grade can flip it.
5. No acceptance check for the stated pass line exists in the consensus. I found no proof that these conditions are absent.

Plan defects both cards missed (Tasks 6 to 10 read against the spec, plus the Task 4, 5, 9 and 13 touchpoints).
1. Task 9 (plan line 153) and Task 4 (line 75) never say where `projectKey`, `producer {name, version}`, `worktreeKey`, `discovered` and `unreadable` come from. They are inputs of `build_document` (spec `source.md:97-98`), and no spec line defines them either (`merged-requirements.md:129` says only "supplied by the scope adapter"). Dedupe in spec 4.5 (line 196) groups on `projectKey`.
2. The size-fit limit and its constant have no home (INV-016 item 2).
3. `revision` (spec 4.5 step 5) is computed over the document, but `fit_budget` (4.6) changes the document afterwards. Neither says the revision is recomputed, so a dropped row set can leave the old revision in place.
4. The zero-evidence and finished-spec-run worktrees (INV-007).
5. Task 13 (plan line 214) says the snapshot carries "the same document unchanged". The view only holds a tolerant, sanitized `ConsumedProgress`, which ignores unknown fields (plan line 90). The raw document is not kept, so "unchanged" cannot be produced as written.
6. The Task 5 fixture ambiguity (INV-016 item 3).

I checked Tasks 6 to 10 against spec 3.3, 4.1 to 4.6 and 6.3. Gate clause (a) (a Start state bullet for CLI-flag changes) holds for Tasks 6, 7, 9, 10 and 12. I did not check the `Budget` method names, the `snapshot.schema.json` embedding of the progress schema, or `golden_release1_records.json` against a live `snapshot_json`.
