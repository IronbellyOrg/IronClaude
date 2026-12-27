```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.755
citations_total: 112
citations_revalidated: 112
citations_dropped: 0
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the second review of the task plan for issue 1673, part 3 of 8 (the claim pre-check experiment). Part 3 freezes the rule for picking 30 claims that are read as a check, and then runs the first real collection of past claims from GitHub. The plan under review was written new after the first review failed. Two reviewers read it separately, their cards were debated and merged, a fault-finding probe tested the agreed repairs, and every line reference was read again. This is review 2 of at most 4.
What each answer does: No answer needed. The verdict is FAIL with four blocking findings; the plan is repaired on a copy, the repaired plan is reviewed again, and only then is approval asked.
Risks: if the plan ran as it is, the frozen analysis plan would record a false history of its own fingerprints, the part could be closed although reads from GitHub had failed, a repair after the collection would be ordered in a way that cannot be carried out, and a second run of the collection could replace good saved replies with failed ones.

Short names: PLAN = `.dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-001835/TASK-WF-part3Of8OfIssue-20261227-001835.md` (the task plan under review). SRC = `.dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-001835/source.md` (the request, with the corrections the first review asked for). SUB = `.dev/issues/1673/sub-issues/03-first-collection.md` (the text of this part). FROZEN = `.dev/eval-workspaces/exp-claim-preflight/plan.md` (the frozen analysis plan). COLLECT = `.dev/eval-workspaces/exp-claim-preflight/collect.py` (the collector, the program that reads past claims from GitHub). FIRSTSHA = `.dev/tasks/done/TASK-WF-subIssue1855Part-20261225-155530/artifacts/plan.sha256` (the fingerprint file of the first task package). MATRIX = `.dev/reflect/pre-part3Of8OfIssue-20261227002600/artifacts/coverage-matrix.json` (this review's coverage table). Round 1 = the first collection command. The trial = the command that reads pull requests closed without a merge. A flag = the mark the collector puts on a claim when one of its reads failed. A reference such as PLAN:178 means line 178 of that file. All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1673/`.

Verdict: **FAIL**. Finding counts after the evidence check: 4 blocking, 0 labelled critical, 6 medium, 5 notes. Merge method: adversarial debate, 9 of 9 diff points agreed; base card: reviewer 1. Two of the four blocking findings (D-M3, D-M4) and one Medium finding (D-M10) were found by the debate's probe, not by a reviewer card; the two advocates agree on their facts and repairs and differ on their grades, which the orchestrator ruled.

## Inferred requirements (Pass 2)

