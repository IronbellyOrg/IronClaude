b0499ed7878d94ee736de996de4d756555b5fe28
Review one task for spec compliance.

Task brief: ## Task 5: Write the registers and fill the Filed proposal cells

Depends on: Task 4

Read the state of each issue with `gh issue view <n> --repo IronbellyOrg/IronClaude --json state,closedAt,updatedAt` and the merged state of each built-since-filing pull request with `gh pr view <n> --repo IronbellyOrg/IronClaude --json state,mergedAt`. "Closed" is not "built": a built item needs a merged pull request and a symbol or file read at the stamp. Write `## Registers: built since filing and open proposals` with two registers (merged spec rules PB-4, PB-5, PB-3). The built register lists #772, #721, #773, #771, #774, #753 and the route floor with their merged pull requests and one sentence that the text of issue #777 as of 2026-12-03 listed the first five as planned. The open register lists #776, #770 (shown in both registers because it is partly built: the `pending-list` verb and contract duties are merged, the scheduled wake and a proven result path are not), #775, #957, #733, #734, #757, #900, #984, #985, #999, #1078, #722, #928 and #716, each with the link in the form `[#N](https://github.com/IronbellyOrg/IronClaude/issues/N)`, the state and date read, one clause of what it proposes taken from the issue text, and the row ids it sits beside. Read the open sub-issues of #716 and add them; if they cannot be read, write "#716 sub-issues not read". Add any open issue whose state differs from the 2026-12-11 list, with the date.

Fill the Filed proposal cell of every row in the form `[#N](url) (state, date): removes <row or person action>; leaves <what a person still does>` (merged spec section 9, PL-1 to PL-8), with at least the placement of the table in rule PL-2a: #957 and #776 beside the plan approval row (changes how or how many; the step stays), #733 and #734 beside the `/sc:implement` and plan review rows (unattended route only), #775 beside the claim approval row, #770 and #757 beside the wake, coordinator pickup, store and adoption rows, #984, #985 and #999 beside the stuck-claim row, #1078 beside the Ruling relay row, #722 and #928 beside the shared-login row and every row that rests on it, #900 beside the approvers row, and #716 beside the claim store and adoption rows as a baseline. No proposal cell describes removing a gate R38 keeps; where one would, it says "would need a new owner ruling against R38". Read the #1150 module list on the write day and fill the `#1150 check` column for every manual row as `could check: <module or kind of check> (reason)`, `could not decide: <reason>` or `unknown`; `n/a` on automatic rows. #727, #781 and #655 appear only in one out-of-scope line in the limits section and #823 only as the owner of `issue-watcher-setup.md`.

Covers: REQ-777004, REQ-777005

Acceptance criteria:
- Every issue named above appears in the file; each open one appears inside at least one table row's Filed proposal cell; every GitHub link starts with `https://github.com/IronbellyOrg/IronClaude/`, and the file has zero occurrences of `SuperClaude-Org`.
- Every issue in a Filed proposal cell was OPEN when read, and every item in the built register has a merged pull request, with the read date printed once in the registers header and once in the header block.
- The #733 cell says the removal is on the unattended `/sc:implement` route only, and the #957 and #776 cells say they reduce the number of approvals or change how they are given, not remove the step.
- Every `manual by design` or `manual by gap` row has a `#1150 check` value of one of the three forms above, and every automatic row has `n/a`.

AC ids (in source order):
- T5.AC1: Every issue named above appears in the file; each open one appears inside at least one table row's Filed proposal cell; every GitHub link starts with `https://github.com/IronbellyOrg/IronClaude/`, and the file has zero occurrences of `SuperClaude-Org`.
- T5.AC2: Every issue in a Filed proposal cell was OPEN when read, and every item in the built register has a merged pull request, with the read date printed once in the registers header and once in the header block.
- T5.AC3: The #733 cell says the removal is on the unattended `/sc:implement` route only, and the #957 and #776 cells say they reduce the number of approvals or change how they are given, not remove the step.
- T5.AC4: Every `manual by design` or `manual by gap` row has a `#1150 check` value of one of the three forms above, and every automatic row has `n/a`.
Global constraints: ## Constraints

