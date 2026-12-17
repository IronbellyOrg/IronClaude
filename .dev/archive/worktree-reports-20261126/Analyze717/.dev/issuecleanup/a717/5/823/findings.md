# Findings: issue 823 (W15, update the owner runbook to the unified design after the live test)

Checked 2026-11-24 against master f2894fc44 in `/home/coder/workspaces/worktrees/IronClaude/Analyze717`. Command run: `/sc:analyze src/superclaude/cli/issue_watch --focus architecture --depth quick` (report: `.dev/issuecleanup/a717/5/analyze/analyze-report.md`).

## Relevancy

The need is real, and part of the text has moved on.
- The runbook `docs/designs/issue-watcher-setup.md` (713 lines) still carries two stories. Sections 7, 8, 14 and 16 are the hand-run rollout (shadow run, lock test, restart test, set `enabled`, install cron: `issue-watcher-setup.md:685-699`). Section 17 (`:701-713`) describes the automatic path through `run-all` and the first-run check, which sets `enabled` itself (`:706`). Section 17 says the manual steps "remain valid as a fallback" (`:713`).
- Issue 774 (open, 2026-11-24) reports the contradiction (section 14.1 says no cron entry and `enabled` false until a live test, while section 17 enables on a passing automatic check) but deliberately leaves that rewrite to this item: its Out of Scope says "We suggest W15 owns that rewrite and this issue owns the other lines", and its acceptance criterion links the contradiction to W15 "without taking over its runbook rewrite". Issue 450 (closed completed) reports the watcher live and the cron installed, so the runbook's "never run live" statements are stale.
- Small runbook fixes already landed: PR 754 (commit a7ae3dd30, wording), PR 707 (commit 2ea524514, the section 17 text and the `Approved` field), PR 485 (commit 91375feb1, rollout checklist), PR 548 (commit d4d1662a8). None is a rewrite from captured steps of a live run.
- "After the S17 live tests": S17 is a stage of the private plan (`/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:501`, "S17 live tests, then enable one throwaway repo"). Its stage completion is UNVERIFIED. No S17 go/no-go record file exists on master, and the live-test record file named by issue 450 (`docs/designs/issue-watcher-live-test.md`) is absent (checked with ls). The rollout was closed on 2026-11-24 by substituting automatic first-run checks (per the 717 backlog review, which I did not re-derive), so there may never be a hand-run S17 record to copy "real captured steps" from. UNVERIFIED.
- "The issue 442 runbook" is `.dev/issues/442/observation-runbook.md` (merged by PR 685, 2026-11-20). Its title and first lines show it is the launch-level guard observation runbook (OB-H1 to OB-CTX); it has one line that mentions enabled/cron/issue-watch and `handoff-runbook.md` has none (grep count 1 and 0). It does not describe switching a repo on or off, so naming it as a target looks like a mix-up. UNVERIFIED which text the item's author meant.

## Value

- What it gives: one runbook a person can follow to switch a repo on and off, which matches how the watcher is actually run now. It is the only place the owner steps are written down.
- What depends on it: #774 hands the 14.1 versus 17 contradiction in `issue-watcher-setup.md` to W15 (its A.6 itself edits the status line of `issue-watcher.md`, not the runbook); the zero-setup goal (a person does not guess which section wins) rests on it.
- Without it: a reader following sections 7 to 8 does hand steps the automatic path already does, and may leave `enabled` false or set a six-field cron line. The contradiction sends a new reader to the wrong steps.

## Contradictions

