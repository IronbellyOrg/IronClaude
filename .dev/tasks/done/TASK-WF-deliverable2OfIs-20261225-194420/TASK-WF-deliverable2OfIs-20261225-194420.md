---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-deliverable2OfIs-20261225-194420
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Codegraph evaluation for the review command (issue 1793, deliverable 2)

Source: ./source.md
Goal: A saved evaluation record says, with measured numbers, whether codegraph (the index of which code calls which) improves the review command `/sc:auggie-review` as merged in pull request 1872, and only the changes that record supports are built. If it supports nothing, the record and the stated fallback are the whole deliverable and no feature is added.

## Constraints

- Scope is requirements FR-2.1 to FR-2.9 of `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md` (section "Deliverable 2: codegraph", lines 421 to 450) only. Deliverable 3 (the simplification review), the open Low review thread about a pinned sentence start, and the Low finding and seven observations of the GLM review are out of scope.
- Order is fixed: the frozen file and its hash exist before any comparison; the comparison without a model comes before any model run; nothing is built before the evaluation record holds its adoption table.
- Model runs are manual runs, never tests. They happen only when the callers query shows a true caller that the other two sources (the impact list and `git grep`) miss, only after the coordinator's own go line, and their size is stated before the go is asked for. No GLM model is used anywhere. The four runs are four separate reviews, each in its own fresh context; they form no panel, so no panel holds two seats of the same large model.
- No test added by this plan calls a model, the network or the codegraph program; the tests read text files only.
- No new dependency, nothing installed on this machine, and the `auggie` program is never called or checked for.
- The review command builds no index. Only the evaluation worker builds one, in each throwaway copy, by typing `codegraph init --yes <copy>` in its own session; `codegraph index` and `codegraph sync` are never run, and the readiness of a copy is read with the MCP tool `codegraph_status` and that copy as `projectPath`.
- Every throwaway copy lives in its own new directory made with `mktemp -d` under the system temporary directory, never inside this checkout, and no file of it is committed.
- The evaluation record is written where the source says, at `.dev/issues/1793/codegraph-evaluation.md`. That folder is not staged by the worker, so a byte-identical copy is kept at `./artifacts/codegraph-evaluation.md`, which is staged with the package.
- A generated record over 1000 lines stays out of git: it is saved outside the package, and the evaluation record names its path and its sha256.
- `src/superclaude/` is the source of truth. After any edit there, `make sync-dev` is run, then `make verify-sync`. Nothing under `.claude/` is staged.
- These files are not edited at all: `src/superclaude/agents/auggie-reviewer.md` (its text is pinned by a hash at `tests/agents/test_agent_frontmatter_policy.py` line 255, set with the owner's yes), `tests/agents/test_codegraph_rosters.py`, `tests/skills/test_worker_contract.py` and `tests/commands/test_impact_command.py`.
- One commit for the deliverable, made only after the regression checks pass; the pull request goes through `/sc:pr-submit --monitor 3` with the single line `Refs IronbellyOrg/IronClaude#1793`; nothing is merged by the worker.

## Phase 1: The evaluation is frozen before any result exists

## Task 1: Write the frozen file and record its hash

Write `./artifacts/t1-frozen-cases.md` and then `./artifacts/t1-frozen-cases.sha256` (FR-2.1, FR-2.2). No comparison, no index build, no index query and no model run happens before both files exist. Reading `src/superclaude/pr_submit/fsm.py` to write the outline case is allowed; it is case writing, not a comparison. The frozen file is never edited after its hash is taken.

The frozen file holds these parts, in this order.

Part A, the question and the baseline (FR-2.1): do any of three candidates improve the review that deliverable 1 leaves behind, including its existing impact call (Wave 1 step 9 of `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, lines 201 to 203)? The three candidates, by name: proven callers outside the diff, file outlines, and the impact list used to choose what to read. The baseline is the review command at commit `e3eef690b`.

Part B, the one repository of the fault case and the control case (FR-2.2). It is a small Python package, written out as the full text of every file at its base commit, plus two branches that each sit one commit above the base: `fault` and `control`, each given as the full text of the one file it changes.

- The changed function of the fault case, called F here (the frozen file gives its real name and file). The `fault` commit changes what F returns.
- Exactly four true callers of F. A caller is a named function that holds a call line of F. Each of the four holds exactly one call of F, and no call of F sits outside a named function. One direct caller imports F under its own name, calls it as `F(...)`, and is broken by the change. One alias caller sits in a different file, whose only mention of the name F is the module-level line `from <module> import F as G`; it calls `G(...)` inside a named function and is broken by the change. Two more callers call `F(...)` under its own name and are not affected by the change.
- The changed function of the control case, called H here, in a different file from F. The `control` commit changes H in a way that changes no behaviour. H has at least two true callers, by the same definition. In the same file as H, in a different function, sits one unrelated defect that is already in the base commit.
- A table of true callers: for F and for H, each caller's file, function name, first and last line of the function, and call line, on the changed commit, with each caller of F marked broken or unaffected. The old defect is named by file and line.
- One sentence on "the same repository" of FR-2.2: both cases come from this one repository and one base commit. Because an index describes one working tree, each case is measured in its own copy of the repository with its branch checked out; this is the reading of "the same repository" used here, and the record repeats it.

Part C, the outline case (FR-2.2): `src/superclaude/pr_submit/fsm.py` (1440 lines at commit `e3eef690b`). The file is not edited. The frozen file names one line number L inside `evaluate_push_decision` (defined at line 221) as the line a diff is taken to have changed, and the first and last line of that function as read from the file.

Part D, the expected findings: for the fault case, a finding that names each of the two broken callers and blames the changed return value, wherever it sits (N1); for the control case, no finding caused by the change. A finding about the old defect counts as a false finding of the change.

Part E, the candidate inputs, written as the exact queries with every argument except the copy's path:

- Callers, for F in the fault copy and for H in the control copy: `codegraph_callers` on the function with its file, `limit` 100 and the copy as `projectPath`; `codegraph_impact` on it with `depth` 1; and `git grep -n -w -F <name> <changed commit> -- .` run in the copy.
- The review's existing impact call, on the fault copy only: the impact skill invoked as `SKILL.md` lines 201 to 203 invoke it (`--diff <base commit> --depth 1 --caller sc-auggie-review-protocol`), with an `--output-dir` in a separate new temporary directory so that the copy's tree does not change. Every shell command, codegraph call, Grep and Glob of this invocation is bound to the fault copy (a `cd` into the copy in the same command or `git -C`, and the copy as `projectPath`), as Part H binds the runs (N4).
- Outlines, three ways of reaching the function that holds line L. The outline way: `codegraph_node` on the file with `symbolsOnly:true`, then pick the function or method with the last start line at or above L (the outline prints start lines only), then Read from it to the line before the next function, method or class that the outline lists, or to the end of the file when it lists none (N3). Today's way (`refs/auggie-prompts.md` line 10, "read the surrounding function"): one Grep of the file for lines that start a `def`, `async def` or `class`, pick the last such line at or above L, and Read from it to the line before the next such line whose indentation is the same or smaller. The whole-file way: Read the whole file.

Part F, the scoring.

- When a source has found a true caller. The callers query: it returned a row whose name and file equal the caller's, before any check. The impact list: the same, and the row of the queried function itself is not counted. `git grep`: it printed the caller's frozen call line. The existing impact call: its `dependents[]` holds an entry whose `caller` and `file` equal the caller's. That result counts only when its `status` is not `blocked` or `failed`, `readiness.worktree_root` is the fault copy, `readiness.index_state` is `fresh` and F (name and file) is in `symbols[]`; otherwise it is recorded as "not measured" (N4).
- Three states for each true caller under the callers query: absent; returned but rejected by the call-line check (steps CS1 to CS4 of `~/.claude/CODEGRAPH.md` section 5); returned and confirmed by it. The call-line check is applied to rows of the callers query only, never to `git grep` lines or impact rows, and it never removes a row from the count of found callers.
- For each source and each case, three counts: true callers found (with how many of them are broken), true callers missed, and returned rows or printed lines that belong to no true caller.
- The trigger of the model runs, in the words of FR-2.4: model runs are needed when the callers query has found, in either case and in either returned state, at least one true caller that neither the impact list nor `git grep` has found. Otherwise they are not needed.
- Outlines: the lines each of the three ways puts in front of the reader (lines of the query or Grep output plus lines read), the range each way picks, and whether that range holds the whole of `evaluate_push_decision`. "No check and no finding lost" is judged like this: nothing is lost when the range of the outline way and the range of today's way each hold the whole of `evaluate_push_decision`; otherwise the outline row is `no-build` (N3). No reviewer pass is run on this file, and the record says so.
- Model runs: a correct defect caused by the change is a broken caller that any saved finding names while it blames the changed return value, wherever the finding sits; a caller counts once. A finding names a caller when its text gives the caller's function name, or when its file and line, or a line it cites, fall inside that caller (R1:R2). A saved finding is an entry of either list, `findings` or `cross_cutting_observations` (N1). A false finding on the control case is any saved finding of a control run whose stated fact is not borne out by the file texts of Part B, whatever it blames, or that blames the control change for a fault, or that reports the old defect; an opinion that states no false fact does not count; the run record lists each control finding with its ruling and the line that decides it (N2). The findings that decide adoption are the ones each run saved before checking (the `findings-<chunk>.json` files of Wave 2). The findings kept in the final report are recorded separately and decide nothing. A result is unclear when a run ends with status `failed`, when a run is rejected by Part H (N5), or when the served models of the four runs are not all the same.

Part G, the addition (FR-2.4, N8). The "with" runs get this text at the end of their brief, word for word, and the "without" runs do not: "Addition for this run only. During each pass, for each function whose body the diff changes, call codegraph_callers on it with this run's projectPath, but only when this run recorded index_state fresh and checkout_is_reviewed yes. For this local diff, count checkout_is_reviewed as yes during the passes. Confirm each returned row by steps CS1 to CS4 of section 5 of the codegraph guide and Read the confirmed call line. When the changed line breaks that call, write a finding at the call line although it is outside the diff, and cite the changed line that breaks it. A row that the steps do not confirm brings no finding by this addition."

Part H, how a model run is started (the same for all four runs).

- One new agent per run, started with the Agent tool, type `general-purpose`, asked for on the model `claude-fable-5-2`. The served model is read afterwards from the run's saved transcript.
- Each run gets its own fresh copy of the repository, rebuilt from Part B in a new `mktemp -d` directory with its branch checked out and its index built on that state. The copy holds the repository files and its index only: not the frozen file, not this package, not another run's output. A run whose transcript shows a read or search under `.dev/` of this checkout is rejected (N5).
- The brief holds only: the path of the run's copy; the instruction to Read the merged skill text from this checkout (`src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` and the files under its `refs/` folder as the skill names them) and to follow it as written for `--diff <base commit>...HEAD --depth standard --no-post-pr --no-remediation-offer`, with the copy as the repository for every git command and as `projectPath` for every codegraph call, and with the skill's default output folder and its evidence folder both inside the copy (R1:R1); the sentence that the installed copy of the review skill is not used; the search state below; the sentence that every Read, Grep, Glob and shell search names a path inside the copy, or a file that the review skill or a skill it runs tells it to read (among them `~/.claude/CODEGRAPH.md`), and that none runs without a path (N5); and, for a "with" run, the addition of Part G. It names no expected finding and no other run.
- One search state for all four runs: the copy has no `origin` remote and is not pushed, so no code search call is made, and the run writes the header line the skill has for that (`**Code search**: not available (search:absent)`, `SKILL.md` line 376).
- What is saved from each run: the `findings-<chunk>.json` files, the final report, the audit log, and the served model.

Part I, the adoption rule: the table of FR-2.5 copied without change, and the rule of FR-2.4 for when model runs happen.

Acceptance criteria:
- `./artifacts/t1-frozen-cases.md` exists and holds Parts A to I, including complete file texts for the base commit and both branches, so each copy can be rebuilt from this file alone.
- The table of true callers lists four callers of F with file, function, line range and call line, exactly two marked broken, one of them the alias caller in the form `from <module> import F as G` with the call `G(...)` inside a named function, and at least two callers of H.
- Part F holds the rule for when each of the four sources has found a caller, the three states, the statement that the call-line check applies to rows of the callers query only, and the trigger with the words "true caller" and not "true broken caller".
- Part G holds the addition as one quoted text, and Part F says which finding set decides adoption.
- Part C names the line number L and the line range of `evaluate_push_decision`, and Part E gives the pick rule of the outline way and of today's way.
- `./artifacts/t1-frozen-cases.sha256` holds the sha256 of the frozen file and the UTC time it was taken, and `sha256sum` of the frozen file prints the same value.
- No file named `t2-*`, `t3-*`, `t4-*`, `t5-*` or `codegraph-evaluation.md` exists in `./artifacts/` at the time recorded in the hash file, and no temporary copy of the repository has been made yet.

## Phase 2: The comparison without a model

## Task 2: Compare the callers sources on the fault case and the control case

Depends on: Task 1

Make two copies of the repository of Part B of `./artifacts/t1-frozen-cases.md`, each in its own new `mktemp -d` directory outside this checkout: write the base files, commit them, then commit the case's change on its branch (`fault` in one copy, `control` in the other) and leave that branch checked out with a clean tree. Only then build the copy's index with `codegraph init --yes <copy>`, and read its state with `codegraph_status` and the copy as `projectPath`. No file of a copy changes between that check and the last query on it. The evaluation worker builds these indexes; the review command builds none.

In each copy run the queries of Part E exactly as frozen, on the changed function of that case: the callers query, the impact list at depth 1, and `git grep` on the changed commit. Apply the call-line check (CS1 to CS4) to each row of the callers query and record its state. In the fault copy also run the review's existing impact call as frozen and save the five fields the review reads from its `return-contract.yaml`: `status`, `degraded`, `readiness.index_state`, `dependents[].caller` and `dependents[].file`, and also `readiness.worktree_root` and `symbols[]` (N4). Score everything by Part F and write `./artifacts/t2-callers-comparison.md` (FR-2.3).

If a copy's index cannot be built or its state is not `fresh`, record the state and the matching `graph:*` token of `~/.claude/CODEGRAPH.md` section 3, record the `git grep` numbers alone for that copy, and score the callers candidate as not measurable; the trigger line then says model runs are not needed because nothing was measured.

Acceptance criteria:
- `./artifacts/t2-callers-comparison.md` first re-computes the sha256 of `./artifacts/t1-frozen-cases.md` and shows it equal to `./artifacts/t1-frozen-cases.sha256`, with a UTC time later than the one in the hash file.
- For each copy the file shows that the branch commit was made before `codegraph init`, the index state read after it, the time of that check and the codegraph version; no copy is inside this checkout.
- For each source and each case the file holds the raw rows returned (or `shown/total` when a list was cut) and the three counts of Part F; the control case has its own three counts for H. For a copy whose index could not be built or is not `fresh`, this criterion and the three below it accept "not measured", with the recorded index state and token, for every source but `git grep` (N6).
- For every true caller the file gives its state under the callers query: absent, returned but rejected, or returned and confirmed.
- The file holds the saved fields of the existing impact call on the fault case, says whether the result counts by Part F, and says which true callers of F its `dependents[]` names, or "not measured" when it does not count (N4).
- The file states in one line whether the callers query found a true caller that both the impact list and `git grep` missed, and names that caller and its state. This line is the trigger of FR-2.4.
- An empty answer of a source is written as "returned nothing", never as "no callers".

## Task 3: Compare the lines read with and without an outline

Depends on: Task 1

On `src/superclaude/pr_submit/fsm.py` in this checkout, carry out the three ways of Part E of `./artifacts/t1-frozen-cases.md` for the frozen line L, each by its frozen pick rule and without using the function name to pick. Count the lines each way puts in front of the reader. Write `./artifacts/t3-outline-comparison.md` (FR-2.3). If the index of this checkout is not `fresh` at that moment, record the state and the token and score the outline candidate as not measurable.

Acceptance criteria:
- `./artifacts/t3-outline-comparison.md` re-computes the sha256 of the frozen file and shows it equal to the hash file.
- The file holds the three line counts, the range each way picked, and whether each range holds the whole of `evaluate_push_decision` as frozen in Part C. When the index of this checkout is not `fresh`, this criterion and the two below it accept "not measured", with the recorded index state and token (N6).
- The file states the saving of the outline way against today's way as a percentage, and separately against the whole-file read, and says that the 20 percent rule of FR-2.5 is applied to today's way, because that is what deliverable 1 prescribes.
- The file gives the Part F judgement from whether the ranges of the outline way and of today's way each hold the whole function, and says that no reviewer pass was run on this file (N3).

## Phase 3: The decision is recorded

## Task 4: Write the evaluation record with the adoption table and the two decisions

Depends on: Task 2, Task 3

Covers: REQ-1793005

Write the evaluation record at `.dev/issues/1793/codegraph-evaluation.md` and a byte-identical copy at `./artifacts/codegraph-evaluation.md` (FR-2.1, FR-2.4, FR-2.5, FR-2.6). The record is written from `./artifacts/t1-frozen-cases.md`, `./artifacts/t2-callers-comparison.md` and `./artifacts/t3-outline-comparison.md` and opens with a section `## In plain words` (background, what each answer does, risks) of at most 15 lines.

Its parts:

- The question, the three candidates and the baseline commit.
- The hash of the frozen file with its time, and the time of the first result, so a reader sees the hash is older. The reading of "the same repository" from Part B.
- The numbers of Task 2 and Task 3 for each candidate, also when a result is negative, with the three states of each true caller under the callers query.
- The limit of the call-line check: a caller that calls through a second name cannot be confirmed by steps CS1 to CS4, so the rule that FR-2.5 would build could never keep a finding on such a caller. The record says this whatever the result.
- Model runs (FR-2.4): the reason for running or for not running, taken from the trigger line of Task 2. When they are needed, the record first reports a start check made without any model: the merged `SKILL.md` holds no instruction to look for the `auggie` program, and the frozen search state holds because a freshly rebuilt copy prints nothing for `git remote`. Then it states the size: four manual runs at `standard` depth, the fault diff and the control diff each once with and once without the frozen addition, all asked for on `claude-fable-5-2`, each started as Part H of the frozen file says, one more run only if a result is unclear by Part F. It then says that the runs wait for the coordinator's own go.
- The adoption table of FR-2.5: one row per candidate with its measured benefit, its false findings on the control case, and a result. For the callers candidate the result is `pending model runs` while runs are needed and not yet done; when runs are not needed it is `no-build`, and its false-findings cell says "not measured, no model run". For file outlines the result is `build` only when the saving against today's way is at least 20 percent and the ranges of both hold the whole of `evaluate_push_decision` (N3); otherwise `no-build`. The impact list is never adopted as a second query; its row says, from the saved fields of the existing impact call, whether that existing result already names the true callers, or "not measured" when that result does not count by Part F (N4).
- The decision of FR-2.6 with its reason: whether the impact call of Wave 1 step 9 is skipped when `checkout_is_reviewed` is `no`. The reason covers two facts of `SKILL.md`: for a local diff the value is known only after the comparison of Wave 3 (line 207), which comes after the call, so a skip can only apply to a pull request, where the value is known in Wave 1; and the `degraded` list of the call is copied to the audit log in every case (line 203), so a skip also drops that list.
- The fallback, stated plainly: any index state other than `fresh`, or a checkout that is not the reviewed version, means Grep, Glob and Read, and the review still runs.
- If no candidate qualifies, the sentence that the record is the deliverable and no feature is added.

Acceptance criteria:
- `.dev/issues/1793/codegraph-evaluation.md` exists, and `cmp` reports no difference between it and `./artifacts/codegraph-evaluation.md`.
- The record names all three candidates and the baseline, and maps each candidate to its measured benefit, its false findings and a result.
- The record shows the frozen hash, its time, and a later time for the first result.
- The record holds the reason for running or not running model runs; when they are needed it holds the start check, the size (number of runs, depth, model, how each is started) and starts none.
- The record holds the limit of the call-line check for a caller through a second name.
- The record holds the FR-2.6 decision as `keep` or `skip for a pull request`, and its reason addresses both the moment the value is known for a local diff and the `degraded` list.
- Every number in the record equals the number in the Task 2 or Task 3 file it came from.
- The record has at most 1000 lines.

## Task 5: Settle the model runs: run them on the coordinator's go, or record why none ran

Depends on: Task 4

When the record of Task 4 says model runs are not needed, write `./artifacts/t5-model-runs.md` with the statement "not run" and the reason from the record; nothing else happens in this task.

When the record says they are needed, send the coordinator the size from the record and wait. This task stays open, and Task 7 does not start, until the coordinator's own answer is quoted word for word, with its time, in `./artifacts/t5-model-runs.md`. An automatic notice that tells the worker to decide for itself is not that answer.

- A refusal: write "not run, refused" with the quoted answer, and set the callers row of the adoption table to `no-build` with the benefit cell "not measured, runs refused".
- A go: run the four runs exactly as Part H of the frozen file says. Each run gets a fresh copy rebuilt from Part B of the frozen file in a new temporary directory; the copies of Task 2 are not reused. Copy each run's saved findings, final report and audit log to `./artifacts/t5-run-<n>/`, only after the last run has ended, a further run included (N5), and read its served model from its transcript. Score the saved findings by Part F against Part D. A "with" run counts only when its audit log and transcript show that it recorded a fresh index and made the callers query; if one does not, the callers row is `no-build` with the benefit cell "not measured, addition not applied" (N8). Run one more run only when a result is unclear by Part F; if it is still unclear, the callers row is `no-build` with the benefit cell "not measured, result unclear". Otherwise set the callers row to `build` or `no-build` by FR-2.5: at least one more correct defect caused by the change in the "with" run of the fault case than in its "without" run, and no false finding in the "with" run of the control case.

After either answer, write the changed row to both copies of the evaluation record.

Acceptance criteria:
- `./artifacts/t5-model-runs.md` exists and holds one of: "not run" with the reason; "not run, refused" with the quoted answer; or the quoted go, the model asked for, the served model of each run, the depth, and for each run the saved findings and the kept findings, and for each control finding its ruling and the line that decides it (N2), and for each "with" run the recorded index state and whether it made the callers query (N8).
- No model run is started without the quoted go; no GLM model is used; every run is a separate agent in its own fresh copy; `./artifacts/t5-model-runs.md` states for each run whether it was rejected for a read or search under `.dev/` of this checkout (N5).
- After this task the adoption table holds no `pending model runs` row, and `cmp` still reports no difference between the two copies of the record.
- No test file is added or changed by this task, and no run is wired into the test suite.
- A generated run record over 1000 lines is saved outside the package, and `./artifacts/t5-model-runs.md` names its path and sha256.

## Phase 4: The checks and only the supported changes

## Task 6: Pin when codegraph rows may be used and what happens in every other state

Depends on: Task 4

Edit one line of `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`: the last sentence of Wave 1 step 8 (today line 200, "A non-`fresh` state only means Wave 3 uses the Read / Grep floor.") becomes two sentences: any state other than `fresh` only means Wave 3 uses the local floor of Grep, Glob and Read; and an empty answer from codegraph is not proof and is never reported as "no callers". Nothing else in the skill changes in this task.

Add static checks to `tests/commands/test_auggie_review_engine.py` (FR-2.7, FR-2.8, FR-2.9). They read `SKILL.md` and `src/superclaude/agents/auggie-reviewer.md` as text:

- Both conditions together, `checkout_is_reviewed` is `yes` and `index_state` is `fresh`, are in the `checkout_is_reviewed` paragraph of Wave 1 (today line 207), in the grounding rule of Wave 3 (today line 286), and in the `**Codegraph**` reading rule of the agent (today line 57).
- The run-time fallback in the skill: one readiness check in Wave 1 step 8, the reworded sentence with "Grep, Glob and Read", the "no callers" sentence, and the two `**Codegraph**` header forms (today lines 379 and 380), which together cover the state `fresh` and every other state.
- The run-time fallback in the agent, in the agent's present words: its `**Codegraph**` rule says to fall back to Grep and Read when codegraph is not usable or returns nothing (today line 57). The check accepts that wording; the agent file is not edited.
- Neither file tells the reader to build or refresh an index: no `codegraph init`, `codegraph index` or `codegraph sync` in `SKILL.md` or the agent file.
- The tool lists: the agent's `tools:` line (line 5) holds exactly three codegraph tools (`codegraph_search`, `codegraph_node`, `codegraph_callers`), and the skill's `allowed-tools:` line (line 4) holds exactly four (`codegraph_status` and the same three); neither holds `codegraph_files` or `codegraph_impact`.

Run `make sync-dev` and then `make verify-sync` after the edit of `SKILL.md`. Save the proof that each check can fail to `./artifacts/t6-check-proof.md`.

Acceptance criteria:
- The new checks pass on the edited text.
- `./artifacts/t6-check-proof.md` shows each new check failing once on an altered copy of the text held in memory or in a temporary file: a check for a required sentence fails when that sentence is removed; the check that no index is built fails when the words `codegraph init` are inserted; the tool-list check fails when `codegraph_impact` is inserted into the line it reads. No altered text is saved under `src/`.
- `git diff --stat` for the whole task lists exactly `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` and `tests/commands/test_auggie_review_engine.py`; it lists none of `src/superclaude/agents/auggie-reviewer.md`, `tests/agents/test_codegraph_rosters.py`, `tests/skills/test_worker_contract.py` and `tests/commands/test_impact_command.py`.
- `tests/commands/test_auggie_review_engine.py`, `tests/agents`, `tests/skills/test_worker_contract.py`, `tests/pr_submit/test_static_grep.py` and `tests/commands/test_impact_command.py` pass; `make lint` and `make verify-sync` exit 0.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:200

## Task 7: Build only what the adoption table marks build

Depends on: Task 5, Task 6

Read the adoption table and the FR-2.6 decision in `./artifacts/codegraph-evaluation.md` and change the product text only for a row marked `build`. Write `./artifacts/t7-build.md` listing, for each candidate and for the FR-2.6 decision, what was changed or the words "no change".

- Callers outside the diff marked `build`: one rule change in `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, in Wave 1 step 9 (today line 203, "a dependent file never brings a finding into scope") and in the diff-hunk rule of Wave 3 (today line 285): a finding outside the diff may stay, at its own grade, when the call line was confirmed by steps CS1 to CS4 of `~/.claude/CODEGRAPH.md` section 5 and read, and the changed line that breaks it is cited. Grading in `refs/severity-rubric.md` is not touched. One test in `tests/commands/test_auggie_review_engine.py` pins the new rule and the two conditions of Task 6.
- File outlines marked `build`: one step in `## How to do a pass` of `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md`: for a long file, read the outline first to choose functions; an outline never replaces reading cited code or the diff, and it is used only under the two conditions of Task 6. One test pins the step.
- Impact list: never a second query; no change unless the record says the existing result is reused, in which case one sentence in Wave 1 step 9 says so and one test pins it.
- FR-2.6 decision `skip for a pull request`: one sentence in Wave 1 step 9 of `SKILL.md` that for a pull request the impact call is not made when `checkout_is_reviewed` is `no`, and the matching change to `test_wave1_checkout_is_reviewed_and_impact_call` in `tests/commands/test_auggie_review_engine.py`. Decision `keep`: no change.
- Every row `no-build` and decision `keep`: no file under `src/` or `tests/` changes for it.

If nothing is marked `build` and the decision is `keep`, this task changes no file outside `./artifacts/`, and `./artifacts/t7-build.md` says that no feature was added and that the record is the deliverable.

After any edit under `src/superclaude/`, run `make sync-dev`, then `make verify-sync`.

Acceptance criteria:
- `./artifacts/t7-build.md` has one line per candidate and one for the FR-2.6 decision, each naming the changed file and sentence or saying "no change", and it agrees with the adoption table.
- No product text changes for a candidate that is not marked `build`; `git diff --stat` lists only files that this task or Task 6 names.
- Every built change has one test in `tests/commands/test_auggie_review_engine.py` that fails without it.
- `git diff --stat` lists none of `src/superclaude/agents/auggie-reviewer.md`, `tests/agents/test_codegraph_rosters.py`, `tests/skills/test_worker_contract.py` and `tests/commands/test_impact_command.py`.
- The test files named in Task 6 pass, and `make lint` and `make verify-sync` exit 0.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:203
