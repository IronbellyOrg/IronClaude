```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.71
citations_total: 67
citations_revalidated: 67
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 67`: the policy name is `sampled` because there are more than 20 citations, but the sample was the whole set: every citation was re-read.
> - `citations_dropped: 0`: drops observed in the sample.
> - `citations_dropped_extrapolated: 0`: population estimate; recording only.
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

# Review before the work starts: replacement plan for sub-issue 1863 (row shapes, notes reader and draw)

## In plain words

Background: this is the second review of the plan for part 1 of 8 of the finding follow-ups experiment (issue 1674, sub-issue 1863): a small reader for saved review notes and a draw of 30 plus 3 finished task packages. The first plan failed its review with four blocking findings and was written again from scratch. This review reads the replacement, `.dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/TASK-WF-subIssue1863Part-20261225-153000.md`, before anything is built. Two reviewers read it, their results were debated and merged, and every quoted line was read again by a separate checker. The result is FAIL with one blocking finding, two medium findings and one note. All four earlier blocking findings are repaired.
What each answer does: No answer needed. The plan goes to the repair step, which corrects the one blocking finding on a copy of the plan; the repaired plan is reviewed again before anyone is asked to approve it.
Risks: if the plan were built as written, its last check would pass while the change carried a generated file of 1,189 lines that the plan's own size limit forbids, together with 25 other files that no requirement names. The two reviewers were asked to run on two different models; what each helper reports about itself and what its session record names do not agree with the models asked for, so no independence between the reviewers is claimed.

Names used below: "plan" is the file above. "Source" is `source.md` beside the plan. "Sub-issue" is `.dev/issues/1674/sub-issues/01-notes-reader-and-draw.md`. "Merged requirements" is `.dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md`. "The folder" is `.dev/brainstorms/20261225-140602-finding-followups-experiment/`. "The long file" is `adversarial/adversarial/scoring-record.json` in the folder, a generated score record of an earlier debate. "Pool commit" is commit `74166bceb2780e625b227a91e27f94e844af838e`. "Staged" means added to the list of files the next commit will hold.

## Inferred requirements (Pass 2)

