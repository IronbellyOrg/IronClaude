a9d23547b04bed88ff5ee77e67fd040f9e32e0f1
Review one task for spec compliance.

Task brief: ## Task 6: Write the proposed order, the open decisions, the whole-chain section, the conflicts, the limits and the change log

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

AC ids (in source order):
- T6.AC1: Every `manual by gap` row id appears in exactly one entry of the order table, and each entry's touches-removed number equals its count of distinct act keys; the section ends with a question to Clay and contains no schedule, estimate or "should".
- T6.AC2: The Open decisions section has three entries; question 1 is recorded as answered on 2026-12-02; questions 2 and 3 carry the story answer and the words "not confirmed on the issue"; `grep -n -i -E "decided|agreed|confirmed"` over the whole file hits only "not confirmed" or a quoted source.
- T6.AC3: The whole-chain section exists under its exact heading, has a fold-in of at most five lines that contains `#773`, lists each search query with its count, and the word UNVERIFIED stands next to "whole-chain review" in the limits section.
- T6.AC4: The conflicts section holds the seven conflicts with both sides cited; the limits section counts the "ruling not in repository" rows and that count equals the number of such rows in the tables.
Global constraints: ## Constraints

- Documentation only: change no code, test, gate or behaviour. The only repository file this plan adds outside the plan package is `docs/designs/issue-watcher-chain-map.md`. Do not edit `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher-zero-setup-coder-handoff.md`, `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md`, `docs/user-guide/commands.md` or `src/superclaude/core/HOW-WE-WORK.md` (all pinned by docs tests or owned by other issues).
- The map keeps the merged R38 design and the approval gates (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, row R38 and the section "Gates that stay manual"). It never describes removing a gate R38 keeps.
- Read every cited file with `git show <stamp>:<path>` at one recorded full SHA, never a branch name. The committed map contains no `/home/` path, no `.dev/issues/` path, no sync-mirror path, no story decision number and no link to any repository other than `IronbellyOrg/IronClaude`.
- Every `gh` call names `--repo IronbellyOrg/IronClaude`. Post nothing on any issue, close nothing, file no issue, pass no Orca link flag, and never touch the public upstream parent repository.
- The rule ids (ST-, LB-, IN-, PB-, PL-, EV-, PR-, OD-, G7-, CF-) quoted in `./source.md` refer to `.dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/merged-requirements.md`. Read the section a task names there before applying a rule.
- Do not stage or commit anything under `.claude/` or `.dev/issues/`.
Start sha: a9d23547b04bed88ff5ee77e67fd040f9e32e0f1
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-chain-map.md b/docs/designs/issue-watcher-chain-map.md
--- a/docs/designs/issue-watcher-chain-map.md
+++ b/docs/designs/issue-watcher-chain-map.md
(compact rendering of `git diff -U0`: a changed table row is shown as its id and only its changed cells; every other changed line is shown whole)
@@ -168,1 +168,1 @@
~ row MRG-04
-   Today: Before any push that would publish worker commits the person has not seen, the coordinator shows them and pushes only on the person's go. R38 (D) of 2026-11-21 asks for a person's typed go for every push and merge, and a clear yes in chat counts as that go. The Full Submit go (MRG-01) belongs to the launched agent's own run and does not extend to a coordinator push.
+   Today: Before any push of worker commits the person has not seen, the coordinator shows them and pushes only on the person's go. R38 (D) of 2026-11-21 asks for a person's typed go for every push and merge, and a clear yes in chat counts as that go. The Full Submit go (MRG-01) belongs to the launched agent's own run and does not extend to a coordinator push.
@@ -366,1 +366,13 @@
-To be filled by the decisions task of this plan.
+This is a proposal for Clay's decision, not a decision. It covers only the five `manual by gap` rows, each in exactly one entry. Sort key: `Class` (yes first), then touches removed (more first), then readiness (most ready first), then the lowest row id. An entry that needs a ruling is ranked by the same key and flagged. Touches removed counts the distinct act keys named in the Gap rows cell.
+
+| Rank | Gap rows (act keys) | Proposal(s) | Class | Touches removed | Readiness | Needs a ruling | Consequence if deferred and dependencies | Frequency |
+|---|---|---|---|---|---|---|---|---|
+| 1 | CLM-07 (act keys: settle a blocked handoff with `handoff-mark`; claim again by hand) | [#999](https://github.com/IronbellyOrg/IronClaude/issues/999) primary; also [#985](https://github.com/IronbellyOrg/IronClaude/issues/985), [#984](https://github.com/IronbellyOrg/IronClaude/issues/984) | yes: `docs/designs/issue-watcher-live-test.md:158` `Claim` (the first decision on test issue 1230 was `launch_unknown`); `src/superclaude/skills/sc-issue-protocol/refs/claim.md:120` `W-NEXT-STEPS-INVALID` (a blocked handoff a person settles) | 2 | open with no design | no | A stuck claim waits for a person. #984 and #985 touch the same adoption and handoff records as #999, so their delivery order depends on one another | per incident |
+| 2 | HND-01 (act key: start the coordinator's wake by hand) | [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) | yes: `docs/designs/issue-watcher-live-test.md:157` `Cron tick` (the wake was started by hand; Not met) | 1 | open with no design | no | The cron-tick row of the live record stays Not met, so the chain stays unshown end to end. Rows HND-02 to HND-04, WRK-03, WRK-04, WRK-07 to WRK-09, MRG-07, CLS-01 and CLS-05 wait for this wake | per host |
+| 3 | WRK-05 (act key: start `/sc:implement` by hand at level none) | [#733](https://github.com/IronbellyOrg/IronClaude/issues/733) | no | 1 | options chosen or design written | yes: the unattended route replaces a person's plan approval with a review verdict, so it touches an approval gate; the issue records an owner decision of 2026-11-23 for that route only | At level none an Implement claim starts nothing (`implement_level_none`). Its review gate may depend on the plan review loop of #734 (not verified) | per issue |
+| 4 | WRK-06 (act key: start the plan review loop by hand) | [#734](https://github.com/IronbellyOrg/IronClaude/issues/734) | no | 1 | open with no design | no | No worker can run the plan review loop; #733 may depend on it (not verified) | per issue |
+| 5 | HND-06 (act key: trace a stuck claim across the three records) | no filed issue | no | 1 | no filed issue | no | A person reads `dispatch.json`, the adoption rows and the handoff record one by one. The gap is reported in the pull request and not filed | per incident |
+
+Under a readiness-only sort the first three would be WRK-05, CLM-07 and HND-01: the same three entries in a different order, with WRK-05 moving from third to first. Delivery order may differ from the rank where one entry depends on another. The `manual by design` rows are not in the order, because closing them needs a new ruling, not a build.
+
+Which of these do you want first, Clay?
@@ -370,1 +382,5 @@
-To be filled by the decisions task of this plan.
+A story answer is an answer the work order for this map carries. It is recorded here and in the pull request, and it is not on the issue. Nothing below was posted on #777 or #773.
+
+1. **Question 1, who owns the map.** Recorded answer, given on 2026-12-02 ([comment by Clay on #777](https://github.com/IronbellyOrg/IronClaude/issues/777#issuecomment-7361254599)): Ryan maps the whole chain, then Clay decides what to cut or consolidate; the pieces R38 names (cron plus one dispatcher, one standing coordinator per project, the start rule, a person's typed go) stay unless Clay rules again; the whole-chain review asked for in #773 is folded in.
+2. **Question 2, where the map lives.** Options: (a) a new file under `docs/designs/` next to `docs/designs/issue-watcher.md`; (b) a new section in `docs/designs/issue-watcher.md`; (c) another place Clay names. Story answer: (a), not confirmed on the issue. Reasons for (a): the wording of `issue-watcher.md` is pinned by `tests/docs/test_watcher_docs_wording.py` (refreshed by PR #1156 for #774), and the runbook `issue-watcher-setup.md` belongs to #823. If Clay chooses (b), the content moves into a new section of `issue-watcher.md` without touching the pinned phrases, and the ids, columns and glossary stay unchanged. This file's place is a working assumption until then. Ryan and Clay: does the map stay at `docs/designs/issue-watcher-chain-map.md`, or move into `docs/designs/issue-watcher.md`?
+3. **Question 3, when to review the map again.** Options: (a) after #773, #776, #770, #775 and #772 are built; (b) once, now; (c) another trigger Clay names. Story answer: (a), not confirmed on the issue. Position of the five as read on 2026-12-13: [#773](https://github.com/IronbellyOrg/IronClaude/issues/773) built and closed 2026-12-08; [#772](https://github.com/IronbellyOrg/IronClaude/issues/772) built and closed 2026-12-03; [#776](https://github.com/IronbellyOrg/IronClaude/issues/776) open; [#775](https://github.com/IronbellyOrg/IronClaude/issues/775) open; [#770](https://github.com/IronbellyOrg/IronClaude/issues/770) closed 2026-12-11 but partly built (the wake is #757, open). The trigger has not fired, and the list in the question is stale as written because two of its five are built; the option is not reworded. The map is published now, and the trigger depends on built scope, not on closed status alone. Ryan and Clay: review again after the five are built, once now, or on another trigger?
@@ -374,1 +390,17 @@
-To be filled by the decisions task of this plan.
+This map takes in the whole-chain review asked for in [#773](https://github.com/IronbellyOrg/IronClaude/issues/773).
+The coverage table and the label counts under `## Label counts and coverage` are that review: the map plus its gap list, not a separate audit.
+The heading is fixed so that the last criterion of #773 can point here.
+Issue #773 is closed, so nobody is told to edit or comment on it.
+
+Bounded search for an existing map, read on 2026-12-13. Commands: `gh search issues "<phrase>" --repo IronbellyOrg/IronClaude --limit 100`, `gh search prs "<phrase>" --repo IronbellyOrg/IronClaude --limit 100`, and `git grep -n -i -F -e "<phrase>" 258b94143 -- docs .dev/releases .dev/tasks`. No query reached the limit of 100.
+
+| Phrase | Issues (count: numbers) | Pull requests (count: numbers) | `git grep` at the stamp |
+|---|---|---|---|
+| "whole chain" | 5: #777 #773 #770 #761 #339 | 1: #1236 | 121 lines in 49 files (0 in `docs/`, 1 in `.dev/releases/`, 48 in `.dev/tasks/`) |
+| "filing to merge" | 2: #777 #1302 | 0: none | 16 lines in 8 files (0 in `docs/`, 1 in `.dev/releases/`, 7 in `.dev/tasks/`) |
+| "manual by gap" | 1: #777 | 0: none | 61 lines in 24 files (0 in `docs/`, 1 in `.dev/releases/`, 23 in `.dev/tasks/`) |
+| "map the whole" | 2: #777 #773 | 0: none | 55 lines in 25 files (0 in `docs/`, 1 in `.dev/releases/`, 24 in `.dev/tasks/`) |
+| "chain map" | 1: #773 | 0: none | 15 lines in 12 files (0 in `docs/`, 1 in `.dev/releases/`, 11 in `.dev/tasks/`) |
+| "moving pieces" | 3: #777 #761 #773 | 0: none | 85 lines in 45 files (0 in `docs/`, 1 in `.dev/releases/`, 44 in `.dev/tasks/`) |
+
+Result: no map found by these queries on 2026-12-13. The issue and pull request hits were judged by title and state: #777 is this issue, #773 asks for the review, #770 and #761 are a design and a gap review, #339 is an orchestrator request, #1302 is a contract follow-up and #1236 is a fix. The one tracked hit outside `.dev/tasks/` is `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`, a gap list. The `.dev/tasks/` hits are plan packages and ledgers of other work and were not opened. Not searched: review comments of pull requests, untracked files and other worktrees, other branches, and any text outside this repository. The claim that no whole-chain review exists stays UNVERIFIED, and the result does not prove its absence.
@@ -378,1 +410,10 @@
-To be filled by the decisions task of this plan.
+Each item shows both sides with their sources. Every one is not resolved here: no source document is edited and the map takes no side beyond the row it already holds.
+
+- **CF-1, ship gate.** Code: `src/superclaude/cli/issue_watch/launch.py:84` `GOVERNED_LEVELS_ALLOWED` holds `True`. Requirements file: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:113` `ship-gate flip` says it is `False` and that only Pipeline None launches; the status-pipelines design at `docs/designs/issue-watcher-status-pipelines.md:147` `Ship gate` gives launch.py line 48. CLM-03 follows the code. Not resolved here.
+- **CF-2, merge.** R38 (D), 2026-11-21: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64` `R38` says the coordinator never merges or closes on its own (the baseline; later dated orders narrow it). O5, 2026-12-02: `src/superclaude/core/WORKER-CONTRACT.md:322` `O5` lets the coordinator merge the owner's own pull requests; O4 at `:321` keeps merges "not ordered" with the owner, and the Post-merge finish duty at `:459` says it does not merge. MRG-05 and MRG-06 show both. Whether O5 is consistent with R38 (D) is an owner question. Not resolved here.
+- **CF-3, terminal release.** The text of #777 lists #771 as still open. #771 closed on 2026-12-05 (PR #1219); O9 at `src/superclaude/core/WORKER-CONTRACT.md:326` `O9` has `/sc:closeout` end the terminal in one case (PR #1307), and `docs/designs/issue-closeout-coordinator-route.md:144` `Not verified` says no live release was run. The `release-worker` verb (`src/superclaude/cli/issue_pipeline/cli.py:512` `release-worker`) is a different step: it releases a worker session from the launch-level guard (`src/superclaude/cli/issue_pipeline/release.py:1` `launch-level guard`). Not resolved here.
+- **CF-4, Status moves.** `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:105` `Project Status` keeps the Status as a gate a person controls; `docs/designs/issue-watcher-status-pipelines.md:199` `advance` and `:94` `not atomic` have the coordinator move it. CLM-04, WRK-08 to WRK-11 show a person's first move, `advance`, `complete` and the failed-move recovery. Not resolved here.
+- **CF-5, plan approval owner.** `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md:357` `Plan approval on every stage` maps gap 9 to #776; [#957](https://github.com/IronbellyOrg/IronClaude/issues/957) proposes approving the plan stage once. Both sit on WRK-02. Not resolved here.
+- **CF-6, question 3's issue list.** Question 3 names #773, #776, #770, #775 and #772; #773 and #772 are built and closed (FIL-02, CLM-06). The list is stale as written. Not resolved here.
+- **CF-7, line drift.** The text of #777 cites `launch.py` line 67 and `ALLOWED_STATUSES` line 321; at the stamp they are at `src/superclaude/cli/issue_watch/launch.py:84` `GOVERNED_LEVELS_ALLOWED` and `src/superclaude/cli/issue_watch/predicates.py:435` `ALLOWED_STATUSES` (accuracy-check comment on #777, [rows 5 and 6](https://github.com/IronbellyOrg/IronClaude/issues/777#issuecomment-7629100847)). The map cites by symbol and the line read at the stamp. Not resolved here.
+- **Found while mapping.** [#1078](https://github.com/IronbellyOrg/IronClaude/issues/1078) says a relay is refused as a Ruling, while `src/superclaude/core/WORKER-CONTRACT.md:60` `A person's confirmation` already counts it (X-02). #770 is closed although its live record has the cron-tick row Not met (`docs/designs/issue-watcher-live-test.md:157` `Cron tick`) and the result row Not observed (`:162` `Result`). That record lists seven rows (`:157` to `:163`). Not resolved here.
@@ -384,1 +425,12 @@
-To be filled by the decisions task of this plan.
+- **UNVERIFIED, whole-chain review.** No cross-search settled whether another whole-chain review exists; the bounded search above is all that was run. The map does not claim the chain was ever run end to end: the one full-chain live run recorded seven rows, five met, the cron tick not met and the result not observed.
+- **Labels rest partly on rulings.** `manual by design` follows a cited ruling, which can hide a gap where a ruling is old or thin. FIL-01 rests on the design of the create command, not on a recorded ruling; the ship gate (CLM-03) is `automatic` because the code holds `True`.
+- **Rows whose ruling is not in the repository: 0.** Every `manual by design` row cites a tracked file or a linked, dated issue comment. Rows published with only `issue` or `unchecked` evidence: 0.
+- **Automatic rows that rest on skill or contract text** carry a `design` token and no `code` token: CLM-08, CLM-09, CLM-10, HND-04, WRK-01, WRK-03, WRK-04, WRK-07, MRG-01, MRG-02, MRG-07, CLS-01, CLS-05, CLS-07, CLS-08. 15 of the 31 automatic rows; for the rows in that list that carry no `live` token no live run is recorded (CLM-08, CLM-09, CLM-10, WRK-01, WRK-03, WRK-04, MRG-01, MRG-02, MRG-07, CLS-01, CLS-05, CLS-07, CLS-08).
+- **No live run is recorded** for HND-05, MRG-01, MRG-07, CLS-04, CLS-05, CLS-08 and WRK-12, and one trial only for FIL-03 (a throw-away issue).
+- **The `live` rows.** The seven rows of the full-chain record map to row ids as follows: Cron tick to HND-01; Claim to CLM-01, CLM-07 and CLM-12; Listing to HND-02; Adoption to HND-03 (and the `steps-check` finding to CLM-06); Run worker to HND-04; Result to WRK-07; Complete to WRK-08. APR-03 carries `live` as a host fact only.
+- **Absence claims.** HND-06 (no verb joins the three records) and the statement that `implement.md` has no unattended mode were read, not searched for across the repository.
+- **Actor differs by level.** WRK-05 and WRK-06 are labelled for the person at level none; at other levels the launched agent starts them.
+- **The "short" figures are guidance.** The map is 441 lines and 54 rows against guidance of 350 lines and 25 to 40 rows; steps with two kinds of work were split, and the overrun is explained in the pull request, not by dropping rows.
+- **The order is crude.** Counting touches treats every act alike, though a per-issue touch and a per-host touch cost different amounts, and two authors could split rows differently.
+- **The map ages within days.** Issue and pull request states were read on 2026-12-13; the stamp is `258b94143`. It has no regression test of its own, so nothing stops citations drifting after merge; a later issue is free to add one.
+- **Completeness is not established.** A step nobody wrote down is not in the map. The `#1150 check` values are possible checks, not built modules.
@@ -389,0 +441,1 @@
+- 2026-12-13: first full version: 54 rows (FIL 3, APR 4, CLM 12, HND 6, WRK 12, MRG 7, CLS 8, X 2), with the registers, Filed proposal cells, `#1150 check` values, proposed order, open decisions, whole-chain section, conflicts and limits. Row ids are assigned once; none is retired or renamed.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/designs/issue-watcher-chain-map.md b/docs/designs/issue-watcher-chain-map.md
--- a/docs/designs/issue-watcher-chain-map.md
+++ b/docs/designs/issue-watcher-chain-map.md
(compact rendering of `git diff -U0`: a changed table row is shown as its id and only its changed cells; every other changed line is shown whole)
@@ -168,1 +168,1 @@
~ row MRG-04
-   Today: Before any push that would publish worker commits the person has not seen, the coordinator shows them and pushes only on the person's go. R38 (D) of 2026-11-21 asks for a person's typed go for every push and merge, and a clear yes in chat counts as that go. The Full Submit go (MRG-01) belongs to the launched agent's own run and does not extend to a coordinator push.
+   Today: Before any push of worker commits the person has not seen, the coordinator shows them and pushes only on the person's go. R38 (D) of 2026-11-21 asks for a person's typed go for every push and merge, and a clear yes in chat counts as that go. The Full Submit go (MRG-01) belongs to the launched agent's own run and does not extend to a coordinator push.
@@ -393,1 +393,1 @@
-#773 is closed, so nobody is told to edit or comment on it.
+Issue #773 is closed, so nobody is told to edit or comment on it.
@@ -428,1 +428,1 @@
-- **Rows that rest on skill or contract text** carry a `design` token and not a `code` token (CLM-08 to CLM-11, HND-03, HND-04, WRK-01, WRK-03, WRK-04, MRG-01, MRG-02, MRG-07, CLS-01, CLS-07); no live run of them is recorded.
+- **Automatic rows that rest on skill or contract text** carry a `design` token and no `code` token: CLM-08, CLM-09, CLM-10, HND-04, WRK-01, WRK-03, WRK-04, WRK-07, MRG-01, MRG-02, MRG-07, CLS-01, CLS-05, CLS-07, CLS-08. 15 of the 31 automatic rows; for the rows in that list that carry no `live` token no live run is recorded (CLM-08, CLM-09, CLM-10, WRK-01, WRK-03, WRK-04, MRG-01, MRG-02, MRG-07, CLS-01, CLS-05, CLS-07, CLS-08).
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T6.AC4 at=docs/designs/issue-watcher-chain-map.md:428 anchor=docs/designs/issue-watcher-chain-map.md:105 (CLM-11 evidence cell carries "code: `src/superclaude/cli/issue_pipeline/cli.py:1109`") and :120 (HND-03 carries "code: `src/superclaude/cli/issue_pipeline/cli.py:117`" and a live token) chk=amiss:n,false:y,harm:n,constraint:n family=limits-evidence-token-claim sev=blocking trigger=false-claim first=r1-1 origin=review fix=Edit `:428` so the list names only rows with a design token and no code token. Drop CLM-11 by changing "CLM-08 to CLM-11" to "CLM-08 to CLM-10", and drop HND-03. HND-04 has a design token and a live token with no code token, so keep it only if the sentence also allows a live token. [covers="the limits section counts the ... rows ... equals the number of such rows in the tables"]: The limits bullet "Rows that rest on skill or contract text carry a `design` token and not a `code` token (CLM-08 to CLM-11, HND-03, HND-04, ...)" is false against the map's own rows. CLM-11 and HND-03 carry `code:` tokens, and HND-03 also carries `live:`. A reader who checks the limits section against the tables will find the contradiction.
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
