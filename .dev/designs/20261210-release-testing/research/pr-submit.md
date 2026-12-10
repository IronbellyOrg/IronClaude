# Research: /sc:pr-submit --monitor 3 and a pull request whose head must not change

Date of reading: 2026-12-10. Read-only research, no edits outside this file. Worktree: release-testing-skill.
Paths are relative to the worktree root. "SKILL" is src/superclaude/skills/sc-pr-submit-protocol/SKILL.md, "CMD" is src/superclaude/commands/pr-submit.md, "fsm.py" is src/superclaude/pr_submit/fsm.py, "refs/" is src/superclaude/skills/sc-pr-submit-protocol/refs/. Every file:line below was read with Read in this session.

Short answer: pr-submit never merges, never force pushes, never amends, never rebases a published head. At ordinal 3 it adds commits to the PR head (fix, CI fix, conflict merge) and pushes them, and nothing in code or text lets a PR be marked "head must not change". Ordinals 1 and 2 already report without pushing; nothing else does.

## 1. What each --monitor ordinal allows

The ordinal is a capability ceiling on one finite state machine, compared at three gates plus one override (refs/state-machine.md:1-6, 72-84; SKILL:36-41). Default is 3 (fsm.py:32; CMD:24).

| Ordinal | Allowed | Stops at | Where stated |
|---|---|---|---|
| 0 | Open the PR only. FSM never leaves S0_IDLE. The create path still rebases when behind the base, and the Wave 0 plan gate runs. | Right after `gh pr create` | CMD:24, CMD:35; SKILL:298-299; fsm.py:166-168, 1131-1133 |
| 1 | Arm, poll Augment and Codex, classify, verify (evidence-validator), diagnose with /sc:troubleshoot, report. No edits. Wave 8 CI wait runs. A Tier 1 conflict is proposed only. | State PROPOSED, prompt "fix these? y/n"; status `proposed` | CMD:36, CMD:69; SKILL:307; fsm.py:49, 171-173, 1188-1193; refs/state-machine.md:45 |
| 2 | Everything at 1, plus applies the diagnosed edits in the local working tree and runs the VG-1..VG-6 gates. No commit, no push, no reply, no resolve. | S4'_HALT_BEFORE_PUSH (enum S4_HALT_BEFORE_PUSH); status `halt_before_push` | CMD:37; SKILL:308; refs/state-machine.md:95-106; models.py:134; tests test_autonomy_gates.py:81, 90 |
| 3 | Everything at 2, plus fix commit, push, reply, resolve, re-trigger of both reviewers, one Augment silence poke, merge guard (draft hold), Tier 1 sync push, Tier 2 merge push | Terminal states; push is gated by the INV-016 five-predicate conjunction | CMD:38; SKILL:309-315; fsm.py:197-228, 789; refs/state-machine.md:191-211 |

The three gates: G-arm `ordinal >= 1` (fsm.py:166-168), G-edit `ordinal >= 2` (fsm.py:171-173), G-push `ordinal >= 3` AND the conjunction (fsm.py:215, refs/state-machine.md:79). The one override is `needs_human_decision` to HALT_HUMAN at any ordinal (refs/state-machine.md:81-84; fsm.py:817-818).

Status values: terminal_clean, terminal_max_rounds, terminal_halted, terminal_timeout, terminal_augment_no_response, terminal_failed, proposed, halt_before_push (CMD:60; SKILL:259).

## 2. Ordinal 3: what touches the PR head or the branch

### 2a. Actions that add commits to the PR head

| # | Action | FSM state or wave | Push kind | Condition | Where |
|---|---|---|---|---|---|
| 1 | One fix commit per review cycle, then push to the head branch | S3_FIXING, S7_VALIDATING, S4_PUSHING (fsm.py:852-863); Wave 6 | `fix` | Verified finding of Medium or higher, VAL green, INV-016 holds | SKILL:309 |
| 2 | One fix commit per CI-fix cycle, then push | Wave 8, same guard and triad | `ci` | CI failure parsed from logs, `round_counter < max_rounds` | SKILL:313 |
| 3 | Merge of the base tip into the head, pushed fast-forward (Tier 1, `uv.lock` regeneration) | Wave 8a, no FSM edge | `sync` | `--conflict-max-tier >= 1`, one conflict cycle per run (`SYNC_CAP = 1`) | SKILL:314; refs/conflict-mechanical.md:192-196; conflicts.py:41 |
| 4 | Same merge for text conflicts (Tier 2), before the first review | C-initial, edge (S2_CLASSIFY, "conflicting") | `merge` | `--conflict-max-tier 2`, at least two rounds left, at most eight text files | SKILL:303; fsm.py:836-844; refs/state-machine.md:173-178 |
| 5 | Single push after the oversized-PR fallback review | S5b_AUGGIE_FALLBACK, `_run_fallback` | `fix` | Augment declined as "abnormally large" | SKILL:311; fsm.py:978-1108 (push at 1084) |