The plan's source carries no numbered requirement ids, so the 53 requirements below were taken by quote from the source text and the sub-issue (34 rows from the first review plus 19 from the first review's findings, which the source now carries). The last column is a word match against the plan's task text, not a judgement: 44 of 53 rows matched a task (0.8302). The 9 unmatched rows were read by hand; each is covered by plan text the word match did not catch (mostly in the Constraints section, which is not task text), and none is a finding.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | build schema.py (six row shapes) | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:1 | Task 1 |
| INF-002 | notes.py (notes reader, landing commits, six path rules, hash draw of 30 plus 3 packages, cap of 20, cases.json) | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:1 | Task 4 |
| INF-003 | with test_schema.py and test_notes.py in .dev/eval-workspaces/exp-finding-followups/ | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:1 | no word match |
| INF-004 | tests written first | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:1 | Task 1 |
| INF-005 | build exactly what the sub-issue file lists and nothing of parts 2 to 8 | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:1 | Task 4 |
| INF-006 | the pull request also adds the specification files under .dev/brainstorms/20261225-140602-finding-followups-experiment/ | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:1 | no word match |
| INF-007 | Runner test command: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q and uv run ruff check .dev/eval-workspaces/exp-finding-followups/ | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:1 | Task 1 |
| INF-008 | `schema.py`, written first: the six row shapes used by every later part (finding, issue, answer, draft, rating, usage) with fixed field names. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:15 | Task 1 |
| INF-009 | A row with an unknown or renamed field is refused. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:15 | Task 1 |
| INF-010 | Lists the notes files from the git tree of the pool commit `74166bceb2780e625b227a91e27f94e844af838e`, not from the working folder. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:17 | Task 3 |
| INF-011 | Reads a line as a finding when, after an optional `A<k> r<k>-<j>` tag and an optional finding id, the next word is `medium`, `minor`, `note` or `low`. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:18 | Task 2 |
| INF-012 | Lines starting with `superseded ` and dispute lines are skipped and counted. Every other non-empty line after line 1 is kept as "unparsed" with its file and line number. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:18 | Task 2 |
| INF-013 | Gives each finding a stable id (package, task, line number) and finds its landing commit: the first-parent commit that added the notes file. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:19 | Task 4 |
| INF-014 | Resolves the path a finding cites with six rules, in order, and records which rule matched | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:20 | Task 3 |
| INF-015 | Pool: packages with at least one parsed finding that landed at least 7 days before the pool commit. A package's landing date is the latest landing commit among its notes files. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:21 | Task 4 |
| INF-016 | Draw: sort the pool by `sha256("1674:" + package name)`. Packages 1 to 15 are stage 1, 16 to 30 are stage 2, 31 to 33 are the trial run. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:22 | Task 4 |
| INF-017 | Cap: in a package with more than 20 findings, sort them by `sha256("1674:" + notes path + ":" + line number)` and keep the first 20. The rest are listed as "not assessed". | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:23 | Task 4 |
| INF-018 | Writes `cases.json`: the 33 packages, the finding ids kept, the unparsed lines, the packages the 7-day floor removed, the number of findings per age group (7 to 13 days, 14 to 20 days, 21 days and more) and the findings outside the cap. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:24 | Task 4 |
| INF-019 | Two runs give a byte-identical `cases.json`. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:29 | Task 4 |
| INF-020 | 30 cases and 3 trial packages, with no overlap. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:30 | no word match |
| INF-021 | For every notes file, findings plus skipped lines plus unparsed lines equal all non-empty lines after line 1. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:31 | Task 2 |
| INF-022 | `cases.json` lists the removed packages, the age groups and the "not assessed" findings. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:32 | Task 4 |
| INF-023 | pass with no network and no model call. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:33 | no word match |
| INF-024 | The diff touches only the experiment folder, the spec files under `.dev/brainstorms/20261225-140602-finding-followups-experiment/` and `.dev/tasks/`. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:34 | Task 4 |
| INF-025 | The documented form, `F1.1 note: ...`, `F1.1 medium (follow-up): ...` and `N1 note ...` all parse. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:38 | Task 2 |
| INF-026 | A `superseded ` line is skipped and counted. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:39 | Task 2 |
| INF-027 | `UNVERIFIED (as decided ...)` is listed as unparsed. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:40 | Task 2 |
| INF-028 | One case for each of the six path rules. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:41 | Task 1 |
| INF-029 | 25 findings are capped to the same 20 every time, and the other 5 are listed "not assessed". | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:42 | Task 4 |
| INF-030 | A package that landed 6 days before the pool commit is left out and appears in the list of removed packages. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:43 | Task 4 |
| INF-031 | A package with one notes file that landed 10 days before and one that landed 6 days before is left out. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:44 | Task 4 |
| INF-032 | Findings of 7, 14 and 21 days fall into the three age groups. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:45 | Task 4 |
| INF-033 | Every row shape refuses a renamed field. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:46 | no word match |
| INF-034 | The tests build a small made-up git repository in a temporary directory; they do not depend on this repository's history. | .dev/issues/1674/sub-issues/01-notes-reader-and-draw.md:48 | no word match |
| INF-035 | the row type is a position-only argument, `make_row(kind, /, **values)`, and one test builds a rating row with its `kind` field set | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:9 | Task 1 |
| INF-036 | stage by naming those three places (`git add .dev/eval-workspaces/exp-finding-followups/ .dev/brainstorms/20261225-140602-finding-followups-experiment/ .dev/tasks/`, never `git add -A` or `git add .`) | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:10 | Task 4 |
| INF-037 | save `git diff --cached --merge-base origin/integration --name-only` as `./artifacts/t4-scope.log`; the check passes only when the list is not empty and every line starts with one of the three places | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:10 | Task 4 |
| INF-038 | `.dev/issues/` is not an allowed place; untracked folders that are not staged are neither read nor deleted | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:10 | Task 4 |
| INF-039 | before the pool is built and before the cap, for every notes file at the pool commit, findings plus skipped lines plus unparsed lines must equal a count taken from the raw file text by code that does not call the parser | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:11 | Task 4 |
| INF-040 | the run records the number of files checked, the number of mismatches (which must be 0) and the totals | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:11 | Task 4 |
| INF-041 | The per-package check (kept plus not assessed equals findings) stays for the 33 drawn packages. | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:11 | Task 4 |
| INF-042 | `git diff-tree --no-commit-id --name-only -r <landing>^1 <landing>`; when the landing commit has no parent, `git ls-tree -r --name-only <landing>` | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:12 | Task 3 |
| INF-043 | two tests: path rule 5 on a merge made after the main line moved and touched a second candidate file, and a notes file added in the first commit of the made-up repository | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:12 | Task 3 |
| INF-044 | Record the added plus removed lines of `git diff --cached --merge-base origin/integration --numstat` in `./artifacts/t4-scope.log`. | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:16 | Task 4 |
| INF-045 | Order: tests and lint pass; stage; scope check; size record; `uv run superclaude evidence check --staged`. | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:17 | Task 4 |
| INF-046 | The commit and `uv run superclaude evidence check --range origin/integration...HEAD` come after the plan, in the submit step. | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:17 | Task 4 |
| INF-047 | Strip trailing punctuation and extra line numbers before the path is read. | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:18 | no word match |
| INF-048 | Four real lines read `advisory note`, `impl-note note` or `caveat note` after the tag; say what they are. | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:19 | Task 2 |
| INF-049 | A line with no path had two possible answers (`unresolved` or an empty rule name). Pick one. | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:20 | Task 3 |
| INF-050 | No test fed an empty text or a one-line text | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:21 | Task 4 |
| INF-051 | The line that names the sub-issue file also says "GitHub issue 1863", because that file is not part of the change. | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:22 | no word match |
| INF-052 | Pass `-c core.quotePath=false` on git calls that print paths. | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:23 | Task 4 |
| INF-053 | Settle whether that means all notes files or the drawn packages. | .dev/tasks/to-do/TASK-WF-subIssue1863Part-20261225-153000/source.md:24 | no word match |

