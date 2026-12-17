VERDICT: FAIL
821: FAIL - suggested action (1) offers an age-only prune that its own Contradictions section says is unsafe (second launch); everything else re-checked true.
822: PASS - all load-bearing claims re-derived from source (first_run restart step, load_config reach, tmpfs gap, size S); only notes.
823: FAIL - the conflicts section misses open issue 775, whose option (a) edits the same runbook file and lines; all other claims re-checked true.

Checked 2026-11-25 on master f2894fc44 (HEAD of /home/coder/workspaces/worktrees/IronClaude/Analyze717), live issues via gh (read-only), plan files under /home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/.

## Blocking defects

### 821-B1: suggested action (1) contains an unsafe prune rule
- Text: "require that an entry is dropped only when its issue is closed (or the entry is older than a stated period and its time is moved to `consumed_log`)".
- Evidence: the same file, Contradictions, says removing a `claimed`/`abandoned`/`failed` entry for an issue that is still open and approved "lets the next cycle start it again". Source agrees: `cycle.py:981-998` (`_examine`) skips a `claimed`/`pending` entry with `already_dispatched`, and for `launched`/`unknown` entries skips unless a marker comment appears; with no entry (`state None`) `mark_pending` (`record.py:545`) is allowed. Moving the time to `consumed_log` (as `reset_entry` does, `record.py:717-720`) protects only the day cap (`record.py:699-703`), not at-most-once. An open, approved issue whose entry is older than the period would be launched again.
- Consequence: the suggested action as written reintroduces the exact failure the item exists to avoid. The age clause must go (or be limited to entries whose issue is closed). This changes the suggested action and a safety claim, so it is blocking.

### 823-B1: missed overlap with open issue 775 (same file, same lines)
- Evidence: `gh issue view 775`: it proposes, as option (a), to "State in the issue template text and the runbook (`docs/designs/issue-watcher-setup.md`) exactly what cancels an approval"; its components list `docs/designs/issue-watcher-setup.md:566,645`. Master `issue-watcher-setup.md:566` is the "Leave an approved issue alone" rule. The 823 findings never name 775 (grep for "775" in 821/822/823 findings: no hit).
- Consequence: the "Conflicts with other open issues" section is incomplete, and suggested action (4) ("this item owns ... inside issue-watcher-setup.md, while #774 owns the other files") ignores a second claimant on the same file. Add #775 (same-file overlap, section 13 text; no hard order, but the rewrite and option (a) edit one file and need one owner or a stated order).

## Re-checks that held (no defect)

821:
- `record.py:34-37` six states; `record.py:370-378` `save` rewrites whole file; `reset_entry` `record.py:706-720` is the only removal, for `abandoned`/`unknown` only (`_RESETTABLE` `record.py:448`); `record.py:668` and `:545` as cited; no 1 MiB constant besides `cycle.py:78` (`_APPROVERS_MAX_BYTES`) and `audit.py` `ROTATE_BYTES` 5 MiB.
- Runbook `issue-watcher-setup.md:678` FU-11 row and `issue-watcher.md:870` match; 2,200/year matches `DAY_CAP = 6` (`cycle.py:36`, 6 x 365 = 2190).
- No `max_in_flight` anywhere in `src/superclaude/cli/issue_watch` (grep empty); `dispatch.py:103` `_OPEN_STATES`; SPEC.md:235 is FR-33 with the listed states and "an unreadable file counts".
- #717 review: "W7/W13 at their triggers" and "W13 a measured size trigger" are in the 2026-11-24 comment; PRs 447, 448, 485, 548, 707, 759 are all in its table. Techref rows 944, 1965, 1990 exist.
- #770 body line "use the existing `dispatch.json` store" is as described. P3 and "medium, S" are reasonable.

822:
- `first_run.py` restart step (lines ~292-308): `record.FileStore(config.state_dir).load()` in the same process, a second `cycle.run_cycle(..., True)`, and a byte compare of the store. It does not restart anything. Correct as the finding says.
- `cycle.load_config` is called by `cli.py:96` (via `_load_config`, used by `check-config` at `cli.py:204`), by `first_run.py:233`, and by the `run-all` path (`dispatch.py:232, 272, 456`, plus first-run). The network check is `cycle.py:293-295`; `NETWORK_FS_TYPES` `cycle.py:49-52`; it came in with PR 447 (commit 4c93b6c73, 2026-11-08, first commit to add the symbol).
- tmpfs/ramfs are not in the deny-list, so a tmpfs `state_dir` passes every automatic step. Real mountinfo here: `/` is overlay, `/home/coder` is ext4, consistent with "overlay must not be refused".
- Tests: `test_cli.py:483` ("network filesystem" in output) and `test_cycle.py` fs_type_of block exist; `test_cli_e2e.py:63-72` `assert_local_filesystem` reads real `/proc/self/mountinfo` while `test_cli.py`, `test_no_text.py`, `test_concurrency.py` patch `_read_mountinfo`, so the "S, not XS" reason holds.
- #717 review: W14 before W5 appears in the body (item 5, line 182) and the comment (item 3, "Internal order"). No FU-12 decision in the plan folder (only techref rows 944, 1966, 1990). No duplicate open issue for a local-filesystem check (searched all open bodies for tmpfs, "network filesystem", state_dir).

