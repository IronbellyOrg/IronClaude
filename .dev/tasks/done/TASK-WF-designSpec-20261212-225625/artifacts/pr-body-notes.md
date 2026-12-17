# Pull request notes for issue 777 (the watcher and coordinator chain map)

Source for the pull request body. Written 2026-12-13 for `/sc:pr-submit`. Reports only reviews and runs that happened.

## Decided block (story lines 23 to 44, word for word)

- **Question:** Nothing is merged except the recorded answer (PRs 1079 and 1106; card batch-22), so all is left. (1) Owner of the map: answered 2026-12-02 (S7). (2) Where the map lives, open: "(a) a new file under `docs/designs/` ... (b) a new section in `docs/designs/issue-watcher.md`". (3) Re-review trigger, open: after #773, #776, #770, #775 and #772 are built, or once now. (4) The labelling rule: every step is "automatic, manual by design, or manual by gap". (5) Scope rule: R38 pieces stay, proposals are shown apart from what is built, the dashboard (#727) and contact agents are out. **Decided:** The owner of this story answers question 2 with option (a), a new file under `docs/designs/`, because `docs/designs/issue-watcher.md` is pinned by `tests/docs/test_watcher_docs_wording.py` (added by PR 1156 for #774) and the setup runbook belongs to #823, and answers question 3 with option (a), a re-review after the five named issues are built; both are recorded in the pull request.
- **How it is in Iteration 4:** (an open question is answered inside the work) Moved into Iteration 4 at the request of Clay on 4 Dec 2026, carried over from Iteration 3 (still open when Iteration 3 ends on 6 Dec, with or without a pull request); every open Iteration 3 issue moves into Iteration 4. Status on 4 Dec: nothing written; where the map lives is answered at the start (recommended: its own file under docs/designs/).
- **Take into account:** IronClaude#773 (not a story of this plan (closed, held back or already in Iteration 3); read its current status): its whole-chain review is folded in here (already recorded as merge-scope). #776, #770, #775, #771: the map links each beside the step it would remove; #771 is now only the worker release step. #957: proposes approving the whole plan stage once, which changes the "two human approvals" piece; the map must list it as a proposal beside the plan approval. #733: removes plan approval on the unattended route only. #753: PR 1167 merged role-based approvers behind `approver_roles` (off by default), so "who may approve" has an off/on state the map must show. #900: moves the approvers list, a piece of the chain. #985, #984 and #999: claim and handoff defects that leave a handoff "nobody can settle" or a claim stuck as `launch_unknown`, today settled by hand, so they are "manual by gap" rows. #757: the sweep wake is a moving piece of the coordinator. #722 and #928: the shared login is the root of "manual by design" for every approval; #928's separate agent login would change several rows. #1078: a relay of the owner's words refused as a Ruling, a manual step (body). #774: its fixes merged by PR 1156, so the map can cite the refreshed docs. #823: owns `docs/designs/issue-watcher-setup.md`, the runbook.
- **Take into account:** IronClaude#776 (Clay, Later): #776, #770, #775, #771: the map links each beside the step it would remove; #771 is now only the worker release step | The two human approvals are "manual by design" in #777's map; #776 may only change how they are given, not remove them, so the map keeps them as manual by design and shows #776 as a proposal.
- **Take into account:** IronClaude#770 (Ryan, Iteration 4): #776, #770, #775, #771: the map links each beside the step it would remove; #771 is now only the worker release step | #770's option choice ((a) a wake through #757, (b) a changed claim launch, (c) a list verb) decides whether "the claim tab" and "two stores" stay manual by gap in #777's map; the map shows #770 as a proposal until it is built.
- **Take into account:** IronClaude#775 (Clay, Later): #776, #770, #775, #771: the map links each beside the step it would remove; #771 is now only the worker release step
- **Take into account:** IronClaude#771 (outside this planning set; read its current status): #776, #770, #775, #771: the map links each beside the step it would remove; #771 is now only the worker release step | From #771 to #777: the post-merge finish is "manual by design" at one point (the person's chat yes before closeout and cleanup, S11) and otherwise automatic (merge notice and merge check since A5, PR 1125); the worker release or retain step is "manual by gap" until #771 lands it.
- **Take into account:** IronClaude#957 (Clay, Iteration 4): #957: proposes approving the whole plan stage once, which changes the "two human approvals" piece; the map must list it as a proposal beside the plan approval | From #957 to #777: the map shows today's rule (WC-17: one approval per plan hash) and #957 as a proposal that would reduce the number of plan approvals, not remove the step. From #777 to #957: none.
- **Take into account:** IronClaude#733 (Clay, Iteration 4): #733: removes plan approval on the unattended route only | Until #733 lands, running `/sc:implement` is a person-run or governed-work-agent step, and the plan review loop must run in a non-worker session (733 comment 2026-11-23); the map should record both as manual steps and name #733 and #734 as the automation that removes them.
- **Take into account:** IronClaude#753 (Ryan, Iteration 4): #753: PR 1167 merged role-based approvers behind `approver_roles` (off by default), so "who may approve" has an off/on state the map must show | From #753 to #777: "who may approve" has two states, the approvers file only (`approver_roles` off, the default) and file OR maintain/admin role (on, after the section 3.4 procedure); turning it on per host is itself a manual-by-design step (the owner reads the roster report and answers in chat).
- **Take into account:** IronClaude#900 (Ryan, Iteration 4): #900: moves the approvers list, a piece of the chain
- **Take into account:** IronClaude#985 (Clay, Iteration 4): #985, #984 and #999: claim and handoff defects that leave a handoff "nobody can settle" or a claim stuck as `launch_unknown`, today settled by hand, so they are "manual by gap" rows
- **Take into account:** IronClaude#984 (Clay, Iteration 4): #985, #984 and #999: claim and handoff defects that leave a handoff "nobody can settle" or a claim stuck as `launch_unknown`, today settled by hand, so they are "manual by gap" rows
- **Take into account:** IronClaude#999 (Clay, Iteration 4): #985, #984 and #999: claim and handoff defects that leave a handoff "nobody can settle" or a claim stuck as `launch_unknown`, today settled by hand, so they are "manual by gap" rows
- **Take into account:** IronClaude#757 (Ryan, Iteration 4): #757: the sweep wake is a moving piece of the coordinator
- **Take into account:** IronClaude#722 (Clay, Later): #722 and #928: the shared login is the root of "manual by design" for every approval; #928's separate agent login would change several rows | From #722 to #777: the map labels the shared login as an accepted, parked decision ("shared login accepted for now", S17) and shows #722's options as proposals only.
- **Take into account:** IronClaude#928 (Clay, Later): #722 and #928: the shared login is the root of "manual by design" for every approval; #928's separate agent login would change several rows | From #777 to #928: the map's "manual by design" rows that rest on the shared login (approvals, the per-issue grant) are the list #928's design must account for. #928 stays a proposal in the map while #722 is unanswered.
- **Take into account:** IronClaude#1078 (Ryan, Iteration 4): #1078: a relay of the owner's words refused as a Ruling, a manual step (body) | In the map, record the Ruling relay as: the coordinator relays the owner's quoted words, scope and date, and the worker records the Ruling (decision of 2026-12-02), and note that the build is #1078. The map owner (Ryan) and the #1078 owner (Ryan) are the same.
- **Take into account:** IronClaude#774 (Ryan, Iteration 4): #774: its fixes merged by PR 1156, so the map can cite the refreshed docs | From #774 to #777: the map cites the refreshed docs (restart rule at `WORKER-CONTRACT.md:199-201`, `docs/designs/issue-watcher.md:3` and `:15`) instead of the old "Nothing manual" and "person-opened coordinator" sentences, and does not re-edit `docs/designs/issue-watcher.md` text pinned by `tests/docs/test_watcher_docs_wording.py`.
- **Take into account:** IronClaude#823 (outside this planning set; read its current status): #823: owns `docs/designs/issue-watcher-setup.md`, the runbook
- **Take into account:** IronClaude#716 (Ryan, Later): From #716 to #777: #716 "keeps the existing claim and store path as the baseline", so the map treats the claim store and adoption rows as fixed pieces, and lists #716's open sub-issues only as proposals.
- **Take into account:** IronClaude#1150 (Clay, Iteration 4): #777's map should show, per manual piece, whether a #1150 module could check it (the plan gate, the destructive removal, the required report), and #1150's module list should use #777's piece names. Two documents in one folder need distinct file names; neither waits for the other.