## Findings

Every finding below is Grounded: each rests on quoted lines of the plan and of the specification files, and the counts named were measured with read-only commands during the debate.

### Blocking

**M1. Blocking (Decision): the staging command of the last check puts a generated file of 1,189 lines into the change, against the plan's own limit.**
- What is wrong: plan line 146 stages the whole folder by name, and plan line 28 has the later submit step stage "the same three places again". The folder holds 28 files that are all untracked today; one is the long file, with 1,189 lines. Plan line 27 says "No generated file in the change exceeds 1,000 lines or 200,000 bytes." No planned check notices: the size check of plan line 142 measures only `cases.json`, and the repository's evidence check treats files under `.dev/brainstorms/` as planning documents and lets them through. So every check passes and the forbidden file is in the change.
- Why it is blocking: the conflict is inside the plan (line 146 against line 27), and correcting it changes a named command and its acceptance check. Repository practice is not the reason: ten files of the same name are already tracked, nine of them over 1,000 lines.
- What the texts ask for: source line 1 says "the pull request also adds the specification files under" the folder, and sub-issue line 34 says "the spec files under" the folder. Neither names the folder's other 26 files. The limit of plan line 27 comes from merged requirements line 287.
- Citations: plan:146, plan:28, plan:27, source.md:1, sub-issue:34, merged-requirements.md:287.
- Found by: reviewer 1 F1 (and the first-pass reading of this session). Reviewer 2 missed it. The fix text was rewritten in the debate: both sides ended with "stage the two specification files by name", and an independent fault-finder then found that the first agreed fix text contradicted another sentence of the same check, which the final text repairs.

### Medium

**M2. Medium: the plan does not say that the list of packages removed by the 7-day age limit holds only packages with a finding.** Plan line 126 opens with "Pool: packages with at least one parsed finding", but its next sentence sends any "package with a younger age" to the removed list, and the test of plan line 137 has no case for a package without findings, so it cannot tell the two readings apart. Sub-issue line 21 applies the limit to "packages with at least one parsed finding". At the pool commit no package has only empty notes files; a package whose lines are all skipped or unparsed is possible and could not be counted, because the parser does not exist yet. Citations: plan:126, plan:137, sub-issue:21. Found by reviewer 1 F2 (the reviewer cited sub-issue line 22; the rule is on line 21).

**M3. Medium: the on-repository check cannot show that the file lister missed a notes file.** Plan line 142 passes when `files` "equals the number of paths `list_notes` returns", which is the plan's own lister, and mentions the count 784 without requiring it. The made-up-repository test of plan line 105 limits the risk. Citations: plan:142, plan:105. Found by reviewer 1 F3 (graded as a note there; both debate sides ended at Medium).

### Notes

**N1. Note, about the review's requirement table; no plan text changes.** The table above has no row for the 2,000 changed-line limit of the whole experiment that source line 16 names; it has only the row for recording the count. The plan carries the limit in line 27 and records this part's share in line 147. Citations: source.md:16, plan:27, plan:147. Found by reviewer 2 F1.

## Checked and found sound

- The four blocking findings of the first review are repaired: the row-type argument, staging by name with a list of staged files, the line count over every notes file, and the file list of a merge commit with both tests.
- The medium findings and notes of the first review each have matching plan text.
- The row fields, the path rules, the draw, the cap and the roles match the sub-issue and the design specification.
- Measured during the debate: 784 notes files in 149 packages at the pool commit; nothing is staged today and the folder is wholly untracked; neither specification file points at any of the folder's other files, so staging only the two specification files breaks no link.

