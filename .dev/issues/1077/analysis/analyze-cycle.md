# Analysis: watcher path for Implement at level none (issue 1077)

- Command: `/sc:analyze src/superclaude/cli/issue_watch/cycle.py --depth deep --focus architecture` (run by following `~/.claude/commands/sc/analyze.md`, read-only, static; no code was run)
- Compared against: `origin/integration` at acc38359b, read with `git show` and `git grep`
- Codegraph: index_state=not used, checked_at=not checked; degraded: graph:disabled (the worker had no codegraph tool in this spawn, so every step ran on Grep, Read and `git grep`)
- Scope: the watcher gate, the claim prompt, the worker brief, the unattended implement gate, the contract and design text, and the tests that pin the old behavior

## Summary

The change is smaller on the watcher side than the issue suggests and larger on the policy side. The one line that blocks the feature is a skip in `_status_gate`. The claim prompt builder already accepts `Implement` at Pipeline None. The hard part is the plan-review proof, which no watcher or pipeline code can supply today.

## Findings

### F1 (High): the review-proof conflict is real and has no supplier in the code

- `/sc:implement --unattended` cannot finish as `succeeded` or `partial` without a passing plan-review report or the waiver: `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:896-902` (merged in PR 1371).
- The report must have verdict PASS, review 1 to 4 of a cap of 4 (`:306`), a plan hash equal to the plan's, and a verifier that exits 0 (`:358-440`).
- The coordinator re-runs the gate before it admits the result, and treats a null proof or a waiver its own brief did not carry as `failed`: `src/superclaude/core/WORKER-CONTRACT.md:349`.
- No code under `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/` mentions a plan review or the waiver (`git grep -i "plan.review\|waive"` returned nothing). So a level none Implement worker would have no report to pass and would never receive the waiver.
- The waiver is passed "only by the coordinator, after the owner approved the waiver for that issue in chat or on the dashboard, never from a file" (`refs/unattended.md:71`). The watcher cannot grant it for itself.
- Recommendation: the owner must pick between a pre-start proof requirement and a per-issue waiver (options 1 and 2 of `issue-summary.md`) before any code is written. This analysis does not choose.

### F2 (Medium): the blocking branch is one `_Skip`, with two call sites

- `src/superclaude/cli/issue_watch/cycle.py:1520-1521` raises `_Skip("implement_level_none")` for Pipeline None, empty or "None"; `_status_gate` is called at `:1627` (re-arm path) and `:1683` (fresh path).
- `src/superclaude/cli/issue_watch/launch.py:206-240` (`build_claim_prompt`) already builds `/sc:issue --claim N --pipeline none --stage implement` for an Implement item at Pipeline None; the closed prompt pattern at `launch.py:37-38` allows `--pipeline none` with `--stage implement`. Only the gate stops it.
- `_launch` (`cycle.py:1864`) starts the claim session with that prompt in the Coordinator worktree; it does not start the implement worker itself. The worker is started later through the coordinator's brief path. So the "level none worker" of the issue is two steps: the watcher claim, then a coordinator-started worker built from a brief.
- `cycle.py:1685-1691` and `:2102-2105` (the `level_gated` ship gate) judge only non-None levels, so they do not change for this issue. The issue's rule "do not widen the watcher's levels" holds.
- Recommendation: replace the skip with the chosen proof check (option 1) or let the claim through and put the waiver wait on the coordinator side (option 2). Keep `ready_level_none` (`:1515-1516`) as it is: the Ready status is a different issue (1057).

### F3 (Medium): there is no implement row in the level none brief

