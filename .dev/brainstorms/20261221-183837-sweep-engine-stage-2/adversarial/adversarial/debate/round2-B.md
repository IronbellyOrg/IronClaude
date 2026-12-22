# Round 2: Rebuttal of Variant B

## 1. Rebuttals of criticisms raised against B

1. **Lifting the module flag starts the ask relay (X-007; A and C). Holds.** `_with_needs` keeps only the named module and its needs (`engine/worker.py:368-381`); `coord_watch` needs only `sweep` (`coord_watch/module.py:157`). B's step 5 must read `--module coord_watch`.
2. **Boot template restores the sweep-only line (X-012; C). Holds.** REQ-B10 ("the engine line survives") would pass with the watcher off. The pass check compares the whole line, module selection included.
3. **REQ-1347004 missing (S-006; A and C). Holds.** Adopt REQ-A09 with the "live target" grep (U-002).
4. **REQ-B02 in CORE before it is known to be needed (S-005; A). Holds on placement, not on substance.** The gap is real: the watcher payload today is only `outcome` and `event_id` (`coord_watch/module.py:135-139`), and the existing not-seeded test asserts only the reason token (`tests/coord_watch/test_module.py:338-346`). So if the host still shows `not_seeded` after step 6, nobody can see why without a hand-run sweep. REQ-B02 moves to a branch triggered by step 6.
5. **Restating REQ-1347003 inside the spec (X-010; A). Holds.** It is a GitHub edit and needs the owner's go.
6. **No rollback column (S-009) and no issue 989 check (A-008). Hold.**
7. **Id clash and placeholders (S-001, S-012). Hold.** Repo-relative real paths are clearer than `<pkg>`.
8. **"An empty root cannot produce `not_seeded`" was unproven (X-002 caveat). Countered, with one limit.** The lookup runs `git -C <root> remote get-url origin` and any non-zero exit becomes `unreadable` (`coord_watch/target.py:48`, `:61-62`, `:70-72`), which `process` turns into `run_mismatch` (`module.py:106-108`). I ran `git -C /home/coder/workspaces rev-parse --show-toplevel` and `remote get-url origin` read-only: both exit 128, "not a git repository (or any parent up to mount point /home)". The limit: I did not confirm this machine is the cron host.
9. **A criticism nobody raised, against myself: REQ-B01 and the negative cases are mostly already built.** `test_a_live_shaped_first_scan_seeds_and_sends_nothing` feeds settled rows with 14 worktree-gone contract sources and asserts a seed (`tests/coord_watch/test_module.py:395-417`); the `outside root` negative exists (`:433-437`); and `tests/engine/test_quiet_tick.py:317-339` already drives `not_seeded` then seed through the real tick with a stand-in sweep. REQ-B01's only new coverage is the live shape through `run_tick`, so U-008 drops from High to Low and U-012 is already met. It also breaks B's own fail-first rule: a pin of merged 1443 code cannot fail first. The rule must apply only to tests of new behaviour.

## 2. Updated assessment of A and C

**A** conceded all four live-mechanics errors (X-006, X-007, X-011, X-012) without hedging, and its new claims check out (section 3). I now rate A higher as the merge base: its step table with rollback and its D-1 read-only diagnosis are the right frame, and A-003 is settled by the test A found. My remaining objection is narrow: REQ-A20's health view and REQ-A05's one-wake test both assume a project without a coordinator Run is simply quiet. It is not; it is reported unhealthy (section 3, item 1).

**C** dropped its liveness file and agreed its delivery rules repeat built code (its own cite, `pending.py:422-432`). What is left of C is decisive and small: watcher-only module selection, keeping that selection at boot, and treating a partial pull-request page as unknown coverage. C's proofs still name suites, not tests, and its round-1 cites use absolute worktree paths.

## 3. New evidence