## Questions 2 and 3 as recorded

These are the story's answers, not confirmed on the issue. They go in the pull request body and nothing is posted on issue 777.

- Question 2, where the map lives: option (a), a new file under `docs/designs/`. Reason: `docs/designs/issue-watcher.md` is pinned by `tests/docs/test_watcher_docs_wording.py` (added by PR 1156 for #774), and the setup runbook belongs to #823.
- Question 3, when to re-review: option (a), a re-review after the five named issues (#773, #776, #770, #775, #772) are built.
- Question 1, the owner of the map: recorded as answered on 2026-12-02 (Ryan).

## Acceptance criteria crosswalk (issue 777, from the plan source section 6)

| Criterion | What the plan must deliver | How it is checked |
|---|---|---|
| REQ-777001: one short map covering every listed piece, including pieces added since filing | The map file with the inventory above, a glossary (`## Pieces`) whose every name appears in the Step cell of at least one row, and the merged-PR query of IN-3a with its count | Check 1 and 5 of section 7 |
| REQ-777002: `Ready` and the stage-claim check | Rows CLM-05 and CLM-06 | Check 6 |
| REQ-777003: every step labelled with one of three labels | One token per row, no qualifier | Check 1 |
| REQ-777004: R38 and gates kept; today versus proposed; #733 limited | Header sentence, no proposal in a Today cell, no proposal that removes an R38 gate (it says "would need a new owner ruling against R38") | Check 3 and 4 |
| REQ-777005: each filed suggestion linked with what it removes and leaves | Proposal register and the Filed proposal cells in the PL-2 form | Check 5 |
| REQ-777006: #773 whole-chain review folded in | The frozen heading `## Whole-chain review asked of #773 and gap 7` with a fold-in of at most five lines | Check 8 |
| REQ-777007: support a choice of gaps, implement none | The proposed order table of D8, ending with a question to Clay | Check 7 |
| REQ-777008: gap 7 absence UNVERIFIED unless settled | D10 | Check 8 |
| REQ-777009: questions 2 and 3 presented, none assumed; question 1 recorded answered | D9; wording rules of OD-5 | Check 9 |

All nine are met as written in the map file `docs/designs/issue-watcher-chain-map.md`. The pass condition of each is the middle column; the last column names the mechanical check that tests it (recorded in `map-checks.txt`).

## Rows whose label the writer was unsure of

- FIL-01: no tracked ruling names filing as a person's step; the label rests on the design of the create command. The other reading is `manual by gap`, but then no missing mechanism can be named.
- HND-06: an absence claim (`no filed issue`).
- WRK-05 and WRK-06: the actor is a person at level none and the launched agent at other levels; the label follows the person's case.
- WRK-11: rests on a stated design limit, not a separate recorded ruling.
- MRG-03: the order starts on the owner's approval and then the coordinator acts without a second yes.
- MRG-05: whether the coordinator merges at a wake without asking is not shown by any source read, so the label is `manual by design`.
- CLS-04: the one live release was recorded after the stamp (#1209 comment of 2026-12-12), and #1209 was closed on 2026-12-13, so the row carries no filed proposal; the label does not change.
- CLS-05: case 3 holds two triggers; the label follows the first, where the coordinator acts at a wake without asking.

## Size report

- The map has 441 lines and 54 rows. The guidance is 350 lines and the limit is 525, so the map is over the guidance and under the limit. No overrun, so no go from Clay is needed before the pull request opens.
- The row count is above the 25 to 40 smell test of the plan. The phase tables hold the rows: Phase 5 (12 rows, the longest by characters), Phase 3 (12 rows), Phase 7 (8 rows). By line count the glossary `## Pieces` is the longest table (37 lines).

## Recorded check results (full output in `map-checks.txt`)

Tested revision: HEAD `b0d081c78677d3124299537cabb94aab6a4e4138` (equals `origin/integration` when checked; the branch was fast-forwarded to it, with no commit of mine to rebase). Citations were read at stamp `258b94143431ae099a97ab6131aa32bd3b0b9f8f`. Three of the 27 cited paths changed after the stamp (`docs/designs/issue-watcher.md`, `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/predicates.py`); the map says so in its "Facts after the stamp" bullet, and `map-checks.txt` lists which cited lines moved.

- Checks 1 to 9 (table shape, banned strings, wording, Today cells, links and citations, named rows, priority table, headings and limits, open decisions): all pass. 54 rows, 212 `path:line` citations read at the stamp.
- Scope: `git diff --name-only origin/integration...HEAD` is empty; the only staged file is the map; the seven pinned files show no diff against `origin/integration`.
- markdownlint 0.38.0 with `.markdownlint.json`, without `--fix`: exit 0. The pre-commit hook runs it with `--fix` and may rewrite the file on commit.
- `uv run pytest tests/docs -q`: 102 passed, 1 skipped. `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py -q`: 1636 passed.
- `make lint`: exit 0.
- `make verify-sync`: fails, exit 2. Pre-existing: 188 "MISSING in .claude/" lines for the gitignored mirror in this worktree, none from this change. Not repaired.
- Check 14, read 2026-12-13: every issue in a Filed proposal cell is OPEN (716, 722, 733, 734, 757, 775, 776, 900, 928, 957, 984, 985, 999, 1078); all 20 pull requests in the built register are MERGED; the built issues 772, 721, 773, 771, 774, 753 and 1209 are CLOSED. #1209 was closed on 2026-12-13 at 04:33 UTC, so the map no longer lists it as a proposal. If the pull request opens on a later day, rerun check 14.

## Reviews that happened

Each of the plan's Tasks 1 to 6 ends in a `complete verdict=compliant` line in `progress.md` of the plan package. This file claims no review of Task 7 or of the whole list.

The six HIGH invariant findings of the brainstorm were merged without advocate debate.

## Closing line

`Fixes #777`. The map covers the nine criteria as written. Questions 2 and 3 are answered by the story, not confirmed on the issue.

## Left out of the pull request

The brainstorm folder `.dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/` and the reflect folder `.dev/reflect/pre-designSpec-20261212225227/` stay untracked; `.dev/issues/777/` is never staged. The plan package is staged under `.dev/tasks/`.