The request carries no labelled requirement ids, so every row is inferred from its text (`coverage_degraded: parsed-sparse`).

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "amend plan.md with the seeded rule for picking the 30 presumed-good claims" | SRC:1 | covered (Task 1, Task 2) |
| INF-002 | "list it under Plan changes" | SRC:1 | covered (Task 2); fault D-M1 |
| INF-003 | "write the new fingerprint as one sha256sum line into this package's artifacts/plan.sha256 with the failing-first check on a copy with one character changed" | SRC:1 | covered (Task 3) |
| INF-004 | "if the rule needs a collector command, add it to collect.py with tests in this same step" | SRC:1 | covered (Task 1) |
| INF-005 | "the lines that collect.plan_texts copies from plan.md must stay identical" | SRC:1 | covered (Constraints, Task 2) |
| INF-006 | "then stop and wait for the coordinator's approval of the amended plan and fingerprint" | SRC:1 | covered (Task 4) |
| INF-007 | "a fresh count of the repository's comment list immediately before the collection" | SRC:1 | covered (Task 6) |
| INF-008 | "the trial on at least 3 pull requests closed without a merge, run first and recorded" | SRC:1 | covered (Task 6, Task 7) |
| INF-009 | "round 1 of the collection" | SRC:1 | covered (Task 8) |
| INF-010 | "the count check, first failing on a made-up claim list with one claim removed, then on the real list" | SRC:1 | covered (Task 5, Task 9) |
| INF-011 | "three cases compared by hand with their GitHub pages" | SRC:1 | covered (Task 10); weakness D-M10 |
| INF-012 | "the four GitHub assumptions of design-spec section 8 marked confirmed or not confirmed" | SRC:1 | covered (Task 10) |
| INF-013 | "the worker session writes nothing to GitHub and creates no issue" | SRC:1 | covered (Constraints) |
| INF-014 | "each such step is its own task that names the exact command and waits for the coordinator's word that it ran" | SRC:1 | covered (Tasks 6, 7, 8, 10) |
| INF-015 | "raw/ and every generated record over 1000 lines stay out of git and are listed with sha256 (raw.sha256)" | SRC:1 | covered (Constraints, Task 9, Task 10) |
| INF-016 | "no model is called in this part" | SRC:1 | covered (Constraints) |
| INF-017 | "nothing under src/ or .claude/ changes" | SRC:1 | covered (Constraints) |
| INF-018 | "parts 4 to 8 are not started" | SRC:1 | covered (Constraints) |
| INF-019 | "and that package's `progress.md` cites the file" | FROZEN:223 | covered (Task 2, Task 4) |
| INF-020 | "The counts add up: claim comments, first claims, claims under 7 days old, presumed good, to be read, and unreadable issues or timelines with the reason." | SUB:24 | covered (Task 9) |
| INF-021 | "where one is not confirmed, the stated fallback is used" | SUB:23 | covered (Task 7, Task 10) |
| INF-022 | "The count task counts the lines of `cases.jsonl` with a non-empty `read_failed`, per flag and per group, and reports them" | SRC:9 | partial: Task 9 counts them, but the rest of the same line of the request is not met (D-M2) |
| INF-023 | "any other difference leaves the task not complete" | SRC:10 | covered (Task 10); the way on it names cannot be carried out (D-M3) |
| INF-024 | ""confirmed" only with three or more of the first kind and none of the second" | SRC:11 | covered (Task 10) |
| INF-025 | ""confirmed" needs three edited and three never-edited items, with at least one issue and one pull request among the edited ones" | SRC:12 | covered (Task 10) |
| INF-026 | "the approval task is complete only when that commit exists" | SRC:13 | covered (Task 4) |
| INF-027 | "The change list also gives the sha256 of `test_collect.py` before and after the collector task." | SRC:14 | covered (Task 1, Task 3) |
| INF-028 | "The trial record gives the saved state and reason of each read that did not come back" | SRC:18 | covered (Task 7) |
| INF-029 | "The assumptions file says which of the five event types were seen in the three cases." | SRC:19 | covered (Task 10) |
| INF-030 | "The final record gives its full path and says the worktree must not be removed before the folder is copied." | SRC:20 | covered (Task 10); weakness D-M7 |
| INF-031 | "It reads "one file per line of `cases.jsonl`"." | SRC:21 | covered (Task 8) |

Union coverage: 30 of 31 (0.97); the one row not fully covered is INF-022. This overrides the coverage table written before the reviewers ran, which marks INF-022 covered and gives 31 of 31 (MATRIX:179-184); finding D-M2 is the reason. Parsed coverage: not defined (no labelled ids).

## Deviations

### Deviation D-M1: Task 2 would freeze a false fingerprint history and a false date into the analysis plan

