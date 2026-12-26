---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-deliverable2OfIs-20261225-181602
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Codegraph evaluation for the review command (issue 1793, deliverable 2)

Source: ./source.md
Goal: A saved evaluation record says, with measured numbers, whether codegraph (the index of which code calls which) improves the review command `/sc:auggie-review` as merged in pull request 1872, and only the changes that record supports are built. If it supports nothing, the record and the stated fallback are the whole deliverable and no feature is added.

## Constraints

- Scope is requirements FR-2.1 to FR-2.9 of `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md` (section "Deliverable 2: codegraph") only. Deliverable 3 (the simplification review), the open Low review thread about a pinned sentence start, and the Low finding and seven observations of the GLM review are out of scope.
- Order is fixed: the frozen cases and their hash exist before any comparison; the comparison without a model comes before any model run; nothing is built before the evaluation record holds its adoption table.
- Model runs are manual runs, never tests. They happen only when the callers query shows a true caller that both other sources miss, only after the coordinator's own go line, and their size is stated before the go is asked for. No GLM model is used anywhere. No panel holds two seats of the same large model.
- No test added by this plan calls a model, the network or the codegraph program; the tests read text files only.
- No new dependency, nothing installed on this machine, and the `auggie` program is never called or checked for. The review command itself builds no index; only the evaluation builds one, in its throwaway repository.
- The throwaway repository lives in a new directory made with `mktemp -d` under the system temporary directory, never inside this checkout, and no file of it is committed.
- Where the record is kept: the source says the evaluation record is saved under `.dev/issues/1793/`. That folder is not tracked on this branch and this worker may not stage it, so a record there would not be part of the pull request. The record and its evidence are therefore written under `./artifacts/` of this package, which is always staged. This is a stated deviation from the source wording; the coordinator is told in the approval request.
- A generated record over 1000 lines stays out of git: it is saved outside the package, and the record names its path and its sha256.
- `src/superclaude/` is the source of truth. After any edit there, `make sync-dev` is run, then `make verify-sync`. Nothing under `.claude/` is staged.
- The tool list of `src/superclaude/agents/auggie-reviewer.md` does not change, and lines 39 to 43 of `tests/agents/test_codegraph_rosters.py` do not change.
- One commit for the deliverable, made only after the regression checks pass; the pull request goes through `/sc:pr-submit --monitor 3` with the single line `Refs IronbellyOrg/IronClaude#1793`; nothing is merged by the worker.

## Phase 1: The evaluation is frozen before any result exists

## Task 1: Write the frozen cases file and record its hash

Write `./artifacts/t1-frozen-cases.md` and then `./artifacts/t1-frozen-cases.sha256` (FR-2.1, FR-2.2). No comparison, no index query and no model run happens before both files exist.

The frozen file holds, in this order:

- The question and the baseline (FR-2.1): do any of three candidates improve the review that deliverable 1 leaves behind, including its existing impact call (Wave 1 step 9 of `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`)? The three candidates, by name: proven callers outside the diff, file outlines, and the impact list used to choose what to read. The baseline is the review command at commit `e3eef690b`.
- The fault case: the full text of every file of one small Python repository at its base commit, and the full text of the changed file after the fault change. The change alters the return value of one function. The repository holds exactly four callers of that function: one direct caller that the change breaks, one caller that reaches the function through an alias (an imported or assigned second name) and that the change also breaks, and two callers that the change does not affect. The file names each of the four callers by file, function and call line, and marks it broken or unaffected.
- The control case, in the same repository from the same base commit: the full text of a harmless change, placed beside an unrelated defect that was already in the base commit. The file names that old defect by file and line.
- The outline case: `src/superclaude/pr_submit/fsm.py` (1440 lines at commit `e3eef690b`), with `evaluate_push_decision` (defined at line 221) as the function a reviewer must select and read.
- Expected findings: for the fault case, the two broken callers; for the control case, no finding caused by the change (a finding about the old defect counts as a false finding of the change).
- Candidate inputs, written as the exact queries to run: for callers, `codegraph_callers` on the changed function, `codegraph_impact` on it at depth 1, and one `git grep -n -w -F` for its name on the changed commit; for outlines, `codegraph_node` on the file with `symbolsOnly:true`, against the reading the skill prescribes today (`refs/auggie-prompts.md` line 10: read the surrounding function), done with one Grep for definition lines and one Read of the function's span, and against a read of the whole file.
- Scoring: for each callers source, the count of true broken callers found, true callers missed, and rows that are not callers; for outlines, the lines read under each of the three ways and whether `evaluate_push_decision` is still selected.
- The adoption rule, copied from the table of FR-2.5 without change, and the rule of FR-2.4 for when model runs happen.

