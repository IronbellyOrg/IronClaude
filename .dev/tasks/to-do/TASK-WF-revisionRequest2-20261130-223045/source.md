# Revision request: bring the issue 761 gap-coverage draft up to date before it is published (30 Nov 2026)

## Why this revision exists

The draft `.dev/issues/761/gap-coverage-761.draft.md` (sha256 `b3c0bbadc44118a78c2c7be57d0ac9811704a8c5d638ba9f44cf06fc07e1f19c`, 2372 lines) was finished at G2 on 29 Nov 2026. A go to publish that hash was relayed on 30 Nov 2026 by the supervising session on Clay's standing delegation. Before publish step P1 the re-read of the register (design `source.md` section 3.4 and 4, FR-8.7: "no verdict, owner or slot moved: one P5 line; otherwise stop for Clay") found that sources moved. The supervising session then ordered: "Update first. Re-read the six changed sources, fix every state that moved (gaps 3, 10, 17 and any other the re-read shows), update the summary table and change log, rebase onto the latest origin/integration before pushing, then print the new hash." Clay delegated the publish and merge to the supervising session; it relays the go on the new hash. More than three edits after G2 need a new plan ending at G2 (design section 3.5, FR-8.5), which is why this is a plan.

This plan ends at the G2 print with the new hash. It does not stage, commit, push, comment or file anything (publish steps P1 to P5 are out of scope, as in the first plan).

## What moved (read 2026-11-30T21:10Z to 21:20Z, by the agent for issue 761)

Register rows whose `updatedAt` differs from the recorded one (112 issue rows compared with `gh api repos/IronbellyOrg/<repo>/issues/<n>`):

| Row | Item | Recorded | Now | What it is |
|---|---|---|---|---|
| S-43 | IronClaude #891 | 2026-11-26T19:22:35Z, OPEN | 2026-11-30T19:28:33Z, CLOSED completed | closed by the owner's decision of 2026-11-30; closing comment: pull request 944 added the Implement Status and the stepwise Status moves, 946 fixed two review findings; closeout "could not confirm" the eight pipeline and continuation criteria against source files and did not run the live behaviour; left open on purpose: #943 and four Medium follow-ups named in the PR 946 text |
| S-63 | IronClaude #698 | 2026-11-29T00:37:48Z, OPEN | 2026-11-29T14:05:24Z, CLOSED completed | built by PR #938 (merge `ec31480ab`, commit `c739bc035`): `release()` needs a live approval row; the approver rule is the approvers file only (assignee clause removed) and subtracts `approval_excluded_ids` on both channels |
| S-113 | IronClaude #766 | 2026-11-28T13:27:27Z | 2026-11-30T20:15:04Z, CLOSED completed | sweep fixes, PRs 937, 945, 948 (check which gap rows cite it; the draft mentions it at lines 139, 710, 724, 743 to 779, 1340, 1362, 1393, 2302) |
| S-137 | IronClaude #442 | 2026-11-26T18:26:54Z | 2026-11-30T02:57:31Z, CLOSED completed | live observations of the launch-level guard; no closing comment found |
| S-147 | IronClaude #825 | 2026-11-27T19:51:11Z | 2026-11-29T21:26:27Z, OPEN | new comment by IB-Lea (local verification of the candidate); PR #952 opened 2026-11-30 (guard must protect integration) |
| S-235 | IronClaude #468 | 2026-11-28T16:33:10Z | 2026-11-30T03:05:47Z, OPEN | accuracy check (out_of_date) and a claim comment added |

Unchanged on re-read: every other row with an `updatedAt` revision (106 of 112), the merged pull request rows (S-50, S-51, S-115, S-158, S-159, S-220 to S-223), IronOrca #13 and #10, IronFlow #2 and Coder #515 (same `updated_at`).

Code and docs at `origin/integration` `02076ed80` against the baseline `44e877319` (40 commits). Files the draft cites that changed after the baseline, with the commit that changed them:

- PR 944 (`92337992f`, `a7697c957`, `8a4d6046f`) and PR 946 (`d50de8e6e`), issue 891: `issue_watch/{cycle,github,launch,predicates,record,audit}.py`, `issue_pipeline/{cli,complete}.py`, `core/WORKER-CONTRACT.md`, `commands/issue.md`, `sc-issue-protocol/{SKILL.md,refs/chains.md,refs/claim.md,scripts/orca_worktree.py,templates/launch-prompt.md,templates/next-steps.md}`, `hooks/scripts/launch-level-guard.sh`, `docs/designs/{issue-watcher,issue-watcher-setup,issue-watcher-status-pipelines}.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, and tests. Facts already read: `PROMPT_PATTERN` now allows `--stage implement`; `STAGE_OF_STATUS` has `Implement`; `END_STATUS` has `Implement: In review`; `complete.py` has a new `advance` verb with `STAGE_MOVES` (Research to Spec, Spec to Plan, Plan to Implement, and In review back to a stage) that posts an advance marker before a move to Implement; `record.py` schema version 2 adds `seen_status` and `rearmed` and a `rearm` function that takes a `claimed` entry out of the store after a person's move to Implement (so the draft's claim "the watcher never picks up an issue it has claimed once", G3.c2, changes for the Implement move); `cycle.py` +171 lines. Still to read: whether the Status field on the board has an Implement option (the draft says UNVERIFIED), what the chain looks like end to end (who calls `advance`), what #772 questions (a) to (d) still ask, and the four relaunch passages (`worker-brief.txt`, `WORKER-CONTRACT.md`, the two passages of `issue-watcher-status-pipelines.md`).
- PR 938 (`c739bc035`), issue 698: `issue_pipeline/{cli,stage_predicates}.py`, `docs/designs/issue-pipeline-fu1.md` (sections "Release protection (issue 698)", "Approver rule (issue 698)", "Migration, risk and rollback (issue 698)"), tests. Facts already read: `_is_allowed_actor(account_id, approvers)` has no assignee clause; `cli.py:323-329` subtracts `config.approval_excluded_ids` from the approvers; `assignee_is_host_login` is still only a diagnostic (`stage_predicates.py:303`).
- PR 933 (`c48c786af`, issue 901): `core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py`: the coordinator's continuation after an API error is bounded to verified idle halts. The draft cites #901 and PR #933 at lines 200, 1341 to 1422, 2064, 2290, 2309, 2371 (gap 12 and K-1; #901 was a neighbour, "not cover", and #933 was open). Read what merged and whether gap 12's verdict, state or neighbour mark moves.
- PR 937, 945, 948 (issue 766): `cli/sweep/classify.py`.

New issues filed after the draft's read time of 2026-11-29T03:31Z (the board now has 341 items, the draft saw 332). Each must be screened against the 18 gaps and the sub-claim rows (title search is not enough: read the body):

- #957 (30 Nov 21:09Z) "Plan approval by exception: approve the whole plan stage once and bind the final plan hash": likely gap 9 (plan approval on every stage) and gap 2.
- #949 (30 Nov 19:01Z) "Issue claims at worktree and full levels leave a second coordinator in the new worktree instead of ...": likely gap 5 or 16.
- #950 (30 Nov 19:38Z) "A Stop hook for workers that blocks ending a turn without worker_done or ask, so every wor...": likely gap 12 or 15.
- #954 (30 Nov 20:14Z) "Keep each worker's return contract before its worktree is removed": check gap 12, 15.
- #943 (29 Nov 21:57Z) "claim-status does not check that the issue is open (gap left from issue 891)": gap 3, 10.
- #939, #942, #955, #956: screen by body; likely none.
- Open pull requests #952 (issue 825 guard) and #953, #951: screen #952 against gap 10 and any gap that cites #825.

## Task

Produce a revised draft, by editing the existing draft in place (section by section, replacing sections by their stable ID), and nothing else outside `.dev/issues/761/` and the plan package, such that:

1. The register: rows S-43, S-63, S-113, S-137, S-147 and S-235 carry the new revision, state and what was re-read; every other issue, pull request and board row is re-compared with GitHub (`updatedAt`, state, comment count) and any difference is recorded; new rows are added from S-240 on for each new source the revision cites (pull requests 944, 946, 938, 933, 937, 945, 948, 952, and the new issues that cover a gap). The IronClaude baseline of the document stays `44e877319` for every line number already cited; facts read at `origin/integration` `02076ed80` are cited as post-baseline reads, with the commit hash and read time, and the header gets one line for that second baseline. The header status line keeps its STOP wording until Clay's go is relayed.
2. Every gap entry whose verdict, state, owner or slot moved is corrected, in all of its places (premise, claims, coverage with its roll-up, the claim table, cover items, state, remaining, story mapping, simplification text if it rested on the moved fact, conflicts, owner decision slot text and recommendation, re-check list, summary row, conflict register row, story-lines section, search-scope section). The gaps named by the supervising session are 3, 10 and 17; the re-read decides the others (candidates: 9, 2, 5, 12, 15, 16, 18). A gap's verdict changes only when the evidence in the sources changes it; the mechanical roll-up rule (FR-3.5) and the "built" rule (a cover counts as built only when merged and present at the commit read) apply. A closed issue with a merged pull request is `built` only for what the pull request's code shows; the closeout comment of #891 says that eight criteria were not tied to source files, so each criterion of #891 that a gap leans on is checked against the code at `02076ed80` before it is called built.
3. The summary table section and its totals (`fully`, `partly`, `not at all`, `n/a`) are recomputed from the sub-claim rows; the slot check (S1 to S18, unique, contiguous) still holds; the open-slot text of every changed gap says what the owner now has to decide (for example #772's questions after #891 closed).
4. The end section's change log gets one line per change, each naming the entries it edited, and a line for "no change since read" for the rows compared unchanged. The "Not fully re-read" list is updated.
5. Rebase: the branch `clayphi/issue-761` is moved onto the latest `origin/integration` (fast-forward when there are no local commits; `git fetch origin` first; no push). Nothing is staged except `.dev/tasks`. If the rebase changes a path the draft cites, say so in the change log.
6. After the build, the plan prints the G2 summary again for the new draft hash (a new `artifacts/g2-summary.txt` for this plan, with the first line "snapshot for draft hash X; valid until the final file exists and its P2 block names a different hash"), and stops. No `git add` beyond `.dev/tasks`, no commit, no push, no comment, no filing. The supervising session relays the go on the new hash; publish steps P1 to P5 follow in a later step that is not part of this plan.

## Constraints

- The draft is evidence a reviewer can check: every changed verdict or state cites the source line, the read time and the commit.
- No verdict word or state changes without a source read in this run; anything not read stays UNVERIFIED.
- Do not change the story file, the requirements, or any other file under `.dev/iterations` or `.dev/releases`.
- The earlier plan folder `.dev/tasks/done/TASK-WF-designRev1-20261129-030455/` is closed; do not edit it. The first plan's G2 snapshot (`artifacts/g2-summary.txt` there) is valid only for hash `b3c0bbad...` and is replaced by this plan's.
- Baseline facts for the plan: `.dev/tasks/done/TASK-WF-designRev1-20261129-030455/source.md` (design, sections 3.1 to 3.6, 4 and 9) and its `artifacts/` (draft hashes, deviations, decided answers).

## Revision 1

- Replaces package: TASK-WF-revisionRequest2-20261130-212206 (archived under .dev/tasks/archive/TASK-WF-revisionRequest2-20261130-212206/)
- Review report: .dev/reflect/pre-revisionRequest2-20261130212811/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-revisionRequest2-20261130-221020 (archived under .dev/tasks/archive/TASK-WF-revisionRequest2-20261130-221020/)
- Review report: .dev/reflect/pre-revisionRequest2-20261130212811/re-review-1/card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
