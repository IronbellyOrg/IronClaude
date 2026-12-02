---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-implementIssue10-20261202-105626
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# RP-14 closeout record for issue 549's transition items (issue 1011)

Source: ./source.md
Goal: One evidence-only file, `.dev/research/review-panel-unify/rp-14-closeout-record.md`, records AC4's final research-commit check, AC5, AC6 and AC8 of issue 549 under the owner's cards D9-a and D11-a, lists the worktrees and branches from read-only commands, runs the G-A baseline gate, and says plainly which items wait for pull requests that are not merged yet.

## Constraints

- The record is the only product file this plan adds or changes. It is new on integration and should stay near 150 changed lines.
- Evidence commands are read-only: `orca worktree list`, `git branch -a`, `git log`, `git ls-tree`, `gh pr view` and `gh issue view` (each `gh` call passes `--repo IronbellyOrg/IronClaude`). Delete no worktree and no branch. The coordinator already archived and removed issue-549-rpanel, issue-997, issue-695 and issue-998 on 2026-12-02 on the owner's typed instruction; the record states that as completed cleanup.
- Post nothing on any issue. Never touch issues 550, 877, 733, 734 or 890. No Orca `--issue` or `--pr` flags.
- Do not edit `src/superclaude/`, the tier file, panel templates, reflect contract fields, Wave 4R code, `tests/cli/reflect/test_verdict_mapping.py` expectations, or evidence from pull requests 873, 886 and 940. Do not edit the RP-1 record; cite it.
- Where an item depends on an open chain pull request (1075, 1074, 1073, 1072, 1071, 1070, 1068, 1067, 1064), the record writes "waiting for pull request N" and never claims that work as merged or implemented.
- No secrets, tokens or personal data in the record or in the artifacts.

## Phase 1: Capture current evidence

Goal: fix the facts the record states to one integration commit and one moment in time.
Inputs: the live repository, GitHub and Orca state.
Outputs: ./artifacts/t1-evidence.md.
Checkpoint: the evidence file exists and names the integration commit it was taken at.

## Task 1: Capture the read-only evidence file