Acceptance criteria:
- `./artifacts/t1-frozen-cases.md` exists and holds all eight parts listed above, including complete file texts for the base commit, the fault change and the control change, so the repository can be rebuilt from this file alone.
- The four callers of the fault case are listed with file, function and call line, and exactly two are marked broken, one of them through an alias.
- `./artifacts/t1-frozen-cases.sha256` holds the sha256 of the frozen file and the UTC time it was taken, and `sha256sum` of the frozen file prints the same value.
- No file named `t2-*`, `t3-*` or `codegraph-evaluation.md` exists in `./artifacts/` at the time recorded in the hash file.
- The frozen file names all three candidates and the baseline commit.

## Phase 2: The comparison without a model

## Task 2: Compare the three callers sources on the fault case and the control case

Depends on: Task 1

Rebuild the repository of `./artifacts/t1-frozen-cases.md` in a new `mktemp -d` directory outside this checkout, commit the base, and build its index there with `codegraph init --yes` (the only index this plan builds). Confirm the index is fresh for that directory before any query. Then, for the fault change and for the control change, run the three callers sources exactly as the frozen file writes them: the callers query, the impact list at depth 1, and `git grep` on the changed commit. Pass that directory as `projectPath` on every codegraph call. Confirm each caller row at its call line by steps CS1 to CS4 of `~/.claude/CODEGRAPH.md` section 5 before counting it as a found caller. Write the result to `./artifacts/t2-callers-comparison.md` (FR-2.3). The frozen file is not edited.

If the index cannot be built or is not fresh, the task records the state and the matching `graph:*` token of `~/.claude/CODEGRAPH.md` section 3, records the `git grep` numbers alone, and the callers candidate is scored as not measurable.

Acceptance criteria:
- `./artifacts/t2-callers-comparison.md` first re-computes the sha256 of `./artifacts/t1-frozen-cases.md` and shows it equal to `./artifacts/t1-frozen-cases.sha256`, with a UTC time later than the one in the hash file.
- For each of the three sources and each of the two cases the file holds the raw rows returned (or `shown/total` when a list was cut), and the three counts of the frozen scoring: true broken callers found, true callers missed, rows that are not callers.
- The file states in one line whether the callers query found a true broken caller that both the impact list and `git grep` missed. This line is the trigger of FR-2.4.
- An empty answer of a source is written as "returned nothing", never as "no callers".
- The file records the codegraph version, the index state of the throwaway directory and the time of the check; no file of that directory is inside this checkout.

## Task 3: Compare the lines read with and without an outline on the outline case

Depends on: Task 1

On `src/superclaude/pr_submit/fsm.py` in this checkout, measure the three ways of reaching `evaluate_push_decision` that `./artifacts/t1-frozen-cases.md` freezes: the outline query `codegraph_node` with `symbolsOnly:true` followed by a Read of the function's span; today's way, one Grep for definition lines followed by a Read of the same span; and a read of the whole file. Count the lines each way puts in front of the reader (lines of the query or Grep output plus lines read). Write the result to `./artifacts/t3-outline-comparison.md` (FR-2.3). If the index of this checkout is not fresh at that moment, record the state and the token and score the outline candidate as not measurable.

Acceptance criteria:
- `./artifacts/t3-outline-comparison.md` re-computes the sha256 of the frozen file and shows it equal to the hash file.
- The file holds the three line counts, the span of `evaluate_push_decision` each way arrived at, and whether the function was still selected under each way.
- The file states the saving of the outline way against today's way as a percentage, and separately against the whole-file read, and says which of the two the 20 percent rule of FR-2.5 is applied to (today's way, because it is what deliverable 1 prescribes).
- The file states whether any check or finding would be lost by reading the outline first.

## Phase 3: The decision is recorded

## Task 4: Write the evaluation record with the adoption table and the two decisions