823:
- Runbook is 713 lines; sections 16 (`:685-699`) and 17 (`:701-713`), the `:706` auto-enable, `:713` fallback sentence, `:283` restart advice, `:543` created_at rule, `:678-679` FU-11/FU-12 rows all match.
- Six-field cron line is still on master: `issue-watcher-setup.md:281` (section 8.7) and `:669` (FU-2 row in 15.3). SPEC.md:326 is FR-69 and SPEC.md:355 is L-02 (five-field cron), as cited. 774 does not edit that file (its components list names it as an overlap reference only).
- Issue 774 Out of Scope text is quoted correctly ("We suggest W15 owns that rewrite and this issue owns the other lines") and its last acceptance criterion links W15 "without taking over its runbook rewrite". 774's A.6 edits `issue-watcher.md:3`; A.8 covers cadence in `issue-watcher-zero-setup-coder-handoff.md:23` and `issue-watcher.md:15`.
- Backlog-review comment on #717 (item 6 and "Internal order") ties W15 to actual captured steps, to the conflicting enable instructions reported on #450, and to #442's open guard observations ("W10/W15's evidence boundary"). The finding states this accurately.
- `.dev/issues/442/observation-runbook.md` is the launch-level guard observation runbook (title confirmed); its only hit for cron/enabled/issue-watch is the `LL-TURN` row at line 493; `handoff-runbook.md` has none. The "looks like a mix-up" claim is fairly hedged as UNVERIFIED.
- Plan facts: SPEC.md:45, 69, 200, 501, 569 match their descriptions; DECISIONS.md:553 ("Status after PR 700 ... moot") and DECISIONS.md:80 ("PR B", "PR E") exist; `docs/designs/orchestrator.md` is absent on master; `docs/designs/issue-watcher-live-test.md` is absent. #450 is CLOSED COMPLETED on 2026-11-24 and its closing comment lists the three leftovers as the finding says (including the six-field-adjacent contradiction of 14.1 vs 17).
- PRs: 754, 707, 485, 548 all touched `issue-watcher-setup.md` (1, 33, 52, 2 inserted lines) with the stated commits; 700, 729, 685 merged as cited. P2 and "medium, M" are reasonable given the build order (W15 after live test, before W12).

## Notes (non-blocking)

- 821: "failed" is listed with `claimed`/`abandoned` as entries whose removal allows a second launch. A `failed` entry already allows a retry (`record.py:545`, `cycle.py:997-998` backoff); dropping it loses `attempts` and backoff rather than at-most-once. The conclusion (do not prune naively) stands.
- 821: action (1) does not itself say `claimed` entries that #770 expects the coordinator to adopt must be kept, though the Conflicts section says "action (1) covers it". Add the words to the action.
- 821: #809 (W1 baseline "records every issue ... as seen") may add stored records that grow the store; not named. Speculative (storage place not stated), so a note only.
- 822: the finding says #774 overlaps "the same runbook text that says FU-12 is not built (line 679)". 774 does not mention FU-12 or line 679; "no conflict" is still right, the overlap wording is loose.
- 822: SPEC.md:200 is FR-10 (the cron entry), not a statement that the daily path moved to `run-all`; the point stands from `issue-watcher-setup.md:713`.
- 822: the #717 review (comment, item 3) says to "gather W14's persistence facts" before W5's restart test, while the finding suggests dropping the wait for "per-host facts". Defensible (the deny-list extension needs no facts), but the finding could say so against the review text. P3 also sits against W14 being a first-part item in the #717 build order (body line 187) and the gate ordering before W5; the finding does acknowledge the order.
- 822: `cycle.py:207-208` is the docstring line for "unreadable mountinfo skips the check"; the code is `cycle.py:294` (`if mountinfo is not None and ...`). Wording only.
- 823: other open issues touch the same runbook text more loosely: #815 (W7: "`check-config` or the runbook states the scopes") and #811 (W3 configurable interval changes the cron instruction, section 8.7). Worth one line each next to the 775 fix.
- 823 and 821 and 822 all cite `.dev/issuecleanup/a717/5/analyze/analyze-report.md`; not re-run, not needed for the claims above.
