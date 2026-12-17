VERDICT: FAIL
821: PASS - every code, doc, plan and issue claim re-checked; suggested action (1) holds against cycle.py _examine and record.py.
822: FAIL - the "no contradiction" claim and the load_config blast-radius claim miss existing tests and callers that the suggested action would hit.
823: PASS - the conflicts with #775, #815 and #811 and suggested actions (1) to (5) all check out against the source and live issues.

## Blocking defects

### 822-B1: tests pin the opposite of the suggested change, and the "Contradictions: none" claim misses them
- Evidence: `tests/issue_watch/test_cycle.py:498-501` (`test_network_fs_deny_set_is_the_design_list__df23`) pins `NETWORK_FS_TYPES` to exactly the seven network types. `tests/issue_watch/test_cycle.py:520-525` (`test_load_config_allows_other_filesystems__df23_df53`) lists `tmpfs` among the types that must be allowed. `docs/designs/issue-watcher.md:75` and `:143` record the design as "Network-FS deny-list", and `:80` says PF-048 was deferred to FU-12.
- The finding says "None with a recorded decision". Two tests tied to design findings DF-23 and DF-53 assert that tmpfs is accepted and that the deny set is the design list. The suggested action ("extension of the existing deny-list" for tmpfs and ramfs) reverses both.
- Consequence: the Contradictions section is wrong. The action must say that adding tmpfs to `NETWORK_FS_TYPES` breaks the pinned-set test, so a second set is needed or the pin changes by owner choice, and that the tmpfs-allowed test case must be flipped. The "a few lines plus tests" size is still about S.

### 822-B2: the suggested placement in `cycle.load_config` reaches more than the finding says, which is a safety point
- Evidence: `cycle.load_config` is called from `cli.py:127`, `:184`, `:204`, `:231` and `:340`. `cli.py:184` is called with `platform=False` and `cli.py:204` is the one the finding cites (check-config). `dispatch.py:232`, `:272` and `:456` and `first_run.py:111`, `:168` and `:233` also call it. The finding lists only check-config, the first-run check and `run-all`.
- A refusal there is `config_invalid`, exit 2, on every command that loads the config. That includes the `once` cron path and `status`, not only check-config. The issue text says "refuse or warn" for `check-config`.
- Consequence: a live host whose `state_dir` is on tmpfs would stop every cycle after the change instead of getting a check-config warning. The action should say this, or choose a warning in check-config and the first-run check only. The finding does not weigh this.

## Notes (no change to action, priority, size or safety)

- 821: the "closed only" prune rule does not discuss a closed issue that is later reopened. After the prune it has no entry, and the next cycle examines it from state None. `_examine` sends it to `_claim` only if an own marker exists after approval (`cycle.py:1009-1010`). Otherwise it can launch. It is an edge worth one line in the issue.
- 821: all line cites check out (`record.py:34-37`, `:370-378`, `:538-546`, `:654-669`, `:693-720`, `cycle.py:78`, `:976-998`, `audit.py:108`, `dispatch.py:103`, `:223-238`). SPEC.md:235 FR-33 says what the finding says. The #717 review item 5 does say W13 needs "a measured size trigger", and its internal-order line puts W7/W13 "at their triggers", so P3 is consistent. #770 does say it uses the existing `dispatch.json` claim list (its question 2 and its `record.py` file note), so keeping `claimed` entries is right. #716 is open.
- 822: "#774 overlaps on the same runbook text (line 679)" is wrong. #774 leaves `issue-watcher-setup.md` to W15 (its Out of Scope and acceptance text). The real overlap on the FU-11 and FU-12 rows (`issue-watcher-setup.md:678-679`) is with #823 (W15), and 821 has the same gap. No action changes.
- 822: #717 review item 3 says to gather W14's persistence facts before W5. The finding's "drop the wait for per-host facts" is a narrower reading than that. The finding should say so. The owner decides.
- 822: the restart-step claim is correct. `first_run.py:292-308` reloads the store in the same process and runs a second dry run. Line 233 calls `cycle.load_config`. The cites `cycle.py:49-52`, `:153-182` (the finding says 149-183) and `:293-295` are right, and PR 447 is commit 4c93b6c73. The `test_cli_e2e.py:63-72` point is also right (the check is at `:65-73`). "This host's root is overlay" was not checked.
- 823: all checked claims are true.
  - SPEC.md lines 45, 69, 325, 326, 355, 501 and 569, and DECISIONS.md lines 80 and 553 (which calls the PR B and PR E gate "moot"), say what the finding says.
  - `issue-watcher-setup.md` has 713 lines and the lines cited are right: 281 (the six-field cron line in 8.7), 283, 566, 579, 645, 669, 678, 679 and 701-713.
  - `docs/designs/issue-watcher-live-test.md` is absent.
  - `.dev/issues/442/observation-runbook.md` is the guard observation runbook; `handoff-runbook.md` has no enable/cron/issue-watch hits.
  - Commits a7ae3dd30 (#754), 2ea524514 (#707), 91375feb1 (#485) and d4d1662a8 (#548) exist, and #485 and #548 do touch `issue-watcher-setup.md`.
  - #774 lines 59 and 78 give the 14.1 versus 17 rewrite to W15.
  - #775 option (a) names `issue-watcher-setup.md`, with R17 at lines 566 and 645.
  - #815 ("`check-config` or the runbook states the scopes") and #811 (the cron/`crontab -l` change) overlap as described.
  - #442 is open and #450 is closed completed.
- 823: possible extra runbook overlaps not named. #816 (W8, alert) and #820 (W12, FU-10 review) may touch sections 12 and 15. #761 lists `issue-watcher-setup.md` among the docs to check. The finding names #775, #815, #811, #774 and #777, which is enough for the action.
- No missed duplicates for any of the three in the open-issue list (`gh issue list --state open --limit 300`). The 821, 822 and 823 issue bodies are copies of #717's W-item text; their bodies also contain sibling W14/W15 text.

## Worker note after the third review (not part of the reviewer report)
The fix-cycle cap (2 fixes, 3 reviews) is reached. The two 822 defects above were checked by the worker against tests/issue_watch/test_cycle.py:498-525 and the load_config callers, and 822/findings.md was corrected after this review. That correction was not re-reviewed, so the verdict above stays FAIL.