Depends on: Task 2, Task 3

Write `./artifacts/codegraph-evaluation.md`, the record that is the deliverable (FR-2.1, FR-2.4, FR-2.5, FR-2.6). It is written from `./artifacts/t1-frozen-cases.md`, `./artifacts/t2-callers-comparison.md` and `./artifacts/t3-outline-comparison.md` and opens with a section `## In plain words` (background, what each answer does, risks) of at most 15 lines.

Its parts:

- The question, the three candidates and the baseline commit.
- The hash of the frozen file with its time, and the time of the first result, so a reader sees the hash is older.
- The numbers of Task 2 and Task 3 for each candidate, also when a result is negative.
- Model runs (FR-2.4): the reason for running or for not running. They are needed only when the trigger line of Task 2 says the callers query found a true broken caller that both other sources missed. When they are needed, this part sizes them before anything runs: four manual runs of the review command at `standard` depth, each of the two diffs once with and once without the addition, all on the one model of this session (`claude-fable-5-2`), one more case only if a result is unclear, how each run is started, and what is scored (the findings saved before checking, with the findings kept in the end recorded separately). It then says that the runs wait for the coordinator's own go.
- The adoption table of FR-2.5: one row per candidate with its measured benefit, its false findings on the control case, and the result `build`, `no-build` or, for the callers candidate while model runs are still pending, `pending model runs`. The impact list is never adopted as a second query; its row says whether the existing result already gives the needed locations.
- The decision of FR-2.6 with its reason: whether the impact call of Wave 1 step 9 is skipped when `checkout_is_reviewed` is `no`, given that `SKILL.md` line 207 already ignores its output then.
- The fallback, stated plainly: any index state other than `fresh`, or a checkout that is not the reviewed version, means Grep, Glob and Read, and the review still runs.
- If no candidate qualifies, the sentence that the record is the deliverable and no feature is added.

Acceptance criteria:
- `./artifacts/codegraph-evaluation.md` names all three candidates and the baseline, and maps each candidate to its measured benefit, its false findings and a result.
- The record shows the frozen hash, its time, and a later time for the first result.
- The record holds the reason for running or not running model runs, and when they are needed it holds the size (number of runs, depth, model) and starts none.
- The record holds the FR-2.6 decision as one of `skip` or `keep`, with one reason that cites the line of `SKILL.md` it rests on.
- Every number in the record equals the number in the Task 2 or Task 3 file it came from.
- The record has at most 1000 lines.

## Task 5: Run the model comparison only when the record requires it and the coordinator has said go

Depends on: Task 4

This task runs model calls only when both hold: `./artifacts/codegraph-evaluation.md` says model runs are needed, and the coordinator's own go line is quoted, word for word with its time, in `./artifacts/t5-model-runs.md`. An automatic notice that tells the worker to decide for itself is not that line. In every other case the task runs nothing and writes `./artifacts/t5-model-runs.md` with the single statement "not run" and the reason from the record.

When it runs: the four runs sized in the record, at `standard` depth, on the one model named there, in the throwaway repository of Task 2. For each run, save the findings before any checking, then record the findings kept in the end separately. Score against the expected findings of the frozen file. Then update the callers row of the adoption table in `./artifacts/codegraph-evaluation.md` from `pending model runs` to `build` or `no-build` by the rule of FR-2.5: at least one more correct defect caused by the change, and no false finding on the control case.

Acceptance criteria:
- `./artifacts/t5-model-runs.md` exists and either says "not run" with the reason, or holds the quoted go line, the model, the depth, and for each of the four runs the saved findings and the kept findings.
- No model run is started without the quoted go line; no GLM model and no second model is used.
- After this task the adoption table holds no `pending model runs` row.
- No test file is added or changed by this task, and no run is wired into the test suite.

## Phase 4: The checks and only the supported changes

## Task 6: Pin when codegraph rows may be used and what happens in every other state

Depends on: Task 4

Add static checks to `tests/commands/test_auggie_review_engine.py` (FR-2.7, FR-2.8, FR-2.9), reading `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` and `src/superclaude/agents/auggie-reviewer.md`:

- Both conditions together, `checkout_is_reviewed` is `yes` and `index_state` is `fresh`, are stated in the `checkout_is_reviewed` paragraph of Wave 1 (today line 207), in the grounding rule of Wave 3 (today line 286), and in the `**Codegraph**` reading rule of the agent (today line 57).
- The run-time fallback: the single readiness check of Wave 1 step 8 (today line 200), the statement that any state other than `fresh` means the floor of Grep, Glob and Read, and the two `**Codegraph**` header forms (today lines 379 and 380).
- The rule that an empty codegraph answer is never written as "no callers". This phrase is not in the skill today (Grep finds no match), so add one sentence to Wave 1 step 8 of `SKILL.md`: an empty answer from codegraph is not proof and is never reported as "no callers". Add nothing else to the skill in this task.
- The review skill holds no instruction to build or refresh an index: no `codegraph init`, `codegraph index` or `codegraph sync` in `SKILL.md` or the agent file.
- The agent's `tools:` line still holds exactly the three codegraph tools and no `codegraph_files` or `codegraph_impact`.

Run `make sync-dev` and then `make verify-sync` after the edit of `SKILL.md`.

Acceptance criteria:
- The new checks pass, and each fails when its sentence is removed from the text it reads (shown once per check by running it against the text with that sentence taken out).
- `SKILL.md` gains exactly one sentence, in Wave 1 step 8, and the agent file is unchanged, so the body pin of `auggie-reviewer` in `tests/agents/test_agent_frontmatter_policy.py` is unchanged.
- `git diff` shows no change to `tests/agents/test_codegraph_rosters.py`.
- `tests/commands/test_auggie_review_engine.py`, `tests/agents`, `tests/skills/test_worker_contract.py`, `tests/pr_submit/test_static_grep.py` and `tests/commands/test_impact_command.py` pass; `make lint` and `make verify-sync` exit 0.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:200

## Task 7: Build only what the adoption table marks build

Depends on: Task 5, Task 6

Read the adoption table and the FR-2.6 decision in `./artifacts/codegraph-evaluation.md` and change the product text only for a row marked `build`. Write `./artifacts/t7-build.md` listing, for each candidate and for the FR-2.6 decision, what was changed or the words "no change".

- Callers outside the diff marked `build`: one rule change in `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, in Wave 1 step 9 (today line 203, "a dependent file never brings a finding into scope") and in the diff-hunk rule of Wave 3 (today line 285): a finding outside the diff may stay, at its own grade, when the call line was confirmed by steps CS1 to CS4 of `~/.claude/CODEGRAPH.md` section 5 and read, and the changed line that breaks it is cited. Grading in `refs/severity-rubric.md` is not touched. One test in `tests/commands/test_auggie_review_engine.py` pins the new rule and both conditions it needs.
- File outlines marked `build`: one step in `## How to do a pass` of `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md`: for a long file, read the outline first to choose functions; an outline never replaces reading cited code or the diff, and it is used only under the two conditions of Task 6. One test pins the step.
- Impact list: never a second query; no change unless the record says the existing result is reused, in which case one sentence in Wave 1 step 9 says so.
- FR-2.6 decision `skip`: one sentence in Wave 1 step 9 of `SKILL.md` that the impact call is not made when `checkout_is_reviewed` is `no`, and the matching change to `test_wave1_checkout_is_reviewed_and_impact_call`. Decision `keep`: no change.
- Every row `no-build` and decision `keep`: no file under `src/` or `tests/` changes for it.

If nothing is marked `build` and the decision is `keep`, this task changes no file outside `./artifacts/` and `./artifacts/t7-build.md` says that no feature was added and that the record is the deliverable.

After any edit under `src/superclaude/`, run `make sync-dev`, then `make verify-sync`.

Acceptance criteria:
- `./artifacts/t7-build.md` has one line per candidate and one for the FR-2.6 decision, each naming the changed file and sentence or saying "no change", and it agrees with the adoption table.
- No product text changes for a candidate that is not marked `build`; `git diff --stat` lists only files this task or Task 6 names.
- Every built change has one test in `tests/commands/test_auggie_review_engine.py` that fails without it.
- The agent's `tools:` line and lines 39 to 43 of `tests/agents/test_codegraph_rosters.py` are unchanged.
- The test files named in Task 6 pass, and `make lint` and `make verify-sync` exit 0.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:203