## How the review ran

- Two reviewers were asked for: Claude Sonnet 5.6 as analyzer and Claude Haiku 5.5 as tester. Reviewer 1 reports itself as `claude-gw-tier1b[1m]` and its session record names `claude-sonnet-5-6`. Reviewer 2 reports itself as `claude-fable-5-2` and its session record names `gpt-6.1-sol`. This report does not say which of these is right and claims no independence between the two reviewers.
- A separate grader re-scored each reviewer's result without seeing how it was formed: 0.76 and 0.66; all 4 findings were scored.
- The two results were debated and merged by the debate pipeline: two rounds, an independent fault-finder pass with 16 rows, and one forced extra round, because the fault-finder found one defect of the highest grade in the first agreed fix text. Agreement at the end: 7 of 7 points (1.00); base: reviewer 1. The debate names no judge; the one scoring disagreement was reconciled by this session.
- Review depth was standard. Not run: any test (there is no code yet), any staging command, any staged move.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 67` = 0.00

## Recommendations

### Recommendation R-001: Stage the two specification files by name and say what is left out
- **File:** the plan, lines 146, 28 and 26
- **Change:** (1) Plan line 146, whole line replaced by: "- Scope check of the change, after the tests and the lint pass: the allowed paths are staged by name with `git add .dev/eval-workspaces/exp-finding-followups/ .dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md .dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md .dev/tasks/` (never `git add -A`, never `git add .`). The output of `git -c core.quotePath=false diff --cached --merge-base origin/integration --name-only --no-renames` is saved as the first part of `./artifacts/t4-scope.log`. The check passes only when that list is not empty, both specification paths named in the command are in it, and every line starts with `.dev/eval-workspaces/exp-finding-followups/` or `.dev/tasks/`, or is exactly one of those two specification paths; any other staged path under `.dev/brainstorms/20261225-140602-finding-followups-experiment/` fails the check. No line starts with `.dev/issues/`, `src/`, `tests/` or `.claude/`. Untracked folders that were not staged are neither read nor deleted." (2) Plan line 28: "that step stages the same three places again" becomes "that step stages the same paths again (the experiment folder, the two specification files, `.dev/tasks/`)". (3) Plan line 26, added after its last sentence: "The folder's other 26 files (the debate folder `adversarial/`, `seed-brief.md` and `return-contract.yaml`) are not part of this change; they stay untracked and untouched, and no task reads them. This narrows the command of source line 10 to what acceptance check 6 of the sub-issue (GitHub issue 1863) names. Whether they go into git is a separate decision outside this plan. One of the 26, the generated file `adversarial/adversarial/scoring-record.json`, is over the limit of the next constraint and is listed here as left out of the change: measured on 2026-12-25, before any task runs, at 1,189 lines, 43,960 bytes, sha256 `89977ef3c92204eff3d7a6ab44f159622ed580c38530bfbb36cc12fb52f7a11b`." Plan lines 21 and 27 stay as they are.
- **Verifier:** `./artifacts/t4-scope.log` lists both specification paths and no other path under the folder.
- **Linked deviation(s):** M1
- **Priority:** P0

### Recommendation R-002: Say which packages enter each list
- **File:** the plan, lines 126 and 137
- **Change:** in plan line 126, "A package with a younger age goes to the list of packages the floor removed, with its age. A package with a notes file that has no landing commit goes to a separate list." becomes "A package with at least one parsed finding and a younger age goes to the list of packages the floor removed, with its age. A package with at least one parsed finding and a notes file that has no landing commit goes to a separate list and to no other list. A package with no parsed finding is in no list." Plan line 137 gets this added at its end, before the full stop: "; a package that landed 6 days before the pool commit and has no parsed finding is in neither the pool nor `removed_by_floor`".
- **Verifier:** the added test case is named in the Task 4 acceptance criteria.
- **Linked deviation(s):** M2
- **Priority:** P1

### Recommendation R-003: Require the file count 784
- **File:** the plan, line 142
- **Change:** "(`files` equals the number of paths `list_notes` returns; a read-only count on 2026-12-25 found 784)" becomes "(`files` equals 784, which is also the number of paths `list_notes` returns)".
- **Verifier:** `./artifacts/t4-cases-run.log` shows `files` 784 and `mismatches` 0.
- **Linked deviation(s):** M3
- **Priority:** P1
