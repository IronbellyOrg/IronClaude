# Round 1, advocate 3 (variant 3, refactorer: drift and safety)

All points were checked against the live files named in the evidence column. Paths are relative to /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb.

## Position summary

Variant 3 is the best-calibrated of the three. It is the only card that found the one defect that makes the delivered documentation unusable and, as I confirmed by reading the host config, breaks the machine's own watcher config. That defect is the label-approval text and the `labels.approval` key left over after R35 (setup.md:77, :94, :176, :182, :574, :721; issue-watcher.md:138). Variant 1 never read those lines and called T26 "met [INFERRED]". Variant 2 cited only the design doc's top lines and called T26 "met". Variant 3 also grades the 270 s cap as Medium drift, which is the right size: the overlap is caught by the lock, so a second sweep does not run in parallel. Its safety scan (writers only in complete.py and repo_init.py, subprocess only in runner.py) is the only complete scan of the three.

Variant 3 is weaker on dispatcher runtime edge cases (variant 2 found the signal-kill hole) and it did not read the tests. I concede both below.

## Steelman

**Variant 1.** It is the most honest about what it did not read: every unread row carries `[INFERRED]`, and it lists its grounding gaps. It also caught real stale-record items that the other two skipped: R11 and R19 still describe label approval, and the "Built and tested" row still points at the `to-do` ledger path (requirements.md:42, :45, :70). Its T9 and T25 notes are precise. Its "no regressions" verdict is coherent for a reviewer who read mostly code and never opened the runbook. If you only want to know whether the code does what the amendment says, V1 is a fair answer.

**Variant 2.** It is the only card that went from the code to the tests and asked what each test proves. That produced the signal-kill hole: `runner.py:122` returns a negative `returncode` with `timed_out=False`, and `dispatch.py:318` sets `killed` only on `timed_out`. It also found that the 270 s check sits at the top of the loop, so repos that need config generation or prechecks can start a child after the cap, and it found that `test_dispatch.py:288` accepts a 300 s sweep. It cites one test line per task, which makes its audit trail the easiest to re-check. The Task 11 test criticism is literally correct. Its verdict FAIL is defensible for a gate that treats any unproven safety brake as blocking.

## Per-point findings

