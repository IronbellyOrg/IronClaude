# Fault-finder findings: invariant probe of the Round 2 consensus

Scope: the emerging consensus (7 items) of the debate between reviewer 1 and reviewer 2 over the plan `TASK-WF-issue1443Stage2T-20261222-174121.md`. Read-only; nothing was run, so every statement about Git behaviour comes from reading code and from Git's documented behaviour, and is marked where it is not verified by a repository line.

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: The agreed fix for item 1 (create and track `zz-last.dat` on disk) is order-neutral: it assumes the marker file is created only by the control's plain status. A clean filter also runs when the file is staged. If the implementer stages `zz-last.dat` (`git add`, or `update-index --add` of a path) after `filter.lfs.clean` and the `.gitattributes` line are in place, the marker exists before the control. Then `assert_plant_works` (which only checks `marker.exists()`) passes without proving that a plain status runs the filter, or a later `assert not marker.exists()` fails.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `tests/sweep/test_git_config_hole.py:92-96` (control only tests `marker.exists()`); the existing pattern deliberately stages before configuring: `_select_filter` at `:168-173` commits `.gitattributes` first and its docstring says "no config yet", then `:180` sets the config, then `:181-183` dirties the stat. Plan lines 89-91 give no order. Git semantics (clean filter runs on add) is from Git documentation, not run here.
AFFECTS: 1 (the agreed fix needs one more clause: stage the file before the filter config, or `unlink` the marker immediately before the control)

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: Item 1 says "make it stat-dirty before the control, as the existing filter tests do". The existing tests do it twice: before the control and again after it (`:181` then `:183`; `:198` then `:200`). The second call is needed because the plain status in the control can refresh the index entry, after which the sweep's own status would not re-run the filter even if the guard failed. If the plan's second test dirties only once, its closing `assert not marker.exists()` can pass vacuously. Whether it is vacuous depends on whether the clean output equals the stored blob: with `touch marker; echo` (the plan's `hook()`) the output is a newline, so an entry whose blob is not a newline stays modified and keeps re-running. With a `cat`-style filter, as in the existing tests, it does not.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `test_git_config_hole.py:176-190`, `:193-206` (double `make_stat_dirty`); `:79-80` (`hook` is `touch marker; echo`); `:92-96` (control runs a plain status without `--no-optional-locks`, so it may write the index). Plan line 91 and the agreed fix name only one dirtying. Refresh behaviour is from Git documentation, not run.
AFFECTS: 1 (the fix makes the test pass, but without the second dirtying the negative half may not discriminate)

ID: INV-003
CATEGORY: sufficiency_challenge
ASSUMPTION: Item 1 claims the fix ALONE (zz-last.dat exists on disk, tracked, stat-dirty before the control) makes the second Task 4 test pass. Gate-by-gate from the fix site to the last assertion (`row.unscanned == FILTER_REASON`, marker absent):
 G1 config has `filter.lfs.clean` before the control: plan line 90 sets it for the first test and line 91 says "the same repository", so it passes.
 G2 `.gitattributes` selects `*.dat` for the worktree: plan line 91, passes; `check-attr` reads the untracked worktree file.
 G3 Git must re-read content: passes if the entry came from `git add` and the fix dirties the mtime; if the entry came through `update-index --index-info` its stat data is zero, and Git treats a zero-size entry with a non-empty blob as needing a content compare, so the filter runs even without the dirtying (from Git source knowledge, not run). Either arrangement passes.
 G4 marker not pre-created by staging: conditional, see INV-001.
 G5 `plain_status` has a 60 s timeout and does not catch `TimeoutExpired` (`:83-89`); 90,000 index-only entries plus one real file: probably passes, unmeasured (note 7).
 G6 sweep path: config gives drivers {lfs} (`probes.py:1384-1388`); ls-files sorts `zz-last.dat` after every `d...` path; it falls in the last batch (about 10 batches of at most 9,362 paths for 112-byte entries); its reply value `lfs` is in `drivers` (`probes.py:1399`), so `(True, origin)` and `FILTER_REASON` (`probes.py:1420-1422`) with no status call.
 Falsifying condition for "fix alone": INV-001 (marker created at staging) and INV-002 (vacuous negative). Neither makes the test fail; they make the control or the negative unreliable. So the fix is sufficient for "passes" and insufficient for "proves the guard".
STATUS: ADDRESSED for pass/fail; UNADDRESSED for validity (INV-001, INV-002)
SEVERITY: MEDIUM
EVIDENCE: `test_git_config_hole.py:73-96`, `:176-190`; `probes.py:1373-1399`, `:1418-1423`; plan lines 89-91, 94.
AFFECTS: 1

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: Item 2 accepts "module-level import or a None sentinel" as equal fixes. They are not equal for Task 3. Task 3 asserts that the config call record "has the default limit" and stores `limit` in the record (plan lines 34 and 71). With a `None` sentinel the record holds `None` unless the method first maps `None` to `probes.OUTPUT_LIMIT` before building the record. An assertion `record["limit"] == probes.OUTPUT_LIMIT` then fails on the correct production code.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `tests/sweep/conftest.py:78-97` (record is built from the parameter values); plan line 34 ("store it in the call record under the key `limit`") and line 71 ("the config call record has the default limit"). The module-level `from superclaude.cli.sweep import probes` form has no such problem.
AFFECTS: 2 (the agreed fix must say: module-level import, or normalise the sentinel before recording)

ID: INV-005
CATEGORY: sufficiency_challenge
ASSUMPTION: Item 2 claims the NameError fix ALONE makes every Task 1 `tests/sweep` acceptance command pass. Gates from the fix site (conftest load) to the assertion sites:
 G1 conftest imports cleanly with a module-level `probes` import: `test_cli_registration.py:51-65` deletes `sys.modules` entries only inside a monkeypatched test and restores them; the file already imports `probes` lazily in four fixtures (`conftest.py:79,114,146,162,393`), so a module-level import adds no ordering hazard that I could find.
 G2 no other stand-in for `probes._git` exists: grep of `tests/` shows the only `setattr(probes, "_git", ...)` at `conftest.py:117`; `FakeRun` replaces `subprocess.run` and runs the real `_git`.
 G3 Task 1 does not yet make production pass `limit` (that is Task 2), so the new keyword is unused when Task 1's acceptance runs.
 G4 `_git`'s new default `limit: int = OUTPUT_LIMIT` is bound at definition. Nothing patches `probes.OUTPUT_LIMIT` (grep: only `probes.py` and the pin at `test_probes_allowlist.py:1988`), so the behaviour change from a global lookup to a bound default is unobservable today.
 G5 `grep -n "limit=" commands.py` prints nothing before and after (confirmed, no match), so that criterion is vacuous but true.
 G6 `test_byte_limits_are_pinned` and the new boundary test depend only on Task 1's own constants. The boundary test allocates 64 MiB plus a decoded copy three times (`BOUNDARY` has three cases, `test_probes_allowlist.py:1974-1978`): slow-ish, not failing.
 Conditional falsifier: the sentinel form (INV-004), which affects Task 3 and not Task 1.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: lines cited above; `conftest.py:78-79`; plan line 42.
AFFECTS: 2

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: Item 3 and the plan treat the Task 5 `_git` stand-in as "small" and only describe its answers. The production code (Task 2) calls `_git(..., binary=True, limit=GIT_LARGE_LIMIT)` and `_git(..., stdin=..., binary=True)` and the status call without `binary`. A stand-in written as `def standin(cwd, *args, timeout, stdin=None, binary=False)` raises `TypeError` on the `limit` keyword; a stand-in that returns `bytes` for the status call breaks `parse_status` (`raw.split("\0")` on bytes). `_read_worktree` catches only `GitCallFailed` (`probes.py:1424`) and `parse_status` runs outside the `try` (`:1429`), so both errors escape `read_worktree`, whose docstring says "never raises" (`:1434`). The failure is loud, not silent, but the plan gives no signature or return-type rule, unlike Task 1 which spells out the `GitFake` change.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: plan line 106 (stand-in described only by its answers); `probes.py:1384-1392`, `:1418-1429`, `:1433-1436`; `tests/sweep/conftest.py:106-108` (the only existing stand-in handles `binary` per call).
AFFECTS: none (new observation, not in either card; it sits beside item 3's Task 5 criticism)

ID: INV-007
CATEGORY: guard_conditions
ASSUMPTION: The callable `check-attr` responders of Task 3 and Task 5 ("answers a triple for every NUL-separated path of the stdin") will drop the empty tail that `split(b"\0")` yields. Task 2 now refuses any reply whose field count is not exactly 3 times the batch size, so a responder that counts the empty tail answers one triple too many and the worktree comes back `unscanned`, not `read`. The old code accepted any multiple of three, and the existing responders return fixed literals (`test_probes_allowlist.py:3268`: `... * 2`), so no existing test shows the pitfall.
STATUS: ADDRESSED (a first run fails visibly, which is the same visible signal as the refusal tests)
SEVERITY: LOW
EVIDENCE: plan line 52 (exact-count rule) and line 70 (responder wording); `probes.py:1392-1398` (old rule: only `% 3`).
AFFECTS: none (new observation)

ID: INV-008
CATEGORY: count_divergence
ASSUMPTION: Task 2's batch rule ("each path counts its own bytes plus the NUL"; "a single path longer than the byte limit forms a batch of its own") and Task 3's edge bullet ("paths whose bytes end exactly at `ATTR_BATCH_BYTES` stay in one batch and one more byte starts a second") use the same unit. They agree only if "bytes" in Task 3 means stdin bytes including NULs. Read as raw path bytes, a test built that way sends a stdin larger than the limit and expects one batch, so it fails on correct code. Second divergence: a path whose raw length equals `ATTR_BATCH_BYTES` has counted size limit+1 but is not "longer than the byte limit", so the own-batch sentence does not cover it, while the general rule ("ends before the path that would take it past") would produce an empty batch. Any implementation of the form "flush only if the batch is non-empty" handles it, so the risk is wording, not behaviour. Line 71's check "stdin of at most `ATTR_BATCH_BYTES` bytes" fixes the NUL-inclusive reading for the many-paths case only.
STATUS: ADDRESSED (partly; the edge bullet and the own-batch sentence stay ambiguous)
SEVERITY: LOW
EVIDENCE: plan lines 52, 71, 72.
AFFECTS: none (new observation)

ID: INV-009
CATEGORY: count_divergence
ASSUMPTION: The "over 8 MiB" claims hold in every task, and the reply-size claim ("near 1.4 MiB") is right. Arithmetic, with OUTPUT_LIMIT = 8,388,608: Task 3/5 ls-files: 90,000 x (100+1) = 9,090,000 (over by about 0.70 MB; the plan's "9 MB of path bytes" without NULs is 9,000,000, still over). Task 3 status entries ` M path\0` = 104 bytes x 90,000 = 9,360,000. Task 4 index paths `d` + 5 digits + `/` + 100 + `.txt` = 111 bytes, +NUL = 112, x 90,000 = 10,080,000; one unbatched `check-attr` reply per entry = 111+1+7+12 = 131 x 90,000 = 11,790,000 (over). Batching: 1,048,576/101 = 10,382 paths per batch (byte bound binds, 20,000 does not), 9 batches; 1,048,576/112 = 9,362 per batch, 10 batches. Worst-case reply: the smallest counted path is 1 MiB/20,000 = 52.4 bytes, reply 52.4+19 = 71.4 x 20,000 = 1.43 MB (about 1.36 MiB), consistent with "near 1.4 MiB". 64 MiB / 91 = 737,000, consistent with "about 700,000". The only margin worth noting: Task 3 and 5 exceed OUTPUT_LIMIT by under 8 percent, so a helper that builds paths 7 bytes shorter would silently fall below the old bound.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: plan lines 32, 55, 71, 76, 89-90, 106; `probes.py:118`, `:112`; arithmetic inline above.
AFFECTS: none (confirms the plan's numbers; item 5's "Task 4 old-code failure is ls-files" is consistent: 10,080,000 > 8,388,608 before any check-attr)

ID: INV-010
CATEGORY: collection_boundaries
ASSUMPTION: The empty-list, empty-entry and no-trailing-NUL cases behave as the plan states. Walk-through: `tracked == b""` keeps the existing early return (`probes.py:1390-1391`, same calls as today); `b"\0"` splits to two empty entries, the tail is dropped, one empty entry remains, so it fails closed (the old code would have sent `b"\0"` to `check-attr`, a safe-direction change); `b"a\0\0b\0"` fails closed (Task 3 covers it); a reply with no trailing NUL (never produced by `ls-files -z`) would be accepted as one path and re-sent with a NUL appended, so the joined stdin would differ from the reply, which only matters to the byte-for-byte test. A single oversize path forms its own batch (INV-008 wording). An `ls-files` list can repeat a path for an unmerged entry (Git behaviour, not run); `check-attr` answers one triple per stdin line, so the exact-count rule still holds and a repeat split across two batches is harmless. The empty last batch cannot occur if the flush is guarded by non-empty.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: plan line 52; `probes.py:1389-1399`; `test_probes_allowlist.py:3263-3274`.
AFFECTS: none (new observation, confirms the plan)

ID: INV-011
CATEGORY: collection_boundaries
ASSUMPTION: The order of the two checks inside a batch does not matter. The plan states the exact-count refusal and the early return `(True, origin)` as separate sentences, without an order. A reply that both has a wrong count and contains a driver value yields `FILTER_REASON` if the driver check runs first and `worktree not readable` if the count check runs first. Both leave the row unscanned with no status call, but a test that pins the text (Task 3's "one triple too few/too many" cases use a non-selecting value, so they pass either way) would not catch an implementation that trusts a malformed reply to claim "blocked". The safe order is count first, because a malformed reply is missing evidence.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan line 52 (order not stated), line 74 (refusal cases use no selecting path).
AFFECTS: none (new observation)

ID: INV-012
CATEGORY: interaction_effects
ASSUMPTION: "One window for the whole attribute walk" cooperates with `Budget.call_timeout()` and the budget-cut reason. What holds: `call_timeout()` sets `_cut` once per worktree at hand-out (`probes.py:264-270`), the walk's own error text starts with `timeout`, and `_read_worktree` maps `timeout` plus `budget.cut()` to the budget reason (`:1425-1426`), so the walk's expiry is attributed correctly. What the plan does not cover: after the walk, the status call receives the same stale `timeout` (plan line 52 keeps `timeout=timeout`), not what is left of the window or of the total budget. A worktree that spends the whole walk window can still spend another full `timeout` on a 64 MiB status read, so one worktree can overshoot the total budget by up to one extra window. This equals the old worst case (four calls with `timeout` each), so it is not a regression; but the larger bounds make using the full window more likely, and Task 3's Time bullet tests only the walk, not the status call after it.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `probes.py:264-270`, `:1413-1428`; plan lines 52 and 75.
AFFECTS: none (new observation; related to note 7)

ID: INV-013
CATEGORY: interaction_effects
ASSUMPTION: Task 3's Time bullet is implementable as worded. (a) It says that with `Budget(total_s=5.0)` the row text is "the budget reason (`Budget.budget_reason()`)". `budget_reason()` returns `"unscanned: time budget reached (5 s)"` while `SourceCoverage.unscanned` holds the text without the `unscanned: ` prefix (`_unscanned`, `probes.py:768-772`); the file's precedent compares `row.unscanned == probes._unscanned(budget.budget_reason())` (`test_probes_allowlist.py:3684`). A literal `== budget.budget_reason()` fails on correct code. (b) The test patches `probes.time.monotonic`. `probes.time` is the global `time` module, so the patch reaches every caller during the test; `Budget` is unaffected only because its default clock was bound at definition (`probes.py:198`). The stub must also be call-count aware: production calls `monotonic` once to set the deadline and once per batch.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan line 75; `probes.py:20`, `:198`, `:300-301`, `:768-772`; `test_probes_allowlist.py:3684`.
AFFECTS: none (new observation)

ID: INV-014
CATEGORY: interaction_effects
ASSUMPTION: `GitFake`'s new callable response and the extra `limit` key do not disturb existing tests. Checked: the callable test must run before the `BaseException` test (`conftest.py:104-105`), and exception instances are not callable, so the existing parameters (`test_probes_allowlist.py:3240-3244`, instances of `GitCallFailed`) are unaffected. No existing test compares a whole call record: `test_trim_tracked.py:89-92` reads `args` and `cwd`, `test_pr_source.py:281-285` reads `args`, `test_project_scope.py:225` reads `cwd`. A callable status response would receive `stdin=None` (harmless). A responder that raises (the "second batch fails" case) works only if the callable runs before the conversion, as the plan says.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `tests/sweep/conftest.py:98-108`; grep results for `precheck_calls` and `calls ==` across `tests/sweep`; plan line 34.
AFFECTS: none (confirms the plan)

ID: INV-015
CATEGORY: sufficiency_challenge
ASSUMPTION: Item 3 says Task 3 and Task 4 "really pin batching". Test against degenerate implementations:
 (a) one `check-attr` call, default limit: Task 3 many-paths fails (stdin 9,090,000 > 1,048,576), Task 4 first test fails (reply 11,790,000 > 8,388,608).
 (b) one `check-attr` call with `limit=GIT_LARGE_LIMIT`: Task 4 passes, Task 3 fails on stdin size. So Task 3 is the only pin against this one; Task 4 pins batching only while `check-attr` keeps the default limit.
 (c) batches by path count only (20,000): 20,000 x 101 = 2,020,000 > 1 MiB, Task 3 many-paths fails.
 (d) batches by bytes only: the "exactly ATTR_BATCH_PATHS short paths / one more path" edge fails.
 (e) batches right but the per-batch count unchecked: the "too few / too many triple" cases fail.
 (f) paths altered across batches (NUL handling, `\xff`): the joined-equals-reply check and the non-UTF-8 edge fail.
 Residual hole: Task 3 compares against the imported constants, so it cannot notice production using different constant values; `test_byte_limits_are_pinned` (plan line 36) closes it.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: plan lines 36, 71-72, 89-91; arithmetic as in INV-009; `probes.py:1389-1399`.
AFFECTS: 3 (the consensus holds, with the added note that Task 3 alone carries (b))

ID: INV-016
CATEGORY: collection_boundaries
ASSUMPTION: Item 4 treats the 64 MiB bound as an accepted-output cap and "memory" as a read-time peak. After a successful read the parsed result is retained, not only the bytes. `parse_status` makes a list of one `str` per field and then a tuple of `(code, path)` tuples (`probes.py:712-733`); `_worktree_state` copies it into `changed_paths` (`:1288-1305`); `collect` keeps every `WorktreeState` in `worktrees` for the whole sweep (`:2114-2118`). A 64 MiB status reply is up to roughly 700,000 entries, with a per-entry Python overhead several times the raw bytes, and several large worktrees stay resident together. For the plan's 90,000-path worked case it is small (tens of MB), so no test fails; the exposure is a pathological worktree, which the 64 MiB bound admits.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `probes.py:710-733`, `:1288-1305`, `:2114-2118`; plan lines 23, 32. The multiplier is an estimate from CPython object sizes, not measured.
AFFECTS: 4 (the memory caveat should mention retained parsed state, not only peak while reading)

ID: INV-017
CATEGORY: state_variables
ASSUMPTION: Note 7 (real-Git per-call time unmeasured) is only a note. The plan's own acceptance gives each Task 4 test 60 s (plan line 94) while `Budget()` hands each Git call at most 10 s (`probes.py:197`, `:264-270`), and the walk gets one 10 s window for about 10 real batches plus a 10 s status. A call that takes over 10 s does not fail the test with a timing message: the row comes back `unscanned` with `worktree not readable`, and the first test then fails on `coverage == "read"`, indistinguishable from the old failure. `t4-timing.md` records only whole-test elapsed time. Expected cost, from Git's usual speed on 90,000 entries, is well under 10 s, but I could not measure it.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan lines 52, 94; `probes.py:1425-1426`; `test_git_config_hole.py:99-100` (`sweep_read` uses a default `Budget()`).
AFFECTS: 7 (keeps it a note; adds that the first test should print `row.unscanned` in its assertion message)

ID: INV-018
CATEGORY: state_variables
ASSUMPTION: Task 5's third case ("a settled row whose own `contract d3` source reads `worktree not readable` stays unread, `obs.complete` False") holds regardless of how the payload is built. It holds only when the payload has no fully read `orca worker-list` source. With one (the file's `list_read()` helper, `test_observation.py:599-601`), `_ended` proves the settled row ended, and `_unread_rows` waives its contract gap because `worktree not readable` is not in `_blocks_ended`; the row is then `waived`, read, and `obs.complete` is True. The plan names the helpers `settled`, `gone`, `source`, `payload` and not `list_read`, so the stated sketch is fine; a copy of `waived_payload` would flip the result.
STATUS: ADDRESSED (by the stated helper list; the dependency is not written down)
SEVERITY: LOW
EVIDENCE: `src/superclaude/cli/coord_watch/observation.py:254-275`, `:292-298`, `:342-377`; `tests/coord_watch/test_observation.py:471-479` (the same shape with `contract not readable`, no list source), `:599-604`; plan line 106.
AFFECTS: none (new observation)

ID: INV-019
CATEGORY: state_variables
ASSUMPTION: Batching does not weaken the filter guard through a longer gap between the tracked-path snapshot and the status call. The list is read once, attributes are read over up to one window, then status runs; a live worktree can gain a selecting path or `.gitattributes` edit in that gap. The old code had the same three separate calls, each allowed 10 s, so the gap is not longer in the worst case. Early return on the first selecting batch also shortens it. No change needed.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `probes.py:1384-1399`, `:1418-1423`; plan line 52.
AFFECTS: none (new observation, no action)