- Documentation only: change no code, test, gate or behaviour. The only repository file this plan adds outside the plan package is `docs/designs/issue-watcher-chain-map.md`. Do not edit `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher-zero-setup-coder-handoff.md`, `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md`, `docs/user-guide/commands.md` or `src/superclaude/core/HOW-WE-WORK.md` (all pinned by docs tests or owned by other issues).
- The map keeps the merged R38 design and the approval gates (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, row R38 and the section "Gates that stay manual"). It never describes removing a gate R38 keeps.
- Read every cited file with `git show <stamp>:<path>` at one recorded full SHA, never a branch name. The committed map contains no `/home/` path, no `.dev/issues/` path, no sync-mirror path, no story decision number and no link to any repository other than `IronbellyOrg/IronClaude`.
- Every `gh` call names `--repo IronbellyOrg/IronClaude`. Post nothing on any issue, close nothing, file no issue, pass no Orca link flag, and never touch the public upstream parent repository.
- The rule ids (ST-, LB-, IN-, PB-, PL-, EV-, PR-, OD-, G7-, CF-) quoted in `./source.md` refer to `.dev/brainstorms/20261211-173532-watcher-coordinator-chain-map/merged-requirements.md`. Read the section a task names there before applying a rule.
- Do not stage or commit anything under `.claude/` or `.dev/issues/`.
Start sha: b0499ed7878d94ee736de996de4d756555b5fe28
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-chain-map.md b/docs/designs/issue-watcher-chain-map.md
--- a/docs/designs/issue-watcher-chain-map.md
+++ b/docs/designs/issue-watcher-chain-map.md
(compact rendering of `git diff -U0`: a changed table row is shown as its id and only its changed cells; every other changed line is shown whole)
@@ -5,1 +5,1 @@
-- **Status:** written 2026-12-12 from `origin/integration` at `258b94143431ae099a97ab6131aa32bd3b0b9f8f` (the stamp); issue and pull request states read on 2026-12-12 and re-read before the pull request opens.
+- **Status:** written 2026-12-12 from `origin/integration` at `258b94143431ae099a97ab6131aa32bd3b0b9f8f` (the stamp); issue and pull request states read on 2026-12-13 and re-read on the day the pull request opens.
@@ -66,3 +66,3 @@
~ row FIL-01
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: what to file and in what words is the person's choice
~ row FIL-02
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: consent to the four setup writes
~ row FIL-03
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
@@ -80,4 +80,4 @@
~ row APR-01
-   Filed proposal: PENDING-T5
+   Filed proposal: [#776](https://github.com/IronbellyOrg/IronClaude/issues/776) (open, 2026-12-13): changes how the two approvals are given (one skill for claim and plan); the step stays. [#775](https://github.com/IronbellyOrg/IronClaude/issues/775) (open, 2026-12-13): would remove a person's repeat approval after a later comment, if the owner softens the rule; leaves the first approval. shared login (#722, #928): [#722](https://github.com/IronbellyOrg/IronClaude/issues/722) (open, 2026-12-13) and [#928](https://github.com/IronbellyOrg/IronClaude/issues/928) (open, 2026-12-13) would change how the owner's acts are told apart from the AI helpers'; changes how; the step stays.
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: consent (the approval itself)
~ row APR-02
-   Filed proposal: PENDING-T5
+   Filed proposal: [#900](https://github.com/IronbellyOrg/IronClaude/issues/900) (open, 2026-12-13): removes the hand-edited local approvers file (code merged by PRs #1212 and #1255; the live cycle, the migration and the Coder rollout remain); leaves the owner's reviewed change to the list.
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: who may approve is the owner's decision
~ row APR-03
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: switching the rule on for a host is the owner's decision
~ row APR-04
-   Filed proposal: PENDING-T5
+   Filed proposal: shared login (#722, #928): [#722](https://github.com/IronbellyOrg/IronClaude/issues/722) (open, 2026-12-13) and [#928](https://github.com/IronbellyOrg/IronClaude/issues/928) (open, 2026-12-13) would change how the owner's acts are told apart from the AI helpers'; changes how; the step stays; leaves the owner's grant row for each issue.
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: consent (the owner's grant for one issue)
@@ -95,12 +95,12 @@
~ row CLM-01
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row CLM-02
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row CLM-03
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row CLM-04
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: which Status to move to is the person's choice
~ row CLM-05
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row CLM-06
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row CLM-07
-   Filed proposal: PENDING-T5
+   Filed proposal: [#999](https://github.com/IronbellyOrg/IronClaude/issues/999) (open, 2026-12-13): removes the `launch_unknown` left by a claim that stopped on a blocker; leaves a person settling any other unknown launch. [#985](https://github.com/IronbellyOrg/IronClaude/issues/985) (open, 2026-12-13): removes the hand-settling of a handoff the watcher did not make; leaves the person's choice to claim again. [#984](https://github.com/IronbellyOrg/IronClaude/issues/984) (open, 2026-12-13): removes the refusal of a new attempt after a settled handoff; leaves the person's choice to start one.
-   #1150 check: PENDING-T5
+   #1150 check: unknown
~ row CLM-08
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row CLM-09
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row CLM-10
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row CLM-11
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row CLM-12
-   Filed proposal: PENDING-T5
+   Filed proposal: [#716](https://github.com/IronbellyOrg/IronClaude/issues/716) (open, 2026-12-13): baseline kept by #716 (the existing claim and store path); its open sub-issues are #786 and #930, which touch other rows; removes nothing here; leaves the claim and store path as it is.
@@ -118,6 +118,6 @@
~ row HND-01
-   Filed proposal: PENDING-T5
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): removes the hand-started wake of the coordinator and the fixed 10-minute prompt that finds nothing; leaves the coordinator's work at the wake and the decisions it surfaces. The label stays `manual by gap` until a scheduled wake is built. The full-chain live record names this wake as its one unmet row.
-   #1150 check: PENDING-T5
+   #1150 check: unknown
~ row HND-02
-   Filed proposal: PENDING-T5
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
~ row HND-03
-   Filed proposal: PENDING-T5
+   Filed proposal: [#716](https://github.com/IronbellyOrg/IronClaude/issues/716) (open, 2026-12-13): baseline kept by #716 (the existing adoption and store path); open sub-issues only. [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): wake (see HND-01).
~ row HND-04
-   Filed proposal: PENDING-T5
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
~ row HND-05
-   Filed proposal: PENDING-T5
+   Filed proposal: [#985](https://github.com/IronbellyOrg/IronClaude/issues/985) (open, 2026-12-13): removes a handoff the watcher did not make that nobody can settle; leaves the person's choice to claim again. [#984](https://github.com/IronbellyOrg/IronClaude/issues/984) (open, 2026-12-13): changes the adoption key to one per attempt so a new attempt after a settled handoff is not refused; leaves the person's decision to start it.
~ row HND-06
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
-   #1150 check: PENDING-T5
+   #1150 check: unknown
@@ -138,12 +138,12 @@
~ row WRK-01
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row WRK-02
-   Filed proposal: PENDING-T5
+   Filed proposal: [#957](https://github.com/IronbellyOrg/IronClaude/issues/957) (open, 2026-12-13): reduces the number of plan approvals (approve the plan stage once, bind the final hash at the implement boundary); the step stays. [#776](https://github.com/IronbellyOrg/IronClaude/issues/776) (open, 2026-12-13): changes how the approval is given; the step stays. shared login (#722, #928): [#722](https://github.com/IronbellyOrg/IronClaude/issues/722) (open, 2026-12-13) and [#928](https://github.com/IronbellyOrg/IronClaude/issues/928) (open, 2026-12-13) would change how the owner's acts are told apart from the AI helpers'; changes how; the step stays.
-   #1150 check: PENDING-T5
+   #1150 check: could check: publication gate module, the plan package's review verdict and open blockers before the ask (a deterministic file read; the approval itself stays the person's)
~ row WRK-03
-   Filed proposal: PENDING-T5
+   Filed proposal: [#957](https://github.com/IronbellyOrg/IronClaude/issues/957) (open, 2026-12-13): the coordinator binds the final plan hash just before `/sc:implement`; changes how many approvals; the step stays. [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): wake (see HND-01).
~ row WRK-04
-   Filed proposal: PENDING-T5
+   Filed proposal: [#957](https://github.com/IronbellyOrg/IronClaude/issues/957) (open, 2026-12-13): binds the final plan hash just before `/sc:implement`; changes how many approvals; the step stays. [#733](https://github.com/IronbellyOrg/IronClaude/issues/733) (open, 2026-12-13): removes a person's plan approval on the unattended `/sc:implement` route only, where a review verdict with no blockers gates the build; leaves the interactive route, the claim approval, the grants and every push and merge. [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): wake (see HND-01).
~ row WRK-05
-   Filed proposal: PENDING-T5
+   Filed proposal: [#733](https://github.com/IronbellyOrg/IronClaude/issues/733) (open, 2026-12-13): removes a person starting `/sc:implement` by hand, on the unattended route only; leaves the interactive route.
-   #1150 check: PENDING-T5
+   #1150 check: unknown
~ row WRK-06
-   Filed proposal: PENDING-T5
+   Filed proposal: [#734](https://github.com/IronbellyOrg/IronClaude/issues/734) (open, 2026-12-13): removes a person starting the plan review loop by hand, on the unattended route only; leaves the interactive route.
-   #1150 check: PENDING-T5
+   #1150 check: unknown
~ row WRK-07
-   Filed proposal: PENDING-T5
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
~ row WRK-08
-   Filed proposal: PENDING-T5
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
~ row WRK-09
-   Filed proposal: PENDING-T5
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
~ row WRK-10
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: which stage to ask for is the person's choice
~ row WRK-11
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
-   #1150 check: PENDING-T5
+   #1150 check: unknown
~ row WRK-12
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
@@ -165,7 +165,7 @@
~ row MRG-01
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row MRG-02
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row MRG-03
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
-   #1150 check: PENDING-T5
+   #1150 check: could check: publication gate module, the refs being pushed and any plan package marked FAIL (the push of a failed plan is denied before the owner's approval counts)
~ row MRG-04
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
-   #1150 check: PENDING-T5
+   #1150 check: could check: publication gate module, a push of a plan package marked FAIL before the go is asked (the go itself stays the person's)
~ row MRG-05
-   Filed proposal: PENDING-T5
+   Filed proposal: shared login (#722, #928): [#722](https://github.com/IronbellyOrg/IronClaude/issues/722) (open, 2026-12-13) and [#928](https://github.com/IronbellyOrg/IronClaude/issues/928) (open, 2026-12-13) would change how the owner's acts are told apart from the AI helpers'; changes how; the step stays; leaves the owner's merge of every other pull request. Any proposal that removed the owner's merge would need a new owner ruling against R38 (D).
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: merge consent
~ row MRG-06
-   Filed proposal: PENDING-T5
+   Filed proposal: shared login (#722, #928): [#722](https://github.com/IronbellyOrg/IronClaude/issues/722) (open, 2026-12-13) and [#928](https://github.com/IronbellyOrg/IronClaude/issues/928) (open, 2026-12-13) would change how the owner's acts are told apart from the AI helpers'; changes how; the step stays; leaves the owner's merge. Any proposal that removed it would need a new owner ruling against R38 (D).
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: merge consent
~ row MRG-07
-   Filed proposal: PENDING-T5
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
@@ -185,8 +185,8 @@
~ row CLS-01
-   Filed proposal: PENDING-T5
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
~ row CLS-02
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: consent to start closeout
~ row CLS-03
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row CLS-04
-   Filed proposal: PENDING-T5
+   Filed proposal: [#1209](https://github.com/IronbellyOrg/IronClaude/issues/1209) (open, 2026-12-13): the closeout side is merged (PR #1307); what remains is its two live checks; removes nothing until they are recorded, so the label does not change.
~ row CLS-05
-   Filed proposal: PENDING-T5
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
~ row CLS-06
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: destructive cleanup is never settled by a module (a destructive-scope module could check the target path)
~ row CLS-07
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
~ row CLS-08
-   Filed proposal: PENDING-T5
+   Filed proposal: none filed
@@ -206,2 +206,2 @@
~ row X-01
-   Filed proposal: PENDING-T5
+   Filed proposal: shared login (#722, #928): [#722](https://github.com/IronbellyOrg/IronClaude/issues/722) (open, 2026-12-13): removes the shared login so that who approved can be told; leaves the owner's approvals and typed go. [#928](https://github.com/IronbellyOrg/IronClaude/issues/928) (open, 2026-12-13): an agent-only workspace with its own login (a design and risk assessment first); leaves the owner's login for the owner's acts.
-   #1150 check: PENDING-T5
+   #1150 check: could not decide: which login the owner accepts is the owner's decision
~ row X-02
-   Filed proposal: PENDING-T5
+   Filed proposal: [#1078](https://github.com/IronbellyOrg/IronClaude/issues/1078) (open, 2026-12-13): removes the owner typing the words into the worker's terminal when a relay quotes them; the text is merged (PRs #1227, #1318), so what remains is proof that a worker records a Ruling from a relay; leaves the person's confirmation.
-   #1150 check: PENDING-T5
+   #1150 check: could check: protocol conformance module, that a recorded Ruling line carries the quoted words, the scope and the date (the confirmation itself stays the person's)
@@ -324,1 +324,39 @@
-To be filled by the registers task of this plan.
+Issue and pull request states in this section were read on 2026-12-13 (UTC) with `gh issue view` and `gh pr view` against `IronbellyOrg/IronClaude`. "Closed" is not "built": a built item needs a merged pull request and a symbol read at the stamp.
+
+**Built since filing.** The text of #777, last edited on 2026-12-03, lists #773, #770, #772 and #771 among the suggestions it calls still open (#771 as partly merged, #772 as not built yet) and asks the map to say that #774 is open; it does not name #721, whose claim estimator appears in it only as pull request #982. All six issues are closed here and have the merged pull requests below.
+
+| Issue | Closed | Merged pull requests | Read at the stamp | Rows |
+|---|---|---|---|---|
+| [#772](https://github.com/IronbellyOrg/IronClaude/issues/772) stage flow and the stage-claim check | 2026-12-03 | #1059 (2026-12-02, design), #1130 (2026-12-03) | `src/superclaude/cli/issue_pipeline/cli.py:302` `steps-check` | CLM-06 |
+| [#721](https://github.com/IronbellyOrg/IronClaude/issues/721) evidence-based claim estimate | 2026-12-04 | #982 (2026-12-01), #1181 and #1216 (2026-12-04) | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:70` `Step 4b` | CLM-10 |
+| [#773](https://github.com/IronbellyOrg/IronClaude/issues/773) `/sc:issue --prepare` | 2026-12-08 | #1203 (2026-12-04), #1236 (2026-12-08) | `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:865` `prepare` | FIL-02, FIL-03 |
+| [#771](https://github.com/IronbellyOrg/IronClaude/issues/771) closeout, unfinished work, cleanup, terminal release | 2026-12-05 | #1012 (2026-12-01), #1125 (2026-12-03), #1219 (2026-12-05); closeout side #1307 (2026-12-11, under #1209) | `src/superclaude/core/WORKER-CONTRACT.md:464` `Terminal settlement` | CLS-01 to CLS-08 |
+| [#774](https://github.com/IronbellyOrg/IronClaude/issues/774) watcher and coordinator docs refresh | 2026-12-08 | #1156 (2026-12-03), #1241 (2026-12-08) | `tests/docs/test_watcher_docs_wording.py` (a wording pin test; docs only) | not a step |
+| [#753](https://github.com/IronbellyOrg/IronClaude/issues/753) maintainers and admins as approvers | 2026-12-08 | #1167 (2026-12-03), #1231 and #1240 (2026-12-08) | `src/superclaude/cli/issue_watch/cycle.py:131` `approver_roles` | APR-02, APR-03 |
+| route floor (issue 1083, not a separate register issue) | n/a | #1107 (2026-12-03), #1199 (2026-12-04) | `src/superclaude/cli/issue_pipeline/cli.py:1109` `route-floor` | CLM-11 |
+| [#770](https://github.com/IronbellyOrg/IronClaude/issues/770) coordinator pickup (built part only) | 2026-12-11 | #1204 (2026-12-04), #1242 (2026-12-08) | `src/superclaude/cli/issue_pipeline/cli.py:1025` `pending-list`; `src/superclaude/core/WORKER-CONTRACT.md:468` `Wake order` | HND-02 to HND-04 |
+
+**Open proposals.** #770 is in both registers because it is partly built: the `pending-list` verb and the wake-order duties are merged, while the scheduled wake and an observed result path are not. It was closed on 2026-12-11 by a comment that gives the scheduled wake to #757, so it carries no proposal cell. #716 has 28 sub-issues, 26 closed; the open ones are #786 and #930.
+
+| Issue | State | What it proposes | Rows |
+|---|---|---|---|
+| [#776](https://github.com/IronbellyOrg/IronClaude/issues/776) | open, updated 2026-12-02 | a skill for the two human approvals (claim and plan), and what Research, Spec and Debug workers do at plan approval | APR-01, WRK-02 |
+| [#775](https://github.com/IronbellyOrg/IronClaude/issues/775) | open, updated 2026-12-02 | a comment on an approved issue should not silently cancel the approval | APR-01 |
+| [#957](https://github.com/IronbellyOrg/IronClaude/issues/957) | open, updated 2026-12-02 | approve the whole plan stage once and bind the final plan hash at the implement boundary | WRK-02, WRK-03, WRK-04 |
+| [#733](https://github.com/IronbellyOrg/IronClaude/issues/733) | open, updated 2026-12-07 | an unattended mode for `/sc:implement` | WRK-04, WRK-05 |
+| [#734](https://github.com/IronbellyOrg/IronClaude/issues/734) | open, updated 2026-12-02 | an unattended mode for the plan review loop (`/sc:spec-panel-stoprule`) | WRK-06 |
+| [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) | open, updated 2026-12-05 | run the coordinator sweep outside the session and wake it only on change | HND-01 to HND-04, WRK-03, WRK-04, WRK-07 to WRK-09, MRG-07, CLS-01, CLS-05 |
+| [#900](https://github.com/IronbellyOrg/IronClaude/issues/900) | open, updated 2026-12-09 | read each project's approvers list from a protected file in the IronClaude repo; code merged (PRs #1212, #1255), live cycle, migration and Coder rollout remain | APR-02 |
+| [#984](https://github.com/IronbellyOrg/IronClaude/issues/984) | open, updated 2026-12-02 | one adoption key per attempt | CLM-07, HND-05 |
+| [#985](https://github.com/IronbellyOrg/IronClaude/issues/985) | open, updated 2026-12-02 | a handoff the watcher did not make should not block a later claim | CLM-07, HND-05 |
+| [#999](https://github.com/IronbellyOrg/IronClaude/issues/999) | open, updated 2026-12-02 | a claim that stops on a blocker should not stay `launch_unknown` | CLM-07 |
+| [#1078](https://github.com/IronbellyOrg/IronClaude/issues/1078) | open, updated 2026-12-12 | count a coordinator's relay of the owner's words as a Ruling; text merged (PRs #1227, #1318), live proof remains | X-02 |
+| [#722](https://github.com/IronbellyOrg/IronClaude/issues/722) | open, updated 2026-12-02 | tell the owner's acts from the AI helpers' on one GitHub login | X-01, APR-01, APR-04, WRK-02, MRG-05, MRG-06 |
+| [#928](https://github.com/IronbellyOrg/IronClaude/issues/928) | open, updated 2026-11-27 | an agent-only workspace with its own GitHub login (design first) | X-01, APR-01, APR-04, WRK-02, MRG-05, MRG-06 |
+| [#770](https://github.com/IronbellyOrg/IronClaude/issues/770) | closed 2026-12-11, partly built | the watcher hands each claim to the coordinator and results come back; the `pending-list` verb and the wake-order duties are merged (PRs #1204, #1242), the scheduled wake (#757) and an observed result path remain | HND-01 to HND-04, WRK-07 |
+| [#716](https://github.com/IronbellyOrg/IronClaude/issues/716) | open, updated 2026-12-10 | the coordinator group of the features of issue 655; the claim and store path stays the baseline | CLM-12, HND-03 |
+| [#1209](https://github.com/IronbellyOrg/IronClaude/issues/1209) | open, updated 2026-12-12 | `/sc:closeout` ends the finished worker's terminal; merged in PR #1307, its two live checks remain | CLS-04 |
+
+**State changes since the list of 2026-12-11.** #770 was closed on 2026-12-11. #1209 is new to the list: its closeout side merged on 2026-12-11 and it is open for its two live checks. #1078 stays open although its text change merged on 2026-12-08 and 2026-12-12. #1150 (open, updated 2026-12-07) is a study of mechanical checks; it holds no proposal for a row.
+
+**`#1150 check` column.** The values come from #1150 as read on 2026-12-13: its pilot names three possible modules, protocol conformance (`/sc:troubleshoot` required agents), a publication gate (the plan gate of #1147) and a destructive-scope check (the IronOrca worktree deletion). None is built. A value is a possible check, never a claim that a module exists.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/designs/issue-watcher-chain-map.md b/docs/designs/issue-watcher-chain-map.md
--- a/docs/designs/issue-watcher-chain-map.md
+++ b/docs/designs/issue-watcher-chain-map.md
(compact rendering of `git diff -U0`: a changed table row is shown as its id and only its changed cells; every other changed line is shown whole)
@@ -106,1 +106,1 @@
~ row CLM-12
-   Filed proposal: [#716](https://github.com/IronbellyOrg/IronClaude/issues/716) (open, 2026-12-13): baseline kept by #716 (the existing claim and store path); its open sub-issues are #786 and #930, which touch other rows; removes nothing here.
+   Filed proposal: [#716](https://github.com/IronbellyOrg/IronClaude/issues/716) (open, 2026-12-13): baseline kept by #716 (the existing claim and store path); its open sub-issues are #786 and #930, which touch other rows; removes nothing here; leaves the claim and store path as it is.
@@ -119,1 +119,1 @@
~ row HND-02
-   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
@@ -121,1 +121,1 @@
~ row HND-04
-   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
@@ -144,3 +144,3 @@
~ row WRK-07
-   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
~ row WRK-08
-   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
~ row WRK-09
-   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
@@ -171,1 +171,1 @@
~ row MRG-07
-   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
@@ -185,1 +185,1 @@
~ row CLS-01
-   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
@@ -189,1 +189,1 @@
~ row CLS-05
-   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else
+   Filed proposal: [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) (open, 2026-12-13): this row waits for the coordinator's wake (see HND-01); removes nothing else; leaves the steps of this row as labelled
@@ -326,1 +326,1 @@
-**Built since filing.** The text of #777 lists #772 as not built yet and #771 as partly merged and open, and names #773 as open; they are built and closed here. #721 and #774 are named in it only as related.
+**Built since filing.** The text of #777, last edited on 2026-12-03, lists #773, #770, #772 and #771 among the suggestions it calls still open (#771 as partly merged, #772 as not built yet) and asks the map to say that #774 is open; it does not name #721, whose claim estimator appears in it only as pull request #982. All six issues are closed here and have the merged pull requests below.
@@ -356,0 +356,1 @@
+| [#770](https://github.com/IronbellyOrg/IronClaude/issues/770) | closed 2026-12-11, partly built | the watcher hands each claim to the coordinator and results come back; the `pending-list` verb and the wake-order duties are merged (PRs #1204, #1242), the scheduled wake (#757) and an observed result path remain | HND-01 to HND-04, WRK-07 |
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=docs/designs/issue-watcher-chain-map.md:339 anchor=docs/designs/issue-watcher-chain-map.md:339 chk=n,y,n,n family=register-770 sev=blocking trigger=false-claim first=r1-1 origin=review fix=Add a #770 row to the open-register table at lines 341-356. Give it the link, the state (closed 2026-12-11, partly built), one clause on the scheduled wake and observed result path that remain, and the rows HND-02 to HND-04. Or reword line 339 so it does not claim #770 is in both registers. [covers="The open register lists ... #770 (shown in both registers because it is partly built"]: Line 339 says "#770 is in both registers", but the open table has no #770 row, only the built table at line 337 does. The brief asks for #770 in both registers.
F1.2 ac=scope at=docs/designs/issue-watcher-chain-map.md:326 anchor="one sentence that the text of issue #777 as of 2026-12-03 listed the first five as planned" chk=n,n,n,y family=built-sentence sev=blocking trigger=quoted-constraint-breach first=r1-1 origin=review fix=Rewrite the sentence to say the text of #777 as of 2026-12-03 listed #772, #721, #773, #771 and #774 as planned. Drop "#721 ... named in it only as related", because #721 does not appear in the current issue text I fetched (updated 2026-12-11). [covers="one sentence that the text of issue #777 as of 2026-12-03 listed the first five as planned"]: The delivered sentence carries no 2026-12-03 date and does not say the five were listed as planned. It also says #721 is named in the issue text as related, but the fetched text has no mention of #721. I could not confirm the 2026-12-03 version of the text.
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
