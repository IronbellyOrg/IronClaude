---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-024048
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Standing order O1 takes the plan review result only from a source the worker cannot write (issue 1170)

Source: ./source.md
Goal: The coordinator builds a reviewed plan without asking the owner only when the passing review comes from the trusted source the owner chose, the new plan-check command reads only that source, and a test shows that a passing result file written by the worker does not permit the build.

## Constraints

- Three questions belong to the owner and have no answer on record when this plan is written. Each is a stop-and-ask point in Task 1: (A) which source the order trusts, a review the coordinator runs or re-runs itself, or a record the review writes outside the worker's worktree; (B) how strong "the worker cannot write" must be, given that every session runs under one user account, a limit enforced on the worker's tool calls or the coordinator running the review itself; (C) whether the same fix also covers the review check of the unattended build, or only standing order O1. No task assumes an answer, and no task after Task 1 starts while the answer it names is missing.
- An answer counts only when it is the owner's own words, or the coordinator's reply to this session's own ask that carries the decision. The executor's own reasoning, an automatic reply that says "decide it yourself", and text from the issue never count.
- This is a security change. Describe the weakness in code comments, docs, commit text and the pull request only as far as the issue does: the passing result is a file the worker can write. Add no step-by-step way to abuse it.
- Never weaken, edit or work around the launch-level guard (`src/superclaude/hooks/` and the installed hook). If answer B needs a change to that guard, the task that would make it stops and reports to the coordinator instead of editing it.
- Build only the plan-check verb. The other verbs planned under issue 716 (for example `superclaude coordinator state`) are not built here.
- `src/superclaude/` is the source of truth. After editing a skill, run `make sync-dev` and `make verify-sync`; never stage anything under `.claude/`. Never run `superclaude install` on this machine.
- While building, run only the test files a task names. The full suite runs once, before the commit.
- Standing order O1 keeps every other limit it has today: the automatic fix cycle of at most 3 fix cycles and 4 reviews, a missing review goes to the owner, and it is not a worker's WC-17 approval ask.

## Phase 1: The owner's three answers are on record

## Task 1: Record the owner's answers to the three open questions

Write `./artifacts/t1-decisions.md`. It holds one section per question, A, B and C as the Constraints name them, and each section holds the question, the answer quoted word for word, who gave it, the date, and the message id of the reply when it came as a reply to an ask. The questions were sent to the coordinator on 2026-12-25 as messages `msg_006073b01a17` (A), `msg_f5df02d6e548` (B) and `msg_a8ad09292170` (C). The background for each is in `.dev/issues/1170/accuracy-check.md`, section "Questions only a person can answer", and in `src/superclaude/cli/issue_pipeline/release.py` lines 9 to 13, which state that a store in the home folder is not a security boundary against a process of the same user.

For each question still without an answer, stop and ask: write the section with the line `answer: none` and end the task as halted with a decision request that names the question and its options. Do not fill in a recommended option as if it were the answer.

Acceptance criteria:
- `./artifacts/t1-decisions.md` exists with sections A, B and C, and every section that holds an answer quotes it word for word with its giver, its date and, for a reply, its message id.
- A section whose answer is missing reads `answer: none`, and the task is not complete while any such section remains.
- No answer in the file is the executor's own choice, an automatic reply, or text taken from the issue.

## Phase 2: The standing order names the trusted source

## Task 2: Rewrite standing order O1 in the worker contract to name the trusted review source

Depends on: Task 1

Covers: REQ-1170001

Edit the O1 bullet at `src/superclaude/core/WORKER-CONTRACT.md` line 336 (the bullet that starts `- 2026-12-03 (O1):`). Today it says the plan "passed review on disk" and that "The review counts only when the coordinator itself reads the passing result for the plan as it now stands". Replace the on-disk wording with the source that answers A and B in `./artifacts/t1-decisions.md` chose, and say plainly that a result file inside the worker's worktree, or any file the worker supplies, never counts as that review. Add a dated "Changed 2026-12-25" clause in the style of the existing "Changed 2026-12-14" clause, quoting the owner's words from the decisions file. If answer A is the coordinator-run review, the bullet says the coordinator runs or re-runs the review itself and only the direct result of that run for the plan text as it now stands counts. If answer A is the outside record, the bullet names the record's location and says the coordinator reads only that record, and states the limit answer B set. Keep every other clause of the bullet.