- Plan dependency that no longer holds. SPEC.md:69 and SPEC.md:569 say PR E (runbook rewrite) is unbuilt and no builder starts PR B or PR E before the amendment of `docs/designs/orchestrator.md` merges. PR 700 deleted that design doc from master (SPEC.md:325, FR-68 "SUPERSEDED BY PR 700"; DECISIONS.md:553), and PR 729 recorded that #707 is the design. So the gate "PR E waits for the amendment" points at a file that is not on master, and "PR E" is a name from Clay's design (DECISIONS.md:80), not a current stage. The issue's own Watch out already says the name's status is unclear; this confirms it is superseded.
- The plan already assigns two runbook edits elsewhere: FR-69 (SPEC.md:326, fix the six-field cron line in `issue-watcher-setup.md`) and L-02 (SPEC.md:355, five-field cron line). Coder PR 526 later changed the managed entry to every minute (per issue 774 A.8, UNVERIFIED on a live host). The six-field line `0 */5 * * * *` is still on master (`issue-watcher-setup.md` section 8.7 and FU-2 in 15.3; FR-69 and L-02 are plan rows only, #774 does not edit that file), so W15, as owner of the rewrite, must carry that fix and use the current cadence.
- W15 says "the S17 record names the PR" while SPEC.md:45 says "The watcher is not switched on before S17"; master and issue 450 say it is live. Plan and reality disagree; the item's trigger text is stale rather than its goal.
- No conflict with WORKER-CONTRACT.md. Its issue pipeline duties (`~/.claude/WORKER-CONTRACT.md`, section 4) are not runbook text.

## Conflicts with other open issues

- #774 (docs refresh for the watcher and coordinator): partial overlap, already divided. #774 edits other files (A.6 the status line of `issue-watcher.md:3`, A.8 the cadence in `issue-watcher-zero-setup-coder-handoff.md:23` and `issue-watcher.md:15`) and leaves the 14.1 versus 17 rewrite of `issue-watcher-setup.md` to W15 (its Out of Scope and acceptance criteria). No ordering between them is required; W15 needs only to take the cadence statement where it appears in the setup runbook.
- #775 (a comment on an approved issue should not silently cancel the approval, open): same-file overlap. Its option (a) edits `docs/designs/issue-watcher-setup.md` (lines 566 and 645 on master, the "leave an approved issue alone" rule and risk R17) to say what cancels an approval. No hard order, but W15's rewrite and #775 (a) edit one file, so they need one owner or a stated order. Looser overlaps on the same runbook: #815 (W7, "`check-config` or the runbook states the scopes") and #811 (W3, a configurable interval changes the cron instruction in section 8.7).
- #777 (map the watcher and coordinator chain and decide what to automate): overlap in intent; a map would feed the runbook.
- #717 (umbrella) and #716 (coordinator follow-ups): W15 sits late in #717's build order ("after the live test", before W12); #716's work changes the coordinator steps the runbook describes, so a rewrite before it lands may need redoing.
- #442 (guard live observations, open): the item names its runbook, and the #717 backlog review (item 6 and its internal-order line) ties W15 to #442's guard observations and "W10/W15's evidence boundary". Not a blocker, but the owner should say which 442 text W15 means.
- #450 is closed (rollout done), not open.

## Recommended priority

P2: the runbook is the owner's only guide and it contradicts itself and the live state today; but the real-captured-steps part cannot start until a live record exists, and the contradiction it fixes is one #774 explicitly hands to this item.

## Recommended complexity and size

medium, M: documentation only, but it touches a 713-line runbook, needs real captured output from a live host (not available to an unattended worker), and must stay in step with #716 (and respect the file split with #774).

## Suggested action

keep open with changes: (1) replace the gate "after the S17 live tests" with "after a real first-run/enable record from a live host exists" (no wait on #774); (2) drop "PR E" as a name and the dependency on the deleted orchestrator design; (3) ask the owner which issue 442 text was meant (`.dev/issues/442/observation-runbook.md` is the guard observation runbook, not a switch-on/off runbook) and keep it as a target only if the owner confirms; (4) state that this item owns the 14.1 versus 17 contradiction, the six-field cron line and the cadence wording inside `issue-watcher-setup.md`, while #774 owns the other files; (5) settle with the owner whether #775 option (a) lands before the rewrite, inside it, or after it, so two PRs do not edit `issue-watcher-setup.md` lines 566 and 645 at once. The owner decides.
