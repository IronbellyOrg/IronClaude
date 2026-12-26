```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.81
citations_total: 43
citations_revalidated: 43
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 43`: the policy name is `sampled` because there are more than 20 citations, but the sample was the whole set: every citation was re-read.
> - `citations_dropped: 1`: drops observed in the sample.
> - `citations_dropped_extrapolated: 1`: population estimate; recording only.
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

# Review before the work starts: plan for sub-issue 1864 (save the issue list once and match findings against it)

## In plain words

Background: this is the first review of the plan for part 2 of 8 of the finding follow-ups experiment (issue 1674, sub-issue 1864). Part 2 saves the GitHub issue list once and then matches review findings against the saved copy: a list of the 5 best-matching issues per finding (the "shortlist"), a check that a quoted sentence really is in an issue, and a test that made-up findings can locate the issue they paraphrase (the "known-match check"), which must pass before the experiment's inputs are frozen. The plan is `.dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/TASK-WF-subIssue1864Part-20261225-190900.md`. Two reviewers read it, their results were debated and merged, and every quoted line was read again by a separate checker. The result is FAIL with two blocking findings, seven medium findings and one note.
What each answer does: No answer needed. The plan goes to the repair step, which corrects the two blocking findings together on a copy of the plan; the repaired plan is reviewed again before anyone is asked to approve it.
Risks: built as the plan is written, the known-match check can pass when nobody could find the issue, and after only one of the two repairs it can refuse a correct snapshot. Nobody ran a test or a GitHub call for this review. The two reviewers were asked to run on two different models; what each helper reports about itself does not agree with the models asked for, so no independence between the reviewers is claimed.

Names used below: "plan" is the file above. "Source" is `source.md` beside the plan. "Work order" is `.dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md`. "Requirements" is `.dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md`. "Merged card" is `.dev/reflect/pre-subIssue1864-20261225191500/adversarial/merged-card.md`, the debate's merged result, which holds every fix text word for word. "Index" is a file with one line per issue (number, state, title). In the plan the known-match check is the function `known_match`, the index search is `index_hits` and the shortlist is `shortlist`.

## Inferred requirements (Pass 2)

