# Round 2: Rebuttal of Variant A

## 1. Rebuttals of criticisms raised against A

Most criticisms hold. I counter only where a criticism goes beyond its evidence.

1. **The module flag (X-007; raised by B and C). Holds.** The registry lists `sweep`, `asks` and `coord_watch` (`engine/registry.py:13-17`). With no `--module` flag, all three run, so A's step 4 would also start the ask relay (the module that sends questions on). The fix is to run `--module coord_watch`, which brings in only the sweep it needs (`coord_watch/module.py:157`).
2. **The boot template (X-012; raised by C). Holds.** The template writes the sweep-only line (`runbook.md:112`, cited in the diff). A's LC9 check, "Line present after boot", would pass even though the watcher is off. The pass check must match the module selection, and LC8 (retiring the in-chat prompt) must wait for it.
3. **The inbox self-wake (X-006; raised by B and C). Holds.** The wake goes `--to run:<id>` (diff, `policy.py:44-47`), so A's REQ-A22 peek would read A's own wakes back. I now prefer B's answer, no inbox source at all, over C's filter, because the coordinator's own wait already wakes on inbox messages (U-013).
4. **LC9 inside the pull request (X-011; raised by B). Holds, but it is narrower than B makes it.** This is a wording error in REQ-A08, not a design error. A's own step 8 already puts LC9 "at the next restart", which agrees with `runbook.md:127`. The fix is to remove LC9 from REQ-A08's same-pull-request list.
5. **The bootstrap claim (X-008; raised by B and C). Holds for the documents; partly countered for the host.** The code mutes the decision bootstrap (`changes.py:19-23`, `:176-181`), so `runbook.md:96` should be deleted, not marked UNVERIFIED. A's doubt was really about the host: the recorded build `0d1727401` predates issue 989 (A-008). That doubt belongs in a step-0 build check, not in the documents. C's "ordinary first seeding sends nothing" is true of this checkout only.
6. **REQ-A02 in CORE while waiting on a ruling (X-001; raised by B). Holds.** It moves to a branch that runs only after the owner rules (`runbook.md:26`).
7. **The command boundary (X-009; raised by C). Holds at the engine level.** The `Allowlist` type has only Orca and git slots (diff, `contract.py:30-36`). `coord_watch/module.py:151-156` fills exactly those two. "Its own allowlist tuple" was therefore not buildable as written.
8. **Not checking issue 989 (A-008; raised by B). Holds.** Step 0 must check that the build contains issue 989, issue 1443 and PR 1563, not only that it accepts `--workspace`.

## 2. Updated assessment of B and C

**B moved toward A on order, and A moves toward B on substance.** B now says A's read-only diagnosis (D-1) is "the cheaper first step". It says REQ-B02 (naming the cause of a `not_seeded` tick) should run only if step 6 still fails, and it concedes that its X-001 reason is narrower than it wrote. In return, I now think B's cause chain (RC1 to RC7) and its host-shaped test (REQ-B01) should supply the root-cause content of C-001. A's D-1 decides only the order of work (C-004). In Round 1 I voted C-001 as a merge; it is B's point. B's case against an inbox source is also stronger than either filter.

