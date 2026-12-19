VERDICT: FAIL
818: FAIL (1 blocking defect: the open-issue conflict list leaves out two issues that overlap its "second approver" half)
819: PASS
820: PASS

## Blocking defect, 818

Statement (818 findings, "Conflicts with other open issues"): the list names #753, #442, #717 siblings, #761 and #774, then says "Checked with `gh issue list --state open`", with no other overlap.

Evidence: I read the live open list and the bodies.
- #698 (open, "Release-worker and plan-approval checks rest on text matching and an assignee shortcut"), finding 2: `_is_allowed_actor` (`stage_predicates.py`) accepts a comment author who is in the issue's assignee list OR in the approvers file. So an approver set that W10 would "refuse or flag a second approver" on is not the only way to become an approver. A check that only counts the approvers file is bypassed by the assignee path, and W10 would have to be settled together with #698.
- #722 (open, "The owner and the AI helpers share one GitHub login: decide how to tell who approved"): on one shared login (`ironbelly`) "per-actor" checks cannot tell a person from an agent. That bears directly on what FU-6 ("per-actor permission checks inside the launched session") can mean and on any "second approver" rule.
- Neither number appears anywhere in 818's findings. The finding does not say "none found", but its list reads as complete and it is not.

Consequence: the conflict claim is incomplete in a way that matters to the suggested action. Action (2) ("flag, never refuse, only when the recorded mode is checks-off") needs a clause that W10's approver half is sequenced with #698 item 2 and #722, or is dropped in favour of them. Fix: add #698 and #722 to the conflicts section and one line to the suggested action. Priority P2 and size (medium, S) can stand.

## What I verified and found correct (all three)

- States: #818, #819, #820, #717, #753, #761, #774, #777, #442 are OPEN; #450 is CLOSED; PR 707 merged 2026-11-20, PR 729 merged 2026-11-23.
- `launch_argv` is the 12-element list (`launch.py:136-157`): orca, agent, launch, --agent, claude, --worktree, path, --surface, terminal, --prompt, prompt, --json. No permission flag. `tests/issue_watch/test_security_invariants.py:16` and `:964` pin it as T10.
- `GOVERNED_LEVELS_ALLOWED = False` at `launch.py:48`. `level_gated` skip at `cycle.py:1036`.
- `retry_argv` (`launch.py:160-173`) puts `--retry-launch <id>` before `--json`. Its only production caller is `cycle.py:1451`, inside `status_report` (starts at `cycle.py:1400`). The other callers are in `tests/issue_watch/test_launch.py`.
- `slo_numbers` (`cycle.py:1497`) and `SloNumbers` have no production caller and no CLI verb. They are used only in `tests/issue_watch/test_slo_helper.py`. The setup doc section 10.5 (`docs/designs/issue-watcher-setup.md:448-471`) says "has no command".
- `docs/designs/issue-watcher-live-test.md` does not exist. `tests/issue_watch/fixtures/_assumed_shape/` holds 20 files, matching the #450 closing comment.
- `generate.py:233-247`: approvers are the default logins plus `_maintainers(...)`; the launch account is discarded (lines 243-245). So maintainers are written as approvers, as claimed.
- #450 closing comment (2026-11-24): 284 cycles, 280 exit 0, 2 `lock_missing`, 2 `launch_unknown`; ship gate closed.
- `mark_unknown` at `record.py:599`; unknown path at `cycle.py:1200-1204`; T-10 self-heal at `cycle.py:983-994`; `_is_stale` at `cycle.py:1343-1357`.
- Doc rows: FU-6, FU-8 and FU-10 at `docs/designs/issue-watcher-setup.md:673/675/677` and `docs/designs/issue-watcher.md:865/867/869`. "Do not add a second approver before FU-6" at `setup.md:628`. Q2 at `issue-watcher.md:873`. D9 at `docs/designs/sc-issue-claim-pipeline-flag.md:387` reads as quoted.
- WC-6 in `~/.claude/WORKER-CONTRACT.md` (lines 73-75) forbids `worker-start --retry-of`; it is about coordinator Tasks, so "no conflict" is right.
- Unification plan: `SPEC.md`, `FOLLOW-UPS.md`, `DECISIONS.md` and every `VERDICT.md` have no FU-6, FU-8, FU-10 or `slo_numbers` hit. S17 does exist in SPEC.md (lines 45, 118). `DECISIONS.md` has the "allowed approver" text at about line 152. `.dev/releases/backlog/issue-watcher-zero-setup/design-comparison-655.md` line 3 records R38 (merged watcher is the design).
- The #717 closing review (2026-11-24) agrees with the findings: P2, W11 needs a confirmed operation-id dedup and a recorded owner choice, W12 should be scheduled from a verified first-enable date, and PR 759 is not W11.
- Suggested action, priority and size for 819 (P2, medium M) and 820 (P2, simple XS) are supported by the above. I found no open issue besides those named that duplicates W11 or W12.

## Notes (non-blocking)

1. 819: the finding ties "never relaunches" to FR-021 via a test docstring (`tests/issue_watch/test_cli.py:953`). In the design, FR-021 is mostly "status writes nothing". The direct contradiction with an automatic retry is acceptance criterion AC-9 at `docs/designs/issue-watcher.md:889` ("No automatic retry; `status` lists the full retry argv", FR-015, FR-021). Add AC-9 to the suggested action as a line to amend. The conclusion stands.
2. 819: `docs/designs/issue-watcher.md:41` uses "Q2" for a different decision (D2, option 3). A reader may confuse it with the W11 Q2 at `:873`. Worth one clarifying clause.
3. 818: "the second approver ... already happens" rests on generate.py plus #753's live roles. I could not read the live approvers file. Say "generated by default" rather than "happens".
4. 818: "exposure ... bounded by Pipeline None and the closed ship gate". The design's own mitigation for risks R13 and R18 is "the deployment gate and the permission mode" (`setup.md:641`, `:646`); Pipeline None limits what the claim protocol does, not what an injected text could make the session do. The finding also omits the recorded owner acceptance of "permission checks off" for the first test session (`setup.md:626`), which makes the mode question more pressing, not less. Priority P2 is still defensible.
5. 818: `issue-watcher.md` "section 2.1" is the owner-decisions section; the "no worktree and no agent" statement is stated at `issue-watcher.md:43` and `src/superclaude/skills/sc-issue-protocol/refs/claim.md:94,148`. Cite those.
6. 818: #442's OB sessions are governed (worktree-level) sessions, not the Pipeline None claim session; "can observe the permission mode at the same time" is a convenience, not an equivalence.
7. 820: the finding says `DECISIONS.md` has "only OA-25 hits" for SLO. A case-sensitive grep for "SLO" and "slo_numbers" in `DECISIONS.md` returns no hits. The conclusion (no SLO row) is the same.
8. 820: date arithmetic uses today as 2026-11-24 ("about six days"). The session context also shows 2026-11-25, which would make it about five days. Either way the due date is 2026-11-30 from the unverified 2026-11-23 enable.
9. Line numbers that are near but not exact (true statements): `cycle.py:1477-1545` for `slo_numbers` (function starts at 1497, dataclass about 1470); `cycle.py:1347-1355` (`_is_stale` spans about 1343-1357); `test_security_invariants.py:16` is the module docstring, the pinning test is at about `:964`.