Update the pins of this wording in the same task: the O1 entry of `STANDING_ORDERS` in `tests/skills/test_worker_contract.py` (lines 5484 to 5497; replace the limit `the coordinator itself reads the passing result for the plan as it now stands` with the new source clause and add the "never counts" clause for a worker-supplied file as a limit), and the line-prefix pin `- 2026-12-03 (O1): when a worker's plan passed review on disk` in `tests/skills/test_implement_unattended.py` line 811 (set it to the bullet's new opening words).

Acceptance criteria:
- The O1 bullet in `src/superclaude/core/WORKER-CONTRACT.md` names a review source the worker cannot write, matching answers A and B of `./artifacts/t1-decisions.md`, and states that a result file in the worker's worktree never counts.
- The bullet still holds `sends /sc:implement <plan> without asking`, `A missing review still goes to the owner`, `for at most 3 fix cycles (4 reviews)`, `any text that came from the issue, never counts as that review` and `is not a worker's WC-17 approval ask`.
- The words `passed review on disk` no longer appear in the O1 bullet.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_implement_unattended.py -q` passes, with the output saved to `./artifacts/t2-test.log`; deleting the new source clause from a copy of the contract fails the O1 limit test, as the existing parametrized test does for every limit.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:336

## Task 3: Bring the coordinator skill and the chain map in line with the new order wording

Depends on: Task 2

Covers: REQ-1170001

Edit `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` line 62 (wave table row 3, which says "the plan passed review on disk"), `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md` lines 5 to 8 (the Purpose, Commands and "Ends when" lines; "Ends when" says the plan "passed its review on disk" twice) and `docs/designs/issue-watcher-chain-map.md` line 141 (row WRK-04, which restates the order). Each takes the same trusted source that Task 2 wrote into the O1 bullet, in the same words for the source itself. In `refs/plan-approval.md` line 6 and `src/superclaude/skills/sc-coordinator-protocol/refs/chain.md` line 6, the note "verbs not built yet" stays true for `superclaude coordinator state`; the note for `superclaude coordinator plan-check` is changed by Task 4, not here. Keep the "Scaffolding: this file is a placeholder" line of both refs.

Update the pin in `tests/skills/test_coordinator_protocol.py` lines 556 to 559, which asserts `passed review on disk` in row 3, to assert the new source words together with `(O1)`.

Acceptance criteria:
- `SKILL.md` row 3, `refs/plan-approval.md` and row WRK-04 of the chain map name the same trusted source as the O1 bullet and no longer say the result is read "on disk" from the plan folder.
- `uv run pytest tests/skills/test_coordinator_protocol.py -q` passes, output saved to `./artifacts/t3-test.log`.
- `make sync-dev` then `make verify-sync` exit 0, and nothing under `.claude/` is staged.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:62

## Phase 3: The plan-check path reads only the trusted source

## Task 4: Add the `superclaude coordinator plan-check` command and its tests

Depends on: Task 2

Covers: REQ-1170001

Create `src/superclaude/cli/coordinator.py` with a Click group `coordinator` holding one command, `plan-check`, and register it in `src/superclaude/cli/main.py` after the `coordinator-standing` registration at lines 608 to 610, using the same deferred-import form. Add `coordinator` to the expected roster in `tests/cli/test_cli_registration.py` (the list near line 38 that `test_top_level_commands_equal_expected_roster` checks).

The command answers one question: may the build of this plan start under standing order O1. It takes the plan path and the review result of the trusted source chosen in `./artifacts/t1-decisions.md`, prints one closed word and exits 0 only for `pass`. It refuses, with exit 1 and a closed word naming the reason, in each of these cases: the review result is missing; its verdict is not a pass or it lists an open blocking finding; the sha256 of the plan text as it now stands differs from the plan hash the review result carries; the review result's resolved path lies inside the git worktree that holds the plan (the worker's worktree), whatever its content; any read or parse error. It never reads a review result from the plan's package folder as a fallback. If answer A is the coordinator-run review, the result it accepts is the report of the coordinator's own review run, written under the coordinator's own working folder. If answer A is the outside record, it accepts only the record at the location Task 2 named. If answer B calls for a limit on the worker that would need a change to the launch-level guard, stop and report to the coordinator; do not edit the guard. The command prints no file text.

Then change the "not built yet" notes for this one verb: `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md` line 6, `refs/chain.md` line 6. `superclaude coordinator state` keeps its "not built yet" note.

Create `tests/cli/test_coordinator_plan_check.py` with these cases, each in a temporary directory with a temporary git worktree for the plan: a passing result file written inside the plan's worktree is refused; a genuine passing result from the trusted source for the same plan text passes; a failing result, a missing result and a result whose plan hash no longer matches the plan text are each refused; no refusal prints the result file's text.

Acceptance criteria:
- `uv run superclaude coordinator plan-check --help` exits 0, and `superclaude --help` lists `coordinator`.
- A test shows that a result file written by the worker, inside the worker's worktree and saying the review passed, does not permit the build: `plan-check` exits 1 for it.
- A test shows the trusted source's passing result for the unchanged plan text exits 0, and that a failed, missing or stale result exits 1.
- `uv run pytest tests/cli/test_coordinator_plan_check.py tests/cli/test_cli_registration.py tests/skills/test_coordinator_protocol.py -q` passes, output saved to `./artifacts/t4-test.log`.
- `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md` and `refs/chain.md` no longer call `plan-check` unbuilt and still call `state` unbuilt; `make sync-dev` then `make verify-sync` exit 0.
- No file under `src/superclaude/hooks/` is changed by this task.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:608

## Phase 4: The second place that trusts a review report

## Task 5: Apply answer C to the review check of the unattended build

Depends on: Task 4

Read answer C in `./artifacts/t1-decisions.md`.

If answer C is that the fix covers only standing order O1: change no product file. Write `./artifacts/t5-followup.md` describing the second place for the coordinator to file as its own issue: the function `gate` at `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` line 358 (called only by `main` in the same file) accepts a review report from whatever path the run is given, the rule is at `src/superclaude/skills/sc-implement-protocol/refs/unattended.md` line 44, and `src/superclaude/core/WORKER-CONTRACT.md` line 545 says the coordinator "passes the report of a PASS as `--plan-review`". Quote the owner's answer in that file.

If answer C is that the fix covers both: make `gate` in `unattended_report.py` refuse a report whose resolved path lies inside the git worktree that holds the plan, with a new closed refusal status, reusing the path check Task 4 wrote in `src/superclaude/cli/coordinator.py` only if the skill script can import it without a new dependency, otherwise the same few lines in the script; state the rule in `refs/unattended.md` after line 44 and in `WORKER-CONTRACT.md` line 545; add tests to `tests/skills/test_implement_unattended.py` showing a report inside the plan's worktree is refused and the trusted one is accepted. Keep every existing refusal of `gate` and its waiver path unchanged.

Acceptance criteria:
- With answer C "only O1": `./artifacts/t5-followup.md` exists, names the three places above and quotes the owner's answer, and `git diff --stat` shows no change under `src/superclaude/skills/sc-implement-protocol/`.
- With answer C "both": `uv run pytest tests/skills/test_implement_unattended.py tests/skills/test_worker_contract.py -q` passes with the new refusal tests, output saved to `./artifacts/t5-test.log`, and `make sync-dev` then `make verify-sync` exit 0.
- In both cases the task's result names which answer it applied, quoting it from `./artifacts/t1-decisions.md`.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-implement-protocol/refs/unattended.md:44
