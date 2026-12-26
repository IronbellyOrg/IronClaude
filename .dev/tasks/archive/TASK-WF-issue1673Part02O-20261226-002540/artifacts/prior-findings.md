```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.82
citations_total: 162
citations_revalidated: 162
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the second review of the task plan for issue 1673, part 02 (the claim pre-check experiment). Part 02 writes and tests the collector, the one program that reads past claims from GitHub and saves them for the experiment. The first plan failed its review with ten blocking findings and was rebuilt once; this review reads the rebuilt plan. Two reviewers read it separately, their cards were debated and merged, and every line reference was read again.
What each answer does: No answer needed. The verdict is FAIL with two blocking findings; the plan is repaired on a copy for those two findings only and reviewed again before approval is asked.
Risks: if the plan ran as it is, a pull request opened after the last allowed day could be shown to the two readers who label each past claim, and after a repeated collection some claims whose history changed could keep labels made from the older history. The experiment's numbers would then rest on wrong labels.

Short names: PLAN = `.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261225-233753/TASK-WF-issue1673Part02O-20261225-233753.md` (the task plan under review). SRC = `.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261225-233753/source.md` (the request, with the findings of the first review). FROZEN = `.dev/eval-workspaces/exp-claim-preflight/plan.md` (the frozen analysis plan of part 01, never edited). REQ = `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md`. DESIGN = `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md`. T = the moment an issue was claimed. Cutoff = the end of the collection date 2026-12-25. `raw/` = the folder of saved GitHub replies. `derive` = the command that rebuilds the record files from `raw/` without reading GitHub. `round1`, `round2` = the first and second collection commands. `draw` = the command that picks the cases to be scored. Reader case file = the text file about one claim that the two readers label. A reference such as PLAN:131 means line 131 of that file.

Verdict: **FAIL**. Finding counts after the evidence check: 2 blocking, 0 labelled critical, 9 medium, 3 notes, and 2 gaps of the frozen plan listed as open (counted in no grade, because the frozen plan is not edited in this part). Merge method: adversarial debate, 10 of 10 diff points agreed; base card: reviewer 1. One grade was lowered after the debate, at the merge step (D-M2, from blocking to medium), because the reason given for blocking did not hold against the plan text, and one was raised by the evidence check (D-M11, from note to medium).

## Inferred requirements (Pass 2)

The request carries no labelled requirement ids, so every row is inferred from its text (`coverage_degraded: parsed-sparse`).

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Deliver exactly two files: .dev/eval-workspaces/exp-claim-preflight/collect.py with the commands trial-unmerged, round1, derive, check-counts, check-labels, draw, round2 (design section 5.1), and .dev/eval-workspaces/exp-claim-preflight/test_collect.py." | SRC:1 | covered (Task 9) |
| INF-002 | "The collector is tested on made-up GitHub replies only; this part makes NO call to GitHub and calls no model (the first real collection is part 03)." | SRC:1 | covered (Constraints) |
| INF-003 | "The part text with its seven acceptance checks and its failing-first tests (each test written and seen failing before the code) is .dev/issues/1673/sub-issues/02-collector.md." | SRC:1 | covered in part: tests first (PLAN:23); the plan does not name the part text file |
| INF-004 | "The record layouts, the seed 1673 and every fixed value come from the frozen analysis plan .dev/eval-workspaces/exp-claim-preflight/plan.md (section 8 and section 4); that plan is frozen and must not be edited in this part: a fault found in it is reported, not repaired." | SRC:1 | covered (Constraints) |
| INF-005 | "the collector makes only read calls and every call names IronbellyOrg/IronClaude, any other target raises an error before a call is made" | SRC:1 | covered (Task 1, PLAN:39-44) |
| INF-006 | "it changes no installed command, skill, agent or hook and nothing under src/superclaude; everything stays in .dev/eval-workspaces/exp-claim-preflight/ and .dev/tasks/" | SRC:1 | covered in substance (PLAN:19, PLAN:22); the word rule matched no task |
| INF-007 | "UV only (uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q must pass)" | SRC:1 | covered (Constraints) |
| INF-008 | "no secret is printed or saved" | SRC:1 | covered (Constraints) |
| INF-009 | "no GitHub issue is created; no commit, push or pull request inside the plan's tasks (the worker does those afterwards)" | SRC:1 | covered (Constraints) |
| INF-010 | "the rebuild that ends `round2` must not erase the draw marks `scored` and `draw_order`. A plain `derive` and the rebuild of `round2` keep them, `round1` drops them, every `draw` run clears them first." | SRC:9 | covered in substance (PLAN:112, PLAN:150, PLAN:172, PLAN:192); the word rule matched no task |
| INF-011 | "a failed or cut-off read must leave a saved record that `derive` can see; a rerun replaces the whole saved list; `derive` is tested on files the read function wrote." | SRC:10 | covered in substance (PLAN:39, PLAN:112, PLAN:115); the word rule matched no task |
| INF-012 | "when the list of claim comments is not shown complete, `round1` and `derive` both stop with an error and write no `cases.jsonl`." | SRC:11 | covered (Task 5, PLAN:112; Task 7, PLAN:155) |
| INF-013 | "every pull request open at T, and every pull request matched only by branch name, is found and gets a line in `prs.jsonl`; a pull request that cannot be read is flagged, never dropped." | SRC:12 | covered (Task 5) |
| INF-014 | "a text that was never edited is told apart from an edit time that could not be read, without any edit of FROZEN." | SRC:13 | covered (Task 3) |
| INF-015 | "the blockers open at T are computed from each blocking issue's own history; a failed history read sets the `blockers` flag." | SRC:14 | covered (Task 2) |
| INF-016 | "with 30 or fewer wasted cases the draw takes all of them; `draw_order` is the position in the seeded order." | SRC:15 | covered (Task 9) |
| INF-017 | "a presumed-good claim labelled wasted stops the draw while any candidate is unlabelled, whether or not that claim was drawn. No command is added that picks the 30 presumed-good claims to read; that gap is reported." | SRC:16 | covered: the draw stops (PLAN:192); the order of its two stops is weak (D-M2) |
| INF-018 | "a rebuild never changes the collector's recorded fingerprint in `raw.sha256`; only the collection rounds record it." | SRC:17 | covered (Task 6) |
| INF-019 | "the guard accepts only the collector's own fixed query texts and rejects `..` in a path." | SRC:18 | covered (Task 1) |
| INF-020 | "test that a pull request merged after the cutoff is hidden from readers." | SRC:22 | covered as worded (PLAN:136); a pull request opened after the cutoff is not excluded (D-M1) |
| INF-021 | "the collection date is saved under `raw/` for `derive`." | SRC:23 | covered (Task 5) |
| INF-022 | "the local git read has an exact branch reference, whole-number matching, a failure rule and a test." | SRC:24 | covered (PLAN:150); which date a commit carries is not said (D-M4) |
| INF-023 | "test that `round2` leaves the reader case files byte for byte unchanged." | SRC:25 | covered (Task 8, PLAN:176) |
| INF-024 | "the count groups of `check-counts` have a stated order of precedence." | SRC:26 | covered (Task 9) |
| INF-025 | "one shared date filter (start date to cutoff) for claim comments." | SRC:27 | covered (Constraints) |
| INF-026 | "the claim marker counts only as a whole line." | SRC:28 | covered (Task 2, PLAN:60) |
| INF-027 | "`read_seconds` holds only reads a live check would make." | SRC:29 | covered for round 1 (PLAN:112); the round 2 timing is lost in the rebuild (D-M11) |
| INF-028 | "the Block 7 text test asserts known first and last sentences." | SRC:30 | covered (Task 6, PLAN:135) |
| INF-029 | "the rerun rule of FROZEN (a rerun keeps the collection date and the claim list, and names the claims whose collected history changed) has a task." | SRC:31 | NOT fully covered: the rerun comparison can miss changed claims (D-M3) |
| INF-030 | "a title change counts as an edit (M26); a reference from another repository is never read as this repository's (M27); a commit list is compared with the pull request's own commit count (M28)." | SRC:33 | covered (Task 3, PLAN:79; Task 4, PLAN:93) |

Union coverage by the word rule: 27 of 30 (0.9); the three rows it did not match (INF-006, INF-010, INF-011) are covered in substance. Parsed coverage: not defined (no labelled ids).

## Deviations

### Deviation D-M1: A pull request opened after the cutoff is not kept away from the readers

- **Location:** PLAN:131, PLAN:136, PLAN:150
- **Mapped tasklist item:** Task 6, Task 7
- **Spec section:** FROZEN:200, FROZEN:336
- **Evidence:** PLAN:131 "Every event, comment, pull request state change and commit dated after the cutoff is left out; a pull request merged or closed after the cutoff is shown in the state it had at the cutoff, without the later time." It never says that a pull request opened after the cutoff is left out as a whole. PLAN:136 tests a comment, an event, a commit and a pull request merged after the cutoff, none opened after it. PLAN:150 reads "the list of all pull requests in every state". FROZEN:200 leaves out "every event, comment, pull request state change and commit dated after the cutoff".
- **Classification:** drift
- **Classification rationale:** Blocking (Decision): the title, text and branch of a pull request opened after the cutoff can reach the readers while every listed test passes, and the readers' labels are what the experiment is scored against. Part that cannot be repaired here: when the branch of such a pull request carries `issue-<N>`, its name still appears in Block 5 (FROZEN:336), because no saved reply holds the date a branch was made (see P2).
- **Default remediation:** Task 6 leaves a pull request created after the cutoff out of the reader case file entirely; tests: one created after the cutoff is absent, one created exactly at the cutoff is shown. The branch-name limit is stated in the plan and written to `./artifacts/plan-faults.md`.

### Deviation D-M2: The draw's ordinary missing-label stop comes before its filter stop

- **Location:** PLAN:192, PLAN:199
- **Mapped tasklist item:** Task 9
- **Spec section:** SRC:16, DESIGN:138
- **Evidence:** PLAN:192 "Labels: when a candidate of the group "to be read" has no final label, it exits with an error that names every such claim, and marks nothing." The Filter step comes after it. PLAN:199 asks for "the filter message while another candidate is unlabelled". SRC:16 asks only that the draw stops.
- **Classification:** drift
- **Classification rationale:** Medium: when a presumed-good claim is labelled wasted and a claim of the group to be read is unlabelled, the draw stops with the ordinary message and does not yet say that the filter is dropped and every claim must be read. The draw still stops and marks nothing, and once that claim is labelled the next run gives the filter message if a presumed-good claim is still unread, so no wrong draw can result. Regraded from blocking at the merge step: the test of PLAN:199 can pass with an unlabelled presumed-good claim, so no acceptance check is impossible.
- **Default remediation:** The draw checks for a presumed-good claim labelled wasted before the ordinary missing-label exit; a test uses an unlabelled claim of the group to be read.

### Deviation D-M3: A rerun can report changed claims as unchanged

- **Location:** PLAN:131, PLAN:150, PLAN:161
- **Mapped tasklist item:** Task 6, Task 7
- **Spec section:** FROZEN:208, DESIGN:135
- **Evidence:** PLAN:150 "It notes the hash line of every reader case file in the existing `raw.sha256`" and after `derive` prints the claims whose file changed; "The collector removes no label itself." PLAN:131 has every `derive` run write `raw.sha256` anew: "one line in `sha256sum` format for every file under `raw/`". FROZEN:208 "keeps the labels of claims whose collected history is unchanged, has the others read again".
- **Classification:** drift
- **Classification rationale:** Blocking (Decision): the list of changed claims exists only as printed text, and the fingerprints it is computed from are overwritten by every `derive` run and every rerun. After a rerun that stopped midway followed by a plain `derive`, or after two reruns in a row, changed claims look unchanged and keep labels made from an older history. With two reruns the first one does print its list, but nothing saves it. The test at PLAN:161 covers neither case.
- **Default remediation:** A separate saved fingerprint list of the reader case files that only `round1` writes and that neither `derive` nor a later rerun overwrites before the changed claims are read again; a claim with no line in it counts as changed; tests: a plain `derive` and then a rerun, and two reruns in a row.

### Deviation D-M4: Which date a commit on the development branch carries is not said

- **Location:** PLAN:93, PLAN:131, PLAN:150
- **Mapped tasklist item:** Task 4, Task 6, Task 7
- **Spec section:** FROZEN:166
- **Evidence:** PLAN:150 "with fixed read-only arguments, it reads the names of the remote branches and the commit list of `origin/integration`", without naming the arguments or the saved fields. PLAN:131 leaves out a "commit dated after the cutoff" without saying which date. PLAN:93 uses the author date for pull request commits only. FROZEN:166 asks what was "already on `integration` (the development branch) at T".
- **Classification:** drift
- **Classification rationale:** Medium: a commit written before T or the cutoff and brought into `integration` later can look already present.
- **Default remediation:** Save each commit's parents and committer date and date a commit by the main-line commit that brought it into `integration`; test a commit written before the cutoff and brought in after it. The frozen plan does not say which date applies; that is reported.

### Deviation D-M5: "Round 2 files" is never defined

- **Location:** PLAN:39, PLAN:112, PLAN:150, PLAN:172
- **Mapped tasklist item:** Task 1, Task 5, Task 7, Task 8
- **Spec section:** FROZEN:316-318
- **Evidence:** PLAN:112 "`commits`, `files_state` and `live_read_seconds` are `null` until round 2 files exist for that pull request." PLAN:39 gives every read a folder "`raw/<key>/`" and names no round. PLAN:172 has `round2` read some pull requests "as in round 1". FROZEN:316-318 say those three fields are added in round 2.
- **Classification:** drift
- **Classification rationale:** Medium: reads of `trial-unmerged`, round 2 folders left after a rerun of `round1`, or a round 2 retry written into a round 1 folder can fill the round 2 fields or change saved round 1 reads.
- **Default remediation:** Round 2 reads, retries included, go to their own named folders; `derive` fills the round 2 fields only from them; a rerun of `round1` removes them.

### Deviation D-M6: No test puts a pull request's opening or closing exactly at T

- **Location:** PLAN:60, PLAN:93, PLAN:96-101
- **Mapped tasklist item:** Task 2, Task 4
- **Spec section:** FROZEN:37, FROZEN:83
- **Evidence:** PLAN:60 "An event dated exactly at T counts as known at T." PLAN:93 "(created at or before T, and not closed or merged at all or last closed or merged after T)". PLAN:96-101 test a commit dated exactly at T and no pull request opened or closed exactly at T. FROZEN:83 "A pull request is open at T if it was created at or before T and was not merged or closed by T."
- **Classification:** drift
- **Classification rationale:** Medium (thin test): the rule is stated, only its boundary test is missing.
- **Default remediation:** Add both tests and restate in the open-interval function which end counts.

### Deviation D-M7: A failed pull request read is not marked in the reader case file

- **Location:** PLAN:112, PLAN:131, PLAN:172, PLAN:176
- **Mapped tasklist item:** Task 5, Task 6, Task 8
- **Spec section:** FROZEN:115
- **Evidence:** PLAN:112 "A pull request whose read failed still gets its line, with `null` in the fields that could not be read; it is never left out." That is the record file; PLAN:131 says nothing of a failed read in the reader case file. FROZEN:115 "a list that cannot be read, or cannot be shown complete, is never treated as empty". PLAN:176 requires the reader files to stay the same through `round2`.
- **Classification:** drift
- **Classification rationale:** Medium: readers can take a pull request that could not be read for no pull request.
- **Default remediation:** The reader case file marks the gap, taken from the round 1 end records only, so that `round2` leaves the file byte for byte unchanged.

### Deviation D-M8: The draw checks only that a final label exists

- **Location:** PLAN:190, PLAN:192, PLAN:197-201
- **Mapped tasklist item:** Task 9
- **Spec section:** REQ:293
- **Evidence:** PLAN:192 has `check-labels` check "two complete reader objects, a `final_label` of part 8.3, a `final_reason` for `neither`, `settled_by`, and `wasted_confirmed_by` for a wasted label", while the draw's Labels step asks only whether a candidate "has no final label". REQ:293 "the draw does not run until it passes". None of PLAN:197-201 tests a draw on an incomplete label line.
- **Classification:** drift
- **Classification rationale:** Medium: a wasted label nobody confirmed can be drawn when `check-labels` was skipped or run without `--all-claims`. Found by the debate's probe, not by a reviewer.
- **Default remediation:** The draw runs the same completeness check itself, or refuses without a recorded pass of it.

### Deviation D-M9: A stale local copy of the repository is not noticed

- **Location:** PLAN:150
- **Mapped tasklist item:** Task 7
- **Spec section:** FROZEN:115, FROZEN:166, FROZEN:200
- **Evidence:** PLAN:150 "It never fetches and never changes the repository." It saves the commit list of `origin/integration` as the local copy has it and never compares its newest commit with what GitHub reports for the branch. FROZEN:115 "a list that cannot be read, or cannot be shown complete, is never treated as empty".
- **Classification:** drift
- **Classification rationale:** Medium: a local copy that was not updated gives short branch and commit lists that look complete. Found by the debate's probe.
- **Default remediation:** `round1` compares the newest saved commit with the tip GitHub reports for the branch and stops when they differ. Updating the local copy before `round1` belongs to part 03 and is reported.

### Deviation D-M10: A rerun removes the draw marks only at its end

- **Location:** PLAN:39, PLAN:150, PLAN:172
- **Mapped tasklist item:** Task 1, Task 7, Task 8
- **Spec section:** n/a
- **Evidence:** PLAN:150 "Last, it removes the marks `scored` and `draw_order` from every line of an existing `cases.jsonl`, runs `derive`". PLAN:172 has `round2` stop only "when no case in `cases.jsonl` is marked `scored`". PLAN:39 empties each read's folder before its first page.
- **Classification:** drift
- **Classification rationale:** Medium: after a rerun that stops midway, `round2` can run on a half-refreshed `raw/` with the old marks. The gap exists only when the collector file is unchanged; a rerun forced by a changed collector is caught by the fingerprint check of PLAN:172. Found by the debate's probe.
- **Default remediation:** The rerun clears the marks first, or writes an "in progress" mark that `round2` and `draw` refuse.

### Deviation D-M11: The round 2 timing of the open pull request list is lost in the rebuild

- **Location:** PLAN:112, PLAN:172
- **Mapped tasklist item:** Task 5, Task 8
- **Spec section:** FROZEN:249, FROZEN:397
- **Evidence:** PLAN:172 has `round2` time one read of the open pull request list, "saved under `open_pr_list_round2` in `read_seconds` of every scored case. Then it runs `derive`". PLAN:112 has `derive` rewrite `cases.jsonl` with `read_seconds` holding "under `open_pr_list` the seconds of the one timed read of the list of open pull requests of round 1" and no round 2 key. FROZEN:249 wants that list timed "once per round".
- **Classification:** drift
- **Classification rationale:** Medium: as written the round 2 timing is overwritten by the rebuild that follows it, and no test would notice. The plan also does not say which of the two timings the time sum of FROZEN:397 uses. Raised from a Note after the evidence check read PLAN:112 against PLAN:172.
- **Default remediation:** `derive` fills `open_pr_list_round2` from the saved round 2 read; the plan says which timing the time sum uses; a test checks the key after `round2`.

### Notes (never repaired, listed for the record)

| Id | Note | Reference |
|---|---|---|
| M12 | The short-page proof of a complete list needs a requested page size no larger than the largest page GitHub returns; the plan names no page size. An outside fact, not checked here | PLAN:39 |
| M13 | No command names a folder argument for `labels.jsonl`, while `derive` has folder arguments | PLAN:112, PLAN:192 |
| M14 | The saved reply the plan cites for the empty last-edit value shows comments, not an issue body | PLAN:79 |

### Open for verification (not graded)

| Id | Open item | Reference |
|---|---|---|
| P1 | Titles, bodies and comments are shown as they read when collected, so text edited after the cutoff reaches the readers. The frozen plan handles text edited after T for the replayed checks (FROZEN:66, FROZEN:117), but its cutoff rule for the reader case files names no edits. A gap of the frozen plan; it goes to the coordinator | PLAN:79, PLAN:131, PLAN:150, FROZEN:66, FROZEN:117, FROZEN:200 |
| P2 | A branch name has no saved creation date, so a branch made after the cutoff still appears in Block 5. The frozen plan dates commits, not branches. A gap of the frozen plan; it goes to the coordinator | PLAN:131, PLAN:150, FROZEN:200, FROZEN:336 |

## How the review ran

- Tier 1 card: `t1-card.md` (0 blocking, 2 medium, 4 notes), calibrated 0.870; the run could not stop there because all requirement rows are inferred.
- Tier 2: two reviewers (analyzer lens on the sonnet class, 8 findings; qa lens pinned to the haiku class, 1 finding), cards in `reviewer-cards/`, blind calibration 0.830 and 0.810. Reviewer 2's session was answered by a different model than the pin (`panel/notes.md`), so no claim of verified independence is made.
- Debate and merge: `adversarial/adversarial/debate-transcript.md`, `adversarial/adversarial/invariant-probe.md` (11 entries, all addressed after the response round), `adversarial/merged-output.md`, `adversarial/merged-verdict.yaml`. All 9 reviewer findings and the 4 remaining first-tier items are carried into the 16 merged rows; none was dropped.
- The ten blocking findings of the first review were each traced to a task and a test of the rebuilt plan; none is open as it was written then.
- Input files unchanged during the run: the hash over the 8 input files was recomputed before this report and equals the first one.

## Dropped citations (evidence check)

The evidence check read 137 references again: 136 kept, 1 corrected, none dropped. Every word-for-word quote matches its line, and all 30 request quotes match the request. After the check, 25 further references that the check itself named (among them PLAN:19, PLAN:115, PLAN:135, PLAN:155, FROZEN:66, FROZEN:117) were added to this report, which gives 162.

- Corrected: the open item P1 said the frozen plan says nothing of edited text. It does handle text edited after T for the replayed checks (FROZEN:66, FROZEN:117); only its cutoff rule for the reader case files (FROZEN:200) names no edits. P1 is reworded.
- Narrowed on the check: D-M1 (a branch name appears in Block 5 only when it carries the issue number), D-M2 (when the filter message appears), D-M3 (one sentence about a first run that stopped was removed, because no reader case files existed then), D-M9 (the commit list is saved; the comparison with GitHub is what is missing), D-M10 (the gap exists only when the collector file is unchanged).
- Raised on the check: D-M11, from note to medium (the round 2 timing is lost in the rebuild).
- Corrected task pointers in the requirement table: INF-003, INF-005, INF-012, INF-023, INF-026, INF-028, INF-030.

## Inferred-claim audit

- `citations_inferred: 1`

[INFERRED] The tests of PLAN:161 would pass although a plain `derive` between two reruns hides changed claims (D-M3); read from the test wording, no run has shown it.

## Recommendations

### Recommendation R-1: Repair the two blocking findings on a copy of the plan

- **File:** `.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261225-233753/TASK-WF-issue1673Part02O-20261225-233753.md` (repaired on a copy and placed as a new package; this one is archived)
- **Change:** Carry the default remediations of D-M1 and D-M3 into Tasks 6 and 7 and their acceptance checks.
- **Verifier:** re-review of the repaired plan.
- **Linked deviation(s):** D-M1, D-M3
- **Priority:** P0

### Recommendation R-2: Repair the nine medium findings in the one later pass

- **File:** same file
- **Change:** The default remediations of D-M2 and D-M4 to D-M11, once no blocking finding is open.
- **Verifier:** the one final review.
- **Linked deviation(s):** D-M2, D-M4, D-M5, D-M6, D-M7, D-M8, D-M9, D-M10, D-M11
- **Priority:** P1

### Recommendation R-3: Tell the approver what the frozen analysis plan leaves open

- **File:** n/a (FROZEN is not edited)
- **Change:** In the approval request name: text edited after the cutoff is shown as it reads on collection day (P1); branch names carry no creation date (P2); the frozen plan does not say which date a commit on the development branch carries (D-M4); a local copy of the repository must be updated before the first collection in part 03 (D-M9).
- **Verifier:** the approval request text.
- **Linked deviation(s):** D-M1, D-M4, D-M9
- **Priority:** P2