- **Location:** PLAN:65, PLAN:68
- **Mapped tasklist item:** Task 2
- **Spec section:** FROZEN:15, FROZEN:21, FROZEN:28
- **Evidence:** PLAN:65 "the package `TASK-WF-amendTheFrozenPl-20261226-223033` keeps the fingerprint before this change, and the first package keeps the first one". FIRSTSHA:1 holds `b535e15be2703fc62e33cd682828a5fdf3aa3d2e396f77b258d01ac1b6fb2cce`. FROZEN:28 "The fingerprint before this change was sha256 `b535e15be2703fc62e33cd682828a5fdf3aa3d2e396f77b258d01ac1b6fb2cce`". FROZEN:21 "The first fingerprint was sha256 `18261e4c280e2e8eb7fa506655a7448e5d7fbeaba5f77dfa287cdc2953b1a0e7`". FROZEN:15 "the package that made the latest change to this plan (the entry of 2026-12-26 below)". PLAN:68 "Nothing else in `plan.md` changes." PLAN:23 "Any later change is a new plan change with a new fingerprint and needs the coordinator's word first."
- **Classification:** drift
- **Classification rationale:** Blocking (Decision): the first package's file holds the second fingerprint, not the first, so the sentence Task 2 writes is false; Task 2 also swaps the package name and leaves the bracket with the old date, so the frozen plan would say that this package made the change of 2026-12-26. The acceptance lines of Task 2 (PLAN:70-75) test neither sentence, and a correction after the freeze is another plan change. Found by reviewer 1; the dated bracket was added in the debate.
- **Default remediation:** PLAN:65 says "three changes": (1) this package holds the current fingerprint, the package `TASK-WF-amendTheFrozenPl-20261226-223033` keeps the fingerprint from before this change, and the first package keeps the fingerprint from before the 2026-12-26 change; (2) the sentence about the record of Task 3, as now; (3) the bracket names the date of the new entry. One acceptance line is added: "What the status paragraph says of each older package matches that package's `plan.sha256`, and the bracket carries the date of the new entry."

### Deviation D-M2: Task 9 lets the part complete with failed reads

- **Location:** PLAN:178, PLAN:182
- **Mapped tasklist item:** Task 9
- **Spec section:** SRC:9
- **Evidence:** PLAN:178 "When any line of a group other than "unreadable" carries a flag, the coordinator decides whether round 1 is run again before part 4". COLLECT:1993-1996 `if {"issue", "timeline"} & set(case["read_failed"]): return UNREADABLE_GROUP`: a claim is in the group "unreadable" exactly when the read of its issue or its timeline failed. PLAN:182 "When that total outside the group "unreadable" is above zero, the file quotes the coordinator's decision word for word with its message id, and the task is not complete before that message exists." SRC:9 "flags that remain after one rerun are reported as a collector fault (a new plan change and round 1 again)". PLAN:178 "the coordinator then decides between a collector repair (a new plan change: Tasks 1 to 4 again, then round 1 again) and going on with those claims".
- **Classification:** drift
- **Classification rationale:** Blocking (Decision): three ways to close the part with failed reads. (a) Failed reads of an issue or a timeline need no decision at all, and the request has no such exception. (b) When the coordinator decides against a rerun, the acceptance line is met by quoting that answer. (c) After one rerun the plan offers "going on", which the request does not. Found by both reviewers; (a) and (b) were added by the probe.
- **Default remediation:** PLAN:178 and the acceptance line PLAN:182 say: "When any line of any group carries a flag, the coordinator decides on a rerun before part 4. The one rerun is one completed round 1 with exit code 0; every flag in its lines counts, new ones included. When the coordinator decides against a rerun, or a flag is left after the rerun, this task is not complete: the worker reports the claim numbers and flags as a fault of the collector or of the read and stops. The way on is a new plan change on the coordinator's word (see D-M3) and round 1 again; how a read that can never succeed is treated is decided by the coordinator in that plan change. With no flag at all, the record says that no decision was needed."

### Deviation D-M3: The way on that Tasks 9 and 10 name cannot be carried out

