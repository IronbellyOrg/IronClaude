# Spec: experiment on a check that runs before an issue is claimed (issue 1673)

## 1. Purpose and words used

Workers are sometimes started on issues that are already fixed, already covered by an open pull request, or stopped by other open work. This experiment replays 60 past claims. It asks whether a script that calls no model would have stopped those starts without refusing good ones. Nothing live uses the script, and a PASS adopts nothing.

- **Claim**: the moment `/sc:issue --claim` assigned an issue and started work on it.
- **Side A**: today's claim checks. **Side B**: the new script, which is side A's checks plus two new ones.
- **Claim time (T)**: the moment at which a past claim is replayed. Both sides may use only facts dated at or before T.
- **Freeze**: writing down the sha256 (a fingerprint of a file's content) of every file that can change the result, before the first scored run.
- **Scored run**: any run of side A or side B on a real past claim. A run on made-up examples is not a scored run.
- **Stop**: an answer of "skip" or "close as fixed". **Hold**: an answer of "needs a look" or "unknown". Only "claim" is permission to start.

Statements marked **Assumption** were not confirmed in the source files. Deliverable 2 checks those about GitHub data before anything depends on them.

## 2. Decisions on the open questions

### 2.1 Side A is the four code stops, and only those decide the result

Side A is the set of stops in `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, Wave 2, at commit 74166bceb: the item is a pull request; the issue is closed; it is assigned to somebody else; it has an open "blocked by" issue. All four are applied to every case, including claims older than the blocker stop (added 2026-11-25). As in the live claim, a blocker check that cannot run lets side A go ahead with a warning.

Reason: these are the only checks that stop a claim today, and they can be replayed without a model.

Consequence to state in the result: every case is a claim that really happened, so side A will have let nearly all of them through. The comparison therefore shows what the two new checks add. It does not show that side A is bad at its own job.

One extra number is reported and never decides anything: how many wasted starts had an accuracy check (the model-written check made after assignment) that said `out_of_date`. It counts only comments that were not edited after they were posted, because a second claim edits the earlier comment.

Rejected:
- Counting `out_of_date` as a stop. It never stops a claim, it needs a model, and it runs after assignment. Issue 1673 itself got that verdict although its problem still exists.
- Counting the coordinator's manual gate. It began on 2026-12-25, after the past claims, and its scores are not in git.
- Several deciding versions of side A. The result must end in one word, so one comparison must decide it.

### 2.2 Side B takes an issue's files only from the issue text

A path counts when it is written in full in the issue's title or body and that file existed on `integration` at T. A trailing line number is removed first. Folder names and shortened paths do not count. The collector looks the paths up in local git and stores the matches with the case.

Reason: this is all that a script without a model has before a claim. When an issue names no file, the script says "files not compared: the issue names none" and goes on. That is a known fact and not a failed read, so it does not make the answer "unknown". The result reports how many cases this affects.

Rejected:
- Paths saved by the estimate agent. A model writes them after assignment, so a live check could not have them.
- The same paths as a second version of side B. It answers a different question and adds a comparison nobody could adopt.
- Files of a similar solved issue. That adds a second guess, and issue 1456 (reuse of solved issues) is out of scope.

### 2.3 A shared file gives "needs a look", never "skip"

The script compares the issue's files with the files that each pull request open at T had changed by T. Any exact match gives "needs a look" and names the file and the pull request. Everything under `.dev/` and `.claude/` is left out, because task folders are committed with many pull requests and `.claude/` holds generated copies.

Reason: two pieces of work can share a file and both be needed, and only one wrongly refused good start is allowed. No list of busy files is kept: a hold costs little, and the pass rule limits how many holds are allowed.

Holds earn side B no credit (section 5), so this check cannot produce a PASS by itself. Its worth is reported separately: how many wasted starts and how many good starts it flagged.

Rejected: "skip" on any shared file (it would refuse good work on common files such as `refs/claim.md`), and a threshold such as three shared files (there is no data to choose the number).

### 2.4 When an open pull request "covers" an issue

A pull request is open at T when it was created at or before T and was neither merged nor closed by T. Drafts count as open.

| Signal, dated at or before T | Meaning | Answer |
|---|---|---|
| The branch name contains `issue-<N>` with no further digit after N | covers | skip |
| A dated cross-reference (GitHub's record that the pull request mentioned the issue), and the words "closes", "fixes" or "resolves" directly before `#<N>` in a pull request text not edited after T | covers | skip |
| A dated cross-reference without either of the above | names it only | needs a look |
| The bare number found by a text search | nothing | ignored |

The branch name is the main signal because it is fixed when the pull request opens. Pull request 1663 delivered issue 1456 from the branch `ironbelly/issue-1456` while its list of closing references was empty, so that list is not used. **Assumption:** GitHub gives the date of a text's last edit. If that date cannot be read, the second row becomes "names it only".

A pull request **merged** before T gives "close as fixed" when the second row's signal holds and the issue was not reopened after the merge. A merged pull request known only by its branch name gives "needs a look", because one issue can need several pull requests.

### 2.5 Rebuilding the past

**Cases.** There is one case per issue: its earliest claim comment. Claims less than 7 days old at collection are left out because their outcome is not settled. The history starts on 2026-11-04, so the period is about seven weeks and not two full months.

**Claim time.** T is the claimer's last assignment event in the two hours before the claim comment was created. If there is none, T is the comment's creation time. The assignment comes first in a claim, so this avoids crediting side B with a pull request opened while the claim was running.

| Fact | Source trusted for time T |
|---|---|
| Issue open or closed, assignees | dated events in the issue timeline (**Assumption:** closed, reopened and assigned events are dated as cross-references are) |
| Blockers | dated link events (**Assumption**). If there are no dated events and the list is empty today, the case has no blocker. If the list is not empty today and has no dates, the fact is lost |
| Pull request open at T, branch name | creation, merge and close times, and branch name, from `gh pr view --json` |
| Files a pull request had changed by T | its commits with an author date at or before T (**Assumption:** a rebase keeps that date), with files read from local git; files that local git no longer has are lost |
| Issue text | today's text, marked "may be later" when it was edited after T or the edit date is not readable |

Today's issue text may contain later knowledge. This cannot help side B pass: the text is used only for the file comparison, which earns no credit.

**What cannot be rebuilt.** A force push can remove a pull request's earlier commits. If no commit dated by T remains, that pull request's files are recorded as "lost". A lost fact makes the answer "unknown" unless another check already gave a stop. The case stays in, and a wasted start answered "unknown" counts as missed.

A case is left out only when GitHub could not return the issue's own timeline after one repeat. It is listed with its reason, and this happens before side B exists.

Rejected: leaving out every case with a force push. That would remove busy periods, where wrong refusals are most likely, and would flatter side B.

### 2.6 Readers and labels

The two readers are two small models from different makers: Claude Haiku and GPT 6 Luna, each with read-only tools. Neither is GLM 5.4, and no large model takes part. The exact model names are written into the plan. **Assumption:** both can be called when the labelling starts; a replacement must be a small model and is recorded before any label is made.

- Each reader works alone and sees the definitions in section 3 and the issue's later history. It does not see side B's rules, the reason a claim was selected, or the other reader's label.
- Every label must name its evidence: a pull request, commit, issue or comment, with its date. A script checks that this evidence exists in the saved data. A label that fails is read once more, then counts as a disagreement.
- When both agree, the label stands. One person named by the owner settles each disagreement. A case without a ruling is marked "undecided" and left out with that reason.

Which claims are read:
1. A cheap filter over all claims flags any with one of these signs: closed without a merged pull request created after T; closed as not planned or duplicate; no pull request within 7 days of T; a comment with words such as "already fixed", "superseded" or "blocked by"; a pull request naming the issue that was open at T or merged before T. Most of these signs come from the outcome and not from side B's own rules, so starts that side B cannot catch are found too.
2. Both readers read every flagged claim, and 20 unflagged claims chosen at random. If two or more of those 20 are wasted, the filter is too narrow: it is widened once and the newly flagged claims are read.
3. All wasted starts become cases. Good starts are then drawn at random from **all** claims, flagged or not, until there are 60 cases. A fixed random seed written in the plan sets the order, and a drawn claim that nobody has read yet is read by both readers first. Drawing only from unflagged claims would hide the good starts that side B is most likely to refuse.
4. If more than 30 starts are wasted, 30 are drawn at random, so that at least 30 good starts remain.

Rejected: two people reading everything (much more of their time for little gain), two copies of one model (they would share the same mistakes), and one reader (the issue asks for two).

### 2.7 Who collects the data

The coordinator's session runs the collector, once per round, as a named step of deliverables 2 and 6. The worker's session has a guard that allows only plain single reads. The worker must not look for a way around it. If the coordinator is not permitted to run the command, a person runs it. The collector sends only read requests.

### 2.8 One collector and one pure decision function

A pure function uses only the data it is given: no network, no clock, no files. Only the collector talks to GitHub, and only the pure part is scored. This makes "a failed read gives unknown" easy to test and prevents later knowledge from entering during a run.

| File in `.dev/eval-workspaces/exp-claim-preflight/` | Job |
|---|---|
| `plan.md` | definitions, decisions, random seed, reader instructions, record formats |
| `pass_rule.json` | the numbers of the pass rule, kept in this one place |
| `collect.py` | the only GitHub reader; saves dated facts and the time each read took |
| `preflight.py` | pure: rebuild the state at T, then side A, then side B |
| `score.py` | check the hashes, run both sides, apply the pass rule, write the results |
| `test_*.py` | tests, using made-up examples only |
| `labels.jsonl`, `cases.jsonl`, `pulls.jsonl` | labels; the 60 cases; each pull request stored once with its dates |
| `manifest.sha256`, `results.json`, `result.md` | the freeze; the numbers; the written result |
| `raw/` | full GitHub replies and reader packets, kept out of git, with their sha256 listed in `raw.sha256` |

**Room to extend, and no more than this:**
- The seam is the **state record**: one plain record of what was known about an issue at one moment, with a format version number. A later live tool would need only a new collector that writes this record for "now".
- Each check is a small function that takes the state record and returns a finding (answer, reason, evidence) or nothing. The checks sit in one ordered list, so a new check is one function, one list entry and its made-up examples.
- There is no plugin system, no settings file and no shared package.

**Order of side B's answers.** The first match decides, and every finding is printed:
1. A side A stop: skip.
2. An open pull request covers the issue: skip.
3. A merged pull request fixed it: close as fixed.
4. A needed fact is missing, failed or lost: unknown.
5. A pull request only names the issue, or shares a file with it: needs a look.
6. Otherwise: claim.

## 3. "Wasted start" and "good start"

Readers answer these questions in order and stop at the first "yes". "Delivered" means that a merged pull request did at least part of what the issue asks.

1. **Did this claim's own work deliver?** This includes finishing a pull request that was already open at T. If yes: **good start**.
2. **Was the thing the issue asks for already on `integration` at T?** If yes: **wasted, already fixed**. Evidence: the earlier commit or pull request, merged at or before T.
3. **Was another pull request, open at T, the one that delivered it?** If yes: **wasted, already covered**. Evidence: that pull request, with its creation and merge dates.
4. **Did the claim's work stop because of other work that was already open at T?** If yes: **wasted, stopped by other work**. Evidence: a dated comment or closing note that names that work.
5. Otherwise: **neither**, with one line saying why. Examples: the owner cancelled it, the work is still running, or a pull request opened after T fixed it.

Only wasted and good starts can be cases. "Neither" is counted and listed, but not scored. Question 1 comes first on purpose: a claim that delivered something was worth starting, even if part of the work existed already. This makes the test harder for side B.

## 4. The freeze

1. **Rules first.** `plan.md` and `pass_rule.json` are committed before any label is made. Their sha256 values are written at the top of `labels.jsonl`, so a later change to a definition is visible.
2. **Full freeze.** This happens after labels, case data and code are finished and all tests pass, and before the first scored run. `manifest.sha256` lists the sha256 of `plan.md`, `pass_rule.json`, `labels.jsonl`, `cases.jsonl`, `pulls.jsonl`, `raw.sha256`, the three code files and every test file. It is committed before the scored run. It uses the format of the standard `sha256sum` tool, so anyone can check it with `sha256sum -c manifest.sha256`.
3. **Check before.** `score.py` refuses to run when the manifest or a listed file is missing, or any hash differs.
4. **Check after.** After the last scored run `score.py` hashes every file again. It writes the sha256 of the manifest from before and after the run into `results.json`, with the start and end time. If anything differs, there is no verdict and the run does not count.
5. **After a change.** Any change to a listed file needs a new manifest and a complete new run. Old results stay under their own name with the reason they were replaced. They are never scored again.

Nobody may run side A or side B on a real case before the freeze. The code cannot fully enforce this, because `preflight.py` can be imported. To limit it, `preflight.py` has no command of its own, and whoever builds it works from the plan and made-up examples and does not open the labels or cases.

The freeze code in `src/superclaude/cli/review/grader_eval/` and `src/superclaude/cli/review/decide/eval/` may be read as a pattern. It is not imported, so the experiment stays in its own folder.

## 5. The pass rule

All five lines must hold for a PASS. Every line is reported with its number, whether it was met or not.

| Line | Rule | Compared with the issue |
|---|---|---|
| 1 | The period has at least 6 wasted starts | same number |
| 2 | Of the wasted starts side A let through, side B stops at least half, and at least 3 | same numbers; made clear that only "skip" and "close as fixed" count |
| 3 | Of the good starts side A let through, side B stops at most 1 | same number; made clear that side A's own stops are not blamed on the new checks |
| 4 | Of the good starts side A let through, side B holds at most one quarter, not counting holds caused only by lost history | **new** |
| 5 | The slowest case takes under 60 seconds, and the script calls no model | same number; made clear that it applies to the slowest case |

**Why line 4 is added.** "Unknown" and "needs a look" are never permission to claim. Without a limit, a script that held almost every good issue could still pass. One quarter is a judgement, not a measured value. Holds caused by lost history are left out because a live check reads today's state and does not lose it. They are counted and shown separately.

**Why holds earn no credit in line 2.** Otherwise a script could pass by asking for a look at everything.

**How time is measured.** The time for a case is the sum of the recorded times of the GitHub reads a live check would need (the issue, its timeline, its blockers, the list of open pull requests, and each pull request open at T) plus the decision itself. The reads are added one after another, so this is a high estimate.

**Spread.** The decision has no randomness. The scored run evaluates every case three times, and any difference between the answers makes the run invalid. The results give the smallest, middle and largest time, and the catches for each type of wasted start.

**Tokens.** The script uses none. The readers' tokens in and out are reported apart from it, added up from the saved session files until the recorder of issue 1666 exists.

## 6. Deliverables

Each is meant to become one sub-issue and must stay at 8 hours or less. The sizes come from the claim's own estimate, which is not measured: planning 1.5 hours, data 5 (shared by deliverables 2 and 6), labels 3, decision code 3 plus 1.5 for tests, scorer 2, final run 2. That is 18 hours in total. "Failing-first" means that the test is seen to fail before the work that makes it pass.

**Order:** 1, then 2, then 3 (GO or STOP), then 4, 5 and 6 side by side, then 7.

### Deliverable 1: the written rules
- **Result:** `plan.md` and `pass_rule.json`, holding every decision of sections 2 to 5, the random seed, the reader instructions and the format of each record.
- **Acceptance:** a person can apply section 3 to a made-up history without asking a question; every line of section 5 has exactly one entry in `pass_rule.json`; the record formats are complete enough to build deliverables 4 and 5 separately.
- **Failing-first test:** the rule file holds all five lines with their numbers (fails while the file is missing).
- **Needs:** agreement on this spec, including pass rule line 4, and the name of the person who settles disagreements. **Parallel:** no.

### Deliverable 2: the list of past claims
- **Result:** `collect.py` and one saved list of all claims in the period, each with T, its dated history and its filter signs, plus a count of claims left out with reasons.
- **Acceptance:** the count agrees with the 385 claim comments on 374 issues found earlier, or the difference is explained; each GitHub assumption in this spec is marked confirmed or not on at least 3 real issues, and where one is not, the fact is treated as lost or the fallback in section 2 is used; full replies are in `raw/` and listed in `raw.sha256`.
- **Failing-first tests**, on made-up replies: an edited claim comment still gives its creation time; a failed read is saved as failed and not as empty; a second claim on the same issue adds no case; a request that would write is refused.
- **Needs:** 1, and the coordinator to run the command. **Parallel:** no.

### Deliverable 3: labels and the early stop
- **Result:** `labels.jsonl` and a short count of wasted, good, neither and undecided starts, ending in the word GO or STOP.
- **Paid test, smallest first:** both readers read 6 claims. A person checks these labels and the tokens used, and the full cost is estimated from them. If the instructions change, `plan.md` is committed again and those 6 are read again. Only then is the rest read.
- **Acceptance:** two separate labels for every claim read; every label has evidence that exists in the saved data; every disagreement shows its ruling or "undecided"; the agreement rate is given; after GO, enough good starts are labelled to fill the 60 cases.
- **Early stop:** with fewer than 6 wasted starts the result is FAIL. Side B is never built, and deliverables 4 to 7 are closed as not needed. The rules, labels and list of claims are hashed. `result.md` gives the counts, marks lines 2 to 5 "not measured: stopped early" and ends in FAIL.
- **Failing-first tests:** a label without evidence is refused; evidence missing from the saved data is refused; 5 wasted starts give STOP and 6 give GO.
- **Needs:** 2. **Parallel:** no, but the two readers work at the same time.

### Deliverable 4: the decision function
- **Result:** `preflight.py`, which gives an answer with reasons for every made-up example.
- **Acceptance:** all tests pass; the file uses no network, clock, file or model; it was built without opening labels or cases.
- **Failing-first tests:** an issue named by the branch of an open pull request gives "skip"; a failed read gives "unknown"; `issue-16730` does not match issue 1673; a pull request opened one second after T is ignored; a file added after T is ignored; a shared file gives "needs a look", but not under `.dev/`; a plain mention gives "needs a look"; a merged pull request with closing words gives "close as fixed"; each of side A's four stops works; an unreadable blocker list gives "claim" with a warning on side A and "unknown" on side B; lost files never give "claim".
- **Needs:** 1, and GO from 3. **Parallel:** yes, with 5 and 6.

### Deliverable 5: the scorer
- **Result:** `score.py`, which turns made-up cases and answers into a correct `results.json` and one word.
- **Acceptance:** all tests pass; each number in the output can be recalculated by hand from the made-up cases.
- **Failing-first tests:** a changed file blocks the run; a file changed during the run removes the verdict; for each pass rule line, one example just inside the limit and one just outside; holds are not counted as catches; a case that failed or was left out appears with its reason; differing answers for one case make the run invalid.
- **Needs:** 1, and GO from 3. It uses the answer format in `plan.md`, not the code of 4. **Parallel:** yes, with 4 and 6.

### Deliverable 6: the 60 cases
- **Result:** `cases.jsonl` and `pulls.jsonl`: 60 cases with every pull request that was open at each T, its dated files, and the time of each read. This adds a second command to `collect.py`.
- **Acceptance:** 60 cases, or fewer with the reason; at most 30 wasted; the good starts match the order set by the seed; lost facts are counted; a person compares 3 cases with GitHub by hand; each file kept in git is within 1000 lines and 200000 bytes, and a larger one stays out of git and is listed by its sha256.
- **Failing-first tests:** the same seed gives the same cases; a flagged good start can be drawn; a commit dated after T is not credited to T; a force-pushed pull request with no earlier commit is marked "lost".
- **Needs:** GO from 3, and the coordinator to run the second collection. **Parallel:** yes, with 4 and 5, but by a different worker than 4.

### Deliverable 7: freeze, run and result
- **Result:** `manifest.sha256`, `results.json`, and `result.md` ending in PASS or FAIL.
- **Acceptance:** a rehearsal on made-up cases passes first; the manifest is committed before the run and still matches after it; the result gives every number per case and per side, the spread, tokens, times, every left-out or failed case with its reason, all five pass rule lines, the reported-only numbers of section 2, and every wrong answer; it says that nothing is adopted; `git diff --name-only origin/integration...HEAD` lists only the two allowed folders; `make test`, `make lint` and `make verify-sync` pass.
- **Failing-first test:** a check on made-up cases that the last word of `result.md` equals the verdict recalculated from `results.json`. It is written before the freeze, and the same check is then run on the real result.
- **Needs:** 4, 5 and 6. **Parallel:** no.

| Acceptance criterion of issue 1673 | Covered by |
|---|---|
| REQ-1673001: everything hashed before the first scored run, and matching after the last | 1, 5, 7 |
| REQ-1673002: a result with every number, spread, tokens, time and left-out runs | 3 (tokens), 5, 6 (times), 7 |
| REQ-1673003: one word, PASS or FAIL, and nothing live changed | 5, 7 |
| REQ-1673004: every pass rule line measured and reported | 1, 5, 7 |
| REQ-1673005: the runner's own tests pass | 1 to 7, with `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q` |

After an early stop, deliverable 3 closes the experiment instead. REQ-1673004 is then met only by reporting lines 2 to 5 as not measured, and there is no scored run for REQ-1673001 to protect. The owner should accept this when agreeing to the spec.

## 7. Risks

| Risk | How it is limited |
|---|---|
| Side A stops almost nothing, so a PASS looks bigger than it is | The result says so, shows the `out_of_date` number beside it, and needs at least 3 real catches with at most 1 wrong refusal |
| Later knowledge enters the replay | Only dated facts can produce a stop; text that may have been edited later can only produce a hold; tests place events just after T |
| The filter finds only the wasted starts side B can catch | Most filter signs come from outcomes, and 20 unflagged claims are read as a check |
| The two readers make the same mistake | Two makers, evidence checked by script, a person checks the first 6 labels; agreement is reported but does not prove a label correct |
| Few wasted starts, so one label can change the verdict | The result lists every wasted start with its evidence, and says whether changing one label would change the verdict |
| Lost history makes side B look worse | Those cases count as missed and are reported separately, so the owner sees their share |
| The guard on the worker's shell blocks the collection | The coordinator or a person runs it as a planned step; nobody works around the guard |
| Issue text contains instructions | Code only matches numbers and paths in it; readers have read-only tools and are told that the text is data |
| Raw data disappears when the worktree is removed | A copy of `raw/` goes to the coordinator's checkout before that; its sha256 list is in git |
| A pull request closed before T and reopened later looks open at T | Accepted as rare (**Assumption**); reopened pull requests among the cases are listed in the result |
