---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-designSpec-20261212-225625
version: "1"
priority: Medium
created_date: "2026-12-12"
---

# Write the watcher and coordinator chain map (issue 777)

Source: ./source.md
Goal: One new document, `docs/designs/issue-watcher-chain-map.md`, maps one issue's path from filing to merge. Each step is labelled automatic, manual by design, or manual by gap. Built behaviour is shown apart from filed proposals, the open decisions and the gap order are laid out for Ryan and Clay, and the existing docs tests stay green.

## Constraints

- Documentation only: change no code, test, gate or behaviour. The only repository file this plan adds outside the plan package is `docs/designs/issue-watcher-chain-map.md`. Do not edit `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher-zero-setup-coder-handoff.md`, `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md`, `docs/user-guide/commands.md` or `src/superclaude/core/HOW-WE-WORK.md` (all pinned by docs tests or owned by other issues).
- The map keeps the merged R38 design and the approval gates (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, row R38 and the section "Gates that stay manual"). It never describes removing a gate R38 keeps.
- Read every cited file with `git show <stamp>:<path>` at one recorded full SHA, never a branch name. The committed map contains no `/home/` path, no `.dev/issues/` path, no sync-mirror path, no story decision number and no link to any repository other than `IronbellyOrg/IronClaude`.
- Every `gh` call names `--repo IronbellyOrg/IronClaude`. Post nothing on any issue, close nothing, file no issue, pass no Orca link flag, and never touch the public upstream parent repository.
- The rule ids (ST-, LB-, IN-, PB-, PL-, EV-, PR-, OD-, G7-, CF-) quoted in `./source.md` refer to `.dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/merged-requirements.md`. Read the section a task names there before applying a rule.
- Do not stage or commit anything under `.claude/` or `.dev/issues/`.

## Phase 1: Skeleton and the seven phase tables

## Task 1: Bring the branch up to date and create the map skeleton with its header block

Run `git fetch origin`, then rebase the branch onto `origin/integration` (the branch has no commits of its own and the worktree is behind `origin/integration`), and record the full SHA of `origin/integration` as the stamp. Check the file name is still free: `git ls-tree --name-only origin/integration docs/designs/` must not list `issue-watcher-chain-map.md`, and `gh pr list --repo IronbellyOrg/IronClaude --state open --search "chain-map"` must show no pull request adding it. If the name is taken, use `docs/designs/issue-watcher-lifecycle.md` and say so in the change log.

Create `docs/designs/issue-watcher-chain-map.md` stub-first, then fill the header. Use exactly these headings in this order (merged spec section 3, rule ST-9): the title as the single H1; `## Status and how to read this map`; `## Pieces`; `## Phase 1: Filing and setup`; `## Phase 2: Approval`; `## Phase 3: Watcher claim`; `## Phase 4: Handoff to the coordinator and adoption`; `## Phase 5: Work and plan approval`; `## Phase 6: Review, push and merge`; `## Phase 7: Closeout and cleanup`; `## Cross-cutting pieces`; `## Label counts and coverage`; `## Registers: built since filing and open proposals`; `## Proposed order for the remaining gaps, for Clay's decision`; `## Open decisions`; `## Whole-chain review asked of #773 and gap 7`; `## Conflicts between sources`; `## Limits and what is UNVERIFIED`; `## Change log`.

Fill `## Status and how to read this map` (at most 15 lines, merged spec rule ST-2) with: the write date, the stamp SHA and the date issue states were read; author Ryan and decider Clay as recorded in the owner answer of 2026-12-02 on issue #777; one purpose paragraph; the three labels with one-line definitions (merged spec rules LB-2 to LB-4); the sentence that the map is documentation only; the sentence that R38 (A) to (D) is the baseline and the approval gates are kept, with the qualifier that later dated standing orders in `src/superclaude/core/WORKER-CONTRACT.md` narrow part (D) (rule LB-12); the sentence that the chain from filing to merge has not been shown to run end to end; relative links to `issue-watcher.md`, `issue-watcher-status-pipelines.md`, `issue-closeout-coordinator-route.md`, `issue-watcher-live-test.md`, `issue-watcher-setup.md` and a path to `src/superclaude/core/WORKER-CONTRACT.md`, each described as a source and none edited; the review-trigger line and the working-assumption sentence about the file location (rules OD-7 and DL-3).