- **Location:** PLAN:178, PLAN:196
- **Mapped tasklist item:** Task 9, Task 10
- **Spec section:** SRC:9, SRC:10
- **Evidence:** PLAN:196 "the way on is a collector repair, which is a new plan change (Tasks 1 to 4 again) and round 1 again". PLAN:105 "No file under `.dev/eval-workspaces/exp-claim-preflight/raw/` exists yet, or the file says which files exist and why they are not real claim data." PLAN:95 "This task is the stop before any real data." PLAN:66 "the words "made before any real data was collected"" and "the fingerprint before this change (sha256 `4195e8ec75df0d511f6330db01c605d738aaf1872c2d294a124251da9eb7b164`)".
- **Classification:** drift
- **Classification rationale:** Blocking (Decision), grade ruled by the orchestrator (one advocate Blocking, one Medium): after round 1 the folder `raw/` holds real claim data, so the acceptance line PLAN:105 cannot pass; run again, Task 2 would write "made before any real data was collected" and the old fingerprint as the one before the change, both false by then, and Task 3 would overwrite this package's fingerprint file. [INFERRED] The Medium grade rests on the fact that the replay stops at PLAN:105, before any GitHub read; the ruling is that an ordered way on that cannot be carried out changes what the worker does next. Found by the debate's probe.
- **Default remediation:** At PLAN:178 and PLAN:196: "A plan change after round 1 is not made by running Tasks 1 to 4 of this plan again. This task stays not complete, the worker reports, and the change gets its own plan and task package on the coordinator's word, with its own fingerprint and freeze, and round 1 again with the same collection date and claim list."

### Deviation D-M4: A second run deletes the saved replies of the first run before it reads again

- **Location:** PLAN:146, PLAN:161, PLAN:178
- **Mapped tasklist item:** Task 7, Task 8, Task 9
- **Spec section:** n/a
- **Evidence:** COLLECT:229-230 `if folder.exists(): shutil.rmtree(folder)`: the collector removes the folder of a read before it reads. COLLECT:1891 `_collect_round1(raw, claims)`: a rerun of round 1 reads the issue, timeline, blocker and pull request replies of every claim again (it reuses the saved claim list). PLAN:146 "asks the coordinator for one rerun of the same command". PLAN:161 "the same command is run again only on the coordinator's word". PLAN:183 "the file and `./artifacts/t8-round1.md` hold the values of the last run and, under their own heading, those of the earlier run".
- **Classification:** drift
- **Classification rationale:** Blocking (Safety), grade ruled by the orchestrator (one advocate Blocking, one Medium): a read that fails in the rerun replaces a good first reply, and the plan keeps only the record values of the earlier run, not its replies. [INFERRED] GitHub's answer may have changed between the two runs. A safety finding is not lowered because the case is unlikely. Found by the debate's probe.
- **Default remediation:** "Before any rerun of the trial or of round 1 the coordinator copies `raw/`, `cases.jsonl`, `prs.jsonl`, `raw.sha256` and `reader-cases.sha256` (those that exist) to a named folder outside the repository, and the record gives its full path. No rerun starts before that copy exists."

### Deviation D-M5: The development branch is fetched too early (Medium)

- **Location:** PLAN:128
- **Mapped tasklist item:** Task 6, Task 8
- **Spec section:** n/a
- **Evidence:** PLAN:128 "Command: `git fetch origin`. Round 1 never fetches and stops when the local tip of `integration` differs from the one GitHub reports". COLLECT:1819-1822 "the local integration branch is not at the tip GitHub reports: fetch it, then rerun".
- **Classification:** drift
- **Classification rationale:** Medium: the fetch runs in Task 6, before the trial, and neither Task 8 nor a rerun fetches again, so a merge in between stops round 1 after all its GitHub reads.
- **Default remediation:** The coordinator fetches right before every round 1 command, a rerun included. This narrows the gap; a merge during the reads can still stop the run.

### Deviation D-M6: The trial pull requests are picked without regard to list length (Medium)

- **Location:** PLAN:127
- **Mapped tasklist item:** Task 6, Task 10
- **Spec section:** SRC:11
- **Evidence:** PLAN:127 "the three with the highest numbers and the two with the lowest". PLAN:203 ""Confirmed" only with three or more of the first kind and none of the second."
- **Classification:** drift
- **Classification rationale:** Medium: "confirmed" for the long-list assumption needs three lists of more than 100 entries, and nothing in the selection looks for them. No pull request size was looked at in this review.
- **Default remediation:** The plan says that "not confirmed" is an accepted result of this selection for that assumption; no new query is added.

