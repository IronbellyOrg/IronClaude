VERDICT: FAIL
818: PASS
819: FAIL
820: PASS

Re-checked 2026-11-24 around 21:20Z against the live issues (#717 and its comments, #818 to #820, #450, #753, #442, #698, #722, #774, #788, #816, #814, #821, PR 707, 729 and 759), the code in src/superclaude/cli/issue_watch/, the designs, WORKER-CONTRACT.md, the unify plan files, and the live state under ~/.local/state/superclaude/issue-watch/IronClaude/ and ~/.config/superclaude/issue-watch.d/. All reads were read-only.

## Blocking defects

### 819-B1. Conflicts section omits where the fixture and real-reply capture is already assigned, so suggested action (1) may create a duplicate
- Statement (819 Conflicts, last line "no duplicate of W11"; Suggested action 1): "first step is to capture Orca's real launch reply and fix the id parse (a separate P2 item may be better)". The Conflicts section does not name #823 (W15), #774 or #813 (W5).
- Evidence:
  - The #450 closing comment (2026-11-24T13:00:43Z) says the 20 `_assumed_shape` fixtures were not replaced and that "the review says issue #717 already carries this (its items W4, W10, W11, W15)".
  - Open #774 (docs refresh) lists "Replacing the 20 assumed test fixtures ... which #450 says #717 carries" as excluded work.
  - Open #823 (W15) is the "real captured steps" item.
  - W11's own text says the real argv is "confirmed by the live test".
  - Fixture count: 20 JSON files under tests/issue_watch/fixtures/_assumed_shape/ (correct as stated in the finding).
- Consequence: the reframed "capture Orca's real launch reply and fix the parse" step overlaps work that #450, #774 and #717 already assign to W4, W10, W11 and W15. A separate P2 issue would duplicate it, and the finding's conflict claim "no duplicate" is incomplete. The action should say to settle this with W11, W15 and the fixture duty first (own one item, not two), and list #823, #774 and #813 as overlaps.

No blocking defect found in 818 or 820.

## What I verified (true as written)

- Live state, dispatch.json: two entries (597, 751), both `claimed`, `launches` 1, `operation_id` null, `lease_expires_at` null.
- Audit, decisions: no decision with reason `launched` (0 lines). Each of 597 and 751 has one `launch_unknown`, with `state: unknown`, at 22:12:11Z and 22:13:13Z. Each later has `claimed`: 751 at 22:19:10Z (6 minutes after) and 597 at 22:28:06Z (16 minutes after). Both match the finding.
- Cycle exits at my read: 1374 exit 0 `cycle_complete`, 2 exit 6 `lock_missing`, 2 exit 7 `launch_unknown` (1378 cycles). The findings' "1373 / 2 / 2" was a few minutes earlier; fine.
- slo_numbers (cycle.py:1497-1544): `waits` and `launched` are filled only when `reason == "launched"` (:1521); `claimed` entries only count against `launched` entries (:1533-1538). With zero `launched` decisions, `approval_to_launch_p95_s` is None and `due` is 0, so `claimed_within_lease_share` is None. `stale_count` is 0 (no `unknown` entry in the store). `cycle_exit0_share` has data: `_SLO_EXCLUDED_REASONS` is only `disabled` and `not_enabled` (:1324), so the 2 `lock_missing` and 2 `launch_unknown` cycles count as non-ok. The finding's claim that two of four numbers are None is correct.
- launch.py:319: a `launched` outcome without an operation id raises. outcome_of (:372-395) returns `unknown` for an exit-0 reply with no id (`no_operation_id`). LAUNCH_TIMEOUT_S is 120 s (cycle.py:40) and the two launch cycles took 5.5 s and 5.2 s, so a timeout is unlikely. The audit does not record the launch detail, so "reply shape does not match" stays an inference, and the finding labels it UNVERIFIED. Correct.
- cycle.py T-10 self-heal (:983-994), `_is_stale` (:1347), and the status retry list requiring `entry.operation_id` (:1445) are correct. Sole production caller of `retry_argv` is cycle.py:1451.
- Docs: setup.md:627 ("Record the mode you saw"), :628 ("Do not add a second approver before FU-6"), :673/:675/:677 (FU-6, FU-8, FU-10), :448-471 (SLO snippet; FileStore and SystemClock exist). issue-watcher.md:865/867/869, Q2 at :873, AC-9 at :889. sc-issue-claim-pipeline-flag.md:387 is D9. `docs/designs/issue-watcher-live-test.md` does not exist (no live-test file in docs/designs).
- Plan files: SPEC.md has zero "FU-6" hits; S17 is the unify plan's live run; DECISIONS.md:151-152 text matches. PR 729 (merged 2026-11-23T01:51:59Z) says the merged watcher is the design.
- #753 and the live approvers file: the file holds 3 ids. The .bak (21:26:11Z) held 2; the file was edited at 22:12:04Z (7 s before the first launch), which matches #753's account. So the "second approver" precondition was breached before the first launch. ship gate closed (`GOVERNED_LEVELS_ALLOWED = False`, launch.py:48) is correct. The 12-element argv with no permission flag is pinned (test_security_invariants.py:16, T10).
- The suggested actions, priorities (818 P2, 819 P3, or P2 if reframed, 820 P2) and sizes follow from the evidence. The 818 sibling and conflict set (#753, #442, #698, #722, #678, #761, #774) is accurate. The 820 set (#819, #816, #814, #821, #777, #757) is accurate. I found no open issue among the 140 open ones that materially conflicts with 818 or 820 and is missing.

## Non-blocking notes

1. 820 first-cycle time. The finding calls 2026-11-23T21:56:04Z "the first real cycle". It is an exit 6 `lock_missing` cycle with 0 GitHub calls. Other candidate anchors: config set `enabled: true` at 21:44:42Z (mtime of IronClaude.json); the second `lock_missing` cycle at 21:57:03Z; the first exit-0 cycle at 21:58:09Z. #717's review asks for a "verified first-enable date". The hard "due 2026-11-30T21:56Z" in action (1) should read "about 2026-11-30, with the anchor chosen by the owner". It moves the date by minutes only.
2. 819 and 820 say the "284 cycles" in #450 was the count "on the morning of 2026-11-24". It was posted at 13:00:43Z, when the audit already held 886 cycles. 284 matches the count at about 02:42Z. The explanation is unsupported; the counts (280/2/2) themselves are not contradicted.
3. 818 internal inconsistency: Relevancy bullet 8 states the live approvers file holds 3 ids (read), while bullet 10 says "UNVERIFIED: the live approvers file was not read". The file was read and holds 3 ids. Drop the UNVERIFIED.
4. 820 gap not mentioned: the audit shows only 41 cycles in the 11:00Z hour of 2026-11-24 (and 56 and 59 in the 18:00Z and 19:00Z hours, versus 60 elsewhere). Missed cron runs leave no audit line, so `cycle_exit0_share` cannot see them. Worth one line in the review. This does not change the action.
5. 819 Value: "a retry would have started a second session" holds only for a fresh launch (these entries have a null id, so no id-based retry was possible); for an id retry it depends on Orca's idempotency, which is UNVERIFIED. Wording only.
6. 818: docs/designs/issue-pipeline-fu1.md:40 gives an exact method to read CCSESSION_PERMISSIONS and CC_CLAUDE_FLAGS from a live process. The same method could record the mode for the claim session, which makes the "record the mode" half cheap. The finding says the doc does not satisfy W10, which is right; mentioning the reusable method would help.
7. 818 and 823 (W15) both cite a dead "S17 record". The rename to the live-test record should be done once for both (and #813, #814, #819, #820).
8. Possible extra overlaps, not required: #770 and #772 (a coordinator-started worker and any opened governed level change what the permission mode must cover) for 818; #810 (W2) for 819 (a second launch path from the poll that needs the same unknown-outcome rule).
9. Line numbers: WORKER-CONTRACT.md:57 does not hold the owner-decision rule quoted in 820 (it is a /sc:implement Ruling line); the rule is stated elsewhere in that file. The cited WC-6 lines 73-75 are right. Other cited file:line values (launch.py:136-157, :160-173, :372-395; cycle.py:1200-1204, :1343-1357, :1446-1458; generate.py:233-247; stage_predicates.py:130-137, which lives in src/superclaude/cli/issue_pipeline/) matched.
