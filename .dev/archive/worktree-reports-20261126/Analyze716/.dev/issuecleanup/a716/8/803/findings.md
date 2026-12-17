# Findings for #803 (C22): Per-repo tier defaults, validation and one recorded fallback

Checked against master `f2894fc44f6e68a7dd6a78c75f59683cb0b5acb9` (HEAD of this worktree), 2026-11-24. Evidence run: `/sc:analyze src/superclaude/cli/issue_watch --focus architecture --depth quick` (`.dev/issuecleanup/a716/8/analyze/analyze-report.md`). Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/` (SPEC = `spec/SPEC.md`, DEC = `DECISIONS.md`). Issue #803, umbrella #716 (body and its 2026-11-24 backlog review) and #655 were read live.

## Relevancy

The need is real but small, and nothing for it is built.

- No tier key exists on master. The per-repo config accepts only `schema_version, enabled, labels, project_id, owner_account_id, worktree, approvers_file, state_dir, approval_excluded_ids, repo` (`src/superclaude/cli/issue_watch/cycle.py:59-72`) and rejects any other key (`cycle.py:223-226`). The central defaults file has no tier key either (`src/superclaude/cli/issue_watch/defaults.py:32-41`). A tier key therefore needs a loader change in the PR that first reads it (SPEC.md:202, FR-12).
- The watcher's claim launch passes no tier and its agent id is fixed on purpose (`src/superclaude/cli/issue_watch/launch.py:26-28`, `launch_argv` at `:136-157`). The coordinator session is started by the Coder image, outside this repository (#770 names the launch prompt in `IronbellyOrg/Coder`), so a "coordinator tier" key in IronClaude config cannot set it by itself. UNVERIFIED: how the Coder launch would read such a key.
- ccsession already validates a tier: a tier not defined or not on the owner's list is refused (`src/superclaude/skills/ccsession-tag/models.py:635-641`, called with `|| exit 2` at `src/superclaude/skills/ccsession-tag/ccsession:1437`), and in tier mode `ccsession --help` lists the workspace's tiers (`ccsession:2273`). Models inside one tier fail over when one runs out of usage (`ccsession:114-119`), but I found no step that moves a refused `--tier` to the next allowed tier and records it (UNVERIFIED beyond `ccsession` and `models.py` as read). So the "fall once to the next allowed tier and record it" part looks new.
- `ccsession-orca` takes no arguments (header of `src/superclaude/skills/ccsession-tag/ccsession-orca`: "Orca takes one executable, no arguments"); the tier default comes from `CCSESSION_DEFAULT_TIER` (`models.py:1004-1043`). How a coordinator would give one worker a different tier through `worker-start` is not shown anywhere. UNVERIFIED.
- The plan adopts the item with a change: SPEC.md:455 row "C6 tier settings: ADOPT+CHANGE ... requests until U28; `plan_depth` (FR-59)"; D15 VERDICT:78 says "`coordinator_tier` and `worker_tier` as requests until U28 passes, record `launch.effective`; `plan_tier` becomes a plain `plan_depth`". The live checks U28 (model) and U30 (effort) are still pending (SPEC.md:710, "Nothing below has run").
- Related facts on master: the issue-protocol workers are pinned to ccsession tiers by agent frontmatter (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md:9-17`), a separate mechanism that this item does not touch. No merged PR delivers C22; `gh pr list --search 716` shows only #729 (policy) and an unrelated PR, per the #716 backlog review.

## Value

- Gives: one place per repo to ask for a stronger model for planning and a cheaper one for workers, with one recorded fallback instead of a failed launch.
- Depends on it: nothing in the build order. #716's review puts it in phase 3, after the skeleton and the worker-start cluster. Workers' tier is applied where the coordinator starts a worker (C7, #788).
- Without it: coordinator and workers run on the workspace's default tier (`CCSESSION_DEFAULT_TIER`); ccsession already refuses an unusable tier loudly. What stays worse is cost control per repo and a silent mismatch when tier names change (see #489, the Tier 2b rename).

## Contradictions

- The item says "defaults named by the owner" and its own watch-out says the defaults come only from Clay (ruling 12) and the owner has not set them. Clay's rulings are not owner rulings (DEC.md:251 says so for R9 and R10; I did not find ruling 12 in the plan files, so for 12 this rests on the item's own statement). Building defaults before the owner names them contradicts the plan's rule that every ruling is given in the owner's chat (SPEC.md:303, SEC-14).
- D15 VERDICT:78 says tiers are requests "until U28 passes"; the item's "Done when" tests a fallback and a recorded line but not the request-versus-effective split (`launch.effective`). Building it as "set" rather than "request" would contradict D15:78 and SPEC.md:455.
- "Plan tier" is gone: SPEC.md:97 (OD-1) and FR-59 (SPEC.md:280) say `plan_depth`, no `plan_tier`. The item correctly names only coordinator and worker tiers; the 655 text it was copied from (issue #655 line 11) still lists `plan_tier`, so a builder reading #655 would add a key the plan removed.
- "A tier the gateway refuses is an escalation" needs the escalation table, which is a plan item not on master (SPEC.md:62 lists `escalate` NOT BUILT). The item's own watch-out says so.
- No conflict with WORKER-CONTRACT.md (grep for `tier` finds no rule there).

## Conflicts with other open issues

- #716 (umbrella): parent; its 2026-11-24 backlog review asks to reconcile "C22's tier keys" before building. Overlap by design, not a duplicate.
- #788 (C7, worker start): blocks. The worker tier is applied at worker start; C22 should land with or after C7.
- #782 (C1, skill layout) and #785 (C4, load Orca's skill): block. There is no coordinator to configure until the skeleton exists.
- #796 (C15, plan request): overlap on the plan depth. C15 uses `plan_depth`; C22 must not add `plan_tier` (SPEC.md:97).
- #517 (ccsession proxy: a tier whose first model rejects the default effort fails every request) and #489 (rename to Tier 2b, update panel tiers): related risks. A "refused tier" can be this exact proxy failure, and tier names are changing under the config. Neither blocks, but the C22 test should not hard-code tier names.
- #770 (watcher hands each claim to the coordinator): related; it touches the same launch path and the Coder launch prompt, which is where a coordinator tier would be applied.
- #777 (map of the whole watcher and coordinator chain): overlap in discussion only.
- Checked `gh issue list --state open` (140 issues on 2026-11-24): no other issue mentions `coordinator_tier`, `worker_tier` or per-repo tiers.

## Recommended priority

P3: phase 3 of the build order, depends on the skeleton and on C7, the defaults are not set by the owner, and ccsession already refuses an unusable tier.

## Recommended complexity and size

medium, M: a loader change, a fallback with a record, a fake `ccsession --help` test and an escalation entry, but the pass-through to `worker-start` and the Coder launch is not designed (UNVERIFIED).

## Suggested action

keep open with changes: (1) store the tiers as requests and record `launch.effective`, as D15:78 says; (2) state that the key is added together with the loader change in `cycle.py`; (3) drop "defaults named by the owner" from the done-when until the owner names them in chat, and use the workspace default meanwhile; (4) do not hard-code tier names (see #489 and #517); (5) split the "gateway refusal is an escalation" part into the escalation-table work (#716 section 9 items), and (6) say where the coordinator's own tier is applied, because the coordinator session is started by the Coder image. The owner decides.