**C is better as a supplier of guards than I credited.** C conceded that its delivery requirements repeat built behaviour (C's own cite, `pending.py:422-432`) and dropped its liveness file. That removes my two main objections to C (C-013, X-005). What remains of C is right and is needed: watcher-only selection (X-007), keeping the module choice at boot (X-012), page failures counting as unknown coverage (U-019) and the command-slot gap (X-009). C's proof quality (S-002, S-003) has not changed. Its line cites in Round 1 use absolute worktree paths, which repeats S-012.

## 3. New evidence

1. **A-003 is already pinned by a test, so the doubt in my Round 1 is resolved.** `tests/coord_watch/test_send.py:93-94` asserts `argv[-3:-1] == ["--from", "coord-watch"] and argv.count("--from") == 1`, with the comment "Orca refuses a send from cron without --from (X-006, 2026-12-14)". Lines `:98-101` pin `WATCH_FROM == "coord-watch"` to the policy. Any build made from this tree keeps the send argument that passed the 2026-12-14 check. Only the build on the host itself still needs the step-0 check.
2. **The watcher-only form is valid and costs less per project.** `coord_watch/module.py:145-157` declares `needs=("sweep",)` and `timeout_s=60.0`, with the comment "100 (sweep) + 60 + 30 overhead = 190 s of the 240 s tick". `registry.validate` requires every needed module to come earlier in the registry (`registry.py:47-60`). So `--module coord_watch` is a set the engine accepts and that does not include `asks`. On a workspace line each project also pays `PROJECT_OVERHEAD_S = 35.0` (`engine/workspace.py:53`). The health-flapping risk A raised (U-005) therefore still holds for the watcher-only line. It is smaller than the 205 s cost without the flag.
3. **B's point about the status command (U-010) is confirmed.** `engine status` declares only `--root`, which defaults to the current folder (`engine/cli.py:173-183`). `tick` accepts `--workspace` (`cli.py:96-108`). A's REQ-A20 text-view change therefore needs B's per-project rows, or a workspace line has no one-command health view.
4. **Negative evidence.** I did not find a `gh` slot in the sweep's own policy: a search for `gh|orca|git` in `sweep/*polic*` files returned no match. Where the sweep's probe policy lives is unresolved. X-009 stays firm at the engine level only.

## 4. What the merged specification takes from each variant

**From A:**
- The id scheme with a clean prefix (S-001).
- The requirement table naming a test and a command (S-002, with B's fail-first rule).
- REQ-A09, which keeps REQ-1347004 as a checked requirement. Its grep must look for "live target" (S-006, U-002).
- The step table, with gate, pass check and rollback for steps 0 to 8 (S-007, S-009, U-004).
- The named invariants I1 to I5 (S-008).
- D-1, the read-only host diagnosis, as the first live step (U-001).
- REQ-A03, the real quiet-tick test (X-003).
- REQ-A05, the one-project wake test (C-017).
- REQ-A20, showing `state.json` facts in the text view (C-003, X-005).
- The WC-16 removal that names `asks outstanding --if-changed` (C-008).
- REQ-A23, which never unmutes decisions without an owner ruling (C-009).
- The fixes to the guide's `:7` and `:9` (C-019).
- The rule that a GitHub write about REQ-1347003 happens only after the owner's go (X-010).
- REQ-A02 becomes a branch that runs only after the owner rules; it is not in CORE (X-001).
- REQ-A22 is dropped.

**From B:**
- The root-cause chain RC1 to RC7 with confidence levels, kept in its own section (C-001, S-004, U-007).
- REQ-B01, the host-shaped seed test through `run_tick`, with the negative cases kept (U-008, U-012).
- Keeping the complete-scan seed rule unless the owner rules otherwise (X-001).
- No inbox source (X-006, U-013).
- Per-project rows in `engine status` (U-010).
- Removing `runbook.md:96` and correcting `:100` (X-008, U-011).
- The pin in `test_runbook.py` that keeps the guide and the runbook in agreement (C-006, U-015).
- REQ-B02, only if step 6 still shows `not_seeded`.
- The new ids must not clash with C's names.

**From C:**
- `--module coord_watch` as the only form of `go wake` (X-007, C-012, U-016).
- The boot writer must keep the module selection, and the LC9 pass check must compare the whole line (X-012, C-011, U-017).
- LC9 is recorded at the next restart the owner authorizes, and no one restarts for this spec (X-011).
- A separate checked runner for pull-request reads, where a page failure means the coverage is unknown (X-009, U-018, U-019).
- REQ-C03 to C06 survive only as regression pins (U-020), never as requirement text (C-013).
- Never reset durable state to turn health green (U-024).
- The question to the owner about crediting PR 1358 (U-021).

## 5. Positions

```positions
POS | S-001 | A | Clean prefix; B's conditional ids clash with variant C
POS | S-002 | MERGE | A's table naming test and command plus B's fail-first
POS | S-003 | B | file:line cites plus confidence per cause point
POS | S-004 | B | Root cause deserves its own section, RC1 to RC7
POS | S-005 | A | Code change only when diagnosis demands it; no re-specification
POS | S-006 | A | REQ-A09 keeps REQ-1347004 checked, with live-target grep
POS | S-007 | A | Gate, pass check and rollback per step
POS | S-008 | MERGE | A's named invariants plus C's never-reset-state invariant
POS | S-009 | A | Rollback for every live step including step 0
POS | S-010 | MERGE | A's table plus B's runbook :96 and :100 lines
POS | S-011 | MERGE | Union of open questions, owner decisions left open
POS | S-012 | A | Real repo-relative names; no absolute worktree paths
POS | C-001 | B | B's cause chain and 1443-never-ran-live finding are strongest
POS | C-002 | MERGE | A's test, B's degraded case, C's publication-to-status case
POS | C-003 | MERGE | No file; A's state.json text view plus B's per-project rows
POS | C-004 | MERGE | A's D-1 first, B's kept guard and host-shaped test
POS | C-005 | MERGE | A's single PR and owner go, plus C's PR 1358 question
POS | C-006 | MERGE | A's :7 :9 fix plus B's runbook test pin
POS | C-007 | B | Code settles it; delete runbook :96
POS | C-008 | A | Remove the clause and name asks outstanding --if-changed
POS | C-009 | A | REQ-A23 bars unmuting decisions without owner ruling
POS | C-010 | MERGE | B's no inbox source, C's checked pull-request runner
POS | C-011 | C | Boot writer must keep module selection, not only workspace
POS | C-012 | C | Lifting the flag starts asks; use --module coord_watch
POS | C-013 | A | Built delivery stays in code; C's rules only as regression pins
POS | C-014 | MERGE | A's step table order with C's module and scope steps
POS | C-015 | MERGE | A's suite order, B's fail-first, C's edge cases
POS | C-016 | MERGE | All three risk lists are real and distinct
POS | C-017 | A | REQ-A05 tests one wake per project with a Run
POS | C-018 | MERGE | A's one sentence plus C's visible safety escalations
POS | C-019 | A | Guide :7 and :9 misstate the host since 2026-12-15
POS | X-001 | MERGE | Keep complete-scan rule now; D-1 first; A02 only on ruling
POS | X-002 | B | Empty root cannot give not_seeded on recorded ticks
POS | X-003 | B | test_quiet_tick uses a stand-in; real path untested
POS | X-004 | B | engine status already prints status and reason_code
POS | X-005 | A | No second file; show state.json facts in text view
POS | X-006 | B | No inbox source; coordinator's own wait covers inbox
POS | X-007 | C | registry holds asks; only --module coord_watch is safe
POS | X-008 | B | changes.py mutes bootstrap; delete stale runbook sentence
POS | X-009 | C | Allowlist has only orca and git slots
POS | X-010 | A | Issue restatement is a GitHub write needing owner go
POS | X-011 | C | LC9 waits for next owner-authorized restart, not a PR
POS | X-012 | C | Template restores sweep-only line; check module selection
POS | A-001 | QUALIFY | True for 2026-12-15 record; today's rows unknown until D-1
POS | A-002 | QUALIFY | Code path verified; host coverage near budget unverified
POS | A-003 | ACCEPT | test_send.py:93-94 pins --from coord-watch; step 0 checks host
POS | A-004 | REJECT | No flag also runs asks per registry.py:13-17
POS | A-005 | ACCEPT | One COORD Run per project, as module and runbook state
POS | A-006 | REJECT | Template writes sweep-only line, runbook.md:112
POS | A-007 | REJECT | LC9 happens only at next restart, runbook.md:127
POS | A-008 | QUALIFY | Precondition checked at step 0: 989, 1443, 1563 in build
POS | A-009 | QUALIFY | Watcher-only line about 195 s per project; 25-worktree time unmeasured
POS | A-010 | QUALIFY | Order right; keep in-chat prompt until LC4 and LC9 pass
```
