VERDICT: FAIL
818: PASS
819: FAIL
820: FAIL

## Blocking defects

### D1 (issue 819, W11): the live store contradicts "the need is demonstrated live" and the P2 reason

Statement (819 findings, Relevancy "Real occurrences" and the intro line "The need is demonstrated live"; Value "removes the person from the 24-hour stale unknown path"; Priority "the need is real (2 live occurrences)"; Relevancy "the manual half already exists"):
the two live `launch_unknown` cycles are presented as evidence that a retry is needed. The findings mark "whether those entries were retried" as UNVERIFIED, but the live state was readable and settles it.

Evidence (read-only, `~/.local/state/superclaude/issue-watch/IronClaude/`):
- `dispatch.json` has two entries, 597 and 751. Both are `state: claimed`, `launches: 1`, `operation_id: null`. There is no `unknown` entry and no stale entry.
- `audit.jsonl`: decision `launch_unknown` for 597 at 2026-11-23T22:12:11Z and for 751 at 22:13:13Z. Then decision `claimed` for 751 at 22:19:10Z and for 597 at 22:28:06Z. So both sessions did start, and the existing T-10 self-heal (`cycle.py:983-994`) settled both in 6 and 16 minutes with no person acting.
- The IronClaude audit holds zero decisions with reason `launched`. Counts: 2296 already_dispatched, 1368 level_gated, 1334 approval_before_trigger, 13 not_approved, 2 launch_unknown, 2 claimed, and a few read-failure reasons. So 2 of 2 real launches ended `unknown`, with no operation id parsed.
- `launch.py:372-395` (`outcome_of`) returns `unknown` for exit 0 when the reply has no recognised operation id, not only for a lost reply. `launch.py:67-73` says the id key path is `[PROPOSAL, UNVERIFIED]`. Both live cases are consistent with the assumed reply shape not matching Orca's real reply (the FU-1 problem), not with a lost reply.
- `status_report` prints a retry argv only when `entry.operation_id` is set (`cycle.py:1445`). With a null id there is no printed manual retry either.

Consequence:
- The "need" is not demonstrated. In both live cases a retry would have started a second session, because the first had already started. That is the exact risk the item's own Watch-out names.
- The Value bullet is wrong for the live data: no person was needed and nothing went stale.
- "The manual half already exists" holds only when an id was parsed, and it was not.
- Priority P2 rests on "2 live occurrences". It must be re-argued. P3, or P2 reframed as "capture Orca's real launch reply and fix the parse", are the candidates.
- The suggested action must lead with the real finding: every real launch so far ended `unknown` with a null id and then self-healed. The first step is to capture the real reply, and a retry is then only a possible later step. Size may stay M but the order of work changes.

### D2 (issue 820, W12): `slo_numbers` cannot produce the four numbers from the live audit, so "simple, XS" and the action are wrong

Statement (820 findings, Relevancy "The inputs still match the live design ... UNVERIFIED: that the live audit log carries `approved_at` on `launched` lines"; Recommended complexity "simple, XS: run the existing snippet and write one dated entry"; Suggested action (2)).

Evidence:
- `cycle.py:1520-1527`: `approval_to_launch_p95_s` and `claimed_within_lease_share` are built only from decisions whose reason is `launched`, plus `claimed` lines for the same issue.
- The live IronClaude audit has no `launched` decision (counts under D1). The only real launches were recorded as `launch_unknown`, then `claimed`.
- Running the owner snippet (`setup.md:448-471`) today would print `approval_to_launch_p95_s=None` and `claimed_within_lease_share=None`. `stale_count` would be 0. Only `cycle_exit0_share` has data: 1370 `cycle_complete` exit 0, plus 2 `launch_unknown` (exit 7) and 2 `lock_missing` (exit 6), which is 1374 cycles.
- The `orchestrator-sandbox` audit has one `launched` decision, but that is a sandbox, not the real host.

Consequence:
- The review as written yields two empty numbers out of four, so "Done when: a written review of the four numbers" cannot be met by running the snippet.
- Size is not XS. Either `slo_numbers` is changed to count an `unknown` entry that later becomes `claimed` (a small code change plus tests, so S), or the review waits for the reply-shape fix from D1 and W11. The action must name that choice (owner decision) and the dependency on W11/D1.
- The UNVERIFIED hedge in the findings is now resolvable: the answer is "no `launched` lines".

