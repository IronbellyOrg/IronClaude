# Issue 1102: next-step plan (agent), 2026-12-08

Issue 1102 (raise /sc:pr-submit's default repair rounds from 2 to 4 and the hard cap from 5 to 6).
Repo: IronbellyOrg/IronClaude. Worktree: /home/coder/workspaces/worktrees/IronClaude/issue-1102 (branch ironbelly/issue-1102).

## What is still open today (checked 2026-12-08)

| Item | State | How I checked |
|---|---|---|
| Code defaults 4 and cap 6 | DONE (PR 1202) | `src/superclaude/pr_submit/fsm.py:33` `DEFAULT_MAX_ROUNDS = 4`, `:46` error text "hard cap is 6" |
| Installed command copy | DONE (owner edit 2026-12-08) | `~/.claude/commands/sc/pr-submit.md:47` says 4 and 6; `~/.claude/skills/sc-pr-submit-protocol/refs/loop-guard.md:18,235` say 4 and 6 |
| Docs and tests | DONE (PR 1202) | closeout comment on the issue says so; I re-run the tests in step 1 |
| Live run that reaches a fourth repair round with no override | OPEN | no pull request yet; this is the only open box |

Two small differences between the installed copies and `src/` exist (the `src/` command has a Wave 0 plan gate line the installed one lacks, and one example sentence in loop-guard.md). Neither touches rounds, so I do not fix them here (out of scope).

## How the live run can reach round four

> **CORRECTION (2026-12-08, found during the live run): the paragraph below is WRONG and is kept only as the record of the original plan.**
> The skill fixes all verified findings of a cycle in one commit and one push, `plan_dispatch` is not used by that flow, and a round counts only when a reviewer re-reviews a push. A round is therefore not spent per file. Round four is reached only when the reviewers keep raising new findings after each push. See `.dev/issues/1102/evidence/live-run.md`, section "Corrected premise".

Original (wrong) text: `plan_dispatch` in `src/superclaude/pr_submit/fsm.py:477` batches verified findings by file, and each batch is one repair round. So one round is spent per file with a finding. If the fixture has six files with one defect each, the reviewers can report them all in the first review and the run still needs six rounds, so it must stop after four fix pushes with the rest deferred (status `terminal_max_rounds`). This removes the issue's assumption that a reviewer must deliver a NEW finding after each push. The counter still only moves when a re-review is seen for our own push (`refs/loop-guard.md` INV-001), so a reviewer must still re-review after each push.

## Steps

1. **Baseline (no change).** Run `uv run pytest tests/pr_submit/ -q`. Show: all pass, and the output names the 4/6 cases in `test_skill_parse.py`, `test_loop_guard.py`, `test_edge_cases.py`. Save the tail to `.dev/issues/1102/evidence/step1-pytest.txt`.

2. **Build the disposable fixture and run live.** This is the live run (owner-approved).
   - Branch `ironbelly/issue-1102-live-fixture` from `origin/integration`. It adds only `scratch_live_1102/` with six small Python modules (`m1.py` to `m6.py`), one independent, plainly wrong, medium-or-higher defect in each (off-by-one in a slice, division by zero, mutable default argument, SQL built by string concatenation, wrong comparison operator, resource not closed). Nothing under `src/`.
   - Open a draft PR to `integration` titled "DO NOT MERGE: disposable live test for issue 1102", with `gh pr create --repo IronbellyOrg/IronClaude --draft`. I check the returned URL is `IronbellyOrg/IronClaude` before going on.
   - In a normal session on that head, run `/sc:pr-submit --pr <N> --monitor 3` with NO `--max-rounds`.
   - Show the criterion: the run's log under its output dir shows `max_rounds=4` from the default, four fix commits pushed by the run on the PR branch (`gh pr view <N> --json commits`), a re-review attributed after each push, and a stop at `terminal_clean` or `terminal_max_rounds`. Not a stop at round 3. Save the run log, `gh pr view` JSON and the commit list under `.dev/issues/1102/evidence/`.
   - Close the disposable PR with `gh pr close <N> --repo IronbellyOrg/IronClaude`, never merge. Delete the remote fixture branch after.

3. **Record and ship the evidence.** Write `.dev/issues/1102/evidence/live-run.md` (what ran, PR number, round-by-round table, cost). Stage `.dev/tasks` and `.dev/issues/1102`. Open the evidence PR (base integration) with `/sc:pr-submit --monitor 3 --head ironbelly/issue-1102 ...`. Report its number to COORD-IronClaude.

## Dependencies of the live run

| Dependency | State today | If it fails |
|---|---|---|
| Installed command, skill and loop-guard copies at 4 and 6 | Met (grep above) | Stop and tell the coordinator |
| Origin branch `origin/integration` reachable, `gh` logged in with write rights on the fork | Met (gh listed open PRs) | Stop and report |
| A configured reviewer (Augment bot or Codex bot) reviews the fixture PR, and re-reviews after each push | Likely: both bots commented on recent PRs 1234 and 1236. Not yet proven for a fixture | If no reviewer ever answers, the run ends `terminal_augment_no_response`. I record the live test as BLOCKED, not as success, and tell the coordinator. If a reviewer answers the first push but not later ones, I record how far it got and retry once with a fresh fixture PR |
| Augment must not decline as "too large" (that clamps the budget to 1) | Met by design: the fixture is about 60 lines | Rebuild a smaller fixture once |
| This session may run `/sc:pr-submit --monitor 3` (it pushes) | A launch guard may block commits or pushes | Stop and tell the coordinator, which does that step |

## GitHub writes the live run makes (all on its own test items)

One disposable branch and one draft PR on IronbellyOrg/IronClaude, the fix commits and replies and resolved threads the run itself makes on that PR, then the PR closed and its branch deleted. No write to issue 1102 (the coordinator runs the closeout), no write to any other PR, nothing to SuperClaude-Org.

## Cost

No paid model call is added beyond this session's own run of `/sc:pr-submit` (four repair rounds, each with a fix and a validation pass). The reviewers are GitHub bots. I report my session's token use at the end.

## Out of scope

Changing any `src/` file, test or doc (already merged in PR 1202), the historical release test `docs/testing/v5.0.0/user/D07-pr-submit.md`, and the two installed-copy differences above.