### Deviation D-M7: The keep-the-worktree warning is incomplete and can go unwritten (Medium)

- **Location:** PLAN:210
- **Mapped tasklist item:** Task 10
- **Spec section:** SRC:20
- **Evidence:** PLAN:210 "gives the full path of the folder `raw/`". PLAN:185 "says for each whether it may enter git by the rule of section 4 of `plan.md` (at most 1000 lines and at most 200000 bytes) or stays out". COLLECT:1919-1924 "raw.sha256 holds no line for this collector as it is now: round 1 must be run again". PLAN:190 "Depends on: Task 9".
- **Classification:** drift
- **Classification rationale:** Medium: `raw.sha256` may also stay out of git, and the second collection round refuses to run without it. The warning is written only in Task 10, which runs after Task 9, so a stop in Tasks 8 to 10 leaves no record of it.
- **Default remediation:** A line in the Constraints, next to PLAN:25: "Once `raw/` holds round 1, every report of this part, a stop included, gives the full path of `raw/` and of every file kept out of git, and says that the worktree must not be removed before they are copied." PLAN:210 names every file kept out of git.

### Deviation D-M8: Task 7 says more about a failed call than the collector knows (Medium)

- **Location:** PLAN:146
- **Mapped tasklist item:** Task 7
- **Spec section:** SRC:18
- **Evidence:** PLAN:146 "A reason of `runner_error`, `runner_failed` or `not_json` is a failed call, not an answer of GitHub about the data". COLLECT:243-244 `if failed is None and (code != 0 or not isinstance(text, str)): failed = "runner_failed"`.
- **Classification:** drift
- **Classification rationale:** Medium: the collector sets `runner_failed` for every call that ends with an error code, whatever the reason. The one rerun and the result stay the same.
- **Default remediation:** The sentence says that the reason alone does not show why the call failed, so the worker reports it and asks for the one rerun.

### Deviation D-M9: A claim that sits on a pull request may fail its blockers read on every run (Medium, open verification)

- **Location:** PLAN:178
- **Mapped tasklist item:** Task 4, Task 9
- **Spec section:** n/a
- **Evidence:** COLLECT:63-71 "issue(number: $number) { blockedBy(first: 100, after: $cursor)": the blockers query asks for an issue. COLLECT:1781-1787 `blocked = graphql(QUERIES["blocked_by"], _number_vars(number), ...)`: it is sent inside the loop over every claim that starts at COLLECT:1776. COLLECT:1430-1440 `except ReplyFieldMissing: failed.add("blockers")`.
- **Classification:** drift
- **Classification rationale:** Medium: [INFERRED] NOT VERIFIED that GitHub refuses this query for a pull request number, and that any real claim sits on a pull request; both need a GitHub read. With D-M2 repaired, one such claim would keep Task 9 open. Found by the debate's probe.
- **Default remediation:** Task 4's message to the coordinator names this risk and asks for a decision before the freeze: verify it, order a collector fix with tests before the freeze, or approve that Task 9 counts and lists a `blockers` flag on a line whose `is_pull_request` is true without a rerun. Without that approval, quoted in the record, the flag falls under the rule of D-M2.

### Deviation D-M10: The rule for the three hand-checked cases has no answer for an empty group (Medium)

- **Location:** PLAN:192
- **Mapped tasklist item:** Task 10
- **Spec section:** SUB:25
- **Evidence:** PLAN:192 "the first claim of the group "to be read", the first claim of the group "presumed good"". SUB:25 "Three cases are compared by hand with their GitHub pages and agree."
- **Classification:** drift
- **Classification rationale:** Medium, grade ruled by the orchestrator (one advocate Blocking, one Medium): when one of the two groups is empty the rule names no case, while the part asks for three. Found by the debate's probe.
- **Default remediation:** "When a group is empty, the next claim in the order is taken instead; no case is taken twice; with fewer than three first claims the task stops and the worker reports."

### Notes