Covers: REQ-777004

Acceptance criteria:
- The branch contains `origin/integration` at the recorded stamp (`git merge-base --is-ancestor <stamp> HEAD` exits 0) and `git status --porcelain` shows no tracked change other than the new file.
- `docs/designs/issue-watcher-chain-map.md` exists, has exactly one H1, and its headings equal the 19 strings above in that order (a `grep -n '^#'` listing shows it).
- The header block is at most 15 lines and holds all nine items named above; it says R38 and the approval gates are kept and that the chain has not been shown to run end to end.
- The file contains no `/home/` path and no link to any repository other than `IronbellyOrg/IronClaude`.

## Task 2: Fill the tables of phases 1 to 3 (filing, approval, watcher claim)

Depends on: Task 1

Read the sources behind each row at the stamp before writing it, in this order: Today cell, then Label, then Evidence, then the Filed proposal cell (merged spec rule IN-8). Sources: `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `refs/prepare.md` and `refs/claim.md`; `src/superclaude/cli/issue_watch/dispatch.py` (`run_sweep`), `launch.py` (`READY_STATUS`, `GOVERNED_LEVELS_ALLOWED`), `predicates.py` (`ALLOWED_STATUSES`), `cycle.py` (`DAY_CAP`, `approver_roles`), `generate.py` (the generated `approver_roles` value); `src/superclaude/cli/issue_pipeline/cli.py` (the verbs `steps-check`, `handoff-mark` and the `route-floor` group); `docs/designs/issue-watcher-status-pipelines.md`; `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` (R38, "Gates that stay manual").

In each of the three phase sections write one table with the seven columns `ID | Step or piece | Label | Today (built): mechanism and source | Filed proposal: removes / leaves | #1150 check | Evidence` and no `|` inside a cell (merged spec rule ST-3a). Use the row inventory in `./source.md` section 4 as the starting set for the rows FIL-01 to FIL-03, APR-01 to APR-04 and CLM-01 to CLM-07. The labels there are proposals: confirm each against its source, apply the labelling rules of merged spec section 6 (LB-1 to LB-11), split a row when two kinds of work share it, and list in a short note under the table any row whose label you are unsure of. Each Step cell names its actor and one glossary piece in bold. Each Evidence cell holds a token from `code`, `design`, `ruling`, `live`, `issue`, `unchecked` plus its citation in the form `path:line` and the symbol, read at the stamp (merged spec rules EV-1 to EV-8). A `manual by design` row cites a ruling the reader can open; a `manual by gap` row names the missing mechanism in one clause and links its filed issue or says `no filed issue`. The `Ready` Status (CLM-05) and the stage-claim check (`steps-check`, in CLM-06) each get their own row.

Covers: REQ-777002, REQ-777003

Acceptance criteria:
- Phase sections 1 to 3 each hold one table with seven cells per data row; ids match `^(FIL|APR|CLM|HND|WRK|MRG|CLS|X)-\d{2}$` and are unique.
- Every data row's Label cell is exactly one of `automatic`, `manual by design`, `manual by gap`; none contains `(`, `/`, `partly` or `until`.
- One row names `Ready` and cites `launch.py` `READY_STATUS`; one row names the stage-claim check and the verb `steps-check`; each has a `built` Today cell and a citation.
- Every `manual by design` row cites R38, a `WC-` rule, a dated standing order with its contract line, or a dated issue comment; every `manual by gap` row has a filed-issue link or `no filed issue`.
- Every `path:line symbol` citation holds its symbol at that line when read with `git show <stamp>:<path>`.
- No Today cell describes a proposal and none uses "ran" or "runs" on a row without a `live` token.

