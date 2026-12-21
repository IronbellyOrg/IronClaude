# Tier 1 observation: issue 1153

Date: 2026-12-20T22:43:05Z. Checkout: `acddaf156ae4971740705ebad8691f198bc4e06d` (branch `ironbelly/issue-1153`, clean apart from `.dev/issues/1153/`).

Grounding tools: Augment search on `IronbellyOrg/IronClaude`, branch `integration` (pushed code only). Codegraph: `index_state` is `partial` (the status call reports 106396 references left unresolved by an interrupted index run), token `graph:stale`. Caller edges were therefore not used; the native floor (Grep, then Read of the range) supplied every caller below.

## Observed in the source (Read, this run)

1. Wave 6 pre-push head guard, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338`: it re-reads `gh pr view <N> --repo "$REPO" --json headRefName,headRefOid,isCrossRepository` and requires `pr_head_ok(...)` plus `headRefName == HEAD_BRANCH`. The `--json` list has no `state` field, and nothing checks the remote branch.
2. `SKILL.md:339` ("Wave 6 merge guard (L3 with `--merge-guard draft` only)") adds the only OPEN read: "the guard's read must show the PR `OPEN`, otherwise append `terminal_halted` with reason `pr_not_open`". Its heading limits it to draft mode.
3. `refs/merge-guard.md:153-159` (section 3) says the OPEN read "applies whatever the guard phase is, including `disabled`, and at every ordinal that reaches the push". "Guard phase" is the guard's own internal phase; with `--merge-guard off` the guard is never loaded, so section 3 never runs. Line 339's heading and section 3's sentence do not say the same thing for mode off.
4. `src/superclaude/pr_submit/fsm.py:638-689`: `pr_branch_ok` and `pr_head_ok` are pure string checks over branch names, commit ids and the cross-repository flag. They take no state and no remote-branch evidence. `evaluate_push_decision` (`fsm.py:220-251`) takes ordinal, validation, human decision, round counter and edit count only.
5. `src/superclaude/pr_submit/merge_guard.py:515-516` and `578-579` (`engage_decision`, `_open_gate`) are the only code that maps a non-OPEN state to `HALT_PR_NOT_OPEN` / `pr_not_open`. They are reached only through the guard.
6. Conflict publication, `refs/conflict-mechanical.md:156-164` (step 10(a)): the same `gh pr view ... --json headRefName,headRefOid,isCrossRepository` read, no `state`, no remote-branch check. Step 12 pushes.
7. No file under `src/superclaude/pr_submit`, `src/superclaude/skills/sc-pr-submit-protocol` or `tests/pr_submit` runs `git ls-remote` or reads a remote branch's existence before a push (Grep for `ls-remote`, from the analysis file `.dev/issues/1153/analysis/analyze-pr_submit.md` finding 2 and re-checked here with the `pr_not_open|pr_head_ok|pr_branch_ok` greps).

## Push call sites that must carry the check

| Site | Where it is written | How it reaches the guard |
|---|---|---|
| Wave 6 fix push | `SKILL.md:338` | The pre-push head guard step itself. |
| CI repair push | `SKILL.md:342` | "An L3 CI push runs the Wave 6 pre-push head guard and push triad". |
| Crash re-drive (Branch B) | `SKILL.md:327` | "the re-driven push first runs the Wave 6 pre-push head guard". |
| `--worktree` run | `SKILL.md:264-265` | Same guard, reads from `$WT`. |
| Tier 1 sync / Tier 2 merge push | `refs/conflict-mechanical.md:156-194` | Its own copy of the guard ("the Wave 6 pre-push head guard with three deltas"), steps 10(a) to 12. |

## Executed observation (same shell)

`uv run pytest .dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/repro/test_repro_unchecked_state.py -q -p no:cacheprovider -o pythonpath=.` finished with `3 passed in 0.65s`:

- `pr_head_ok("fix/x", "a"*40, "fix/x", "a"*40, False)` is `True`. A merged pull request whose head branch was deleted still returns `headRefName` and `headRefOid` from `gh pr view`, so the head guard accepts it.
- The scenario driver `Guarded(mode=OFF, ordinal=3, state="MERGED").pre_push()` is `True`, no `terminal_halted` event is written and `script_calls == []` (the PR is never read). The driver mirrors `SKILL.md:339`, whose OPEN read runs in draft mode only (`tests/pr_submit/test_merge_guard_scenarios.py:290-298`).
- The same driver in draft mode with a MERGED PR is `False` and writes `terminal_halted` with reason `pr_not_open`.

Limit: the driver is a model of the protocol prose, not the agent. The result shows what the written protocol asks for; it is not a live push.

## Live read-only observation (added 2026-12-20T23:21:06Z, after the Tier 2 cards)

Same shell, reads only against the fork `IronbellyOrg/IronClaude` (details and raw output: `repro/live-merged-pr-observation.txt`):

- Pull request 1556: `state` is `MERGED`, and `gh pr view --json` still returns `headRefName` `clayphi/issue-1472` and `headRefOid` `8337fa9dfd3185eac3330c16965f4744154787b5`; `ls-remote origin refs/heads/clayphi/issue-1472` printed nothing, so the branch is gone from origin. This is the case of the issue, observed on a real merged pull request.
- Pull request 1559: `state` is `MERGED`, the head fields are returned, and the branch `ironbelly/ember-seat-5c` is still on origin at the same commit id.

## Not observed

- Nothing was pushed, and no live push to a merged pull request was attempted (outward actions are not allowed for this worker).
- The PR 368 incident described in the issue was not independently checked.