1. **On a workspace line, every project without a coordinator Run shows the watcher unhealthy forever (new; bears on C-003, C-017, U-010, U-014, A-005).** The chain: a missing Run returns `ok=True` with `reason=run_mismatch` (`coord_watch/module.py:116-127`); the worker turns any reason into `degraded` (`engine/worker.py:166-167`); `finish_attempt` moves `last_complete_scan_at` only on `success` (`engine/state.py:259-269`); and `_health` reports a missing stamp as "no complete scan yet" (`engine/cli.py:137-139`). So once the line is `--workspace ... --module coord_watch`, every checkout that is not a coordinator's project reads `coord_watch ... UNHEALTHY` in `engine status`. Neither A nor C says this; B named it only as a risk with an open question. The merged spec must decide it before LC3: either the status view (A's REQ-A20, B's per-project rows) shows `run_mismatch` as "no coordinator here, expected", or the watcher runs only where a Run exists. Otherwise the health check the owner reads after `go wake` is red by design and hides real faults. This is a design choice, not an owner decision among the three.
2. **Tested A's round-2 claims. All four hold.** `tests/coord_watch/test_send.py:93-94` asserts `--from coord-watch` once, and `:98-101` pins `WATCH_FROM`; `coord_watch/module.py:150` carries the comment "100 (sweep) + 60 + 30 overhead = 190 s of the 240 s tick" and `:157` `needs=("sweep",)`; `engine status` declares only `--root` (`engine/cli.py:173-183`). A's "about 195 s per project" in its A-009 vote I did not verify.
3. **The empty-root path ends `run_mismatch` on this machine** (section 1, item 8).
4. **Existing coverage of 1443** (section 1, item 9): the live-shaped seed and the `outside root` negative exist at module level.
5. **The degraded-tick half of REQ-B03 is already pinned at engine level for the watcher** (`tests/engine/test_quiet_tick.py:330`: `last_complete_scan_at is None` after incomplete ticks). What stays untested is the real quiet sweep through `run_tick` (X-003), since that file's sweep is a stand-in.

## 4. What the merged specification takes from each variant

**From A (the base):** id scheme (S-001); requirement table naming a test and a command (S-002); REQ-A09 with the "live target" grep (S-006); step table with gate, pass check and rollback for steps 0 to 8 (S-007, S-009); invariants I1 to I5 (S-008); D-1 read-only diagnosis first (U-001, C-004); REQ-A03 real quiet-sweep tick (X-003); REQ-A05 one-wake test, extended to assert what `engine status` shows for the other projects (C-017); REQ-A20 text view (X-005); WC-16 removal naming `asks outstanding --if-changed` (C-008); REQ-A23 (C-009); guide `:7`, `:9` fixes (C-019); step 0 checks 989, 1443 and PR 1563 in the host build (A-008); REQ-1347003 edits only after the owner's go (X-010). REQ-A02 moves to an owner-ruling branch; REQ-A22 is dropped.

**From B:** cause chain RC1 to RC7 in its own section (C-001, S-004, U-007), citing the existing 1443 tests instead of asking for new ones; complete-scan seed rule kept (X-001); no inbox source (X-006, U-013); per-project `engine status` rows (U-010) with `run_mismatch` shown as expected; delete `runbook.md:96`, correct `:100` (X-008, U-011); runbook agreement pin in `tests/engine/test_runbook.py` (C-006, U-015); fail-first only for tests of new behaviour; REQ-B01 reduced to one engine-level case; REQ-B02 only if step 6 still shows `not_seeded`; the question of which projects should run the watcher (U-014), now with section 3 evidence.

**From C:** `--module coord_watch` as the only form of `go wake` (X-007, C-012); the boot writer keeps the module selection and LC9 compares the whole line (X-012, C-011); LC9 at the next owner-authorized restart (X-011); separate checked runner for pull-request reads, partial pages mean unknown coverage (X-009, U-018, U-019); delivery rules only as regression pins (C-013, U-020); never reset state to turn health green (U-024); the PR 1358 question (U-021); safety escalations stay visible under the no-change rule (C-018).

The owner's three open decisions (field-report scope, `go wake`, retiring the in-chat prompt) stay open.

## 5. Positions

