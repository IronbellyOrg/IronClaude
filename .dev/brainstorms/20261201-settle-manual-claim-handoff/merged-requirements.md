---
adversarial_status: not-run
---
# Merged Requirements: settle a manual-claim handoff (issue 985)

## Method and deviations
Unattended single pass. Waves 0, 1, 2A done directly (gh and git show reads). Wave 3 was NOT delegated to sc-adversarial-protocol: five options were compared inline against the two safety properties. No Opus model was used. No convergence score exists. Treat the ranking as one reviewer's, not a debated result.

## Evidence (PR #968 head 4dcecd0ad, read via git show)
- handoff.py `create`: `any(r["state"] != "settled" ...)` returns blocked `handoff-open`.
- handoff.py `_check_move`: `handed-off` to `settled` needs `outcome != ready` (`settle-not-allowed`).
- claim.md Wave 8: failed handoff "a person settles it"; manual text says ready handoff "stays open ... until the owner decides".
- WORKER-CONTRACT H2: blocked or failed outcome is reported, starts nothing, closed by `handoff-mark --to settled`. H3 needs the watcher `claimed` entry.
- orca_worktree.py `cmd_launch`: already_launched refusal, enforcement check, pending nonce; writes launch-result.json and a worktree.json entry; touches no handoff and no adoption row.
- UNVERIFIED: the watcher code that calls the claim; whether the `claimed` entry exists when Wave 8 runs; handoff.py `_validate_setup` rules for a non-ready record with path fields; the `launch` code after line 1990.

## Options
| Option | Never starts twice | Approvals stay with coordinator | Fixes blocking | Cost and risk |
|---|---|---|---|---|
| (a) no handoff for manual claims | Yes (launch guard only) | Yes | Yes | Detection must be right: a watcher claim wrongly seen as manual silently gets no agent. No Task or Dispatch for manual work. |
| (b) person settles a ready handoff | Yes if limited to state handed-off, under lock and revision check (coordinator's start-reserved from settled is a refused backward move) | Yes, settle is not an approval | Yes | Needs a new transition and a closed settle reason in the record. Person can settle by mistake while a coordinator is about to adopt. |
| (c) coordinator adopts on next wake | Relies on H4 foreign-agent block | No: skips the watcher approval evidence that H3 reads | Only if the coordinator acts | Breaks the grant gate; double start risk with a manual launch, saved only by H4. Rejected. |
| (d) expiry | Weak | Yes | Eventually | A down coordinator keeps records by design; a timer could settle a handoff the coordinator was about to start. Rejected as the main fix. |
| (e) write a `blocked` handoff for a manual claim, and let `launch` settle it | Yes: never ready, so no coordinator path can start it | Yes | Yes, in one person step they already run | Uses existing vocabulary (outcome blocked, closed reason `manual-claim`) and the existing person-settle path. Small code. Same detection need as (a). |

## Recommendation
(e) with a narrow (b) backstop.
1. Wave 8: when the claim finds no watcher `claimed` entry for the issue, run handoff-create with `--outcome blocked --reason manual-claim` instead of `ready`. It keeps the audit trail and never reaches H5 to H9.
2. `launch` (a person's command), after it returns `launched` for that worktree, settles the open `manual-claim` blocked handoff of the issue through the existing `mark` path. Failure to settle is a warning, never undoes the launch.
3. Backstop for records already written ready (current PR #968 behaviour) or a wrong detection: allow a person to settle from `handed-off` only, for a ready record, with a closed settle reason (`person-abandoned` or `manual-launch`). Lock plus revision check keep it race safe against H7. Skip this part if the owner wants fewer moving parts; then those records need a one-time hand edit.
4. Failing safe: if the watcher store cannot be read, keep today's behaviour (ready) and warn.

## Why not the others
(c) bypasses the watcher grant evidence. (d) acts on elapsed time, not facts, and can race a returning coordinator. (a) alone loses the audit record and has the same detection risk without the settle loop. (b) alone leaves every manual claim needing a second command.

## Files a plan touches (all exist only at the PR #968 head until it merges)
- src/superclaude/skills/sc-issue-protocol/refs/claim.md (Wave 8 and final output lines)
- src/superclaude/skills/sc-issue-protocol/SKILL.md (Wave 8 line)
- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py (cmd_launch settle step, claim detection helper)
- src/superclaude/cli/issue_pipeline/handoff.py and cli.py (only for backstop (b))
- src/superclaude/core/WORKER-CONTRACT.md (H2 line: manual-claim reason)
- tests/issue_pipeline/test_handoff.py, test_handoff_cli.py, test_handoff_concurrency.py; a new launch-settles test
- the plugins/ mirror and `make sync-dev`, per repo rules
