---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designRev1-20261129-013237
version: "1"
priority: Medium
created_date: "2026-11-29"
---

# Build the issue 761 gap-coverage draft, up to the findings stop

Source: ./source.md
Goal: One draft coverage document for the 18 gaps of issue 761 exists at `.dev/issues/761/gap-coverage-761.draft.md`, built from re-read evidence at the baseline, with the findings summary printed and the session stopped for Clay's review (G2). Nothing is committed, commented or filed, and the draft is never staged; `.dev/tasks` is staged as the repository rule requires.

## Constraints

- The saved memory "E2 stories: no-stop" does not govern story 761 (`761.md:15` orders both stops). No session answers a slot or any of the questions O-1 to O-8 of source section 7.
- The draft is the one deliverable: `.dev/issues/761/gap-coverage-761.draft.md`, called "the draft" below. It is never staged and never committed. The only other file a task may change is `.dev/issues/761/next-steps.md` (Task 4) and files under `./artifacts/` of this package.
- The spec is `.dev/brainstorms/20261128-211948-761-gap-coverage/merged-requirements.md`; requirement IDs (FR-n.m, AC-n, K-n, RK-n, O-n, RC-n) are its IDs. The design is this package's `./source.md` (section 3.1 schema, 3.2 research procedure, 3.3 steps; section 9 "Revision 1" fixes the defects of the first plan and wins where it conflicts with sections 1 to 8). Evidence digests: `.dev/brainstorms/20261128-211948-761-gap-coverage/enrichment/codebase-context.md` (sections 0 to 5, called "the enrichment") and `enrichment/research-deep.md`. The story is `.dev/iterations/iteration-3/stories/761.md` (cited `761.md:<line>`). The gap text is the body of issue 761: `gh issue view 761 --repo IronbellyOrg/IronClaude --json body`.
- Baseline: IronClaude `origin/integration` at `44e877319` (code and tracked docs are read in this worktree, which is at that commit). The enrichment is a lead, never proof: every verdict rests on a source read in this run (FR-4.1). Remarks in the tasks such as "stale", "built, not wired" or "premise stale" are leads from the enrichment: a check reads "marked X if the re-read confirms Y, otherwise record the change".
- Answers to the open questions: before Task 1, read the Decided block of `.dev/issues/761/issue-summary.md`. An answer to O-1 to O-8 replaces its default only when its entry is attributed to Clay in his own words (quoted, with its date); a bullet a session wrote itself, or one without attribution, is not an answer and the default stands. Every rule below that depends on a default (O-1 final path, O-2 whether `fully` needs a built cover, O-4 the 24 Nov PASS1 calls, O-7 the #717 comment as cover, O-8 gap 16 owners) holds "default O-n unless the Decided block holds Clay's answer". Clay's answers are appended to the Decided block after the G1 go and before `/sc:implement`; no task of this plan writes them.
- Read-only commands such as `gh issue view`, `gh pr view`, `gh issue list`, `gh search issues`, `gh api` GET, `gh project list`, `gh project item-list`, `gh repo list`, `git show`, `git grep`, `git log`, `git status`, `git diff`, `crontab -l`, `sha256sum`, `date -u`, Read, Grep and Glob. Every `gh` call names its repository explicitly (`--repo IronbellyOrg/<repo>` with IronClaude, Coder, IronOrca or IronFlow, a `repos/IronbellyOrg/<repo>/...` path, or `--owner IronbellyOrg`; the IronbellyGroup list is `gh repo list IronbellyGroup`). Every read of the Coder repository passes the ref pinned to the Coder SHA recorded in the draft header. Nothing touches `SuperClaude-Org/SuperClaude_Framework`. No GitHub write of any kind (no comment, issue, label, field), no commit, no push. The only `git add` is `git add .dev/tasks`, which the repository rule and the managed executor require for this package; the draft, `next-steps.md`, `.claude/` and `.dev/issues/` are never staged. A read of a sibling worktree (`gaps-761-new-j`, `gaps-761-research`, folders next to this worktree's folder) uses `git --no-optional-locks -C <path> status --short` and never changes it.
- The IronFlow Iteration 4 plan is an untracked local folder; its path, clone HEAD and file dates are in the enrichment section 0. Cite it with path, line and file modification time and tag it `volatile` (FR-4.4). Sources that cannot be read (ClickUp, IronOrca bodies beyond titles, IronbellyGroup repositories, host logs `audit.jsonl` and `dispatch.json`) are `UNVERIFIED` and never raise a verdict (FR-4.5).
- Inventory record for every list, search or board read: command, limit, count returned, total. A count equal to the limit is `truncated`; `denied`, `empty` and `truncated` are distinct; a `not at all` never rests on a truncated or denied search; an `org:` search is not proof, use `repo:` qualifiers or `gh repo view` (FR-4.11).
- Section markers: every replaceable part of the draft sits between two invisible HTML comment lines, an opening one whose text is `section:<id>` and a closing one whose text is `/section:<id>`. A task replaces its sections by ID and never appends a second copy (FR-8.2, FR-8.6). Ids: `header`, `register`, `summary`, `gap-1` to `gap-18`, `simplification`, `conflicts`, `story-lines`, `search-scope`, `end`. The first line inside each `section:gap-N` is an HTML anchor with the id `gap-N`, so section replacement and the section hashes cover it.
- Resume safety (hash file): every task that writes the draft appends one line to `./artifacts/draft-hashes.txt` as its last action, after its final edit of the draft, and appends one further line with the same `T<n>` after any review fix pass, repair or retry attempt that changes or restores a section of the draft, so that the last line always equals the hashes of the draft as it now stands (a task is not complete while it does not): `T<n> whole=<sha256> section:<id>=<sha256> ...` with one sha256 per section body between its two markers. Every task after Task 1 starts by recomputing these hashes and comparing them section by section: a section outside the task's `Writes` list must equal the last line; a section inside it may differ (a crashed attempt). Any other difference, or a missing, empty or unreadable hash file, stops the run for Clay. The `register` section is exempt only for appended rows (rows hashed earlier must be unchanged). The file holds hashes only, never findings. The review of every task that writes the draft compares the `whole=` value of the last line of the hash file with `sha256sum` of the draft. Each task names its `Writes` sections, `register` included when it adds rows.
- Register rows: a task that needs a source reuses its existing `S-nn` row and adds a row only for a source with none; a source never has two rows.
- Entry shape (FR-3.3): the anchor line, then `### Gap N: <title verbatim>`, then the gap text quoted word for word from the issue, then these eleven fields in this order, each as a bold label: `**premise**`, `**claims**`, `**coverage**`, `**cover items**`, `**state**`, `**remaining**`, `**story mapping**`, `**simplification**`, `**conflicts**`, `**owner decision**`, `**re-check when**`. Citations use source IDs `S-nn` from the register, not raw URLs (FR-3.2). Claims are `GN.c1`, `GN.c2` and so on. Before the verdict of every entry (Tasks 5 to 21 and 25) the task checks the Task 2 inventory and runs a keyword search per repository (`gh search issues <keywords> --repo IronbellyOrg/<repo>`, one per repository) for cover the story missed, records command, limit, count and total, and adds any cover found.
- Verdict vocabulary (FR-3.4 to FR-3.6): coverage is `fully`, `partly`, `not at all` or `n/a`. `fully` needs, for every live sub-claim, an owner issue or ruling whose quoted text would close it if done as written (default O-2: no built cover is needed), and no unresolved equal-or-higher-rank conflict, and no support resting only on a `volatile` source. Neighbours, umbrellas and unanswered comments never qualify. The roll-up is mechanical: `fully` only if every live sub-claim is fully covered, `not at all` only if none is covered, otherwise `partly`; an equal-rank conflict caps at `partly`. A stale-premise sub-claim leaves the roll-up (`premise stale: <evidence>`); a gap with no live sub-claim shows `still applies: no (premise stale: <evidence>)`, coverage `n/a`, plus a slot. State per cover item: `built` (merged pull request with number, merge SHA and date, and the behavior present and wired at the baseline, path:line), `built, not wired` (counts as none), `planned-scheduled`, `planned-unscheduled`, `decided` (a ruling with nothing to build), `none`. Roles: owner, dependant, neighbour, ruling. Coverage never implies built (FR-4.2, FR-3.6).
- Rank of sources (FR-5.1): R37 and R38 (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` lines 63 and 64) and code at the baseline first; other R rules next; the story's Decided block and its decided-on-other-issues lines (`761.md:18-57`) fix which issue is cited as owner and that nothing new is filed, never the verdict word or state; covering-issue text and tracked contract and design text; proposals; Iteration 4 plan text; earlier drafts. Where a story line implies more than the roll-up gives, show `decided cover: #N (761.md:L)`, the evidence verdict and `differs: <limiting quote>` (FR-3.8). Every issue the story names for the gap appears in `story mapping` marked `confirmed`, `partly` or `does not cover` with a quote of the sentence that limits its scope (FR-5.5). #901 is never restart cover for gap 12.
- Owner-decision slot (FR-3.9): `slot: S<n>` with the question, the options from the owner issue's own list, and a labelled recommendation with reason. Slots hold no answer; answers are written only after G2. A slot is required when coverage is not `fully`, the only cover is `planned-unscheduled`, a conflict is named, a `differs` is shown, or no live sub-claim remains. Otherwise the field reads `no decision needed`. The next free slot number is the highest `S<n>` already in the draft plus one.
- Out of this plan's scope, defined in `./source.md` sections 3.5 and 3.6: the publish steps P1 to P5, the re-read of every register row before story step 9, the frozen lines, the pull request and the #761 comment. No task of this plan performs them.
- STOP string: `STOP at G2: no git add, commit, push, comment or filing until Clay types go in this session` is written byte for byte wherever this plan says "the STOP string". Beside every copy of it (the draft status line, the printed summary and `g2-summary.txt`) the task writes one scope line: `.dev/tasks` is staged by repository rule and is not a breach of this STOP; every other path stays unstaged until Clay's go.
- Every fact the task needs is named in the task; no task relies on another task's chat output. A task that uses an ID from another task reads it from the draft.

## Phase 1: Draft foundation and registers

## Task 1: Create the draft skeleton with the header and the stop line

Writes: `header`, `register`, `summary`, `gap-1` to `gap-18`, `simplification`, `conflicts`, `story-lines`, `search-scope`, `end` (skeleton only).

Read the Decided block of `.dev/issues/761/issue-summary.md` first and record, in `./artifacts/decided-answers.txt`, for each of O-1 to O-8 either `answered (Clay, <date>): <quote>` or `default`. Then create `.dev/issues/761/gap-coverage-761.draft.md` with the layout of source section 3.1 and FR-3.1: header section, source register, summary table, 18 empty entry sections, simplification table, conflict register, story lines naming no gap, search-scope appendix, and the end section `## Approval, decisions and later changes` containing the text `pending G2`. Header fields: `schema: 1`, the baseline (IronClaude `integration` `44e877319`, Coder `main` read from `gh api repos/IronbellyOrg/Coder/commits/main`, the IronFlow clone HEAD from the enrichment section 0), the gh read time in UTC from `date -u`, author `clayphi`, and the status line exactly: `status: draft, not approved. STOP at G2: no git add, commit, push, comment or filing until Clay types go in this session`, followed on the next line by the scope line of the Constraints. Each of the 18 entry sections holds the anchor line `<a id="gap-N"></a>`, its heading `### Gap N: <title verbatim from the issue>` and the line `pending`. Write section markers as the Constraints define. Create `./artifacts/draft-hashes.txt` with the first line for this task.

Acceptance criteria:
- The file exists; `grep -c '^### Gap ' .dev/issues/761/gap-coverage-761.draft.md` prints 18, the headings run from Gap 1 to Gap 18 in order, and `grep -c '<a id="gap-' .dev/issues/761/gap-coverage-761.draft.md` prints 18.
- For each id listed in the Constraints, `grep` finds both its opening and its closing marker (check each id, not one total count).
- The status line is present verbatim in the first 12 lines with the scope line right after it, the header carries a UTC time and the baseline SHAs, and the draft path is absent from `git diff --cached --name-only` and `git status --short` shows it untracked.
- The titles equal the titles in the issue body (diff against `gh issue view 761 --repo IronbellyOrg/IronClaude --json body`).
- `./artifacts/decided-answers.txt` has eight lines, one per question, each `answered (Clay, <date>)` with a quote or `default`; `./artifacts/draft-hashes.txt` exists and its last line starts `T1 whole=`.

## Task 2: Build the baseline and the source register skeleton with the inventory records

Depends on: Task 1

Writes: `header` (baseline details), `register`.

Fill the sections `header` (baseline details) and `register` (spec FR-3.2, FR-4.4, FR-4.11). Register rows have a stable ID `S-nn`, kind, repo, number or path, URL, state at read time, revision (SHA, UTC read time or file modification time) and read time. Seed the register with these sources, each read in this run: issue 761 (body and comments), the story file, `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` (R37 line 63, R38 line 64), `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/issue_watch/launch.py`, `predicates.py`, `cycle.py`, `src/superclaude/cli/issue_pipeline/` files named in the enrichment section 2, `docs/designs/issue-watcher.md`, `issue-watcher-setup.md`, `issue-watcher-status-pipelines.md`, `issue-watcher-zero-setup-coder-handoff.md`, `docs/user-guide/orchestrator-mode.md`, the IronFlow Iteration 4 plan files the enrichment cites (tag `volatile`, "untracked, not on GitHub"), the 24 Nov IronFlow `COVERAGE.md` and `PASS1` (kind `prior scope reused`), and the backlog finding at `05ef7aac0`. Iteration 3 work (source section 9.1, B-7): add `.dev/iterations/iteration-3/epics/E1-ryan.md` and, for each cover issue (771, 772, 774, 777, 790, 816, 818, 753, 698, 901), its story file under `.dev/iterations/iteration-3/stories/` as register rows, and record the listing of that `stories/` folder as one inventory record; for an issue with no story file write `no Iteration 3 story` in its row (the listing is expected to show none for 773, 776, 775, 770, 722, 891, 781, 727 and 820; check it). Add an inventory block to `search-scope` with one record for each of these reads, run now: all open IronClaude issues (`gh issue list --repo IronbellyOrg/IronClaude --state open --limit 1000 --json number,title,labels`), the Project board items (find the project number with `gh project list --owner IronbellyOrg`, then `gh project item-list <number> --owner IronbellyOrg --limit 1000 --format json`; the default limit returns 30 of about 331 items), and the open issues of IronbellyOrg/Coder, IronbellyOrg/IronOrca and IronbellyOrg/IronFlow. Record the command, limit, count and total for each; where a count equals its limit mark it `truncated` and page until complete.

Acceptance criteria:
- Every listed source has a row with a URL or path, state, revision and read time; `grep -c '^| S-' ` of the register is at least 20, IDs are contiguous from `S-01`, and no source has two rows.
- The IronFlow plan rows carry the tag `volatile` and a file modification time.
- The inventory records for IronClaude, the Project board, Coder, IronOrca, IronFlow and the Iteration 3 `stories/` folder each show command, limit, count and total, and none says complete when count equals limit.
- `E1-ryan.md` and the story file of each cover issue that has one have a row; each other cover issue's row says `no Iteration 3 story`.
- The enrichment's five corrections C-a to C-e (enrichment section 0) each have a row or note showing the source re-read at the baseline and the result (confirmed or changed), per FR-4.12.

## Task 3: Write the conflict register K-1 to K-7 and the story lines naming no gap

Depends on: Task 2

Writes: `conflicts`, `story-lines`.

Fill the sections `conflicts` and `story-lines`. Register rows follow FR-5.4 and FR-5.6: ID, gaps, the sources on each side with revisions, the consequence, one answer owner per decision question, dependants and what the owner must decide. Rows: K-1 restart (gap 12: `src/superclaude/core/WORKER-CONTRACT.md` lines 155, 158 and 160 against line 303; answer owner #774 part B, decision at `E1-ryan.md` line 388; dependants #788, #793, #869; #901 and #339 neighbours; the sleeping-worker claim UNVERIFIED), K-2 hand-over (gap 5: #770 options (a) to (c) against #790's Decided text, `E1-ryan.md` line 193; owner #770), K-3 stage flow (gaps 3, 9, 10: #772 question (a), `E1-ryan.md` line 372, against #891; `launch-prompt.md` line 25 against 45; both issues quote the ship gate as closed though `launch.py` line 48 is `True`), K-4 approvers (gap 17: #753 and #818 against #698 and #722; #900 protects the list only), K-5 never closes (gap 11: R38 (D) against #771, `E1-ryan.md` line 223), K-6 docs (gap 18: one owner per sentence among #774 part A, #772 and #823; the section 14.1 against 17 enable contradiction in `docs/designs/issue-watcher-setup.md`), K-7 coordinator restart (gap 16: Coder#516, Coder#531, Coder#552 and IronClaude #925; one answer owner per sub-claim: Coder#552 for the restart check and #925 for the claim-tab question). Re-read each issue named here in full before writing its row, and re-read each `E1-ryan.md` line before citing it. The story-lines table lists the lines of `761.md:30-57` that name no gap: #339 (761.md:55), #924 (761.md:56) and Coder#554 (761.md:57), each marked `no gap named` with its condition, and notes that `761.md:49-50` write "#10516 and #10531" next to Coder#516 and #531, keeping both strings beside the verified repository-qualified identity.

Acceptance criteria:
- The register holds exactly the rows K-1 to K-7, each with one named answer owner (K-4 has two decision questions, K-6 one owner per sentence and K-7 one owner per sub-claim), and no row names #901 as owner or cover for gap 12.
- Each row's sources carry source IDs that exist in the register and each issue named was re-read (its row shows state and read time); K-1, K-2, K-3 and K-5 each cite their `E1-ryan.md` line.
- The story-lines table has three rows and keeps both identity strings for Coder#516 and #531.
- K-3 states that neither #772 nor #891 counts as cover for gap 10 until its ship-gate premise is re-read (FR-5.6).

## Task 4: Correct the second-stop line in next-steps.md

Depends on: Task 3

Writes: none (the draft is not written; the file changed is `.dev/issues/761/next-steps.md`).

First save a copy of `.dev/issues/761/next-steps.md` as `./artifacts/next-steps.before.md`. Then edit `.dev/issues/761/next-steps.md` only: its last bullet line says the agent stops after step 3 and again after its findings and waits before step 4. Change that bullet to name the second stop precisely: the second stop is after step 4 (`/sc:implement`) and after story step 8 (Confirm), before story step 9 (Commit and push); the findings go to Clay for the G2 go before any commit (spec FR-8.3(b), source section 3.4). The bullet also says: at that stop print again the saved G2 summary after recomputing the sha256 of the draft and comparing it with the printed hash, stop on any difference, then wait; story step 9 starts only when the end section of the final file (the answered O-1 path in the Decided block of `.dev/issues/761/issue-summary.md`, default `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`; never the draft, which stays byte-identical to the approved hash) holds a P2 block quoting a go Clay typed after that print and naming the approved draft hash. It names the summary as a repo-relative path: the package's `artifacts/g2-summary.txt` under `.dev/tasks/done/<package id>/`, or under the same package id in `.dev/tasks/to-do/` if `/sc:implement` printed archive-blocked (`<package id>` is the `slug` in this plan's frontmatter; `./artifacts/` does not resolve from `next-steps.md` after the package moves). Change nothing else in the file and do not stage it.

Acceptance criteria:
- `.dev/issues/761/next-steps.md` contains the phrases `after step 4`, `story step 8`, `before story step 9`, `print again`, `P2`, `final file`, `typed after` and the path `artifacts/g2-summary.txt`, and `diff ./artifacts/next-steps.before.md .dev/issues/761/next-steps.md` shows only that bullet changed.
- The file is not in `git diff --cached --name-only`.

## Phase 2: Entries for gaps 1 to 7

## Task 5: Write the entry for gap 1 (humans click in GitHub)

Depends on: Task 3

Writes: `gap-1`, `register` (new rows only).

Replace section `gap-1` with the entry for gap 1, quoting the gap text from the issue body. Re-read in full (`gh issue view <n> --repo IronbellyOrg/IronClaude --comments`): #773, #777, #776 and #891. Read the enrichment section 2 row 1 and section 3 line 1, `src/superclaude/commands/issue.md` lines 102 and 103 (`/sc:issue` writes no issue field except Complexity), `src/superclaude/cli/issue_pipeline/complete.py` around line 124 (the only Project writer), `docs/designs/issue-watcher-setup.md` section 6, and the section "Gates that stay manual" and R38 (A) in `requirements.md`. Sub-claims: G1.c1 setup is done by clicking in GitHub, G1.c2 an agent could do the setup through `/sc:issue` (cover #773), G1.c3 the per-issue grant row (the owner's gate). The simplification cell reads `pending step 5` (Task 22 fills it). Story mapping marks #773 and #777 (the story cites them: gap 1 by #773 and gap 7 by #777).

Acceptance criteria:
- Section `gap-1` has the anchor, the quoted gap text and all eleven bold fields in order; `grep -c '^### Gap 1:'` prints 1.
- #773, #777, #776 and #891 each appear with a state, board field and read time through register rows, and #773 and #777 carry a `confirmed`, `partly` or `does not cover` mark with a quoted limiting sentence.
- Coverage and state are consistent with the Constraints (for example a Later issue is `planned-unscheduled`, never `built`), and the slot is present with options from #773's own list.
- The `simplification` field reads `pending step 5`.

## Task 6: Write the entry for gap 2 (the two approvals are done by agents by hand)

Depends on: Task 3

Writes: `gap-2`, `register` (new rows only).

Replace section `gap-2`. Re-read in full: #776, #775, #727, #794, #733, #734 and #698. Read the enrichment section 2 row 2 and section 3 line 2, `src/superclaude/core/WORKER-CONTRACT.md` line 59 (the plan approval ask and reply), `src/superclaude/cli/issue_pipeline/stage_predicates.py` (plan approval code), and `src/superclaude/skills/sc-issue-protocol/refs/claim.md` lines 55 to 61 (the summary half of the claim). Sub-claims: G2.c1 approvals are done by hand by agents, G2.c2 a thin skill for the claim approval, G2.c3 a thin skill for the plan approval. Note #775 option (c) is delivered by #776's skill (enrichment section 2 row 2). The simplification cell reads `pending step 5`. Story mapping covers #776.

Acceptance criteria:
- Section `gap-2` has the anchor, the quoted gap text and all eleven fields in order.
- #776 carries a story-mapping mark with a quote; #775 is cited as a neighbour or dependant with its option (c) noted.
- No cover item is `built` unless the Grep shows an approval skill or `approve` verb at the baseline; the Grep result is recorded in the entry's `remaining` or search-scope.
- The slot is present with the options of #776 and its recommendation.

## Task 7: Write the entry for gap 3 (issues do not move between stages)

Depends on: Task 3

Writes: `gap-3`, `register` (new rows only).

Replace section `gap-3`. Re-read in full: #891, #772, #918, #733, #689 (closed not planned), #924 and PR #851. Read the enrichment section 2 row 3, section 3 line 3 and section 5 risk 1, `src/superclaude/cli/issue_watch/cycle.py` lines 981 to 982 (a `claimed` entry is skipped), `src/superclaude/cli/issue_watch/predicates.py` lines 300 to 313 (the In review Status check), `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` line 17, `src/superclaude/core/WORKER-CONTRACT.md` line 297 and `src/superclaude/cli/issue_pipeline/complete.py` line 55. Sub-claims: G3.c1 each Status runs one step and ends at In review, G3.c2 the watcher never picks up a claimed issue again, G3.c3 no column runs the build, G3.c4 the suggestion to approve once and run end to end. State the K-3 conflict between #772 question (a) and #891's chain, and whether #891 is on the Iteration 3 board with an Iteration 3 story or owner decision (the Task 2 listing says). The simplification cell reads `pending step 5`. Story mapping covers #891 and #772.

Acceptance criteria:
- Section `gap-3` has the anchor, the quoted gap text and all eleven fields; the `conflicts` field names K-3.
- #891 is shown with its Iteration 3 story status from the register, and its ship-gate premise is marked stale if the re-read confirms `launch.py` line 48 is `True` (PR #851), otherwise the change is recorded.
- Both story-cited issues have a mark and a quoted limiting sentence; the owner for the gap is #772 question (a).
- A slot is present with #772's options (a) to (d) and a recommendation.

## Task 8: Write the entry for gap 4 (the coordinator has no skill, agent or command)

Depends on: Task 3

Writes: `gap-4`, `register` (new rows only).

Replace section `gap-4`. Re-read in full: #716, #782, #785 and #755, #786, #787, #790 and #792, and the issue comment by Ryan on #716 of 2026-11-24 asking whether the coordinator is a skill call or an agent. Read the enrichment section 2 row 4 and correction C-a, `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (S13 at line 497, S14 at 498, S15 at 499; draft superseded by R38), `requirements.md` R38 (names stay coordinator and `/sc:coordinator`), `src/superclaude/core/WORKER-CONTRACT.md` section 4, and run `Glob` over `src/superclaude/**/*coordinator*` to record whether such a file exists. Sub-claims: G4.c1 no skill, agent or command for the coordinator, G4.c2 the launch prompt does not tell it to load Orca's orchestration guide (the launch prompt is in the Coder repository; read `gh api repos/IronbellyOrg/Coder/contents/<path>?ref=<Coder SHA from the header>`, or mark UNVERIFIED), G4.c3 the plan S13 to S15 is not on GitHub (a lead says it is on `integration`), G4.c4 #716 asks to build parts of the 655 design while R38 says none is adopted. Story mapping covers #716, #782 and #785.

Acceptance criteria:
- Section `gap-4` has the anchor, the quoted gap text and all eleven fields; G4.c3 is marked `premise stale` with the SPEC.md path, lines and the commit that added it if the re-read confirms the file is on `integration`, otherwise the change is recorded.
- The `Glob` result for coordinator files is recorded with the date.
- #716 is marked as an umbrella (never selected) and #782 and #785 as the Iteration 4 owners if the re-read confirms it, each with a quote.
- A slot is present (coverage is `partly` or has an open question).

## Task 9: Write the entry for gap 5 (nothing hands a claim to the coordinator)

Depends on: Task 3

Writes: `gap-5`, `register` (new rows only).

Replace section `gap-5`. Re-read in full: #770, #757, #790, #792, #788, #918, #766, #590, #755 and PR #907, and the result comments on #517, #597, #751, #703 and #891 (an HTML comment marker whose text is `sc:issue:result`). Read the enrichment section 2 row 5, correction C-c and section 5 risk 4, `src/superclaude/core/WORKER-CONTRACT.md` lines 296 and 302, `.dev/iterations/iteration-3/epics/E1-ryan.md` line 193 (the #790 decision; re-read it before citing), and run Grep for `result.md` over `src/superclaude/cli/sweep/` and `src/superclaude/skills/sc-sweep-protocol/` and record the result and date. Sub-claims: G5.c1 hand-over at the start (no message tells the standing coordinator), G5.c2 hand-over at the end (the sweep never reads `result.md` though line 302 says it is noticed through the sweep), G5.c3 the whole chain has not been run live (a lead says stale in part: five result comments exist; whether cron or hand started them is UNVERIFIED). State K-2: #790's Decided text against #770's open options; coverage is at most `partly`.

Acceptance criteria:
- Section `gap-5` has the anchor, the quoted gap text and all eleven fields and names K-2 in `conflicts`.
- G5.c3 is marked `premise stale` in part if the re-read confirms the result comments, lists the issues with result comments, and marks the cron-versus-hand question UNVERIFIED with the check that would settle it (`audit.jsonl` and `dispatch.json` on the host).
- #770 is the owner; #757 is shown as dependant only if #770 option (a) is chosen; #790 is shown as decided text, not built, with its `E1-ryan.md` line.
- The `Grep` record for `result.md` in the sweep paths is present, and a slot exists with #770's options (a) to (c).

## Task 10: Write the entry for gap 6 (no single point of contact, no way to reach us)

Depends on: Task 3

Writes: `gap-6`, `register` (new rows only).

Replace section `gap-6`. Re-read in full: #781, #727, #409, #706, #808, #816 and #725, and read the draft of issue 781, file `.dev/issues/781/issue-body.md` inside the sibling worktree folder `gaps-761-new-j` (a folder next to this worktree's folder), read-only (never change it). Record the output of `git --no-optional-locks -C <that folder> status --short` before and after the read. Read the enrichment section 2 row 6 and `docs/user-guide/observer.md` lines 154 to 156 (the observer is read-only, local host only, never messages) and `src/superclaude/core/WORKER-CONTRACT.md` line 294 (one coordinator per project). Sub-claims: G6.c1 no single point of contact across coordinators, G6.c2 nothing notifies a person when a decision is needed. Story mapping covers #781 and #727 (the story also says #781's coverage is by #727 for the longer-term agent set).

Acceptance criteria:
- Section `gap-6` has the anchor, the quoted gap text and all eleven fields in order.
- #781 and #727 carry a story-mapping mark with a quote; #808, #816 and #725 are cited with a role (owner, dependant or neighbour) and their states.
- The sibling worktree file is cited as `prior scope reused` (read-only) in the register, and the recorded `status --short` output of `gaps-761-new-j` is the same before and after.
- A slot is present with options from #781 and #727.

## Task 11: Write the entry for gap 7 (maybe a lot of moving pieces)

Depends on: Task 3

Writes: `gap-7`, `register` (new rows only).

Replace section `gap-7`. Re-read in full: #777, #773 and #733. Read the enrichment section 2 row 7, `requirements.md` R38 (A) to (D) and the two preceding rulings R37 and R36, and `docs/designs/issue-watcher.md` for the list of pieces. The gap is an opinion, not a checkable claim: write `premise: opinion, not a checkable claim` and judge cover only for the part that #777 maps the chain (size S, a docs map that decides no cuts). Sub-claims: G7.c1 the number of moving pieces may exceed what is needed (opinion), G7.c2 a map of the whole chain exists to decide what to automate (cover #777). The simplification cell reads `pending step 5`. Story mapping covers #777 and notes the story marks gap 7 as covered by #777 (and gap 1 by #773).

Acceptance criteria:
- Section `gap-7` has the anchor, the quoted gap text and all eleven fields; the `premise` field says the gap is an opinion.
- #777 is shown with its story mapping mark and the quote that it decides no cuts, #773's last criterion is cited, and the summary says what is still undecided (which pieces to cut).
- A slot is present and the `simplification` field reads `pending step 5`.

## Phase 3: Entries for gaps 8 to 17

## Task 12: Write the entry for gap 8 (any comment after approval cancels it silently)

Depends on: Task 11

Writes: `gap-8`, `register` (new rows only).

Replace section `gap-8`. Re-read in full: #775, #789 and #816, and #761 itself for the sentence "No open issue changes this". Read `src/superclaude/cli/issue_watch/predicates.py` lines 275 to 297 (`unchanged_since`), `src/superclaude/cli/issue_watch/cycle.py` lines 1014 to 1021, `requirements.md` R37 (line 63), `docs/designs/issue-watcher-setup.md` lines 566 and 645 (design risk R17) and the enrichment section 2 row 8. Sub-claims: G8.c1 a comment after approval cancels it, G8.c2 the cancel is silent (only a local log line), G8.c3 the own-login exemption makes the outcome depend on who comments. State R37 as `decided` (nothing to build). Keep the gap text verbatim and add one line `correction (761.md:42): #775 proposes changing this` below the quote. Story mapping covers #775.

Acceptance criteria:
- Section `gap-8` has the anchor, the quoted gap text, then the correction line, then all eleven fields.
- The state of the cancel rule is `decided` with R37 at `requirements.md` line 63 as the ruling; #775 is `planned-unscheduled` with its options (a) to (d) in the slot, if the re-read confirms both, otherwise the change is recorded.
- The `predicates.py` lines are cited with the commit SHA and a quoted fragment showing comments by other logins count.

## Task 13: Write the entry for gap 9 (plan approval on every stage)

Depends on: Task 11

Writes: `gap-9`, `register` (new rows only).

Replace section `gap-9`. Re-read in full: #776 and #891. Read `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` line 12, `src/superclaude/cli/issue_pipeline/brief.py` line 78, `src/superclaude/cli/issue_pipeline/stage_predicates.py` line 45 (`STAGE = "plan"`), `tests/issue_pipeline/test_brief.py` lines 281 to 284 and the enrichment section 2 row 9. Sub-claims: G9.c1 Research, Spec and Debug workers are told to get plan approval, G9.c2 the approval code only knows plans, so the outcome is undefined. Story mapping covers #776 (and #891 reuses its answer).

Acceptance criteria:
- Section `gap-9` has the anchor, the quoted gap text and all eleven fields.
- Each cited file and line is quoted with the baseline SHA, and the premise is `still applies: yes` only if those lines still read as the enrichment says.
- #776 carries a mark and a quote; no cover item is `built`.
- A slot is present.

## Task 14: Write the entry for gap 10 (no build step through the watcher)

Depends on: Task 11

Writes: `gap-10`, `register` (new rows only).

Replace section `gap-10`. Re-read in full: #891, #772, #918, #733 (item B8), #442 and PR #851. Read `src/superclaude/cli/issue_watch/launch.py` line 48, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` lines 25, 28 and 45, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` lines 20 to 30, `docs/designs/sc-issue-launch-level-hook.md` and the enrichment section 2 row 10 and correction C-d. Sub-claims: G10.c1 no path runs `/sc:implement` through the watcher, G10.c2 at Full the instruction "only run the stage command" is not checked by code (a lead says partly changed: the gate is open and a launch-level hook exists), G10.c3 the Worktree level plan block says both "wait for a person to type /sc:implement" and "never run /sc:implement for this stage" (lines 25 and 45). Name K-3. Story mapping covers #891 and #772.

Acceptance criteria:
- Section `gap-10` has the anchor, the quoted gap text and all eleven fields and names K-3.
- G10.c2 is marked `premise stale` in part with `launch.py` line 48 and PR #851 if the re-read confirms them, otherwise the change is recorded; the `launch-prompt.md` contradiction is quoted from lines 25 and 45.
- #891 and #772 are each marked with a quote and a statement of whether their premise about the ship gate is out of date, so neither counts as cover until re-read.
- A slot is present with #772's option about a build step.

## Task 15: Write the entry for gap 11 (nothing carries work to the finish)

Depends on: Task 11

Writes: `gap-11`, `register` (new rows only).

Replace section `gap-11`. Re-read in full: #771, #716 (C16 is #797, C18 is #799, C19 is #800; C15 #796 and C17 #798 are closed), #674, #857, #339 and PRs #683 and #711. Read the enrichment section 2 row 11 and section 5 risk 5, `src/superclaude/core/WORKER-CONTRACT.md` line 23 (closeout and worktrees on the never-as-worker list) and line 302, `.dev/iterations/iteration-3/epics/E1-ryan.md` line 223 (the #771 question and decision; re-read it before citing), and Grep for `closeout` and `sc:worktrees` over `src/superclaude/cli/issue_watch/`, `src/superclaude/cli/issue_pipeline/` and `launch-prompt.md`, recording the result and date. Sub-claims: G11.c1 nothing drives a pull request to merge after Full Submit, G11.c2 `/sc:closeout` and `/sc:worktrees` are not wired in (a lead says merged by #683 and #711, state `built, not wired`), G11.c3 a not-done result from closeout has nobody to hand back to. State K-5: R38 (D) says the coordinator never merges or closes on its own, #771 reads that as merging only. Story mapping covers #771.

Acceptance criteria:
- Section `gap-11` has the anchor, the quoted gap text and all eleven fields and names K-5.
- #683 and #711 are marked `built, not wired` if the Grep record shows they are merged and not wired, otherwise the change is recorded; they do not count as cover.
- #771 carries a mark and a quote with the `E1-ryan.md` line 223 decision; both readings of R38 (D) are shown and the slot asks Clay which stands.

## Task 16: Write the entry for gap 12 (workers that die wait for a person)

Depends on: Task 11

Writes: `gap-12`, `register` (new rows only).

Replace section `gap-12`. Re-read in full: #774 (part B), #793, #901, #788, #869 and #339, and IronOrca#13, Coder#533 and IronOrca#10 (bodies; mark UNVERIFIED what cannot be read). Read `src/superclaude/core/WORKER-CONTRACT.md` lines 155, 158, 160 and 303, `.dev/iterations/iteration-3/epics/E1-ryan.md` line 388 (the #774 decision on restart; re-read it before citing) and the enrichment section 2 row 12 and section 5 risk 3. Sub-claims: G12.c1 the coordinator may not restart a dead worker on its own, G12.c2 the contract contradicts itself (restart on Orca's `exited` proof within 1 per rolling 60 minutes and 2 per lineage against "relaunch a dead worker by itself" under Never). Name K-1. #774 part B owns the restart rule (`761.md:35`); #793 and #788 are dependants; #901 is `named, not restart cover` (a capped retry message for an API-error halt, per its own body). The claim that a sleeping worker reads as `exited` is UNVERIFIED. Story mapping covers #716 C12 (#793), #901 and #774, with `differs` shown for #901.

Acceptance criteria:
- Section `gap-12` has the anchor, the quoted gap text and all eleven fields and names K-1.
- Both contract passages are quoted with line numbers; the `decided cover` display lists #793, #901 and #774 each with a verified role, #774's carries the `E1-ryan.md` line 388 decision, and #901 is never marked as cover.
- The sleeping-worker claim is marked UNVERIFIED with the check that would settle it.
- A slot is present naming #774 part B as owner.

## Task 17: Write the entry for gap 13 (throughput is low)

Depends on: Task 11

Writes: `gap-13`, `register` (new rows only).

Replace section `gap-13`. Re-read in full: #717 (Clay's comment of 2026-11-24T18:14:29Z and ironbelly's reply of 2026-11-26T05:09Z), #816, #820 (W12), #812 (W4), #817 (W9), #774 (item A.8) and Coder PR #526. Read `src/superclaude/cli/issue_watch/cycle.py` lines 35 to 36 (`MAX_LAUNCHES_PER_CYCLE = 1`, `DAY_CAP = 6`), `src/superclaude/cli/issue_watch/dispatch.py` lines 22 to 27, the Coder `startup.sh` cron line (via `gh api repos/IronbellyOrg/Coder/contents/<path>?ref=<Coder SHA from the header>`, path in the enrichment section 2 and correction C-b) and `crontab -l` on this host, and `docs/designs/issue-watcher-zero-setup-coder-handoff.md` line 23. Sub-claims: G13.c1 one issue per 5-minute run (a lead says stale: cron now runs every minute), G13.c2 at most 6 per repository per day (`DAY_CAP`, a lead says now the binding limit), G13.c3 a busy week queues up. A named issue covers this gap only if the re-read shows one: a search-scope record is mandatory (repositories, exact queries, count, total, date). Clay's comment on #717 is not cover by default O-7 (umbrella, never selected) unless the Decided block holds Clay's answer; #820 W12 is the nearest owner and is a neighbour.

Acceptance criteria:
- Section `gap-13` has the anchor, the quoted gap text and all eleven fields; G13.c1 is marked `premise stale` with the Coder PR #526 evidence if the re-read confirms it, otherwise the change is recorded.
- A search-scope record with command, limit, count and total is in the entry or the appendix and none of its searches is `truncated` or `denied` unless stated.
- Coverage is `not at all` or `partly` and says so with the evidence; #717's comment is shown as `raised, not owned` under default O-7 (or as the answered O-7 says); #816 carries a mark with a quote.
- A slot is present with the candidate follow-up (a comment on #820 or a new issue) as options.

## Task 18: Write the entry for gap 14 (only IronbellyOrg repositories are watched by default)

Depends on: Task 11

Writes: `gap-14`, `register` (new rows only).

Replace section `gap-14`. Re-read in full: #717 (Clay's comment), #816 (named in the story for gaps 13 to 15), #815 (W7, held) and IronbellyOrg/IronFlow issue 2. Read `src/superclaude/cli/issue_watch/defaults.py` lines 30 and 153 to 155 (`BUILTIN_ALLOWED_OWNERS`, the `allowed_owners` key), `src/superclaude/cli/issue_watch/repos.py` line 140 (`foreign_owner`) and the enrichment section 2 row 14. Record `gh repo list IronbellyGroup --limit 1000` (command, limit, count, total) and a search of watcher or coordinator issues in IronbellyGroup repositories (mark `denied` if the login cannot read them). Sub-claims: G14.c1 only IronbellyOrg repositories are watched by default, G14.c2 IronbellyGroup repositories are skipped unless the defaults file adds that owner. A named issue covers it only if the re-read shows one; #815 is a neighbour (a token covers one owner), IronFlow#2 is a different unbuilt spec.

Acceptance criteria:
- Section `gap-14` has the anchor, the quoted gap text and all eleven fields.
- The code is quoted with line numbers at the baseline; the search-scope record is present with command, limit, count and total, and any `denied` result is stated.
- Clay's #717 comment is shown as `raised, not owned` under default O-7 (or as the answered O-7 says); #816 is re-read and carries a mark with a quote; coverage follows from the Constraints; a slot is present.

## Task 19: Write the entry for gap 15 (silent skips and a hidden stop)

Depends on: Task 11

Writes: `gap-15`, `register` (new rows only).

Replace section `gap-15`. Re-read in full: #816, #717 (Clay's comment), #918, #775 (option (b)), #815, #751 and PR #759. Read `.dev/iterations/iteration-3/epics/E1-ryan.md` line 122 (the #816 alert decision; re-read it before citing), `src/superclaude/cli/issue_watch/github.py` lines 261 to 270 and 975 to 976, `src/superclaude/cli/issue_watch/cycle.py` lines 47 and 833 to 840, Grep for `unlabel` and label removal over `src/superclaude/cli/issue_watch/` (record the result), and count issues carrying `issue-watch:trigger` (`gh issue list --repo IronbellyOrg/IronClaude --label issue-watch:trigger --state all --limit 1000`, recording count and total). Sub-claims: G15.c1 skipped or queued issues show only in a local log (partly covered by #816's alert), G15.c2 claimed issues keep the trigger label and nothing removes it (no owner if the Grep confirms), G15.c3 at 100 labelled issues the watcher stops entirely (the stop and a warning from 80 exist; #816 alerts on it), G15.c4 the first-run retry for #751 (a lead says stale: built by PR #759). The label removal and skip-visibility remainder goes to #816 as a comment, never a second issue (`761.md:48`). Story mapping covers #816 and Clay's comment on #717.

Acceptance criteria:
- Section `gap-15` has the anchor, the quoted gap text and all eleven fields; G15.c4 is `premise stale` with PR #759 and its merge SHA if the re-read confirms it, otherwise the change is recorded.
- #816 is marked `partly` with a quote showing its alert scope and the `E1-ryan.md` line 122 decision; the follow-up recorded in the slot is a comment on #816, and no new issue is proposed for gap 15.
- The `unlabel` Grep result and the labelled-issue count (with limit and total) are recorded.

## Task 20: Write the entry for gap 16 (a dead coordinator may not be restarted)

Depends on: Task 11

Writes: `gap-16`, `register` (new rows only).

Replace section `gap-16`. Re-read in full: Coder#516, Coder#531, Coder#552, Coder#515, Coder PR #553, IronClaude #925 and IronOrca#10 (use `--repo IronbellyOrg/Coder` and `--repo IronbellyOrg/IronOrca` as needed). Read the Coder script `coordinator-ensure` (path in the story's issue text: `templates/VSCode-AIDev02/image/bin/coordinator-ensure`, lines 64 to 65 and 121 to 126 per the enrichment) through `gh api repos/IronbellyOrg/Coder/contents/<path>?ref=<Coder SHA from the header>`, `src/superclaude/core/WORKER-CONTRACT.md` line 71 and the enrichment section 2 row 16 and correction C-e. Sub-claims: G16.c1 the restart check counts any open Claude terminal in the worktree as the coordinator, G16.c2 claim tabs live in the same worktree. The failure itself was not reproduced: state UNVERIFIED with the check that would settle it. Name K-7. Keep `#10516` and `#10531` from `761.md:49-50` beside the verified identities Coder#516 and #531. Owners per sub-claim follow default O-8 unless the Decided block holds Clay's answer.

Acceptance criteria:
- Section `gap-16` has the anchor, the quoted gap text and all eleven fields and names K-7.
- The script lines are quoted with the Coder commit SHA; the live-failure claim is marked UNVERIFIED.
- Coder#516 and #531 carry a story-mapping mark with a quote (#531 is about resume, not counting claim tabs, if the re-read confirms it); Coder#552 and IronClaude #925 appear as owners per sub-claim not named by the story.
- A slot is present.

## Task 21: Write the entry for gap 17 (the shared login can approve its own work)

Depends on: Task 11

Writes: `gap-17`, `register` (new rows only).

Replace section `gap-17`. Re-read in full: #698, #722, #900, #753, #818, #702 and #839. Read `src/superclaude/cli/issue_watch/predicates.py` line 259 (`approval_excluded_ids`), `src/superclaude/cli/issue_watch/cycle.py` lines 111 and 268 to 273, `src/superclaude/cli/issue_watch/cli.py` lines 215 to 224 (warning `approver_is_launch_account`), and the enrichment section 2 row 17 and section 5 risk 6. Sub-claims: G17.c1 the approver list, G17.c2 knowing who approved. Name K-4: #753 and #818 widen who can approve while #698 and #722 treat the shared login as the problem; #900 protects the list only. Clay's 24 Nov PASS1 call ("not really a problem; record a decision") is input to confirm under default O-4, not a decision. Story mapping covers #698, #722 and #900 (the story marks gap 17 as covered by #698 and #722 and partly by #900).

Acceptance criteria:
- Section `gap-17` has the anchor, the quoted gap text and all eleven fields and names K-4; coverage is at most `partly`.
- #900 is marked as protecting the list, not who approved, with a quote if the re-read confirms it; #753 is shown as pulling the other way.
- The opt-in `approval_excluded_ids` and the warning are cited as `built` (merged, wired, opt-in) with path and line, a pull request number, merge SHA and date, if the re-read confirms them, otherwise the change is recorded.
- A slot is present with #698's and #722's options.

## Phase 4: Simplification verdicts for gaps 1, 2, 3 and 7

## Task 22: Judge the simplification suggestions of gaps 1 and 2 against R37 and R38

Depends on: Task 21

Writes: `gap-1`, `gap-2`, `simplification`.

Fill the `simplification` field of gaps 1 and 2 and the first rows of the `simplification` section. Read `requirements.md` lines 63 and 64 (R37 and R38 (A) to (D)) and the K-4 row of the conflict register in the draft. Split each suggestion into parts and give each part exactly one outcome: `compatible`, `compatible on a condition: <condition>`, `conflicts with R3x (clause)` or `not judged: <missing evidence>` (FR-6.2). Starting readings to test, not adopt: gap 1 (an agent does the GitHub setup through `/sc:issue`) is compatible except an agent setting `Approved` on the shared login, which depends on #722 and #698; gap 2 (a thin skill for the two approvals) is compatible with R38 (A) only if a person's recorded yes comes before the field is written. The summary word is mechanical: all parts compatible gives `appropriate`; any conflict gives `owner decision required: R3x (clause)`; otherwise `conditional: <conditions>`. The `simplification` field of every gap other than 1, 2, 3 and 7 reads `not applicable` (FR-6.6).

Acceptance criteria:
- Gaps 1 and 2 each have a `simplification` field with one outcome per part naming the R37 or R38 clause letter, and a summary word that follows the rule.
- The same rows appear in the `simplification` section with the owner issue (#773 for gap 1, #776 for gap 2).
- No outcome relies on a story line or Iteration 4 plan text to override R37 or R38 (FR-6.2).

## Task 23: Judge the simplification suggestion of gap 3 against R37, R38 and #891

Depends on: Task 22

Writes: `gap-3`, `simplification`.

Fill the `simplification` field of gap 3 and its row in the `simplification` section. The suggestion is: approve once, run end to end at the Pipeline level, Status only shows progress. Read `requirements.md` lines 63 and 64, the K-3 row in the draft and the gap 3 entry. Parts: compatible with R37 (an approval stays valid when Status or Pipeline changes); compatible with R38 (D) only if a person's typed go for every push and merge stays; the opposite of the chain #891 specifies (Spec to Plan to Implement to In review). The field reads `owner decision required: #772 question (a)`, broken into those parts, and says it is Clay's decision and not a verdict the document makes.

Acceptance criteria:
- The `simplification` field of gap 3 reads `owner decision required: #772 question (a)` and lists the three parts with their outcomes and clause letters.
- The row in the `simplification` section matches the field.

## Task 24: Write the gap 7 table of the ten pieces

Depends on: Task 23

Writes: `gap-7`, `simplification`, `search-scope` (records for `none found` rows).

Fill the `simplification` field of gap 7 and its table in the `simplification` section: one row per piece named by the gap (watcher, claim tab, coordinator, worker, two stores, two approvals, grant rows, ship gate, Status rules, labels). Each row gives the ruling clause that fixes the piece or `none found` plus the search ID in the search-scope appendix, one outcome from FR-6.2 and the owner issue. Starting clauses to test: watcher R38 (B); coordinator R38 (C); two approvals R38 (A) and R37; ship gate R33 (its constant is `True` at `launch.py` line 48); Status rules and labels R38 (A); claim tab, two stores and grant rows none found yet (search before concluding). Cite #777 as owner of the chain map and as deciding no cuts. The research warning signs from `enrichment/research-deep.md` (a stage that only makes up for another, one fact held in two places, a queue nobody can inspect) may be quoted marked `external, not binding`.

Acceptance criteria:
- The table has exactly ten rows and each row has a clause or `none found` with a search ID, an outcome and an owner issue.
- The summary word of the gap 7 `simplification` field follows the rule of Task 22.
- Every `none found` row has a search-scope record with command, limit, count, total and date.

## Phase 5: Gap 18

## Task 25: Write the entry for gap 18 (docs out of date), seven sub-claims

Depends on: Task 11

Writes: `gap-18`, `register` (new rows only).

Replace section `gap-18`. Re-read in full: #774 (part A items A.1 to A.7; A.8 is the cron cadence and belongs to gap 13), #823, #772 and #775 (option (a)), and #900. Read `docs/designs/issue-watcher.md` lines 3, 21 and 43, `docs/user-guide/orchestrator-mode.md` lines 11 and 19, `docs/designs/issue-watcher-zero-setup-coder-handoff.md` lines 13 and 23, `docs/designs/issue-watcher-status-pipelines.md` line 19 against `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` line 28, `docs/designs/issue-watcher-setup.md` sections 14.1 and 17, and the enrichment section 2 row 18. Sub-claims G18.c1 to G18.c7, one per sentence of the gap: approval label now a field; person-opened coordinator now automatic (a lead says mostly fixed by PRs #752, #754 and #851; `orchestrator-mode.md` line 11 remains); Full says it implements (a lead says not found); the coordinator does every push and merge (a person's go is needed); nothing manual (each issue needs a grant row); the watcher design header says never run live; the status-pipelines note says one local commit while the launch prompt says make no commit. Name K-6 with one owner per sentence among #774 part A, #772 and #823 (#823 is conditional on a captured live test). The story says gap 18 is covered by #774 (contract and design text) and #823 (the setup runbook).

Acceptance criteria:
- Section `gap-18` has the anchor, the quoted gap text and all eleven fields, seven sub-claims G18.c1 to G18.c7 and a table giving one owner per sentence.
- Each sub-claim is marked `still applies` or `premise stale` with a quoted line at the baseline and the PR that fixed it if any; the Full-implements sub-claim records the search that found nothing, if the search finds nothing.
- #774 and #823 each carry a story-mapping mark with a quote; #823's condition (a live test) is stated.
- A slot is present naming the owner per sentence.

## Phase 6: Re-check, recount and the findings stop

## Task 26: Complete the search-scope appendix and the UNVERIFIED list

Depends on: Task 21, Task 24, Task 25

Writes: `search-scope`, and every `gap-N` section whose entry a search changes.

Fill the section `search-scope`: for every sub-claim marked `not at all` or uncovered across the draft, one record with repositories searched (IronClaude, Coder, IronOrca, IronFlow, IronbellyGroup repositories), exact `gh search` and `gh issue list` queries and `git grep` patterns, paths read with SHA, planning documents read, the date, and what was out of reach and why. Gaps 13 and 14 and the label-removal half of gap 15 need one each. If a search finds cover that an entry does not show, update that entry (cover items, story mapping, coverage, slot) in the same task. Add the UNVERIFIED list: every fact the draft leaves unverified, each with the check that would settle it (the sleeping-worker claim, the cron-versus-hand origin of the result comments, the real daily claim count, the gap 16 failure, ClickUp, IronOrca bodies, IronbellyGroup repositories). Reuse the scope of the 24 Nov `COVERAGE.md` and `PASS1` as `prior scope reused`; never copy their verdict words (FR-4.7).

Acceptance criteria:
- Every `not at all` or uncovered claim in the draft has a record with command, limit, count, total and date, and none relies on a `truncated` or `denied` result.
- The UNVERIFIED list names each check and no UNVERIFIED fact raises a verdict in any entry (spot check three entries).
- The section cites the prior drafts only as `prior scope reused`.

## Task 27: Re-check every cited source and record each change

Depends on: Task 26

Writes: `register`, `end` (change log), and every `gap-N` section an edit touches.

Re-read the current state of every issue and pull request in the source register (state, board fields, comments since its read time) and every cited file line at the baseline. For each change, update the register row and the affected entries and add one change-log line in the section `end` under `Change log` (create it if absent): the line names the source, what changed and which entries were edited. If the re-check moves any claim to `not at all` or uncovered, add its search-scope record (command, limit, count, total, date) in this task, before the recount of Task 28. This task runs before the recount on purpose: it differs from the sentence order of source section 3.3 step 7, because an entry edited by the re-check must not keep a roll-up computed before the edit.

Acceptance criteria:
- Every register row shows a read time after the start of Task 27 or a note why it was not re-read (UNVERIFIED sources).
- The `end` section holds one change-log line per change found, each naming the entries it edited.
- Any claim that moved to `not at all` or uncovered has a search-scope record with command, limit, count, total and date.

## Task 28: Recount every roll-up, build the summary, set the draft hash and print the findings summary

Depends on: Task 27

Writes: `summary`, `end`, every `gap-N` section a recount corrects, and `./artifacts/g2-summary.txt`.

Recompute, from each entry's sub-claims, the coverage verdict by the mechanical rule of the Constraints, correct any entry that differs, and fill the section `summary`: one row per gap with number, title, premise, coverage, state, owner issue, simplification and slot ID. Check that every entry named in FR-3.9 has a slot, that slot IDs are unique and contiguous from `S1`, and that no gap with no live sub-claim reads `fully`. Add the list of every `decided cover` against `evidence verdict` mark (`differs`) in the summary section. Run the final checks of the draft: every quoted gap text equals the issue body (diff); every `none` in a cover or search field has a reason; every `built` cites a pull request number, merge SHA and date; the gaps other than 1, 2, 3 and 7 read `not applicable` in `simplification`; no source has two register rows; the draft holds 18 anchors and, for each id, both section markers. Then take the draft hash and append the last line to `./artifacts/draft-hashes.txt`. Write `./artifacts/g2-summary.txt` in this package with this first line: `snapshot for draft hash <sha256>; valid until the final file exists and its P2 block names a different hash`, then: the draft path, its sha256 (`sha256sum`), the summary table, the conflict register, the open slots with their questions, the `differs` list, each of O-1 to O-8 with its question and `answered (Clay, <date>)` or `default` from `./artifacts/decided-answers.txt` (re-read the Decided block first), a pointer to `./source.md` sections 3.5 and 3.6 for the publish steps P1 to P5 (out of this plan's scope; story step 9 requires a P2 block quoting a go typed after the second print), the draft's status line verbatim (the STOP string) and the scope line of the Constraints. Print the same text. Do not write the final path, copy the draft, comment, file or commit anything.

Acceptance criteria:
- `./artifacts/g2-summary.txt` exists, starts with the snapshot line, contains the draft's sha256 equal to `sha256sum .dev/issues/761/gap-coverage-761.draft.md`, the summary table, the conflict register, the open slots, the `differs` list, O-1 to O-8 each as `answered` or `default`, the pointer to source sections 3.5 and 3.6, the STOP string and the scope line; the draft's status line text appears in it verbatim.
- The summary table has 18 rows that agree with the entries (compare coverage, state, owner and slot row by row), `grep -c 'slot: S'` of the draft equals the number of entries that need a slot, and the count of unique slot IDs equals that number.
- No entry contains a coverage word outside `fully`, `partly`, `not at all` or `n/a`; each use of `fully` has all sub-claims covered; the `differs` list is present, possibly empty with the sentence `none`.
- The `end` section holds a change-log with one line per change found by Task 27, or the line `no change since read`.
- `git diff --cached --name-only` lists only paths under `.dev/tasks/` (the draft and `next-steps.md` are not staged), `git log origin/integration..HEAD` prints nothing, and the answered O-1 final path (default `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`) does not exist.