```positions
POS | S-001 | A | Clean prefix; B's conditional ids clash with variant C
POS | S-002 | MERGE | A's table plus fail-first for new behaviour only
POS | S-003 | B | file:line cites plus confidence per cause point
POS | S-004 | B | Root cause belongs in its own section
POS | S-005 | A | Code change only when diagnosis demands it
POS | S-006 | A | REQ-A09 keeps REQ-1347004, grep on live target
POS | S-007 | A | Gate, pass check and rollback per step
POS | S-008 | MERGE | A's invariants plus C's never-reset-state rule
POS | S-009 | A | Rollback for every live step including step 0
POS | S-010 | MERGE | A's guide lines plus B's runbook :96 and :100
POS | S-011 | MERGE | Union of open questions; owner decisions stay open
POS | S-012 | A | Real repo-relative names, no placeholders or absolute paths
POS | C-001 | B | Cause chain with 1443-never-ran-live finding is strongest
POS | C-002 | MERGE | A03 real quiet sweep plus C's publication case
POS | C-003 | MERGE | A's text view plus B's per-project rows, run_mismatch marked
POS | C-004 | MERGE | A's D-1 first, B's kept guard, existing 1443 tests
POS | C-005 | MERGE | A's owner-go comment plus C's PR 1358 question
POS | C-006 | MERGE | A's :7 :9 fix plus B's runbook test pin
POS | C-007 | B | changes.py mutes bootstrap; delete runbook :96
POS | C-008 | A | Remove clause and name asks outstanding --if-changed
POS | C-009 | A | REQ-A23 bars unmuting decisions without owner ruling
POS | C-010 | MERGE | B's no inbox source, C's checked pull-request runner
POS | C-011 | C | Boot writer must keep module selection
POS | C-012 | C | No flag starts asks; use --module coord_watch
POS | C-013 | A | Built delivery stays in code; C's rules as pins only
POS | C-014 | MERGE | A's step table with C's module and scope steps
POS | C-015 | MERGE | A's suite order, scoped fail-first, C's edge cases
POS | C-016 | MERGE | All three risk lists are real and distinct
POS | C-017 | MERGE | A05 test plus status view for projects without a Run
POS | C-018 | MERGE | One sentence plus C's visible safety escalations
POS | C-019 | A | Guide :7 and :9 misstate the host today
POS | X-001 | MERGE | Keep complete-scan rule; D-1 first; A02 only on ruling
POS | X-002 | B | git fails outside a repo, giving run_mismatch not not_seeded
POS | X-003 | B | Stand-in sweep; real quiet path through run_tick untested
POS | X-004 | B | engine status already prints status and reason_code
POS | X-005 | A | No second file; show state.json facts in text view
POS | X-006 | B | No inbox source; coordinator's own wait covers inbox
POS | X-007 | C | registry holds asks; only --module coord_watch is safe
POS | X-008 | B | Mute and test settle it; delete stale sentence
POS | X-009 | C | Allowlist has only orca and git slots
POS | X-010 | A | Issue restatement is a GitHub write needing owner go
POS | X-011 | C | LC9 waits for next owner-authorized restart
POS | X-012 | C | Template restores sweep-only line; compare whole line
POS | A-001 | QUALIFY | True for 2026-12-15 record; today's rows unknown until D-1
POS | A-002 | QUALIFY | Code path verified; host coverage near budget unverified
POS | A-003 | QUALIFY | test_send.py pins argv in tree; host build checked at step 0
POS | A-004 | REJECT | No flag also runs asks per registry and _with_needs
POS | A-005 | QUALIFY | True where a Run exists; elsewhere run_mismatch reads unhealthy
POS | A-006 | REJECT | Template writes sweep-only line, runbook.md:112
POS | A-007 | REJECT | LC9 happens only at next restart, runbook.md:127
POS | A-008 | QUALIFY | Step 0 confirms 989, 1443 and PR 1563 in build
POS | A-009 | QUALIFY | Budget holds in code; workspace scan time unmeasured
POS | A-010 | QUALIFY | Order right; keep in-chat prompt until LC4 and LC9 pass
```