## Non-blocking notes

818 (PASS):
- All cited code and doc lines check out: `launch.py:48`, `:136-157`, `:67-73`; `test_security_invariants.py:16` (T10); `setup.md:626-628`, `:673`; `issue-watcher.md:43`, `:865`; `DECISIONS.md:152`; no FU-6 in the unification SPEC or FOLLOW-UPS. The live-test record is absent on `origin/master`.
- The "second approver is already possible (UNVERIFIED)" point is now verified. `~/.config/superclaude/issue-watch.d/IronClaude-approvers.txt` has 3 ids (`orchestrator-sandbox` 2, `Coder` 1, `IronOrca` 1). The FU-6 precondition ("no second approver") is already breached live. This supports the findings' advice to drop the "block" half and does not change the action.
- The IronClaude config was enabled by hand (`IronClaude.json.bak.20261123` has `enabled: false`; `first-run.txt` says `failed config: worktree_invalid`). Two real claim sessions (issues 597 and 751) already ran with an unrecorded permission mode. Worth one sentence under Relevancy. It makes the record more urgent but does not change P2, because the ship gate held (1368 `level_gated`) and only `--pipeline none` prompts were launched (`launch-prompts.json`).
- The #698 overlap is real but imprecise. `_is_allowed_actor` (`stage_predicates.py:130-137`) belongs to the plan-approval path in `issue_pipeline`, not the watcher's claim approval (`approval_of` in `issue_watch/predicates.py`). The shared point is that the approvers file is also read by `issue_pipeline/cli.py:274` (#753 review). Say that.
- "Issue 753 is blocked in spirit by it" (Value) sits oddly with the Contradictions bullet saying W10's block refuses what #753 orders. The #753 review says it has no hard prerequisite. Reword.
- The "#717 review point 5" cite is off. W10 evidence is in point 3 and W11 is in point 5.
- Related open issues that could be added: #678 (launch-level guard, bare `claude <prompt>` escape; only matters once governed levels open); #773 and #776 (both hold the approver-rule question for #698); #775 (approval silently cancelled by a comment, relevant to the approver set).

819:
- Other open issues not in Conflicts: #788 (Coordinator C7) designs the same "unknown outcome: ask Orca once, retry only with the same request id, escalate on the second failure" rule for `worker-start`, and #716 S02-F25 carries it. It is a different launch path, but one owner decision on Orca idempotency should serve both. Cite it.
- The code and doc cites check out: `cycle.py:1200-1204`, `:983-994`, `:1347-1355`, `:1446-1458`; `record.py:599`; `launch.py:160-173`; `issue-watcher.md:748`, `:873`, `:889`; `setup.md:523-526`; `test_cli.py:953`; D9 at `sc-issue-claim-pipeline-flag.md:387`; WC-6 covers `worker-start --retry-of`, not `--retry-launch`. 20 fixtures under `_assumed_shape`.

820:
- The seven-day date is now verifiable. The first real cycle is 2026-11-23T21:56:04Z and the cron has run every minute since, so the review is due 2026-11-30T21:56Z. This matches #717's closing review ("schedule W12 from a verified first-enable date"). The findings' "due 2026-11-30" is right.
- "284 cycles (280 exit 0)" is copied from the #450 closing comment. The live IronClaude audit has 1374 cycles (1370 exit 0) by 2026-11-24T21:13Z. All three findings repeat 284. Use the live count or drop it.
- The two `lock_missing` cycles are the first two cycles at 21:56 and 21:57 on 2026-11-23, before the lock file existed. They are explained, not "uninterpreted".
- Other open issues not in Conflicts: #816 (W8) also makes `issue-watch status` read the audit log, so an optional W12 `status` field overlaps it. #814 (W6) checks that every cycle ends with exit 0 or a named reason, which overlaps the exit-0 share.
- `test_slo_helper.py` has 14 tests and 6 `slo_numbers(` calls, not "5 test functions". Immaterial. The snippet's file names (`audit.jsonl` and `.1` to `.4`, rotation at 5 MiB) and `FileStore.load` and `SystemClock` exist.
- The audit file grows about 1.9 MB a day (mostly repeated `level_gated` and `already_dispatched` lines), so seven days stays inside the four rotations. No issue is needed, but it is relevant to #821 (W13).