| point id | level | winner variant | confidence | evidence path:line |
|---|---|---|---|---|
| X-001 (T23 cap met?) | L3 | V3 for the grade (partially, drift); V2 is right that setup time is outside the check | 75 | dispatch.py:398 (check at loop top, before ensure_config :411, first_run :417, _precheck :432); child started at :439 with a fixed 255 s kill (:316, :53); the plan text (task file :331, :336) names "total loop cap 270" and its own acceptance test is "the 270 second cap with unreached repos reported", which test_dispatch.py:279-288 matches |
| X-002 (T26 docs met?) | L3 | V3 | 90 | setup.md:77 (config example still `"approval": "issue-watch:approved"`), :94, :176, :182, :574, :721 ("manual commands ... remain valid"); issue-watcher.md:138; against setup.md:191 and :717 and issue-watcher.md:962 (approval is the `Approved` field); cycle.py:251-254 rejects the old value |
| X-003 (T9 warning always printed?) | L2 | V2 and V3 (met), weak | 55 | cli.py:220-224: the warning prints only when the account is not in `approval_excluded_ids`; the comment at :214-215 ties it to R33's "warn only"; the plan's T9 text was not re-read, so V1's reading is not excluded |
| X-004 (T11 spec judgment test) | L2 | V2 on the literal reading, but severity Low-Medium, not a regression | 60 | test_brief.py:88-94 passes `"design"`/`"brainstorm"` straight to `brief.build`; :97-106 only pins text. The judgment is made by the claim worker (requirements.md R23(c) calls it "an agent judgment, recorded in the claim's summary"), so code cannot test it; the plan wording at task file :194 still asks for a test of it |
| X-005 (T28 record complete?) | L1 | V1 | 85 | requirements.md:42 (R11 names `issue-watch:approved` as a required label), :45 (R19 "applies the approval label"), :70 (ledger path `.dev/tasks/to-do/...`; the package is under `done/`) |
| X-006 (run-all exit 1) | L1 | V1 (Note) | 60 | cli.py:36 `_EXIT_UNHEALTHY = 1`, :415-423 exit 1 for a failed or killed child; the plan lists only 0, 2, 75 |
| X-007 (severity of the 270 s finding) | L3 | V3 (Medium) | 75 | The next tick is skipped by `flock -n` and the loop lock, so no parallel sweep (handoff doc :23; dispatch.py:153-171 per V3, not re-read). Each child is still bounded at 255 s. Nothing is launched twice. The one-launch-per-sweep brake is untouched by the overrun. HIGH is not supported |
| U-001 (signal-killed child) | L3 | V2 | 80 | runner.py:122-129 (negative returncode, `timed_out=False`); dispatch.py:318 (`killed` only on `timed_out`), :447-450 (store check only if `child.killed`). The plan says "killed or timed out" (task file :331) |
| U-002 (fractional second `since`) | L3 | V2 on existence; Low in practice | 65 | dispatch.py:141-142 `_now()` keeps microseconds; :359 `since = now()`; :229 `pending_at >= since`; record.py:292 and predicates.py:57 drop fractions on save. The window is the first second of the sweep only, which repo listing and prechecks make unlikely, and `_pend` in test_dispatch.py:225-246 does not cover it |
| U-003 (host config now fails) | L3 | V3 | 90 | /home/coder/.config/superclaude/issue-watch.json:6 has `"approval": "issue-watch:approved"`; cycle.py:56 and predicates.py:22 set the default to `issue-field:Approved`; cycle.py:251-254 raises `config_invalid` for any other value. The file is `enabled: false`, but `load_config` runs before that flag matters to `check-config` and `once` |
| U-004 (complete.py ignores `outcome:` in result file) | L3 | V3 | 70 | complete.py:150 compares only the key names; :180 and :365 use the caller's `--outcome`. Low-Medium: the coordinator is the only caller and the verb is grant-gated |
| U-005 (repo name unvalidated, no O_NOFOLLOW) | L3 | V3, Low | 60 | dispatch.py:206-207 builds the path from `name`; dispatch.py:194-195 and :250-252 open the temp file without `O_NOFOLLOW`; :252 uses plain `os.O_TRUNC` |
| U-006 (unrelated files, stale header) | L1 | V1 and V3 tie | 70 | launch-prompt.md:2 header "Four blocks" (V3 read it; not re-opened by me); untracked `.dev/reflect/pre-planDecision6BFo-*` per both cards |
| C-002 (dispatcher runtime defects) | L3 | V2 for coverage | 75 | V2 found three; V3 found one; V1 none. See U-001, U-002, X-001. Severity: V2 overstates all three as HIGH |
| C-003 (doc state) | L3 | V3 | 90 | see X-002 and U-003 |

## Shared assumption responses

- **A-001**: ACCEPT. R36 is recorded as an owner decision ("Yes, withdraw") in requirements.md:62, and the code and docs removal matches its remove and keep lists.
- **A-002**: QUALIFY. A working tree that other sessions are writing into is a usable target for a read-only audit, but every file:line must be re-read at merge time, and the untracked files from other sessions must be left out of the commit.
- **A-003**: REJECT for any row graded "met": a ledger entry is the executor's own claim and V1's and V3's `[INFERRED]` rows should count as unverified, not as met. The runbook case is the proof, because the ledger said T26 was done while setup.md still teaches label approval.

## Concessions

1. V3 missed the signal-killed child (U-001). V2 is right, and this is a real gap in the one-launch brake. It is a Medium finding.
2. V3 missed the point that the cap check runs before config generation and prechecks (V2's D1 detail). V3 wrote that the cap "only stops new children from starting", which is true but understates that a child can start after 270 s.
3. V3 read no test bodies, so it has nothing on X-004 or the cap test that accepts 300 s (test_dispatch.py:288). V2's approach of reading tests is better evidence for "met on paper only".
4. V3 gave T4, T6 and T22 `[INFERRED]` and quoted the host config only as a gap. I have now read it (U-003), which strengthens V3, but V3 itself did not verify it.
5. V3 left X-005 (stale R11 and ledger path) out entirely, and V1 caught it.
6. V3's self-reported confidence (0.7) and V3's reuse items (C-005) are mostly Low-value polish. They do not change the verdict and should not weigh in the merge.