- M11 (Note): PLAN:167 asks for "the summary line" of `sha256sum -c raw.sha256`; when every file matches, the command prints one OK line per file and no summary. Fix: record the exit code and the number of OK lines.
- M12 (Note): a rerun of round 1 removes the lines of changed claims from `reader-cases.sha256` until each is read again (COLLECT:1858-1866); this is designed, and no claim is read in this part.
- M13 (Note): "the first claim after those two" (PLAN:192) can be read two ways. Fix: "after the later of those two in the order".
- M14 (Note): after Task 2 the entry of 2026-12-26 in FROZEN:28 still says that "the fingerprint file named in the first paragraph of this section holds the hash"; it is a dated record and stays as written.
- M15 (Note, about this review's record, not the plan): the coverage table has no row of its own for the comparison of the comment count with the limit and its stop rule, for the date comparison, and for the two allowed output folders (MATRIX:59-64, MATRIX:139-152); the plan holds all three (PLAN:27, PLAN:130-133).

## How the review ran

- Tier 2, shared review panel: 2 reviewers resolved of 2 requested (reviewer 1: analyzer on the sonnet class, 10 findings; reviewer 2: qa on the haiku class, 2 findings).
- Blind calibration of both cards: 0.76 and 0.75 (mean 0.755), 12 of 12 findings calibrated; cluster agreement 0.719.
- Debate (`/sc:adversarial`, two rounds, a fault-finding probe with 13 entries and a response round): 9 of 9 points agreed (1.0); base card reviewer 1; 12 of 12 planned merge changes applied; 15 merged findings. Three grades (D-M3, D-M4, D-M10) were ruled by the orchestrator because the advocates differed.
- Which model answered: the reviewer on the haiku class was answered by another model than the one asked for (its session log names `gpt-6.1-sol`). This review makes no claim that the two reviewers are independent in a verified way.
- The reviewers ran no command and read nothing from GitHub. The comment count was not measured again in this review. The review with GLM 5.4 was not run (coordinator: "The GLM review is skipped: that model is out of quota until 2026-12-31.").

## Dropped citations (evidence check)

No citation of 112 was dropped; all 112 were read again and hold (31 requirement rows, 71 in the deviations, 8 in the notes, and the two references the validator's corrections added, MATRIX:179-184 and COLLECT:1776, which it had read itself). A check that drops nothing is itself marked in the audit log (`zero-drop-flag: true`), so it can be spot-checked.

- The evidence validator corrected four statements that held but were imprecise, and the text above carries the corrections: the tagged sentence of D-M3 (the replay stops before any GitHub read, not before any write), the description of COLLECT:1891 in D-M4 (a rerun reuses the saved claim list), the line of the loop in D-M9 (COLLECT:1776), and the coverage figure (this report overrides the coverage table for INF-022).
- The four citations that the automatic pre-check flagged as files outside the input list were read again and hold.
- No finding was dropped.

## Inferred-claim audit

- `citations_inferred: 3` (D-M3, D-M4, D-M9, each tagged `[INFERRED]`)
- Inferred-fraction: `3 / 112` = 0.03

## Recommendations

### Recommendation R-001: Repair the four blocking findings on a copy of the plan

- **File:** .dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-001835/TASK-WF-part3Of8OfIssue-20261227-001835.md
- **Change:** Apply the default remediation of D-M1 to D-M4 (Tasks 2, 7, 8, 9 and 10), one finding per edit, and place the result as a new package.
- **Verifier:** A re-review of the placed plan by a reviewer that did not write it finds none of the four open.
- **Linked deviation(s):** D-M1, D-M2, D-M3, D-M4
- **Priority:** P0

### Recommendation R-002: Repair the six Medium findings in one separate pass

- **File:** the plan of the placed package
- **Change:** Apply the default remediation of D-M5 to D-M10 (Tasks 4, 6, 7, 8 and 10 and the Constraints) once no blocking finding is open.
- **Verifier:** The single final review of the placed plan.
- **Linked deviation(s):** D-M5, D-M6, D-M7, D-M8, D-M9, D-M10
- **Priority:** P1