Run `git fetch origin`, then write ./artifacts/t1-evidence.md holding, each under its own heading with the exact command and its output: the output of `git rev-parse origin/integration`; `git log --oneline origin/integration..origin/ironbelly/shadow-runs`; `gh issue view 549 --repo IronbellyOrg/IronClaude --json state,closedAt`; `gh issue view 1010 --repo IronbellyOrg/IronClaude --json state`; `gh pr view N --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName` for N in 1075, 1074, 1073, 1072, 1071, 1070, 1068, 1067, 1064, 953 and 951; `orca worktree list`; `git branch -a`; `git ls-tree -r --name-only origin/integration -- .dev/research/review-panel-unify`; and a listing of `.dev/archive/worktree-leftovers-20261202/` inside the Coordinator worktree (find that worktree's path in the `orca worktree list` output). Take the card answers from issue 992 with `gh issue view 992 --repo IronbellyOrg/IronClaude --json body,comments` and copy into the file only the owner's D9 and D11 answer lines with their date and words ("D9-A Close it now" and "D11-A"; settled rows S10 and S13). Leave out tokens and personal data.

Acceptance criteria:
- ./artifacts/t1-evidence.md exists, is non-empty and states the integration commit hash and a UTC timestamp at the top.
- The shadow-runs range output is present and its hash count is stated; if it differs from the 13 hashes 9874d63fb through 8994079e8, the file says which hashes are new or gone.
- The four removed worktrees (issue-549-rpanel, issue-997, issue-695, issue-998) are shown absent from the `orca worktree list` output, or the file says which one is still listed.
- Each of the eleven pull requests has its state shown, so later tasks can write "waiting for pull request N" from fact.
- No worktree or branch was changed by the capture: after `git fetch origin`, `git branch -a` and `orca worktree list` are taken once at the start and once at the end of Task 1. The file lists every command run, none a delete, move or worktree command, and explains any difference between the two snapshots (a remote ref moved by another session is explained, not failed).

## Phase 2: Record the four transition items

Goal: the record carries AC4, AC5, AC6 and AC8, each with the owner answer it rests on.
Inputs: ./artifacts/t1-evidence.md and the RP-1 record `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` (section 4 holds the commit fates).
Outputs: the first three sections of `.dev/research/review-panel-unify/rp-14-closeout-record.md`.
Checkpoint: AC4, AC5, AC8 and AC6 each appear once, in a table row and a short section.

## Task 2: Create the record with the transition table and the AC4 and Gate C section

Depends on: Task 1

Create `.dev/research/review-panel-unify/rp-14-closeout-record.md` (new file). Start with a header giving the issue (1011, RP-14), the integration commit hash and date from ./artifacts/t1-evidence.md, and one plain sentence saying this is an evidence record that changes no code. Add a four-row table (AC4, AC5, AC6, AC8) with the columns item, what the item asked, status today, and the card answer or evidence it relies on. Then write the section "AC4 and Gate C": Gate C is RP-14's closeout checklist (not RP-4's Gate P), it accepts a written reason for each commit instead of an empty log, and the `git log` range from ./artifacts/t1-evidence.md is the list to account for (13 hashes, 9874d63fb through 8994079e8, when Task 1 finds no change; if the captured range differs, use the captured hashes and say which are new or gone; if it is empty, say so, which meets Gate C). List every captured hash in a table, each with the reason read from section 4 of `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` (landed under another hash, with the #581 or #582 evidence it names). Read that section before copying a reason, and cite RP-1 by path; do not rewrite it. State that deleting the shadow-runs branch is a separate owner decision and is not done here.

Acceptance criteria:
- `test -s .dev/research/review-panel-unify/rp-14-closeout-record.md` succeeds.
- The record names the integration commit hash and quotes the Gate C wording from the issue ("empty, or each listed commit has a written reason").
- Exactly the hashes of the range captured in ./artifacts/t1-evidence.md appear in the AC4 table (13 in the historical comparison; an empty captured range needs no rows and satisfies Gate C), each with a non-empty reason that matches RP-1 section 4; any hash that RP-1 does not cover is flagged in the record as an open discrepancy, not invented.
- `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` is unchanged (`git diff --name-only` does not list it).

## Task 3: Add the AC5 and AC8 section under cards D9-a and D11-a

Depends on: Task 2

Append to `.dev/research/review-panel-unify/rp-14-closeout-record.md` the section "AC5 and AC8". Quote the owner's D11 answer with date and words: 2026-12-02, "D11-A", meaning branches follow the repo rule `<login>/issue-<N>`, there is no standing unification worktree, and RP-14 records these words as replacing #549 AC5 and AC8 (issue 992 settled row S13). Quote the owner's D9 answer: 2026-12-02, "D9-A Close it now", issue 549 closed the same day (settled row S10), with the closing comment URL https://github.com/IronbellyOrg/IronClaude/issues/549#issuecomment-7332238768 and the state read in ./artifacts/t1-evidence.md. Say that AC5 and AC8 are replaced rather than met, that no standing unification worktree was created, and that issue 549 needs no second close. State that issue 549's older comments describing it as open are history, not the current rule.

Acceptance criteria:
- The section quotes "D11-A" and "D9-A Close it now" with the date 2026-12-02 and names settled rows S13 and S10 of issue 992.
- The section states issue 549 is CLOSED, matching the `gh issue view 549` output in ./artifacts/t1-evidence.md.
- The section contains no instruction to create a standing worktree and does not post or promise a post on any issue.

## Task 4: Add the AC6 section with the completed cleanup and the current inventories

Depends on: Task 3

Append to `.dev/research/review-panel-unify/rp-14-closeout-record.md` the section "AC6". State, as completed cleanup done by the coordinator on 2026-12-02 on the owner's typed instruction, that the worktrees issue-549-rpanel, issue-997, issue-695 and issue-998 were archived and removed, with the archive folder `.dev/archive/worktree-leftovers-20261202/` (in the Coordinator worktree) and the archive subfolders seen in ./artifacts/t1-evidence.md. Paste the `orca worktree list` output and the `git branch -a` output from ./artifacts/t1-evidence.md in two fenced blocks, after checking them for secrets and personal data. Say that the surviving branch refs (local and remote shadow-runs, remote issue-997 and issue-998) are not permission to delete them and that no branch or worktree is deleted by this record. Say that the removals do not prove that unfinished programme work is complete, and that the shared repository shows unrelated worktree changes, so the inventory is a snapshot at the stated time.

Acceptance criteria:
- The section lists all four removed worktree names and shows them absent from the pasted `orca worktree list` block (or flags any still listed).
- Both inventory blocks are present, carry the capture timestamp, and contain no token, key or personal address.
- The section says "no deletion" in plain words and names the branch refs that still exist, as seen in the pasted `git branch -a` block.

## Phase 3: State what is not merged yet

Goal: a reader cannot mistake plans or branch-only records for integrated work.
Inputs: the pull request states in ./artifacts/t1-evidence.md.
Outputs: the "Waiting for pull requests" section of the record.
Checkpoint: every open chain pull request is named once with what it carries.

## Task 5: Add the waiting-for-pull-requests section

Depends on: Task 4

Append to `.dev/research/review-panel-unify/rp-14-closeout-record.md` the section "Waiting for pull requests". Make a table with one row per pull request, using the state read in ./artifacts/t1-evidence.md: 1075 (issue 1010, RP-13 none-proven retest record), 1074 (1009, RP-12 cross-caller plan package), 1073 (1007, RP-10 opt-in panel-engine plan package), 1072 (1006, RP-9 telemetry plan package), 1071 (1004, RP-7 stoprule-verification plan package), 1070 (1003, RP-6 prose-fold and loop-test plan package), 1068 (1002, RP-5 shared-finding-model plan package), 1067 (1001, RP-4 decision and plan record), 1064 (1000, RP-3 tasklist-experiment inventory). For each still-open pull request write "waiting for pull request N" and what it would change in this record; for any that has merged since, write the merge commit and say it is now in integration. Add one short list of claims this record does not make: that RP-4 or RP-13 evidence is integrated, that plan-only children are implemented, and that the final baseline covers the changes in open pull requests. Add one line that pull requests 951 and 953 move gate inputs and were open at capture time (state from the evidence file), and that the coordinator reruns this step after the merges.

Acceptance criteria:
- All nine chain pull request numbers appear, each with its state from ./artifacts/t1-evidence.md and the exact words "waiting for pull request N" for each one that is still open.
- The list of claims the record does not make is present and names RP-4, RP-13 and plan-only children.
- Pull requests 951 and 953 are mentioned with their captured state.

## Phase 4: Run the G-A gate and finish the record

Goal: a fresh gate result on the closeout baseline, recorded honestly.
Inputs: the repository at the implementing worktree, RP-1's recorded baseline (1325 passed, 1 skipped on 0a1a8f8de).
Outputs: ./artifacts/t6-ga.log and the "G-A baseline gate" section of the record.
Checkpoint: the record states pass or the exact failing test ids, and only the allowed file changed.

## Task 6: Run the G-A gate in order and save its output

Depends on: Task 5

From the implementing worktree, after rebasing onto `origin/integration`, run in this order and append each command with its output and exit status to ./artifacts/t6-ga.log: `make sync-dev`; `make verify-sync`; `make lint`; `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`; `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`. The pytest run includes the accepted-contract-version test in `tests/cli/reflect/test_panel_contract_lint.py`. If a command fails, record the exact failing test ids and compare them with the RP-1 record's clean baseline; do not skip a command and do not change source or tests to make it pass. Re-read the state of pull requests 951 and 953 first (`gh pr view N --repo IronbellyOrg/IronClaude --json state`); if one has merged, say so in the log and run on the fresh `origin/integration`.

Acceptance criteria:
- ./artifacts/t6-ga.log shows all five commands in the stated order, each with its exit status and the integration commit hash the run used.
- `make sync-dev` and `make verify-sync` show no drift; `make lint` is clean; pytest shows zero failures and zero errors, or every failing test id is listed with its comparison against the RP-1 record.
- The `grep -c` line prints at least 38.
- No file under `.claude/` appears in `git status --short` as staged, and no source or test file changed.

## Task 7: Add the G-A section and close out the record

Depends on: Task 6

Append to `.dev/research/review-panel-unify/rp-14-closeout-record.md` the section "G-A baseline gate": the five commands, their results from ./artifacts/t6-ga.log, the integration commit hash, and one sentence saying how this result relates to RP-1's historical 1325 passed, 1 skipped (a fresh result, not a copy of it). End with a short "Status" line that says which of AC4, AC5, AC6 and AC8 are fully recorded now and which parts wait for pull requests, quoting the "waiting for pull request N" rows. Then check the whole record for secrets and personal data and for any sentence that calls unmerged work done.

Acceptance criteria:
- The record has the sections AC4 and Gate C, AC5 and AC8, AC6, Waiting for pull requests, G-A baseline gate, and a final Status line.
- After the Task 6 rebase, `git add` of the record and of `.dev/tasks` (staging is not committing), then `git diff --cached --name-only` lists `.dev/research/review-panel-unify/rp-14-closeout-record.md` and, apart from paths under `.dev/tasks/`, nothing else; and `git status --short` shows no unstaged change to a tracked file and no untracked path, except paths under `.dev/tasks/` and `.dev/issues/1011/` (the issue's own working folder, not part of the change).
- The record is within about 150 changed lines, or the source of the extra length is stated in one line.
- The Status line names each of the four items with "recorded" or "waiting for pull request N", never "complete" for an item that depends on an open pull request.