The plan's source carries no numbered requirement ids, so the 36 requirements below were taken by quote from the source text and the work order. The last column is a word match against the plan's task text, not a judgement: 26 of 36 rows matched a task (0.7222). The 10 unmatched rows were read by hand; each is covered by plan text the word match did not catch, and none is a finding. Note N1 says which requirement-bearing text has no row here.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | build issues.py (one read-only issue list snapshot through a single gh argument list | .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/source.md:1 | Task 4 |
| INF-002 | stop at 5000 rows or on a failed read | .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/source.md:1 | Task 1 |
| INF-003 | snapshot plus index plus one file per issue under local/issues/ | .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/source.md:1 | Task 2 |
| INF-004 | shortlist of 5 per finding | .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/source.md:1 | Task 3 |
| INF-005 | word-for-word quote check with the minimum size | .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/source.md:1 | Task 3 |
| INF-006 | known-match check | .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/source.md:1 | Task 4 |
| INF-007 | with test_issues.py in .dev/eval-workspaces/exp-finding-followups/ | .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/source.md:1 | Task 2 |
| INF-008 | tests written first on made-up issues with no network and no model call | .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/source.md:1 | no word match |
| INF-009 | reuse schema.py of part 1 | .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/source.md:1 | no word match |
| INF-010 | build exactly what the sub-issue file lists and nothing of parts 3 to 8 | .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/source.md:1 | no word match |
| INF-011 | keep the change small: parts 2 to 8 together may add at most 953 changed lines | .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/source.md:1 | no word match |
| INF-012 | Runner test command: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q and uv run ruff check .dev/eval-workspaces/exp-finding-followups/ | .dev/tasks/to-do/TASK-WF-subIssue1864Part-20261225-190900/source.md:1 | Task 4 |
| INF-013 | All files go into `.dev/eval-workspaces/exp-finding-followups/`. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:13 | Task 2 |
| INF-014 | Snapshot: one call with the argument list of `gh issue list --repo IronbellyOrg/IronClaude --state all --limit 5000 --json number,title,state,body,url`. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:16 | Task 1 |
| INF-015 | The script stops if it receives 5,000 rows (the list may be cut short) and stops on a failed read; a failed read is never treated as "no issues". | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:16 | Task 1 |
| INF-016 | Writes the snapshot, an index file with one line per issue, and one file per issue into `local/issues/` | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:17 | Task 2 |
| INF-017 | Shortlist: for a finding, the 5 best issues: first those that name the cited path or file name, then by shared words. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:18 | Task 3 |
| INF-018 | Each entry carries title, state and the first 500 characters of the body. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:18 | Task 3 |
| INF-019 | Quote check: says whether a quote exists word for word in a named issue. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:19 | no word match |
| INF-020 | A quote counts only when it is at least one full line or at least 20 characters that are not spaces. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:19 | Task 3 |
| INF-021 | Known-match check: given made-up findings that paraphrase a real issue without naming its path, reports whether that issue is in the shortlist of 5 or can be found through the index. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:20 | Task 4 |
| INF-022 | Part 7 refuses to freeze unless this passes for at least 5 such findings. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:20 | no word match |
| INF-023 | The saved snapshot has as many issues as the reply had rows. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:25 | no word match |
| INF-024 | The same finding always gets the same 5 issues. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:26 | no word match |
| INF-025 | The index has one line per issue and there is one file per issue. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:27 | Task 2 |
| INF-026 | No quote under the minimum size is accepted. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:28 | Task 3 |
| INF-027 | The only `gh` argument list in the code is the read above; there is no GitHub write anywhere. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:29 | Task 3 |
| INF-028 | pass with no network and no model call (the tests use made-up issues) | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:30 | no word match |
| INF-029 | An issue that names the cited file ranks above one that shares only words. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:34 | Task 3 |
| INF-030 | A quote that is not in the issue is refused. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:35 | Task 3 |
| INF-031 | A quote of 19 characters that are not spaces and less than a full line is refused; one of 20 is accepted. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:36 | Task 3 |
| INF-032 | A made-up finding that paraphrases an issue without naming its path has that issue in its shortlist of 5 or is found through the index, and the known-match check fails when it is not. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:37 | Task 4 |
| INF-033 | 5,000 rows stop the script. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:38 | Task 1 |
| INF-034 | A failed read stops the script and yields no empty snapshot. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:39 | no word match |
| INF-035 | A search of the code finds exactly one `gh` argument list. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:40 | Task 1 |
| INF-036 | `schema.py` from part 1. | .dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md:44 | Task 3 |

## Findings

Every finding below is Grounded: each rests on quoted lines of the plan, the work order and the requirements. The numbers named under "Checked and found sound" were measured with read-only commands during the debate.

### Blocking

**M1. Blocking (Decision): the index search matches almost anything, so the known-match check can pass when nobody could find the issue.**
- What is wrong: plan line 97 defines the index search as "the numbers of the issues whose `index_line` shares at least 2 words (by `words`) with `finding["text"]`". Plan line 77 says a word is any of "the set of lower-case runs of at least 3 letters, digits or underscores", so "the" plus "and" is enough for a match. Plan line 55 says the index line is "the issue number, the state and the title joined by one tab character", so "open", "closed" or a cited issue number count as shared words too.
- Why it is blocking: correcting plan line 97 changes the outcome of the gate "Without this the freeze is refused" (requirements line 93) and the required behaviour "the known-match check fails when it is not" (work order line 37). The freeze gate itself is in work order line 20.
- Citations: plan:97, plan:77, plan:55, requirements:93, work order:37, work order:20.
- Found by: reviewer 1 F1. The fix text was amended in the debate by the fault-finder's rows INV-001, INV-002, INV-004 and INV-006.

**M2. Blocking (Decision): the known-match check compares a number with a list of dictionaries, and its shortlist half is never proven.**
- What is wrong: plan line 98 says "A pair is found when the number is in `shortlist(finding, issues)` or in `index_hits(finding, issues)`". Plan line 78 says the shortlist returns its entries "each as a dictionary with `number`, `title`, `state` and `body`". A number is never equal to a dictionary, so written as the plan says the shortlist half is always false. Plan line 104 ends "the test asserts that the number is not in the shortlist", which is then true for every number. No check has a pair that is found only through the shortlist.
- Why it is blocking: the shortlist is the first-named path of the required behaviour "reports whether that issue is in the shortlist of 5 or can be found through the index" (work order line 20). Correcting plan line 98 changes that behaviour and the outcome of the freeze gate of requirements line 93. The two blockers depend on each other: once the index rule of M1 is tightened, a pair found only through the shortlist would be reported missing, and part 7 would refuse the freeze for a correct snapshot. M1 and M2 must be repaired together.
- Citations: plan:98, plan:78, plan:104, work order:20, work order:37, requirements:93.
- Found by: reviewer 2 F2. Reviewer 1's side conceded the point in round 2 of the debate.

### Medium

**M3. Medium: no check has an issue that is present and not reached.** The only check that expects a finding in `missing` is plan line 102 ("When one of the five expected issues is removed from the issue list, `passed` is false and `missing` holds that finding's `id`."); plan line 103 also expects `passed` false, but only because there are fewer than 5 pairs. Code that says "found" whenever the issue number is in the list passes all four checks of plan lines 101 to 104. Citations: plan:102, plan:103, work order:37. Found by reviewer 1 F2 (blocking there; both debate sides ended at Medium). The checker dropped the first wording of this finding ("the only failing case is plan line 102"); the sentence above is the corrected one. Repaired by the new text of plan line 102; needs no text of its own.

**M4. Medium: the single-`gh` test cannot fail before the code exists.** The test that the code holds only one `gh` command is in Task 4 (plan line 105), but the command is written in Task 1 (plan line 36, the constant `GH_ARGS`), so the test passes on its first run although plan line 106 says "The new tests were run once before the code and failed". The work order asks that "each must fail before the code exists" (work order line 32). Citations: plan:105, plan:36, plan:106, work order:32, work order:40. Found by reviewer 1 F3.

**M5. Medium: the default save folder is never tested.** Plan line 58 says `main` writes "into `local/issues/` beside `issues.py` when `out_dir` is not given". No check of plan lines 61 to 64 uses the default folder, so a default that is relative to the current directory would pass every check and would put all issue bodies in `local/issues/` at the repository root, which git does not ignore there. Citations: plan:58, plan:61-64, work order:17. Found by reviewer 1 F4.

**M6. Medium: the file-name-only half of the path rule is untested.** Plan line 78 defines the rule correctly ("the issue text holds the cited path or the file name"), but the check of plan line 82 does not say that the issue body holds only the file name, so a build that matches the full path only may pass it. Citations: plan:78, plan:82, work order:18. Found by reviewer 1 F5.

**M7. Medium: a half-written snapshot blocks a retry and can look complete.** Plan line 56 says `write_snapshot` "raises `RuntimeError` and writes nothing when `out_dir` already holds `snapshot.json`". The line states no write order (it only lists `snapshot.json` first), and the presence of `snapshot.json` is what refuses the next run, so a write that stops half way can leave `snapshot.json` in place with issue files missing. Citation: plan:56. Found by reviewer 1 F6.

**M8. Medium: a second run makes a second GitHub call before it refuses.** Plan line 58 says `main` "calls `fetch(run)`, then `write_snapshot`", and only `write_snapshot` looks for an existing snapshot (plan line 56). The work order calls the one read "the only GitHub call in the whole experiment" (work order line 9). Citations: plan:58, plan:56, work order:9. Found by reviewer 2 F1 (blocking there; reviewer 2's own side conceded the grade).

**M9. Medium (unverified, put off): Windows line endings in a quote.** Plan line 79 accepts a quote only when it "is found word for word in the issue text". If a saved issue body uses Windows line endings, a correct quote that spans two lines is not found. No real issue body was checked for this; a refused quote fails on the safe side. No plan text is proposed now; look again after the one real read in part 7. Citations: plan:79, work order:19. Found by reviewer 1 F7.

### Notes

**N1. Note, about the review's requirement table; no plan text changes.** The table above has no row for the ignored-folder and later-copy text of work order line 17, and no row from the requirements file (for example requirements lines 92 to 96). Those rows are already met by the plan or belong to later parts. Citations: work order:17, requirements:92-96. Found by reviewer 2 F3 (its citation of the table, lines 416 to 451 of its own brief, was confirmed by the checker).

## Checked and found sound

- Part 1's recorded 1,047 changed lines match its scope log, so the plan's total of 2,000 is the same limit as the 953 lines named in line 1 of the source.
- The issue fields of the plan match `schema.py` of part 1.
- The experiment folder's `.gitignore` covers its own `local/`; `local/issues/` at the repository root is not ignored (measured with `git check-ignore`).
- The installed `gh` 2.103.3 lists `--json`, `--limit` and `--state`. The five field names were not checked by a run.
- The bounds "at least 2 words", "shortlist of 5", "`checked` at least 5" and "at least 12 issues" can be met by one set of made-up issues.

## How the review ran

- Two reviewers were asked for: Claude Sonnet 5.6 as analyzer and Claude Haiku 5.5 as tester. Reviewer 1 reports itself as `claude-gw-tier1b[1m]`; reviewer 2 reports itself as `claude-fable-5-2`. This report does not say which name is right and claims no independence between the two reviewers.
- A separate grader re-scored each reviewer's result without seeing how it was formed: 0.86 and 0.80; all 10 findings were scored.
- The two results were debated and merged by the debate pipeline: two rounds, an independent fault-finder pass with 19 rows, and one forced extra round, because the fault-finder found one defect of the highest grade in the first agreed fix text. Agreement at the end: 8 of 8 points (1.00); base: reviewer 1. The debate names no judge; the four scoring disagreements were reconciled by this session.
- The checker re-read 43 citations: 42 kept, 1 dropped (the first wording of M3), and three wordings corrected (M5, M7, N1). All ten findings stand.
- Review depth was standard. Not run: any test (there is no code yet), any `gh` call, any staging command.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 43` = 0.00

## Recommendations

### Recommendation R-001: Repair the two halves of the known-match check together
- **File:** the plan, lines 97, 98, 102 and 104, and one new criterion after line 104
- **Change:** the texts marked M1 and M2 in the list below.
- **Verifier:** the repaired plan has a check that fails a build which compares a number with dictionaries, and a check that fails a build whose index search reads the whole index line.
- **Linked deviation(s):** M1, M2
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings in the one Medium pass
- **File:** the plan, lines 56, 58, 63, 64, 82, 91 and 105, one new criterion after line 44 and one after line 63
- **Change:** the texts marked M4 to M8 in the list below; M3 is repaired by plan line 102; M9 gets no text now.
- **Verifier:** each new criterion names a test that fails on the wrong build the finding describes.
- **Linked deviation(s):** M3, M4, M5, M6, M7, M8, M9
- **Priority:** P1

Fix texts, copied word for word from the merged card (section "Fix texts by plan line"):

- **After plan line 44, a new criterion (M4):** plan line 105 moved here with one change of words: "- A test reads the source text of every `.py` file in `.dev/eval-workspaces/exp-finding-followups/` whose name does not start with `test_`: the quoted word `"gh"` appears exactly once in `issues.py` and not at all in the others, and `issues.py` holds neither the string `shell=True` nor any of the words `create`, `edit`, `comment`, `close` or `delete` as a whole quoted string (for example `"delete"`)." Its first run fails because `issues.py` does not exist, which plan line 45 already records. Plan line 105 is removed from Task 4.
- **Plan line 56, whole line (M7, M8, M5):** "- `write_snapshot(rows, out_dir)`: raises `RuntimeError` and writes nothing when `out_dir` already exists; the message names the folder (a second snapshot, or a retry after a write that stopped half way, needs the folder removed by hand). Otherwise it creates `out_dir` with its missing parent folders and writes, in this order: `index.tsv` (one `index_line` per issue, in number order); one file `issue-<number>.md` per issue whose first three lines are `# <number>: <title>`, `state: <state>` and `url: <url>`, followed by an empty line and the body; and `snapshot.json` (the rows as one JSON list with sorted keys, ending with a newline). `snapshot.json` is written last, so its presence means the write finished. It returns the number of issues written."
- **Plan line 58, whole line (M8, M5):** "- `OUT_DIR`: a constant, the folder `local/issues/` beside `issues.py`, built from the location of `issues.py`. `main(out_dir=OUT_DIR, run=subprocess.run)`: raises `RuntimeError` without calling `run` when `out_dir` already exists; otherwise it calls `fetch(run)`, then `write_snapshot(rows, out_dir)`, and prints one line `issues=<count>`. Running the file as a script calls `main()`. Because `fetch` runs before `write_snapshot`, a failed or cut read writes no file. The script takes no arguments."
- **Plan line 63, whole line (M8):** "- A second `write_snapshot` into the same folder raises `RuntimeError` whose message holds the folder's path, and leaves the first snapshot's bytes unchanged."
- **After plan line 63, a new criterion (M7):** "- `write_snapshot` with a made-up row that is a plain dictionary without `url` raises an error, and `out_dir` holds no `snapshot.json` afterwards."
- **Plan line 64, appended to the end of the line (M8, M5):** " Every `out_dir` of the tests of this task is a folder two levels below the temporary directory, and neither level exists before the call. A second `main(out_dir, run)` raises `RuntimeError` and the runner was called once in total. `issues.OUT_DIR` equals the folder of `issues.py` joined with `local/issues`, and the default value of `main`'s `out_dir` is `issues.OUT_DIR`; the test does not call `main` without a folder."
- **Plan line 82 (M6):** "whose body names the cited file" becomes "whose body holds only the file name of the cited path, not the full path,".
- **Plan line 91 (M4):** the words "pin the single `gh` argument list, " are dropped from the title, which becomes "## Task 4: Add the known-match check, and check scope, size and evidence".
- **Plan line 97, first sentence (M1):** "- `index_hits(finding, issues)`: the numbers of the issues whose title shares at least 2 words of 5 or more characters (by `words`) with `finding["text"]`; the number and the state of the index line do not count." The second sentence of the line stays.
- **Plan line 98 (M2):** "the number is in `shortlist(finding, issues)` or in `index_hits(finding, issues)`" becomes "the number equals the `number` of an entry of `shortlist(finding, issues)` or is in `index_hits(finding, issues)`".
- **Plan line 102, whole line (M1, M3):** "- When the finding of one of the five pairs is replaced by a finding whose issue stays in the list but lies outside its shortlist of 5, and the issue's title shares with that finding exactly one word of 5 or more characters and at least 2 words of 3 or 4 characters (the issue's state is `CLOSED` and its number has 5 digits, and the finding text holds the word `closed` and that number), `index_hits` does not return the issue, `passed` is false and `missing` holds that finding's `id`. A pair whose issue number is not in the list is also reported in `missing`."
- **Plan line 104, whole line (M1, M2):** "- A pair whose issue is outside the shortlist of 5 (more than 5 issues share more words with it) and whose title shares 2 words of 5 or more characters with the finding is not in `missing` of `known_match` for that pair, and the test asserts that no shortlist entry has that number."
- **After plan line 104, a new criterion (M2):** "- A pair whose issue shares words with the finding only in its body, so that `index_hits` does not return it, is not in `missing` of `known_match` for that pair: the test also asserts that a shortlist entry has that number and that `index_hits` does not hold it."
- **Plan lines 38, 61, 76, 79, 86 and 101:** no change.
- **Which finding needs which text**: M1 needs plan lines 97, 102 and 104. M2 needs plan line 98, plan line 104 and the new criterion after it. M1 and M2 must be repaired together. M3 is repaired by plan line 102 and needs no text of its own. M4: the moved criterion and plan line 91. M5: `OUT_DIR` in plan line 58, its two assertions in plan line 64, "with its missing parent folders" in plan line 56 and "two levels below" in plan line 64. M6: plan line 82. M7: the write order and "written last" in plan line 56 and the new criterion after plan line 63. M8: "already exists" in plan line 56, the refusal before `run` and "runs before `write_snapshot`" in plan line 58, plan line 63, and the second-run sentence of plan line 64. M9: no text now.
- **Which wrong build fails which check** (from the forced round): a build that compares a number with dictionaries fails the new criterion after plan line 104; a build whose index search reads the whole index line, a build that counts words of 3 or more characters, and a build that reports found whenever the number is in the list each fail plan line 102; a build that leaves the index out of `known_match` fails plan line 104.
- **Size**: about 23 added test lines and about 3 lines of code for all texts together, counted by reading and not by building (both advocates, forced round).