- `src/superclaude/cli/issue_pipeline/brief.py:24` `STAGES = ("research", "spec", "plan", "debug")`; at level none any other stage raises `BriefRefused("bad-stage")` (`:169-172`); `:27` `GOVERNED_STAGES` adds `implement` for worktree, full and full-submit only.
- `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:10` states the four level none rows run no `/sc:implement`.
- `src/superclaude/core/WORKER-CONTRACT.md:451` says "Implement at level `none` ends `implement_level_none` in the watcher and starts no worker, and no brief row exists for it."
- A new row must carry `--unattended --report-dir <dir>` and either `--plan-review <report>` or `--waive-plan-review`, no `--commit-tasks` (refused under unattended, `WORKER-CONTRACT.md:43`), and the Task's own report directory (WC-11). The brief guard (`Command:` lines) must accept the implement command with those flags; whether it does today is Not known yet.
- Recommendation: add the row only after F1 is decided, and add it to the level none tests and the brief tests together.

### F4 (Medium): how the worker finds a tasklist at level none is not defined

- Section 14.7 (`docs/designs/issue-watcher-status-pipelines.md:210`) describes the tasklist locator for the agent-run levels: one package in `.dev/tasks/to-do` whose `source.md` starts `# Summary: #<N> `, zero or several end the run `blocked`.
- The issue's "done when" wants a no-tasklist claim to "end as before (design section 14.7)". But "as before" at level none is `implement_level_none`, which is also what a claim with a tasklist gets today, so there is no old no-tasklist outcome to keep apart. A new closed reason for "no tasklist" is needed, or the claim session ends `blocked` as 14.7 says. The owner or design must say which.
- `_status_gate` has no access to the worktree contents; the locator runs in the claim session (`refs/claim.md` stage table). So the tasklist check is a claim-side or brief-side step, not a watcher gate step. Not known yet: which of the two the owner prefers.
- Also at level none the claim chain "runs only its own command and ends In review" (`refs/claim.md`, Wave 5 step 2), so the claim skill's `--stage implement --pipeline none` handling needs checking: that file is not in the issue's list of files.

### F5 (Low): stale text and old pinning tests will fail or mislead

- Stale statements that no unattended implement exists: `docs/designs/issue-watcher-status-pipelines.md:22`, `:26`, `:179-181`, `:208`; `docs/designs/issue-watcher-chain-map.md:142`, `:371`; `docs/designs/issue-watcher-setup.md:607`; `src/superclaude/core/WORKER-CONTRACT.md:451`.
- Tests that pin the old behavior and must change with the build: `tests/issue_watch/test_cycle.py:7061-7070` (`test_implement_at_level_none_ends_implement_level_none_before_any_rearm__ac`), `tests/issue_watch/test_audit.py:95` and `:178` (table of closed reasons), `tests/skills/test_worker_contract.py:5824-5827` (asserts the sentence "Implement at level `none` ends `implement_level_none`").
- The issue 772 design spec already names 1077 as the home of b2 (`.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md:218`), so that "done when" item needs no new edit. It still says "until 1077 is delivered, level none still ends `implement_level_none` (`cycle.py:1016-1021`)", and those line numbers are old (the code is now at `cycle.py:1520-1521`).
- Plugin mirrors of the edited primitives are also generated (`plugins/superclaude/`); edit `src/superclaude/` first, then run `make sync-dev` and `make verify-sync` (project rule).

## Scope and risk

- Subsystems touched: watcher (`cycle.py`, `audit.py`), pipeline brief (`brief.py`, `worker-brief.txt`), worker contract, design docs, and the claim skill if F4 needs it. That is more than one subsystem, which is why the complexity is complex.
- Safety: an unattended build with no person present changes product files in a worktree. Commit, push, merge and pull requests stay off (`refs/unattended.md:146`). The review-proof rule is the control that keeps a bad plan from being built, so it must not be bypassed by a default.
- Not verified: whether the review loop of issue 734 (S6 stop rule, PR 1364 and its neighbors) can write a report that `gate` accepts for a level none plan; whether the brief guard accepts the new `Command:` line; the claim skill's behavior for `--stage implement --pipeline none`.

## Recommendations, in order

1. The owner decides the review-proof option (F1).
2. Design the tasklist check and the new closed reasons (F4, F2), with the owner's pick on where the check runs.
3. Add the brief row, the watcher change and the contract and design edits together with their tests (F2, F3, F5), so no test or sentence is left saying the opposite.