## Task 3: Fill the tables of phases 4 to 7 and the cross-cutting rows, with handoff notes

Depends on: Task 2

Read, at the stamp, `src/superclaude/core/WORKER-CONTRACT.md` (WC-17, the liveness table with its L4 restart row, the standing orders O1 to O9 with their dates, the "Post-merge finish" duty, the issue pipeline duties and the wake order), `src/superclaude/cli/issue_pipeline/cli.py` (the verbs `adopt-create`, `handoff-create`, `handoff-show`, `pending-list`, `plan-hash`, `check-approval`, `advance`, `complete`, `release-worker`), `docs/designs/issue-watcher-status-pipelines.md` (sections on Status moves, `advance`, completion, the failed-move limit and the Full Submit push rule), `docs/designs/issue-closeout-coordinator-route.md` and `docs/designs/issue-watcher-live-test.md` (the full-chain section for issue 770). Use the rows HND-01 to HND-04, WRK-01 to WRK-07, MRG-01 to MRG-04, CLS-01 to CLS-03 and X-01 of `./source.md` section 4 as the starting set and write them in the same seven-column form as Task 2, in the sections of phases 4 to 7 and `## Cross-cutting pieces`.

Settle the rows the design leaves open from the sources and write both sides where sources disagree: the merge rows follow merged spec rule LB-12 (two rows: the coordinator merging the owner's own pull requests under standing order O5, and every other merge under R38 (D)), the release row follows LB-14 (the three O9 cases; the relation between `settle.sh` and the `release-worker` verb stays UNVERIFIED unless you read it), the Status-move rows follow merged spec section 7 item 4 of IN-2 (a person's first move into an acting Status, the coordinator's `advance`, the completion move, and the failed-move recovery), and the coordinator wake row says that no scheduled wake exists and that the live run of issue 770 started it by hand. Do not decide whether standing order O5 is consistent with R38 (D); show both texts with their dates.

Under each phase table add a "Handoff notes" block (merged spec section 5, rules HN-1 to HN-4, CN-1) for the principal handoffs of that phase, each with producer, consumer, record, completion condition and known failure path, or the words "no handoff in this phase". Notes claim no atomicity, exactly-once or retry guarantee that a source does not state, and say "not verified" where a protection could not be read.

Covers: REQ-777003

Acceptance criteria:
- Phase sections 4 to 7 and the cross-cutting section each hold one table of the same seven columns; ids are unique across the whole file and follow the regular expression of Task 2.
- Every Label cell holds exactly one label token; the merge, release and Status-move rows are split as named above.
- The principal handoffs (the claim and its handoff record, adoption, the plan-hash approval, the worker result, the Status moves, the release step) each have a handoff note, and no note uses "atomic", "exactly once" or "guaranteed" without a cited source.
- Each row that the full-chain run of issue 770 recorded carries a `live` token and the recorded verdict; no other row is called live, and no sentence calls the chain as a whole tested, proven or verified live.
- Every `path:line symbol` citation holds its symbol at that line at the stamp, and every backticked repository path exists at the stamp (`git cat-file -e <stamp>:<path>`).

## Phase 2: Glossary, registers and proposal links

## Task 4: Write the glossary, the coverage table, the label counts and the since-filing pull request list

Depends on: Task 3

In `## Pieces` list each canonical piece once with a one-line definition and its source, using the 34-line union list of merged spec rule IN-3 (merged spec section 7) as the required set: watcher, claim tab, standing coordinator, worker, claim store, adoption rows, handoff record, claim approval, plan approval, per-issue grant, ship gate, board fields, `Ready`, stage-claim check, route floor, claim estimate, issue prepare, `pending-list`, approver rule, closeout, terminal release, sweep wake, `launch_unknown` claim, Ruling relay, shared login, daily cap, push, pull request and merge, the `/sc:implement` run, the plan review loop, the Full Submit push rule, the Implement Status, Status moves and the blocked-by check. Print the count N of the final list. Each name appears verbatim in the Step cell of at least one row; edit a Step cell of Task 2 or Task 3 if a name is missing or the row does not name it.

In `## Label counts and coverage` print the number of rows per label, the total, and per label how many rows carry `live`, and add the coverage table that maps each line of the union list to its row ids with no empty cell (merged spec rule IN-6). Record the since-filing query of rule IN-3a: list the merged pull requests after 2026-11-24 that touch `src/superclaude/cli/issue_watch/`, `src/superclaude/cli/issue_pipeline/`, `src/superclaude/core/WORKER-CONTRACT.md` or `docs/designs/` (use `gh pr list --repo IronbellyOrg/IronClaude --state merged --search "merged:>=2026-11-24" --json number,title,mergedAt,files --limit 200` and filter by path, and say if the result reached the limit), print the query and the count, and map each pull request to a row id or to a listed "not a step" line; the pull requests #1177, #1165, #1111 and #1027 each get a row or such a line.

Covers: REQ-777001

Acceptance criteria:
- `## Pieces` lists every piece of the union list once, prints the count N, and each glossary name appears verbatim in the Step cell of at least one row (a script check over the file reports zero missing names).
- The label counts in `## Label counts and coverage` equal the counts obtained by counting the Label cells of all tables, and the per-label `live` counts are printed.
- The coverage table has an id in every line of the union list, and the since-filing query, its count and its truncation note are printed, with every listed pull request mapped to a row id or a "not a step" line.

## Task 5: Write the registers and fill the Filed proposal cells

Depends on: Task 4

Read the state of each issue with `gh issue view <n> --repo IronbellyOrg/IronClaude --json state,closedAt,updatedAt` and the merged state of each built-since-filing pull request with `gh pr view <n> --repo IronbellyOrg/IronClaude --json state,mergedAt`. "Closed" is not "built": a built item needs a merged pull request and a symbol or file read at the stamp. Write `## Registers: built since filing and open proposals` with two registers (merged spec rules PB-4, PB-5, PB-3). The built register lists #772, #721, #773, #771, #774, #753 and the route floor with their merged pull requests and one sentence that the text of issue #777 as of 2026-12-03 listed the first five as planned. The open register lists #776, #770 (shown in both registers because it is partly built: the `pending-list` verb and contract duties are merged, the scheduled wake and a proven result path are not), #775, #957, #733, #734, #757, #900, #984, #985, #999, #1078, #722, #928 and #716, each with the link in the form `[#N](https://github.com/IronbellyOrg/IronClaude/issues/N)`, the state and date read, one clause of what it proposes taken from the issue text, and the row ids it sits beside. Read the open sub-issues of #716 and add them; if they cannot be read, write "#716 sub-issues not read". Add any open issue whose state differs from the 2026-12-11 list, with the date.

Fill the Filed proposal cell of every row in the form `[#N](url) (state, date): removes <row or person action>; leaves <what a person still does>` (merged spec section 9, PL-1 to PL-8), with at least the placement of the table in rule PL-2a: #957 and #776 beside the plan approval row (changes how or how many; the step stays), #733 and #734 beside the `/sc:implement` and plan review rows (unattended route only), #775 beside the claim approval row, #770 and #757 beside the wake, coordinator pickup, store and adoption rows, #984, #985 and #999 beside the stuck-claim row, #1078 beside the Ruling relay row, #722 and #928 beside the shared-login row and every row that rests on it, #900 beside the approvers row, and #716 beside the claim store and adoption rows as a baseline. No proposal cell describes removing a gate R38 keeps; where one would, it says "would need a new owner ruling against R38". Read the #1150 module list on the write day and fill the `#1150 check` column for every manual row as `could check: <module or kind of check> (reason)`, `could not decide: <reason>` or `unknown`; `n/a` on automatic rows. #727, #781 and #655 appear only in one out-of-scope line in the limits section and #823 only as the owner of `issue-watcher-setup.md`.

Covers: REQ-777004, REQ-777005

Acceptance criteria:
- Every issue named above appears in the file; each open one appears inside at least one table row's Filed proposal cell; every GitHub link starts with `https://github.com/IronbellyOrg/IronClaude/`, and the file has zero occurrences of `SuperClaude-Org`.
- Every issue in a Filed proposal cell was OPEN when read, and every item in the built register has a merged pull request, with the read date printed once in the registers header and once in the header block.
- The #733 cell says the removal is on the unattended `/sc:implement` route only, and the #957 and #776 cells say they reduce the number of approvals or change how they are given, not remove the step.
- Every `manual by design` or `manual by gap` row has a `#1150 check` value of one of the three forms above, and every automatic row has `n/a`.

## Phase 3: Decisions, search, limits and checks

## Task 6: Write the proposed order, the open decisions, the whole-chain section, the conflicts, the limits and the change log

Depends on: Task 5

`## Proposed order for the remaining gaps, for Clay's decision` (merged spec section 11, PR-1 to PR-8): one table of the `manual by gap` rows only, with the columns Rank | Gap rows (ids) | Proposal(s) | Class | Touches removed | Readiness | Needs a ruling | Consequence if deferred and dependencies | Frequency; the sort key printed above the table (Class yes first, then touches removed descending, then readiness, then lowest row id); touches removed counted as distinct act keys shown in the Gap rows cell; every `manual by gap` row id in exactly one entry; one sentence on how the top three would change under a readiness-only sort; a sentence that `manual by design` rows are not in the order because closing them needs a ruling, not a build; no schedule, estimate or "should"; a closing question to Clay.

`## Open decisions` (merged spec section 12, OD-1 to OD-7): three entries. Question 1, the map's owner, recorded as answered on 2026-12-02 (Ryan maps, Clay decides cuts, R38 pieces stay, the #773 review is folded in) with the comment cited by date, not by a local file. Questions 2 (where the map lives) and 3 (when to re-review) each give both options, the story answer (option (a) for both) worded "story answer, not confirmed on the issue", the reasons for option (a), the position of the five issues of question 3 as read on the write day (note that #773 and #772 are built and closed, so that list is stale as written, without rewording the owner's option), and a closing question to Ryan and Clay. Use the words "story answer", "recorded answer" and "not confirmed"; do not use "decided", "agreed" or "owner confirmed" for questions 2 and 3. State that moving the map into a section of `docs/designs/issue-watcher.md` (option (b)) would keep ids, columns and glossary unchanged.