Every push is `git push origin <target_sha>:<HEAD_BRANCH>`, where `HEAD_BRANCH` is the PR's `headRefName` bound at Wave 0 (SKILL:300, 309). Push kinds are the closed set fix, merge, sync, ci (fsm.py:306).

Local-only head-adjacent actions: at ordinal 2 and above edits land in the working tree of the checkout (SKILL:307-308); an ordinal 2 conflict resolution leaves an uncommitted merge (CMD:69).

### 2b. What it never does to the head

- Force push: forbidden in text (SKILL:344) and pinned by a regex test over every file of the skill directory (tests/pr_submit/test_static_grep.py:764-782).
- Amend: "never amend" (refs/conflict-mechanical.md:278; refs/conflict-intent.md:67). One commit per cycle, never a second one (SKILL:309).
- Rebase of a published head: forbidden (SKILL:349). The only rebase is the L0 create path, before the PR exists (SKILL:298); with `--pr` it never rebases at any level (SKILL:298).
- Hard reset, stash, checkout of the base branch: forbidden in conflict cycles (refs/conflict-mechanical.md:278).
- A push of more than the cycle's one commit: `push_range_mismatch` halt (SKILL:309, 349; CMD:121).

### 2c. Which guard decides whether a push is allowed

In the order they run. All are pure checks in fsm.py or prose steps executed by the model; none is a hook.

1. Wave 0 head binding (L1 and above): `pr_head_ok(local_branch, local_sha, headRefName, headRefOid, isCrossRepository)` (fsm.py:642-666). Failure halts `pr_head_mismatch` before Wave 1 (SKILL:300). A detached checkout fails closed because "HEAD" is a rejected branch name (fsm.py:612, 632-634). A PR whose head is on a fork is accepted below ordinal 3 only (SKILL:300; fsm.py:620-639).
2. Fix commit step (Wave 6): refuses files that held the operator's own pending changes, halts `fix_commit_failed` (SKILL:309).
3. Pre-push head guard (Wave 6 and Wave 8): re-reads the PR head, requires `pr_head_ok(..., pre_push_sha, ...)` and `headRefName == HEAD_BRANCH`, then `push_parent_ok(parents, pre_push_sha)`, meaning exactly one parent and it is the stored head (fsm.py:669-687). Failures halt `pr_head_mismatch` or `push_range_mismatch` and write no `push_decision` (SKILL:309; refs/state-machine.md:205-211). Tests: tests/pr_submit/test_pre_pr_checks.py:143-180, 231-263; tests/pr_submit/test_static_grep.py:632-761.
4. Merge-guard pre-push read: the PR must be OPEN, else halt `pr_not_open`, nothing pushed (refs/merge-guard.md:92-97; SKILL:310; merge_guard.py:431-432).
5. INV-016 conjunction `evaluate_push_decision` (fsm.py:197-228): ordinal at least 3, `validation_status == "validated"`, no `needs_human_decision`, `round_counter < max_rounds`, `applied_edits > 0`. Failure routes per `push_fail_state` (fsm.py:231-243). Conflict pushes use the sibling `evaluate_sync_decision` and `merge_parent_ok` instead (refs/state-machine.md:179-181; conflicts.py:1139, 1157).
6. Write-ahead triad `push_decision`, `push_initiated`, `push_completed`, keyed `push:<run_id>:<cycle_id>:<pre_push_sha>:<target_branch>` (fsm.py:260-268, 271-354).
7. Backstop: git rejecting a non-fast-forward push (SKILL:344).

The core decides and records; the model performs `git push` through Bash (fsm.py:8-13; SKILL:309). No entry for pr-submit exists in `.claude/settings.json` (grep returned nothing) and `src/superclaude/hooks/hooks.json` only registers `launch-level-guard.sh` (hooks.json:67, 120). See section 3c for that hook.

### 2d. Other PR changes at ordinal 3 that are not head changes

Draft toggle by the merge guard (`gh pr ready --undo`, then `gh pr ready`; scripts/set-draft-state.sh:113-116), reply and resolve of review threads, re-trigger comments, one Augment silence poke (fsm.py:789), one summary comment (refs/thread-reply.md:87-90).

## 3. Base branch and merging

### 3a. Does pr-submit merge a PR?

