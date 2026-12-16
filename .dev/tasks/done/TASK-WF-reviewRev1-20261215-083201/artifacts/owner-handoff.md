# Owner handoff for issue 1388 (frozen head and branch names)

Written 2026-12-15. Nothing in this file was created on GitHub or in a design branch. Each patch quotes the old text exactly (checked against the live source on the date above) and gives the new text. The runbook in `docs/developer-guide/branch-protection.md` already carries the new proof command; these patches make the design copies and the issue text agree with it.

## 1. Identity design (branch `clayphi/release-identity-file`, file `.dev/designs/20261210-identity-file/design.md`)

Finding CR-01: the proof command lets the agent push a fix to the proof pull request's own head at the default level, and the closing sentence of section 13.3 is not a guard.

Patch 1a, line 337 (start of section 13.3's first paragraph). Old text:

> Opened and watched with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value> --title "proof: staging setup, do not merge" --body "<text>"`

New text:

> Opened and watched with `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800 --head proof/staging-setup-<yyyymmdd> --base <the staging value> --title "proof: staging setup, do not merge" --body "<text>"`

Patch 1b, line 352 (last sentence of the paragraph that starts "When P1 to P8 hold"). Old text:

> Fixes that `--monitor 3` proposes for a comment line are not wanted: if it would push one, stop the run and record why.

New text:

> The proof run is frozen (`--frozen-head`), so it pushes nothing to the proof head. If a vendor fix is needed, open a new proof pull request from a fresh head (runbook step R3) instead of repeating the run on the old one.

Why: at level 3 the skill applies, commits and pushes a fix with no operator step, so "stop the run" cannot be followed. `--frozen-head` caps the run at level 1, which never pushes. `--timeout 1800` matches the frozen command of the release script; it does not change the 300 second silence window.

## 2. Issue 1268 (open): the proof line in the acceptance list and the commands paragraph

Patch 2a, acceptance item 9 (the ninth checkbox). Old text:

> A proof pull request into `staging`, opened with `/sc:pr-submit --monitor 3` and closed without merging,

New text:

> A proof pull request into `staging`, opened with `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800` and closed without merging,

Patch 2b, the "Commands, in order" paragraph. Old text:

> R6 proof pull request through `/sc:pr-submit --monitor 3`

New text:

> R6 proof pull request through `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800`

The issue stays open. Nothing here says staging is ready.

## 3. Release-testing design, decision D19.2 (branch `clayphi/release-testing-skill`, file `.dev/designs/20261210-release-testing/design.md`, line 540)

Finding CR-10 (design half). The skill now waits for CI at the frozen level only when the review ends clean, report-only, at the maximum rounds or with no Augment response, and a pull request that still conflicts skips the wait with `pr_conflicting`. Old text (inside D19.2):

> it arms, polls Augment and Codex, classifies, verifies each finding, diagnoses with `/sc:troubleshoot`, waits for CI and reports;

New text:

> it arms, polls Augment and Codex, classifies, verifies each finding, diagnoses with `/sc:troubleshoot`, waits for CI only when the review ended clean, report-only, at the maximum rounds or with no Augment response (a pull request that still conflicts skips the wait with `pr_conflicting`), and reports;

The same line 540 also exists in this repository as `docs/designs/sc-release-testing.md:540` (a tracked copy with the same D19.2 text). It was left unchanged by this work: patching one copy would make the two differ, and the design branch belongs to its owner. If the owner patches the design branch, the same new text applies to the tracked copy in one step.

## 4. Issue 1276 (pull request 1311 merged): the sentence that is no longer true

Finding CR-02. Old text in the issue body:

> No new state or rebase guard is needed.

What changed: a frozen run now records the freeze in the run log (the `run_started` event field `frozen_head`), so `--resume` keeps the freeze instead of needing the flag typed again. That is new recorded state, so the sentence is reversed for the freeze. New text:

> The freeze is recorded in the run log by the `run_started` event, so `--resume` keeps it. No rebase guard is added: the skill and the command now say it never merges the base into the pull request head.

If the owner flips this choice back to the documented limit (type `--frozen-head` again with `--resume`), these change: the retype sentence returns in six texts (`SKILL.md`, `pr-submit.md`, `refs/state-machine.md`, `refs/loop-guard.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`), the `frozen_head` key leaves `rebuild_state` in `run_log.py`, the `recorded_frozen_head` field leaves `RunConfig` in `fsm.py`, and the tests added by Tasks 11 to 13 are removed. A resumed run that is not typed again would then run at level 3 and could push to the pull request head, which is the risk the record removes.

## 5. Open item OI-1: what only a person can do (issue 1268 stays open)

Code cannot do these, because each one needs an account or a machine the agents do not have. Do not mark staging ready until the parity run below prints `PARITY_OK items=21`.

The step names (R0 to R8) are those of the runbook table in `docs/developer-guide/branch-protection.md`, section "Set up the staging branch".

Status read on 16 Dec 2026 (issue 1416; read-only calls, saved as `t12-live-reads.log` in `.dev/tasks/done/TASK-WF-issueSummaryRev-20261216-185922/artifacts/` once that package is archived): the branch `staging` exists (item 2, DONE), a ruleset named `protect-staging` is active on it (item 3, applied but not read back as the owner), and every other item below is still pending. The branch existing does not make staging ready: nothing here claims it is ready until the parity run prints `PARITY_OK items=21`.

1. PENDING. Install the hooks on the machines that run agents (issue 1268's fifth checkbox; R0 checks the versions): the person who owns each machine runs `superclaude install`, because the installed hook files sit in that person's own Claude config folder and the parity script only reads them.
2. DONE on 16 Dec 2026. Create the staging branch from the development tip (R1): a person in their own shell, any account with push access, because a launched agent session cannot do it. Read live: the branch `staging` exists at `35c13f457b947d1e3dd6d6b90abe7381bcc41261` and reports protected; the activity feed shows it was created by `clayphi` with a plain push on 16 Dec 2026 at 16:43 UTC (10:43 AM US Central). Push access was enough, as this item says; no admin login was needed for the branch. Use that sha as `<sha>` in items 4 and 5.
3. PENDING (the ruleset is applied, the read-back is not). Apply the staging ruleset and read it back (R2): the owner, because creating a ruleset needs an admin login. Read live on 16 Dec 2026: a ruleset named `protect-staging` (id 29727246) is active on `refs/heads/staging` with the rule types `deletion`, `non_fast_forward` and `pull_request` (one approval, code-owner review, stale reviews dismissed on push), the same as `.github/rulesets/protect-staging.json`. The live read shows `bypass_actors` as null while the file lists one (the admin repository role): this login cannot tell whether that is hidden from it or absent, so the owner still reads it back with an admin login and fixes any difference.
4. PENDING. Sign the GitHub CLI in as the owner's admin account and add the read scopes (R4), then run `scripts/staging_parity.py --cut-from <sha>` on the machine that runs the agents (R5): the owner, because the script reads bypass actors, Actions settings, hooks, keys, apps and organization settings, and those reads answer NEEDS-ADMIN without an admin login.
5. PENDING. Run the proof pull request (R6, next section of the runbook) with the new command `--monitor 3 --frozen-head --timeout 1800`: the agent, after the head branch is pushed. Then the owner runs the parity script again with `--pr <N>`, which must print `PARITY_OK items=21` (the parity run needs the admin login).
6. PENDING. If the proof shows a review bot silent (R3): the owner of the app account fixes the vendor setting, then a new proof pull request is opened from a fresh head. Only the app owner can change those settings.
7. PENDING. Close the proof pull request, delete its branch and paste the final parity output into issue 1268 (R7), then take the added scopes off the CLI (R8): the agent for R7 (the owner if the guard refuses), the owner for R8.