`## Whole-chain review asked of #773 and gap 7` (rules G7-1 to G7-5): a fold-in of at most five lines saying this map takes in that review and the coverage table and label counts are it, and that nobody is told to edit or comment on #773. Run the bounded search: `gh search issues` and `gh search prs` with `--repo IronbellyOrg/IronClaude` and `git grep` at the stamp for "whole chain", "filing to merge", "manual by gap", "map the whole", "chain map" and "moving pieces"; print each query with its count and its limits; write "no map found by these queries on <date>"; keep the absence claim marked UNVERIFIED and say what was not searched. The absence claim appears only in this section.

`## Conflicts between sources` (merged spec section 17, CF-1 to CF-7): the ship gate (`launch.py` `GOVERNED_LEVELS_ALLOWED = True` against open decision 3 in `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`), R38 (D) against standing order O5, the release step against the issue's "until #771 lands it", the Status movers, the plan-approval proposal owner (#776 in `gap-coverage-761.md` against #957), question 3's stale issue list, and line drift in cited documents; each with both sides cited and the words "not resolved here". `## Limits and what is UNVERIFIED`: the weaknesses of merged spec section 18 that apply to the written map (labels partly a ruling question, the "short" figures are guidance, the proposal order is crude, the map ages within days, no regression guard on the map itself, completeness not proven, the live evidence is one partial run), each row whose ruling is not in the repository (counted), every row published with only `issue` or `unchecked` evidence, the six #770 live-record rows mapped to row ids, and the one out-of-scope line naming #727, #781 and #655. `## Change log`: the first line records the creation date and stamp.