No. A grep of src/superclaude/pr_submit, the skill directory and CMD for `gh pr merge`, `auto-merge` and `--auto` finds no merge command; the single hit is a report note about auto-merge being armed (refs/merge-guard.md:70). The user guide says the same about the claim pipeline: "never merges" (docs/user-guide/commands.md:345). The release procedure confirms the division of labour: the release-prep PR "is merged by the person, not by the monitor" (docs/developer-guide/release-procedure.md:73).

### 3b. What it does with the base branch

- Reads the base name from `--base` or the repo default (SKILL:298) and, with `--pr`, from the PR (`baseRefName`, SKILL:299, 301).
- Uses the base tip read-only: `git fetch origin <base>`, `git merge-base --is-ancestor <base_sha> origin/<base>` (refs/conflict-mechanical.md:170-175).
- In a conflict cycle it merges the base tip INTO the head and pushes that to the head branch only; it "never" checks out the base branch or touches another branch (refs/conflict-mechanical.md:192, 278; SKILL:349). Parents of that merge commit must be exactly the PR head and the recorded base tip (`merge_parent_ok`, conflicts.py:1139; CMD:121).
- Never pushes to the base branch, the default branch, or an upstream parent (SKILL:343; CMD:121). This is prose only: no function in src/superclaude/pr_submit tests a branch name against a protected or default list (grep for `refs/heads`, `default_branch`, `protected` in pr_submit/*.py, the skill directory and CMD found only docstrings). The push target is whatever `headRefName` the PR has. If a PR's head were `integration` or `master`, pr-submit's own code would push there; the release procedure therefore forbids using it for that PR: "Do not use `/sc:pr-submit --monitor 3` for this PR" (docs/developer-guide/release-procedure.md:85).

### 3c. What the "merge guard" refuses

The merge guard does not refuse merges. It is a draft hold (refs/merge-guard.md:1-7; merge_guard.py:1-19). At ordinal 3 it converts the PR to a draft when a verified Medium-or-higher finding is routed to a fix, and marks it ready after the fix push is confirmed (SKILL:306, 310; CMD:81-94). What it refuses is pr-submit's own continuation:

- Pre-push: PR not OPEN, so halt `pr_not_open` and push nothing (refs/merge-guard.md:92-97; merge_guard.py:431-432).
- Engage: unreadable draft timeline or failed read halts `draft_guard_unavailable` before any edit (refs/merge-guard.md:80-83).
- Release: never marks ready when the head is not the cycle's `target_sha`, the push did not complete, or the timeline is unreadable; exits with unpublished work leave the PR a draft and report `held` (refs/merge-guard.md:107-118, 150-154).
- Inert below ordinal 3 and with `--merge-guard off` (merge_guard.py:404-411; CMD:83).
- A PR already a draft is left alone; a foreign draft toggle makes it stand down (actions `SKIP_ALREADY_DRAFT` and `SKIP_USER_OVERRIDE`; merge_guard.py:450-453, 446-449).

The mutation scripts are scripts/set-draft-state.sh (`gh pr ready --undo` and `gh pr ready`, lines 113-116). Side effect for a frozen PR: at ordinal 3 the guard would itself change the PR (draft state) and, if the push then fails, leave it a draft (refs/merge-guard.md:150-154).

### 3d. Launch-level hooks (governed sessions only)

`src/superclaude/hooks/scripts/launch-level-guard.sh` applies only to a session the claim script launched; every other session is ordinary and never blocked (launch-level-guard.sh:3-7). For a governed session: `/sc:pr-submit` and `gh pr create|edit|comment|ready` are class SUBMIT, allowed only at level full-submit (launch-level-guard.sh:79-82, 528, 796, 951-953); a merge (`git merge`, `git pull`, `gh pr merge`, MCP merge tool) is denied at every level (launch-level-guard.sh:71-74, 962); a push to master, main or integration is denied at every level (launch-level-guard.sh:59-62, 873, 957); a full-submit session may push only its recorded branch (launch-level-guard.sh:63-66, 958). `launch-level-pre-push.sh` repeats the protected-ref refusal as a git pre-push hook (launch-level-pre-push.sh:19, 249-257). Inference, not read in the classifier lines: pr-submit's `gh api --method POST` calls for reply, resolve and re-trigger look like the GHWRITE class that is denied at every level (launch-level-guard.sh:75-78, 963); this fits the worker contract test text that pr-submit "never run in a worker" (tests/skills/test_worker_contract.py:2970). Neither hook can mark a branch frozen: the protected names are the literals master, main, integration.

## 4. What it replies to and resolves, and what it records

### 4a. Replies and resolves (ordinal 3 only)

- Which threads: every verified, remediated review thread of either reviewer (Augment, Codex). An unverified member, or a Low or Nit finding, gets no reply and no resolve (SKILL:309; refs/severity-routing.md:88-89; refs/finding-verify.md:51-52, 65-72). Inside a dedup group every verified member is replied to and resolved, all citing the cycle's one fix SHA (SKILL:309).
- How: reply first with REST `in_reply_to` on the thread's root comment id, then resolve with GraphQL `resolveReviewThread`; script scripts/reply-resolve-thread.sh finds the thread by root comment id and skips a thread already resolved (refs/thread-reply.md:9-22, 32-78, 82-86).
- Text: cites the fix, the commit SHA and the passing gates. A cycle with `applied_edits == 0` must say "no code change applied" and never "resolved" (refs/thread-reply.md:20-22; fsm.py:361, 416-420). A trivial fix (at most 10 changed lines, one file, one hunk) embeds a `suggestion` block (refs/thread-reply.md:24-30; fsm.py:396-398).
- Order: Wave 6 is push, then merge-guard release, then reply and resolve, then re-trigger (SKILL:309-310).
- Other comments: one `auggie review` and one `@codex review` re-trigger comment per present reviewer after each push with edits (refs/review-retrigger.md:22-44; SKILL:309); one Augment `augment review` silence poke (fsm.py:789; refs/review-retrigger.md:45-50); exactly one summary comment on a clean re-review and one follow-up comment for fallback-only findings (refs/thread-reply.md:87-104).
- A permissions failure on resolve is a HALT, not a retry (refs/thread-reply.md:76-78).

### 4b. Recorded state

- Run directory: default `<repo-root>/.dev/pr-monitor/pr-<N>-<YYYYMMDDHHMMSS>/`, or `--output-dir` (run_log.py:399-413; CMD:57). `.dev/pr-monitor/` is gitignored (.gitignore:250).
- Files (refs/loop-guard.md:73-79): `monitor-run-<PR>.jsonl` (authoritative, append-only, write-ahead, fsynced before each side effect), `state.snapshot.json` (rebuildable cache), `findings.latest.json`, `validation/round-<N>/`, `troubleshoot/round-<N>/`. A grep of src/superclaude finds `findings.latest.json` only in that doc line, so no writer for it was found.
- Events: a closed enum of 45 types (refs/loop-guard.md:86-105; models.py:24). Per finding: `findings_normalized`, `finding_verified`, `finding_unverified`, `route_decision`, `fix_applied`, each with a `reviewer` field (refs/loop-guard.md:111-122). Per push: `push_decision`, `push_initiated`, `push_completed` (fsm.py:340-354). Also `reply_posted`, `thread_resolved`, `rereview_requested`, `reviewer_absent`, `reviewer_incomplete`, `draft_guard_requested`, `draft_guard_settled`, `sync_started`, `sync_concluded`.
- Round counter: `round_counter` counts completed monitor-triggered remediation cycles; it ticks at one edge only, `S5_AWAITING_REREVIEW -> S2_CLASSIFY` when a re-review is attributed to our pushed SHA; the gate is `round_counter >= max_rounds` (default 4, cap 6); the user-facing label is the counter plus 1 (refs/loop-guard.md:10-28; fsm.py:176-183, 872-873, 1270). A timed-out re-trigger does not tick it (refs/review-retrigger.md:106-110).
- Rebuild keys (run_log.py:215-235): `round_counter`, `push_count`, `reply_count`, `rereview_request_count`, `absent_reviewers`, `sync_push_count`, `conflict_cycles`, `open_conflict_cycle`, `push_rejected`, `draft_guard`, plus the idempotency sets. `processed_finding_ids` is keyed on `fix_key = sha256(path + line + finding_body)`, independent of comment id (refs/loop-guard.md:147-159).
- Output contract fields: `status`, `pr_url`, `round_counter`, `push_count`, `sync_*`, `merge_guard`, `reply_count`, `summary_posted`, `applied_edits`, `rereview_request_count`, `reviewers`, `fallback_*`, `run_log_path` (SKILL:257-275).

## 5. Is there an existing way to report findings without pushing?

By ordinal: yes. By anything else: none.

- Ordinal 1 (`--monitor 1`): reads and reports only. No edits, no commit, no push, no reply, no resolve, no re-trigger (re-trigger needs a push, SKILL:309), no silence poke (needs ordinal 3, fsm.py:789), no draft toggle (merge_guard.py:404-408). Findings are verified and diagnosed, then recorded in the run log and shown as "fix these? y/n" (fsm.py:49, 1188-1193). With `--pr` it makes no GitHub write at all; the CI wait is read-only (SKILL:313). Residual changes: it still writes the run directory under `.dev/pr-monitor/`.
- Ordinal 2 (`--monitor 2`): as 1, but edits the local working tree and stops before commit (SKILL:308). For a frozen head this dirties the checkout of the pinned branch, so ordinal 1 is the safe one.
- A flag, state, label or branch-name rule that keeps ordinal 3 behaviour (reply, resolve, re-trigger, draft guard) but blocks the push or the edit: none. A grep of src/superclaude/pr_submit, the skill directory and CMD for `frozen`, `no-push`, `dry-run`, label handling and branch patterns finds no such thing; the argument parser has exactly `--monitor --max-rounds --poll-interval --timeout --silence-timeout --base --head --title --body --output-dir --resume --pr --conflict-max-tier --merge-guard` (fsm.py:82-121).

Gap at ordinal 1 for the use case: it cannot reply to or resolve a thread (nothing is fixed, so nothing to say), and the end prompt invites a fix. Also the repo rule says "always use /sc:pr-submit --monitor 3" and "There are no exceptions" (CLAUDE.md:58, 76); opening the PR itself works at any ordinal (SKILL:298), so a rule edit, not a code edit, is what lets a monitor-1 run be the sanctioned path.

## 6. Inputs

| Input | Behaviour | Where |
|---|---|---|
| `--head <branch>` | PR head branch for a create. With `--pr`, the head is read from the PR (`headRefName`, `headRefOid`), and the local checkout must equal it. | SKILL:298, 300 |
| `--base <branch>` | Any branch name. Default: the repo's default branch via `gh repo view "$REPO" --json defaultBranchRef`. With `--pr`, the plan gate reads the PR's own `baseRefName` (SKILL:299); the text does not say what `--base` does when given alongside `--pr`. | CMD:51; SKILL:298-299 |
| `--title`, `--body` | Passed to `gh pr create` only. | SKILL:298 |
| `--repo` | Not a flag (fsm.py:82-121; CMD:8). The repo is computed from `git remote get-url origin`; `gh repo view` is a fallback only when origin has no URL. Every `gh` call gets `--repo "$REPO"`; `gh api` paths are `repos/<owner/repo>/...`. | SKILL:298; CMD:119; refs/thread-reply.md:3-5 |
| `--pr <N>` | Attach to an existing open PR instead of creating one; must be a positive integer. | CMD:26, 53; fsm.py:107, 141-142; test_skill_parse.py:98-103 |
| `--resume <jsonl>` | Rebuild state from the run log, repeat the head binding against the live PR. | CMD:58; SKILL:300 |

### Adopting an existing PR

Yes, with `--pr <N>`: Wave 0 skips `gh pr create`, checks the URL with `gh pr view <N> --repo "$REPO" --json url`, and never rebases a published head (SKILL:298). Preconditions, in order, at ordinal 1 and above:

1. CI-wait preflight: `gh pr checks --help` lists `--json` and `superclaude.pr_submit.ci` imports (SKILL:248-253).
2. Foreign operation probe (merge, rebase, cherry-pick, revert in progress) halts `foreign_op_in_progress` (SKILL:298).
3. Plan gate on every ordinal: `remediate.py gate --root . --base origin/<base>` with `<base>` read from the PR's `baseRefName`; refusal halts `plan_gate_refused` (SKILL:299). The gate refuses when a plan package under `.dev/tasks/to-do` or `.dev/tasks/done` touched since the merge base with that base has a failed review (src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:804, 864-869, 980-1043, 1209-1244). It has no branch-name literal: the base is the explicit `--base` or `origin/HEAD` (remediate.py:828-861). Risk for a promotion or release PR: its diff against the base can contain many packages, and any one with a non-PASS verdict, open blockers or an edited reviewed plan refuses the run.
4. Head binding: local branch name equals `headRefName` and local HEAD equals `headRefOid`, else halt `pr_head_mismatch` and tell the operator to check out the head branch (SKILL:300). A fork head is allowed below ordinal 3.

When the PR already exists and `--pr` is not given: no text handles it. A grep of src/superclaude/pr_submit, the skill directory and CMD for "already exists" finds nothing, so Wave 0 would still issue `gh pr create` (SKILL:298) and the outcome is whatever `gh` returns; the protocol does not say. The events `pr_create_attempted` and `pr_created` exist (models.py:48-49).

## 7. A finding that needs a code fix when the head must not change: today

Nothing in code or text knows the head is frozen, so ordinal 3 follows its normal path (SKILL:303-315):

1. Wave 3: verified Medium-or-higher finding. The merge guard converts the PR to a draft before any edit (SKILL:306; refs/merge-guard.md:49-62).
2. Wave 4 and 5: troubleshoot diagnoses, pr-submit edits the working tree, VAL runs (SKILL:307-308).
3. Wave 6: one commit, pre-push head guard passes (the head has not moved), `push_decision` is authorized, and `git push origin <target_sha>:<HEAD_BRANCH>` moves the PR head (SKILL:309; fsm.py:197-228). Reply, resolve and re-triggers follow.
4. Only mechanical stops: server-side branch protection or a ruleset would reject the push (surfaces as a rejected or failed push, which leaves the PR a draft and reported `held`, refs/merge-guard.md:150-154); the launch-level hooks stop only governed sessions and only the literals master, main, integration (launch-level-guard.sh:873; launch-level-pre-push.sh:19).

Release practice already routes around this: release PRs with head `integration` and merge-back PRs are opened with plain `gh pr create` and merged with a head pin, and pr-submit is explicitly not used for them (docs/developer-guide/release-procedure.md:85, 184). A content-carrying sync goes through a new branch and "an ordinary `/sc:pr-submit` PR" (release-procedure.md:184).

## 8. Smallest change so a "head must not change" PR can use pr-submit

Constraint found while reading: several tests pin existing SKILL text byte for byte or by order (tests/pr_submit/test_static_grep.py:632-761 for Wave 0, 6 and 8 head-guard text; tests/pr_submit/test_merge_guard_protocol.py:403-425, 511, 645-668 for the Wave 0 and Wave 6 guard bullets and "byte-identical" sentences). New text should go in new bullets and table rows, not into those sentences.

Constraint on enforcement: the push is performed by the model with `git push` (fsm.py:8-13; SKILL:309), so any rule written in fsm.py or SKILL.md is a protocol rule the model follows, not a technical block. A technical block needs a hook or a server-side rule (candidate D, add-on E).

### Candidate A: option `--frozen-head` that clamps the ceiling (smallest code change)

Meaning: with the flag, the effective ordinal is `min(monitor, 1)` and `--conflict-max-tier` is forced to 0. Findings are still polled, verified, diagnosed and recorded; no edit, no commit, no push, no reply, no resolve, no re-trigger, no draft toggle, no silence poke, no conflict merge. The end report says the head is frozen and the fix belongs on the source branch, instead of "fix these? y/n". Why it is small: every one of those stops already exists at ordinal 1 (G-edit fsm.py:171-173; G-push p1 fsm.py:215; poke fsm.py:789; guard inert merge_guard.py:404-408; Tier 1 proposes only CMD:69). No new state, no new event, no new transition.

Files that change:

| File | Change |
|---|---|
| src/superclaude/pr_submit/fsm.py | `SkillArgs.frozen_head` (57-79); `--frozen-head` store_true in `build_arg_parser` (82-121); clamp of `monitor` and `conflict_max_tier` in `parse_args` (124-158); a constant beside `PROPOSE_PROMPT` (49) for the frozen report text; `RunConfig.frozen_head` (933-975) and its use at the proposal assignment (1189-1193). `transition`, `evaluate_push_decision`, `models.py`, `run_log.py`, `recovery.py`, `merge_guard.py` unchanged. |
| src/superclaude/commands/pr-submit.md | argument-hint (8), Options row (44-58), Activation context list (111), Boundaries "Will Not" (121): never edit or push when `--frozen-head`. |
| src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | Required Input row (233-241); one new Wave 0 bullet placed after the existing Wave 0 bullets (298-302) saying the clamp applies before any wave; Output Contract note (257-275); one "Will Not Do" line (340-350). Do not reword Wave 4 (307) or Wave 6 (309) bullets. |
| src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md | one paragraph under 5.2 (72-93): clamp is applied to the ordinal before the gates; no new state. Keep the ref free of shell tokens (8-12). |
| docs/user-guide/commands.md, docs/user-guide/flags.md | usage line (commands.md:504), section (497-529), flag table (flags.md:175-191). |
| CLAUDE.md (PR Target section, line 58 and 76) and docs/developer-guide/release-procedure.md (85) | policy wording: say when `--frozen-head` is the sanctioned form. Only if the owner wants it. |
| .claude/ copies | `make sync-dev` only; never staged (CLAUDE.md "Never Stage or Commit .claude/"). plugins/superclaude has no pr-submit copy (checked: no skills dir, no pr-submit command). |

Tests to add (all under tests/pr_submit/):

- test_skill_parse.py: `test_frozen_head_default_off`; `test_frozen_head_clamps_monitor_to_one` (3, 2, 1 give 1; 0 stays 0); `test_frozen_head_forces_conflict_tier_zero` (`--conflict-max-tier 2` becomes 0); `test_frozen_head_takes_no_value`.
- test_autonomy_gates.py: `test_frozen_head_requested_at_l3_never_edits_pushes_or_replies` (recorder seams see zero calls, state PROPOSED, push_count 0); `test_frozen_head_report_is_not_the_fix_prompt` (proposal differs from "fix these? y/n").
- test_merge_guard.py: `test_frozen_head_ordinal_leaves_the_guard_inert` (engage and release decisions return NOOP with reason `ordinal`).
- test_static_grep.py: `test_frozen_head_is_named_in_command_skill_and_state_machine_ref` (hint, Options row, Required Input row, Wave 0 bullet, Will Not lines); the existing `test_tn50_core_pure_no_gh_git_tokens` (136) and head-guard test (632) must stay green unchanged.
- test_merge_guard_protocol.py: `test_the_user_guides_document_the_frozen_head_flag` (modelled on the test at line 768).

Caveats: (1) enforcement is protocol-level; (2) the Wave 0 head binding still needs the pinned branch checked out by name, because a detached checkout fails closed (fsm.py:612, 632-634), so a run at a detached pinned commit would halt `pr_head_mismatch`; relaxing that is extra code (a branch-less variant of `pr_head_ok`); (3) the Wave 0 plan gate still runs and can refuse a promotion PR (section 6).

### Candidate B: rule keyed on the head branch name

Meaning: Wave 0 and the pre-push guard halt, reason `head_frozen`, when `headRefName` matches a pattern list (for example `release/*`, `promote/*`) or equals the repo default or a protected branch.

Files: fsm.py (new pure function next to `pr_branch_ok`, 615-639); SKILL.md Wave 0 head binding (300), Wave 6 pre-push guard (309), Wave 8 CI push (313), error table (354-373); refs/state-machine.md 5.3 (205-211, because a guard failure is not a push decision); CMD Boundaries; docs as in A; a new place to store the patterns (no config surface exists; the closest precedent is the gitignored contract override at CMD:102 or a constant in fsm.py).
Tests: `test_head_frozen_matches_pattern`, `test_head_frozen_fails_closed_on_missing_name`, `test_head_frozen_halts_at_wave0_before_wave1`, `test_head_frozen_halts_before_push_decision_with_no_record`, `test_default_branch_head_is_frozen`, plus the same static-text pins as A.
Not smallest: it needs a new config surface and a naming convention; I found no rule naming pinned promotion heads in the files read. It also changes behaviour of existing runs whose head matches. Its merit: no flag to forget. The narrow variant "head equals default or protected branch" makes the prose rule at SKILL:343 mechanical and would cover the `integration` to `master` release PR, but not a pinned `promote/x` head.

### Candidate C: state-machine transition "record the finding and open a separate fix PR"

Meaning: when frozen, the edge `S7_VALIDATING -> S4_PUSHING` (fsm.py:854-858) is replaced by a record step and a new branch plus PR for the fix.

Files: models.py (new `MonitorState` members, 116-151; `EventType`, 24; `TERMINAL_STATES`, 155); fsm.py (`transition` 803-898, `run_skill` 1198-1220, push kinds 306, a new seam); run_log.py (`rebuild_state` folds, 215-235); recovery.py (crash window for the new action); refs/loop-guard.md (event count, 86-105); refs/state-machine.md (5.1, 5.2, 5.3); SKILL.md Waves 3, 6, 8 and Output Contract (new status); CMD status enum (60); refs/thread-reply.md (what to say on the threads); a new script to create the branch and the PR with the repo pin (test T-105, test_static_grep.py:168); and the Orca rule that worktrees are created by an Orca agent, which the skill cannot do in process.
Tests: transition-table rows, crash recovery for the new action, run-log fold, idempotency, static-grep repo pin, an end-to-end scenario.
Largest: touches the state lexicon, the event enum, recovery and the status enum, and needs a design decision the frozen PR does not carry (which branch holds the source of the fix). For a promotion PR the right fix is a new commit on the source branch and a new promotion, which is a different workflow from an in-PR fix.

### Candidate D: no code, existing ordinal 1 plus a hard backstop

`/sc:pr-submit --monitor 1 --pr <N>` already reports without a GitHub write (section 5). Add a server-side rule or ruleset on the pinned branch (outside this repo) so a stray ordinal 3 push is rejected. Files in this repo: none, except the policy wording in CLAUDE.md (58, 76). Smallest of all, but it relies on the operator typing `1` and leaves the end prompt asking "fix these? y/n".

### Add-on E: mechanical hook

A PreToolUse hook that refuses `git push` to a named frozen ref would make A or B enforceable. The only push hooks today are governed-session only (launch-level-guard.sh:3-7; launch-level-pre-push.sh:8-13). A new one needs a script in src/superclaude/hooks/scripts, a registration in src/superclaude/hooks/hooks.json (67, 120 show the form), and tests under tests/hooks (test_launch_level_guard.py exists there). Not needed for A to be correct; needed for A to be a guarantee.

### Which is smallest, and why

Without any code: D. With code: A. It is about fifteen lines in fsm.py plus text, because it only forces the ordinal to 1, and ordinal 1 already blocks every head-changing and PR-changing action through gates that are tested today. B adds a configuration surface and three guard sites. C adds states, events, recovery and a new PR flow.

## 9. The repo rule for opening PRs and how pr-submit enforces it

CLAUDE.md section "ABSOLUTE RULE: PR Target = Fork" (CLAUDE.md:39-78):

- Never a bare `gh pr create`; always `--repo IronbellyOrg/IronClaude` (47). Never open a PR on SuperClaude-Org/SuperClaude_Framework; never push, fetch or pull from it (41, 48-49). Allowed gh forms (52).
- The mandatory way: `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."` (58-62); fallback `gh pr create --repo IronbellyOrg/IronClaude --base integration --head <branch> ...` (64-68). "There are no exceptions" (76).
- Pre-PR checks: origin URL and `gh repo view` name the fork; rebase onto `origin/integration` if behind; verify the returned URL (70-74).

How pr-submit enforces the fork target:

- Resolves the repo from `git remote get-url origin` (SKILL:298), never from a flag, never preferring `gh repo view` because gh picks an `upstream` remote over `origin` (SKILL:298). Pure checks: `origin_ok` (fsm.py:559-587, boundary-anchored), `pr_target_ok` (fsm.py:543-556).
- Pins `--repo "$REPO"` on every `gh` call and `repos/<owner/repo>/...` on every `gh api` path (CMD:119; SKILL:298; refs/thread-reply.md:3-5). Tests: `test_t105_runtime_repo_pin` (test_static_grep.py:168), `test_repo_scoped_rejects_bare_gh_bypasses` (601), `test_repo_resolution_prefers_origin_over_gh_default` (534).
- Verifies the returned PR URL; a misroute halts and tells the operator to close the PR (SKILL:243-245; SKILL:356; tests `test_t106_*` and `test_t108_*`, test_pre_pr_checks.py:51-116).
- Governed launch sessions additionally must pass `--repo` to `gh pr create` (launch-level-guard.sh:87-90, 800-809).

Base branch handling:

- `--base` accepts any branch name, including a staging branch (CMD:51; fsm.py:101). Default is the repo's default branch read from GitHub with `gh repo view ... defaultBranchRef` (SKILL:298). In this clone `refs/remotes/origin/HEAD` points at `origin/master` (read with `git symbolic-ref`); the GitHub value was not queried. The CLAUDE.md example (61) omits `--base`, while the fallback (67) and docs/developer-guide/release-procedure.md:67 pass `--base integration`; with the example form the PR base would be the default branch, not `integration`.
- No code hardcodes a base branch name. A grep for integration, master and main in src/superclaude/pr_submit and the skill directory finds only prose and a docstring saying "not a literal `master` assumption" (fsm.py:695). `needs_rebase` is arithmetic over a count the model computes against the resolved base (fsm.py:690-697; test_pre_pr_checks.py:66-74). The plan gate uses the explicit base or `origin/HEAD` (remediate.py:828-861).
- Hardcoded names live elsewhere: the governed-session hooks (`master | main | integration`, launch-level-guard.sh:873; `L2_PROTECTED`, launch-level-pre-push.sh:19) and the CLAUDE.md and release-procedure command text above.
- Weak test: `test_ec16_base_branch_halt_documented` (test_edge_cases.py:262-267) only asserts that the SKILL text contains the words "Wrong origin", "behind" or "wrong-owner"; I found no code and no SKILL error-table row for a `--base` that does not exist on the fork, so the test name overstates what is pinned.

## Not verified

- No GitHub call was made (no `gh repo view`, no PR read), so the fork's real default branch and any ruleset on integration or master were not read.
- The claim that `gh api --method POST` falls into the GHWRITE class in governed sessions is inferred from the message text, not from the classifier lines.
- I did not run any test; test names and what they pin come from reading their source.


