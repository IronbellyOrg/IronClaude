# Worktree status: open-decisions (2026-11-25)

Worktree: /home/coder/workspaces/worktrees/IronClaude/open-decisions
Branch: `ironbelly/open-decisions` (tracks `origin/ironbelly/open-decisions`)

## Session logs used

Only two session logs exist for this worktree (not three). Both are in /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-open-decisions/:

1. `645b14d6-e8a1-4704-862b-1fbb335d0d42.jsonl` (last written 2026-11-16 16:54, 83 lines). The only real work session. A dispatched Orca worker.
2. `fdad5554-d0cb-4ce1-a0f1-16bf18eeb6bb.jsonl` (2026-11-25 13:47, 60 lines). This is the current status-scout session that wrote this report; it has no earlier work in it.

Other facts below come from git and from the file /home/coder/workspaces/worktrees/IronClaude/open-decisions/.dev/research/open-decisions-20261115/OPEN-DECISIONS.md. Several commits on this branch (2026-11-15 and 2026-11-16 watch and answer records) were made by a coordinator session whose log is not in this folder, so I could not read it. UNVERIFIED: what that session said last.

## What this worktree is for

A holding branch for one document: a central list of the open owner decisions across all IronClaude worktrees, written 2026-11-15 by the coordinator (ORCH-IronClaude). It has 35 "Owner answer" slots grouped in Parts A to H (worktree cleanup, review panel program, tiers and models, issue watcher and claim pipeline, `--unattended` flag, observer and orchestrator TUI, model defaults and research, and where the file goes next). No pull request is open for it.

## What was done

- Session 645b14d6: as a dispatched worker, copied the coordinator's file unedited (checksum `66055acd...28d4` matched), committed only that file as `45705d4b2`, pushed to `origin` (the fork), opened no PR, and sent `worker_done` with outcome succeeded.
- Later commits (coordinator, not in the logs I read), all dated 2026-11-16: `d0225dca8` started and ended a 2-hour watch on the file; `3bd7db0e9`, `4cca3855d`, `f4be813b1` recorded owner answers for the Jev plugin pin (#553, pin the latest release tag; plain tags are enough) and the eval coverage gate (#562, decision recorded, not implemented); `81e09ea0b` recorded the owner's hold on the Jev evaluations (#574, #575); `89de8fe8e` recorded the claim-handoff plan split in D-32.

## In progress

Nothing is running. The 2-hour watch window (2026-11-16 16:55 to 18:55 UTC) is over and was closed out in `81e09ea0b`.

## Open decisions (from the file; 1 of 35 has an owner answer filled in on its line, D-65)

- D-01: two commits exist only on this computer (observer branch `409-Phase2`). Recommendation: push and open a PR, do not merge until the live test passes.
- D-02, D-03, D-04: uncommitted decision records and uncommitted work in other worktrees; a leftover local branch.
- D-10 to D-15: review panel program (defaults, unification research, 17 blocker-classification decisions, issue #520, model-policy hook #546/#551).
- D-20 to D-24: tier and model items (#523, #488 housekeeping, #489, #517, Muse model labels).
- D-30 to D-33: issue watcher rollout (#450), pre-push guard refusal, claim-handoff plan, issue #443 leftovers.
- D-40, D-50 to D-54, D-60 to D-64: `--unattended` leftovers, observer release 3, orchestrator TUI questions Q7 to Q41, other research and housekeeping.
- D-66, D-67, D-68: eval coverage gate (decided, not built); Jev evaluations #574 and #575 on hold by owner.
- D-70: put the file on master through a PR, or keep it as a branch.

## Open questions

- D-32: which GitHub issue the owner wrote should supply real recorded fixtures; whether the owner gives the separate go to run Plan A with `/sc:implement`; who runs and records the first live test (Plan B task 20, 11 PENDING facts); whether to re-run `/sc:reflect --mode pre --tier 2` with a real advocate debate (the earlier Tier 2 merge was not a real debate).
- D-70: PR now or keep as a branch.

## Last recommendation in each session

- 645b14d6: none beyond reporting completion (file pushed, no PR, nothing left).
- fdad5554: none (this scout run).
- Coordinator's file recommendation for D-70: keep it as a branch while the owner answers; open a PR (`/sc:pr-submit --monitor 3`) once it is mostly answered. For D-32: re-run the review first, then give the go.

## Blockers

- Waiting on the owner for the unanswered items. Jev evaluations (#574, #575) are on hold by the owner's order. No technical blocker found.
- Staleness: the file was last updated 2026-11-16; it is now 2026-11-25, so many "facts" about other worktrees (D-01 to D-03) are 9 days old and unchecked.

## Git state (checked 2026-11-25)

- `git status -sb`: clean, branch in sync with `origin/ironbelly/open-decisions`.
- Unpushed commits: none (`@{u}..HEAD` empty). Branch tip: `89de8fe8e`.
- No PR open for this branch (stated in the file's D-70; I did not query GitHub).
- This report file is the only new, untracked change; I did not stage or commit it.