Covers: REQ-777006, REQ-777007, REQ-777008, REQ-777009

Acceptance criteria:
- Every `manual by gap` row id appears in exactly one entry of the order table, and each entry's touches-removed number equals its count of distinct act keys; the section ends with a question to Clay and contains no schedule, estimate or "should".
- The Open decisions section has three entries; question 1 is recorded as answered on 2026-12-02; questions 2 and 3 carry the story answer and the words "not confirmed on the issue"; `grep -n -i -E "decided|agreed|confirmed"` over the whole file hits only "not confirmed" or a quoted source.
- The whole-chain section exists under its exact heading, has a fold-in of at most five lines that contains `#773`, lists each search query with its count, and the word UNVERIFIED stands next to "whole-chain review" in the limits section.
- The conflicts section holds the seven conflicts with both sides cited; the limits section counts the "ruling not in repository" rows and that count equals the number of such rows in the tables.

## Task 7: Make the file pass the checks, run the existing tests and write the pull request notes

Depends on: Task 6

Run the mechanical checks of `./source.md` section 7 (checks 1 to 9) as one throwaway script in `/tmp` (not committed, not a new test; one Bash call per the repository's batching policy) against the map at the recorded stamp, fix every failure in the map, and write the script output to `./artifacts/map-checks.txt`. Run markdownlint with the repository config `.markdownlint.json` on the map before staging (the pre-commit hook rewrites files, so re-read the result after the run) and record the result in `./artifacts/map-checks.txt`. Run `uv run pytest tests/docs -q` and `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py -q`, `make lint` and `make verify-sync`; append the commands, the tested revision and the actual outcomes to `./artifacts/map-checks.txt`. A failure that already existed before the change is recorded as pre-existing and not repaired; do not edit a test or an unrelated file. Re-fetch `origin/integration` and, if it moved, rebase and rerun the citation checks, or record the stamp that was read. On the day the pull request opens, run check 14: read the state of every issue in a Filed proposal cell and of every issue cited as built with `gh issue view <n> --repo IronbellyOrg/IronClaude --json state`, read the merged state of its pull request with `gh pr view <n> --repo IronbellyOrg/IronClaude --json state,mergedAt`, and append the result to `./artifacts/map-checks.txt`.

Write `./artifacts/pr-body-notes.md` with the items the pull request body must carry: the story's Decided block word for word, the answers to questions 2 and 3 as recorded (both go in the pull request body, not on the issue), the crosswalk of the nine acceptance criteria of issue #777 with one pass condition each taken from `./source.md` section 6, the list of rows whose label the writer was unsure of, the size report (lines, rows, against the 350-line guidance and the 525-line limit), the recorded check results with their real outcomes, a sentence that the six HIGH invariant findings of the brainstorm were merged without advocate debate, and `Fixes #777`. The notes report only reviews and runs that actually happened.

Acceptance criteria:
- `./artifacts/map-checks.txt` shows checks 1 to 9 passing on the final map, check 14 read on the day the pull request opens (every issue in a Filed proposal cell OPEN, every issue cited as built with a merged pull request), markdownlint passing, and the real outcomes of the two pytest runs, `make lint` and `make verify-sync` (a pre-existing failure is named as such).
- `git diff --name-only origin/integration...HEAD`, `git diff --cached --name-only` and `git status --porcelain` list no tracked change other than `docs/designs/issue-watcher-chain-map.md` (and the plan package files under `.dev/tasks/`); `git diff origin/integration -- docs/designs/issue-watcher.md docs/designs/issue-watcher-setup.md docs/designs/issue-watcher-zero-setup-coder-handoff.md docs/designs/sc-issue-claim-pipeline-flag.md docs/designs/sc-issue-command.md docs/user-guide/commands.md src/superclaude/core/HOW-WE-WORK.md` prints nothing.
- The final map has at most 525 lines, or `./artifacts/pr-body-notes.md` names its three longest tables and says an overrun needs Clay's go before the pull request opens.
- `./artifacts/pr-body-notes.md` holds every item named above and no claim of a review or run that did not happen.
