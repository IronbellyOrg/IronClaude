persona: analyzer
model_class: sonnet
reviewer: 1

Grounding: direct Read/Grep of the worktree; codegraph not used. 4.9 trace holds in code: `_observe` never records Implement (cycle.py:1007), `_launch` restores `seen_status` (1359-1361), `_rearm` has no newer-than-launch check (1027-1062).

F1 [Blocking, Decision] Task 9's dry-run acceptance cannot pass as written. (a) Acceptance line 128 requires the dry run to print "would retry", but no source text says so; the dry-run output is `would_launch: N` (cli.py:147-148); Task 9 changes only cycle.py and tests, Task 10 changes cli.py for `status` only. (b) Source D-12 and Task 9 step 1 set `self.would_launch = n` (source.md:55, 67); `_commit_shadow` treats `would_launch is not None` as a launch (cycle.py:1407-1408) and then calls `record.save_dry_run` unconditionally (1416-1419), so a replay dry run with no prior shadow file creates `dry-run.json`, contradicting "shadow file unchanged". Fix: carry the replay report in a separate attribute or have `_commit_shadow` ignore it; say where "would retry" is printed. Evidence: cycle.py:1407-1419, cli.py:140-148, record.py:951-965, source.md:55,67, plan line 128.

F2 [Blocking, Missing] Tasks 12 and 13 edit docs/designs/issue-watcher.md and issue-watcher-setup.md with no approval gate. Source section 8 says "Docs edits need the owner's approval in chat before they are made" (source.md:379); the plan's Constraints (line 23) record Q2, OQ-ID, OQ-IMPL, DQ-1 but no doc-edit approval and neither task has a precondition.

F3 [Medium] Task 7 adds `retry_no_prompt` and `retry_id_unusable` to REASON_TABLE, but source section 5 says those two are not written to the audit log and appear in `status` only (source.md:324; nine audit rows, source.md:71). They are dead rows and change pinned lists (test_audit.py:88, :157).

F4 [Medium] Task 9 says the pass "stops after the first entry that reaches revalidation"; source 4.2 step 3.3 stops the pass whatever the result after `_replay` (source.md:145), and Task 9 omits step 3.1 (stop if `halt` or `timeout_for` is None). A literal reading continues after a step-2 deferral and after a dry-run `would_launch`.

F5 [Medium] Task 9's "definite no" does not say which `_revalidate` outcomes count. `_revalidate` can raise `_Skip("budget_exhausted")` (cycle.py:1189-1190) or `implement_source_unknown/invalid` (1248-1250); source row 3 lists only `revalidation_failed` and an owner or Project skip as definite no (source.md:57). Catching every `_Skip` would spend the retry on a budget cut-off, contradicting step 8.

F6 [Medium] Task 4 misses test lines that break at schema 3: test_record.py:420, :509, :2417 (3 treated as too new).

F7 [Medium] Source 7.2 still lists the case "Implement entry skipped" (source.md:362), contradicting D-8 and 4.9 (source.md:24, 285). Source defect only; the plan correctly omits it.

F8 [Medium] No task for tests/issue_watch/test_security_invariants.py listed in source section 7 (source.md:354): "argv holds only stored values" has no named home.

F9 [Note] Off line cites: test_predicates.py:766/:770 are `def` lines (calls at 767, 772, 773); PendingContext callers are 2477, 2034, 230; test_audit.py 88/157; source 4.9.1 `predicates.py:371-382` authorizing return is 389-398; source 4.4 step 7 says OSError but `_save` converts it to `_Stop("state_dir_unwritable")` (cycle.py:635-639); `_examine` also reads `c.issue.assignees` (cycle.py:1135).

F10 [Note] Task order acyclic. R-1 and T-11 are label gaps only; Task 3 carries R-1 content (SKEW_WARN_S cycle.py:44 = 60, used at 809; `mark_claimed` sets `updated_at = now`, record.py:719).

Correctness gap (advisory): a retained undiscovered Implement entry may fail the replay's source check: `set_seen_status` with `discovered` prunes `seen_status` for undiscovered issues (record.py:794-799), `_revalidate` then sees `seen=None` and raises `implement_source_unknown` (cycle.py:1247-1250), while the plan's `test_retained_undiscovered_entry_requires_all_current_guards` expects it to pass every check. Moderate confidence; discovery selection not read.

Not verified: Orca reply shapes; test_cli.py/test_cycle.py lines in Tasks 10 and 4 beyond 5161, 204, 1145; doc line numbers; status_report cites (cycle.py:1584-1651, 1636, 1639); FakeLauncher and MIGRATIONS cites.

calibrated self-confidence: 0.8
