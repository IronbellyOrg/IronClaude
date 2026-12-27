# Analysis plan: claim pre-check experiment (issue 1673)

## In plain words

Background: Workers are sometimes started on issues that are already fixed or already covered by an open pull request. This plan puts every rule of an experiment on record before any past claim is looked at. A small read-only script is replayed on 60 past claims, with no model call, to see whether it would have stopped those wasted starts without refusing good ones. Nothing live changes, and a PASS adopts nothing. Section 9 lists six points, and all six are answered. The sub-issue text speaks of the owner's six answers; in fact four answers (points 1, 2, 3 and 6) are Decide's (Decide is the pipeline that answers worker questions), which are not owner decisions. Point 5 is answered by the coordinator. Point 4 is answered by the owner: the owner settles reader disagreements.

What each answer does:
- No answer is needed now. The first fingerprint (hash) of this plan is recorded, so the collector can be built and run.
- A later change to this plan, such as the owner overruling one of Decide's four answers, follows the rule for plan changes in section 5: that answer, every rule that rests on it and every made-up example that rests on it are changed together, the change is listed under `Plan changes` below, and a new fingerprint is recorded.

Risks: The experiment may stop early with FAIL if fewer wasted starts are found than pass line 1 asks for. Today's checks let every past claim through, so a PASS shows less than it seems to. The work is estimated at 32 hours, plus the time of the person who checks each "wasted" label.

## Status of this plan

The current fingerprint of this plan is the single line of `artifacts/plan.sha256` in the task package `TASK-WF-issue1673Part03C-20261227-042706` under `.dev/tasks/`, the package that made the latest change to this plan (the second entry of 2026-12-27 below). The record of Task 3 in that package's `progress.md` cites that file. The task package `TASK-WF-part3Of8OfIssue-20261227-011934` keeps the fingerprint from before that second entry in its `artifacts/plan.sha256`. The task package `TASK-WF-amendTheFrozenPl-20261226-223033` keeps the fingerprint from before the first change of 2026-12-27 in its `artifacts/plan.sha256`. The plan was first written from the task package `TASK-WF-subIssue1855Part-20261225-155530`, and that package's `artifacts/plan.sha256` keeps the fingerprint from before the 2026-12-26 change. The sub-issue text says the hash is written into `progress.md` itself. It is not a raw line there, because that ledger accepts only its own record kinds, and any other last line would make it unreadable.

### Plan changes

Every change made to this plan after the first fingerprint is added to this list with its date and reason.

- 2026-12-25, one change, made before any data was collected. Reason: the reviews of pull request 1906 (the pull request that put this plan on record) found six gaps. The first fingerprint was sha256 `18261e4c280e2e8eb7fa506655a7448e5d7fbeaba5f77dfa287cdc2953b1a0e7`; the fingerprint file now holds the hash of this changed text. No pass number and no pass line changed. The six parts:
  1. The opening summary said the six points of section 9 were open; all six are answered. As a consequence the first sentence of this section says "current fingerprint". The sentences elsewhere that say the owner "may overrule before the first hash" (two of them in section 6) are left as written; that moment has passed, and an overrule now goes through this list.
  2. Part 2.4 and the decision table (8.6, step 3): a reopening counts against "close as fixed" only when it is after the merge and at or before T, and `reopened_after` (8.1) holds only reopen times at or before T. Before, a reopening after T could change a replayed answer with a fact the live check could not know.
  3. Part 2.6: a label whose saved model id differs from the model id that answered for that reader at the trial is read again.
  4. Section 4, fixed values: the first reader is requested and recorded by the exact id `claude-haiku-5-5`; the gateway name, which can move to a newer model of the family, is no longer given.
  5. Section 6, result list: the result lists any catch whose pull request appeared within an hour before the claim comment (requirements, risks table).
  6. Section 8: `files_state` (8.2) has the value `lost`, so the record tells a lost file list from an unreadable one, and says when a readable list counts as lost for one case; and `prs` (8.6) also holds the pull requests matched by branch name and every pull request open at T of the case, without which the shared-file hold of part 2.4 could never be given.
- 2026-12-26, one change, made before any real data was collected. The owner allowed it in chat on 2026-12-26 at 22:03 UTC with the words "B4 - yes", in answer to the coordinator's question whether the frozen plan may be amended for the gaps found and then frozen again (coordinator message `msg_102457061986`). Reason: building the collector (part 02, pull request 1923) showed places where this plan was silent or disagreed with itself, and each amended sentence now says what the merged collector does. The fingerprint before this change was sha256 `b535e15be2703fc62e33cd682828a5fdf3aa3d2e396f77b258d01ac1b6fb2cce`; the fingerprint file named in the first paragraph of this section holds the hash of this changed text. No row was scored and no real data was collected under that earlier fingerprint. No pass number and no pass line changed, and `collect.py` did not change. Below, "plan-faults" means the file `artifacts/plan-faults.md` of the task package `TASK-WF-issue1673Part02O-20261226-003555` (the package that built the collector), whose nine entries are counted from the top, and "part 02 report" means the worker's report to the coordinator on the task plan of part 02, which is not kept in git. The twelve parts:
  1. Part 2.6, the paragraph on presumed-good claims: it now says that the collector has no command that picks the 30 claims and when its `draw` command stops. Reason: the plan named the check of 30 claims without saying that no program carries it out. No plan-faults entry (part 02 report). No rule for picking the 30 claims was added.
  2. Section 4, "Collection date": the title and body of an issue or pull request, and the words of every comment that is shown, are shown as they read when collected. Reason: the plan was silent on text edited after the cutoff. No plan-faults entry (part 02 report).
  3. Section 4, "Collection date": a branch made after the cutoff still appears in Block 5 of a reader case file. Reason: no saved reply holds the date a branch was made. Plan-faults entry 2.
  4. Part 8.2, `files_state`: a failed file read of a merge commit does not make the state `unreadable`. Reason: the plan did not say whether a failed read of a commit that is skipped anyway counts. Plan-faults entry 9.
  5. Part 8.2, `text_last_edited`: the value is the later of the last edit of the text and the last title change, and the creation time when neither was ever changed. Reason: the row could not record "never edited". No plan-faults entry (part 02 report).
  6. Part 8.4, Block 6: the date of a commit is the committer date of the main-line commit that brought it into `integration`. Reason: the plan did not say which date of a commit is meant. Plan-faults entry 3.
  7. Part 8.7, "Time of a case": the timed read of the open pull request list that counts is the one of round 1. Reason: both rounds time that read, and the plan did not say which one counts. Plan-faults entry 5.
  8. Part 2.5 (the bullet on a lost file list) and part 8.2, `files_state`: merge commits do not count when a file list is tested as lost. Reason: part 8.2 disagreed with part 2.5, which skips merge commits. Plan-faults entry 1. The wording of "Rules for line 5" in section 6 is unchanged.
  9. Part 2.7, "Round 1": round 1 never fetches; it compares the local tip of `integration` with the one GitHub reports and stops when they differ. Reason: the plan did not say how the collector makes sure that the local copy of `integration` is the one GitHub holds. Plan-faults entry 4.
  10. Part 2.5, a new bullet: a failed read of a related pull request created after T sets no failed-read flag. Reason: the plan never said whether a pull request created after T is a needed fact. Plan-faults entry 6.
  11. Part 8.4, Block 4: the comments of a related pull request are shown. Reason: the layout line did not name them, although the label rules rely on them. Plan-faults entry 7.
  12. Part 8.4, Block 4: the author of a related pull request is shown. Reason: the layout line did not name the author, although the made-up histories show it and the label questions need it. Plan-faults entry 8.

  The comment list that round 1 reads (every issue and pull request comment last updated since 2026-11-04, from which the claim comments are picked) held 8,503 comments on 2026-12-26 at 22:10 UTC and grows by about 570 a day. The collector can read fewer than 20,000 of them (`COMMENT_PAGES = 200` in `collect.py`, 100 comments a page). So round 1 of part 03 (the first real collection) must run by 2027-01-15, or the limit must be raised first, which is a collector change and a new plan change.
- 2026-12-27, one change, made before any real data was collected. Reason: the coordinator's order for the task plan of part 03 (the first real collection), in these words: "Its plan comes first and must hold the seeded rule for picking the 30 presumed-good claims, frozen before any real collection, and a fresh count of the comment list (limit 20,000, date 2027-01-15)." The fingerprint before this change was sha256 `4195e8ec75df0d511f6330db01c605d738aaf1872c2d294a124251da9eb7b164`; the fingerprint file named in the first paragraph of this section holds the hash of this changed text. No pass number and no pass line changed. `collect.py` changed by one added command, `check-sample`, which reads no GitHub data. The one part:
  1. Part 2.6, the paragraph on presumed-good claims: it now gives the rule for picking the 30 claims and names the collector command that carries it out. Reason: the check of 30 claims had no rule and no program that picks them.
- 2026-12-27, a second change, made after the first round 1 and before round 1 was run again. Reason: round 1 of 2026-12-27 marked 33 of 380 first claims unreadable. The collector read the blocking issue of a blocker link event from the key `blocking_issue`, and the 57 saved events of the kinds `blocked_by_added` (45) and `blocked_by_removed` (12) carry it under the key `blocked_by`. The coordinator's decision, message `msg_bbd2d36dafdc`, in these words: "decision on the 33 unreadable claims: REPAIR". The fingerprint before this change was sha256 `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1`; the fingerprint file named in the first paragraph of this section holds the hash of this changed text. No pass number and no pass line changed, and no label, no draw and no scored row existed. `collect.py` changed in two lines of one function. So by section 5 round 1 is run again, with the collection date 2026-12-25 and the same claim list.

## 0. What this is, and the one thing to know first

A read-only script answers, for an issue about to be claimed: claim, skip, close as fixed, needs a look, or unknown. It is replayed on 60 past claims (fewer if fewer can be labelled) with no model call and compared with today's claim checks. A PASS adopts nothing.

The one thing to know: every case is a claim that did happen, so today's checks let it through at the time (apart from the blocker check, which is newer than the oldest claims). Today's checks will therefore catch almost nothing, and the experiment really asks whether the script beats doing nothing without refusing good issues. The result file must say this. The limit on refused good starts is the bar that matters.

## 1. Words used

- Claim moment (T): the claimer's last assignment event (GitHub's dated record that the issue was assigned to the claimer) in the two hours before the first claim comment on the issue was created. The claim comment is the comment marked `<!-- sc:issue:claim -->`. If there is no such event, T is that comment's creation time. A later claim edits the comment, so only its creation time is trusted. A fact dated exactly at T counts as known at T.
- Replay: answering with only what was true at or before T.
- Side A: today's checks (the baseline). Side B: the new script.
- Stop: the answer "skip" or "close as fixed". Hold: the answer "needs a look". Only "claim" is permission to start.
- Collector: the program that reads GitHub and saves the data.
- Hash: a sha256 fingerprint of a file. Freeze: saving those fingerprints before the scored run.
- Timeline: GitHub's dated list of events on an issue. Cross-reference: a timeline event saying another item mentioned this issue.
- Closing word: close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved, written directly before `#<N>`.
- Wasted start and good start: the two labels a past claim can get (section 3). Catch and refused good start: the two counts the pass rule uses (section 6).

## 2. Decisions on the open questions

### 2.1 Side A

Side A is the four stops in `src/superclaude/skills/sc-issue-protocol/refs/claim.md` lines 40-46 as of commit 74166bceb: the number is a pull request; the issue is closed; it is assigned to someone other than the claimer; it has an open "blocked by" issue. Any stop gives "skip", otherwise "claim". There is exactly one side A.

- Reason: these are the only checks that stop a claim today.
- Blocker dates: use the dated link event if GitHub gives one (assumption). If not, count a link that exists today when the blocking issue was open at T. This can only strengthen side A.
- Failed blocker read: side A warns and goes on, as the live claim does today. Side B answers "unknown" in the same situation (2.4).
- The result says that it does not compare the script with the coordinator's manual gate.
- Rejected: adding the accuracy check's "out of date" verdict, or reporting its number beside side A. It never stops a claim, it means the issue text is stale and not that the work is wasted, and a later claim overwrites the saved comment.
- Rejected: the coordinator's scoring gate of 2026-12-25. It existed at none of the past claims, its scores come from a model, and replaying it would use hindsight.
- Rejected: reporting several baselines. It invites picking the flattering one.

### 2.2 File source for side B

Side B uses only file paths written in the issue's title and body. A path counts only if it contains a slash. A trailing line number is stripped first. Absolute paths, paths containing `..`, wildcards and web addresses are ignored. A path matches a changed file that equals it or ends with a slash followed by it.

- Reason: this is all a script with no model can have before the claim writes anything.
- If the issue text was edited after T (GitHub's last edit time, assumption: readable by a GraphQL query, GitHub's second read interface), the case stays in the set. Today's text is used and marked "may be later". Such text can only produce "needs a look", never "unknown" and never a stop.
- When there is nothing to compare, the result says "files not compared" with its reason: no path named, all named paths under `.dev/`, or file list unreadable. This is reported apart from "no overlap", and the result counts these cases. Naming no path is a known fact, not a failed read.
- When the issue names no path (or only paths under `.dev/`), an unreadable pull request file list adds no hold, because there is nothing to compare it with.
- Rejected: leaving out every issue whose text was edited after T. The text feeds only the file comparison, which earns no catch, so later knowledge in it cannot help side B pass.
- Rejected: saved estimate paths. A model writes them after the issue is assigned, so no live pre-claim script could have them. No second version of B is built.
- Rejected: the solved-precedent file list. It was added on 2026-12-23, after nearly all the past claims.

### 2.3 File overlap

A file shared with an open pull request gives "needs a look", never "skip". All paths under `.dev/` are ignored. No other folder or file is left out.

- Reason: central files are changed by several pull requests, and pass line 3 limits the refused good starts. With "needs a look" no list of central files has to be tuned.
- Consequence, stated plainly: the file check cannot help B pass. It can only cost B, through the hold limit in pass line 5 (section 6). The result reports how many wasted and how many good starts it flagged, so the owner can judge its worth.
- Rejected: "skip" on any overlap, and overlap thresholds (numbers that would need tuning on real cases).

### 2.4 What "an open pull request covers this issue" means

A pull request is open at T if it was created at or before T and was not merged or closed by T. Drafts count as open. A pull request that was closed and reopened is open only in the intervals when it was open. Only pull requests in `IronbellyOrg/IronClaude` count. An open pull request covers issue N if either:

- Way 1: its branch name contains `issue-<N>` followed by the end of the name or a hyphen (so `issue-14560` does not match 1456); or
- Way 2: its title or body has a closing word directly before `#<N>`, the issue timeline has a cross-reference from it dated at or before T, and its text was not edited after T.

Anything weaker from a pull request open at T (a dated cross-reference or a `#<N>` with no closing word) is a plain mention and gives "needs a look". A plain mention from a pull request that was merged or closed by T gives nothing, with one exception: a merged pull request whose branch carries `issue-<N>` and that does not meet the three "close as fixed" conditions below gives "needs a look", whatever its text or cross-reference says. If the date of the last text edit cannot be read, closing words count only as a mention.

A pull request merged at or before T gives "close as fixed" only when all three of these hold: the issue timeline has a cross-reference from it dated at or before T; its text has a closing word directly before `#<N>` and was not edited after T; and the issue was not reopened after the merge and at or before T. A merged pull request known only by its branch name gives "needs a look".

- Reason for the branch rule: the branch name is fixed when the pull request opens. Pull request 1663 delivered issue 1456 from the branch `ironbelly/issue-1456` while GitHub's closing-reference list for it was empty.
- Reason for the stricter merged rule: one issue can need several pull requests, so a merged branch alone does not prove the issue is done.
- The result lists every good start that was refused on a branch name alone.
- Rejected: GitHub's closing-reference list (empty on pull request 1663); search by bare number (matches unrelated text); treating every cross-reference as cover (refuses good starts); asking for a dated link in addition to the branch name (the branch name is already fixed at opening; refusals on a branch name alone are listed in the result instead).

Order of side B's answers, first match wins:

- Step 1: The issue or its timeline could not be read: unknown. (In the replay such a case has already left the set, 2.5.)
- Step 2: Any side A stop: skip.
- Step 3: A merged pull request meets the three conditions above: close as fixed.
- Step 4: An open pull request covers the issue: skip.
- Step 5: Any other needed fact is lost or failed to read (for example the pull request list or the blocker list): unknown.
- Step 6: A plain mention from a pull request open at T, a merged pull request whose branch carries `issue-<N>` and that did not give "close as fixed", a shared file, or a pull request file list that is lost or unreadable while the issue names a path to compare: needs a look.
- Step 7: Otherwise: claim.

### 2.5 Rebuilding the past state

Trusted as of T: event times in the timeline (closed, reopened, assigned, unassigned, cross-referenced); each pull request's creation, merge, close and reopen times and its branch name; and the file lists of its commits on GitHub whose author date is at or before T. The author date is the date the commit was written (assumption: re-uploading a commit keeps it). Commits with more than one parent (merge commits) are skipped. Today's pull request file list is never used as evidence (it is read only to time the call, section 6). Who was assigned at T is rebuilt from both the assigned and the unassigned events. The claimer is the author of the claim comment.

- T is the assignment event, not the comment (section 1). Reason: the assignment comes first in a claim, so this avoids crediting side B with a pull request opened while the claim was running. Rejected: using only the comment's creation time.
- A case leaves the set only when its issue or its timeline could not be read. It is listed with its reason. No case is swapped for another.
- An issue whose text was edited after T stays in (2.2).
- A pull request's file list is lost only when no commit dated at or before T remains, for example after a force push (replacing already uploaded commits). Merge commits, which are skipped, do not count as remaining commits. A lost list gives "needs a look" if nothing stronger applies.
- Every list is read to its last page, and a list that cannot be read, or cannot be shown complete, is never treated as empty. Only a pull request's commit or file list that is unreadable gives "needs a look". Any other unreadable or incomplete list (the pull request list, the blocker list) is a failed read and gives "unknown" (2.4 step 5). An incomplete issue timeline removes the case, as above.
- A failed read of a related pull request that was created after T is not a needed fact, so by itself it sets no failed-read flag (`pr_list`) for the case. A failed read of a related pull request whose creation time is unknown, or equal to T, still sets it.
- Any other lost fact gives "unknown", unless another check already gave a stop.
- A closing-word match on text edited after T is downgraded to a mention. This can only weaken B.
- A commit uploaded late (written before T, sent to GitHub after it) can only add a hold. It never earns a catch. The result states this.
- Rejected: leaving out every case that overlaps a force-pushed pull request (it could empty the set, and it removes busy periods where wrong refusals are most likely); demanding proof of each pull request's past branch head (it feeds only holds and would often be missing).

### 2.6 Readers and labels

Two small models from different families read each case: Claude Haiku and GPT 6 Luna. They have no tools. Each is shown one fixed case file per claim, built by the collector in round 1: the issue title and body, its timeline with comments, every related pull request with its text, times, state and branch, the branches that carry `issue-<N>`, and the commits on `integration` whose message carries `#<N>` (read from the local repository, read-only). Each reader returns one label and the dated evidence for it, and for a "good" label under question 1 the number of the delivering pull request, which is saved in `labels.jsonl` so that the scorer can tell when that pull request was open at T. A person named in the plan (section 9, point 4) settles every disagreement and checks every "wasted" label. That person is not one of the readers. A case the person cannot settle is labelled "neither: undecided". No third reader votes.

- Smallest paid test first: 5 cases, also labelled by the person. If a reader differs from the person on 2 or more, that reader is swapped for another small model of a different family, so that the two readers still come from different families, and the trial is repeated (the threshold is an assumption). A reader that labels any of the 6 made-up histories wrongly is swapped under the same rule. Allowed readers: Claude Haiku, GPT 6 Luna, Muse Ember, a small Flash model. If no allowed pair passes, the experiment ends in FAIL, "not measurable": the reading step is skipped, the plan, the claim list and any trial labels are hashed, every pass line is marked "not measured", and all later deliverables are closed.
- Reader tokens are recorded from the session files and reported apart from the two sides, which use zero.
- A label whose saved model id differs from the model id that answered for that reader at the trial is read again.
- Rejected: letting the person take over a failed reader's seat (the person would then check their own labels); two people (much more human time); two large models (forbidden); one reader (the issue asks for two); any GLM 5.4 seat (forbidden).

To save labelling, a claim is "presumed good" when a pull request from its own `issue-<N>` branch, created after T, merged. Only the rest go to the readers at first. This filter looks at what happened to the claim's own work, not at what side B could see at T, so it does not steer the result toward B. It is checked by reading 30 randomly chosen presumed-good claims. The 30 claims are picked by the collector's command `check-sample` from the saved seed (section 4, 1673). The candidates (every claim of the groups "presumed good" and "to be read") are sorted by T and then by issue number, and the seed sets their random order, which is the same order the draw uses. The first 30 presumed-good claims in that order are the check; with 30 or fewer presumed-good claims all are read. The pick uses no label and nothing that happened after the collection. The collector's `draw` command stops with an error when a presumed-good claim carries a wasted label while any claim is still unread. If even one is labelled wasted, the filter is dropped and every claim is read.

The draw of the scored set happens at the end of the labelling deliverable (D4), not at collection time:

- Candidates are sorted by T and then by issue number. The saved seed sets the random order.
- At most 30 wasted cases are drawn, so that good starts remain in the set. With 30 or fewer wasted cases, all are taken.
- Good starts are drawn from all claims, presumed good or not, until the set holds 60. Both readers read every drawn case that has not been read yet.
- If a drawn presumed-good claim is labelled wasted, the filter is dropped, every claim is read, and the draw starts again from the same seed.
- Any other drawn claim whose final label is not "good" (a "neither", or a wasted start outside the 30) is skipped, does not count toward the 60, and the next claim in the seeded order is taken.
- With fewer than 60 labelled cases, all are scored and the shortfall is reported. With fewer wasted cases in the scored set than the minimum of pass line 1, the verdict is FAIL.
- The wasted count is reported as a confirmed minimum unless every claim was read.
- Rejected: drawing good starts only from presumed-good claims (it would hide the good starts side B is most likely to refuse); drawing at collection time (the labels the draw depends on do not exist yet).

### 2.7 Who collects the data

The worker writes and tests the collector. The coordinator session runs it, once per round (assumption: its shell is not under the worker's launch guard); if it cannot, the owner runs the same command (section 9, point 5: the coordinator session runs the two collections). The worker must not use a script to get GitHub calls past its own guard. The collector only reads, and every call names `IronbellyOrg/IronClaude` outright.

There are two collection rounds:

- Round 1, for every claim: the issue, its timeline, its blockers, and for every pull request that refers to the issue or carries its number in the branch name: its times, state changes, branch, cross-references, text and last edit time; also the branches that carry `issue-<N>`, the commits on `integration` whose message carries `#<N>`, and from these the reader case file of 2.6. For the branches and the commits on `integration`, round 1 reads the commit list of the local `origin/integration` and the names of the remote branches as the local repository holds them; it never fetches, and its two git calls only read. It then reads the tip of `integration` as GitHub reports it and stops with an error when that read fails; otherwise it saves both tips in `raw/integration-tips.json` and stops with an error when the two tips differ.
- Round 2, only for the drawn cases and only after the early stop (D4) is passed: the pull requests open at T and the per-commit file lists of each of them.

- Reason: the file lists are the costly part and are needed only for the drawn cases. If the early stop fires, round 2 never happens.
- Rejected: collecting everything in a single round (it reads pull request file lists before anyone knows which cases are scored, or whether the early stop fires); hundreds of single calls by the worker (slow and not repeatable); loosening the guard.

### 2.8 Collector and decision function

They are split. `collect.py` does all reading and saves dated facts. `preflight.py` is one pure function (same input, same output, no network, no model) taking the case, the pull request records and the side (A or B) and returning an answer with reasons. A failed read is stored as a flag, which the function turns into the answer that the order in 2.4 gives: "unknown" for side B, except that a lost or unreadable pull request file list gives "needs a look".

- Rejected: one script that reads and decides (not repeatable, hard to test); separate A and B scripts (duplicated stops that could drift apart).

## 3. Wasted start and good start

Readers judge from the history up to the collection date and apply the questions in order. The first "yes" sets the label. "Delivered" means that a merged pull request from the claim did at least part of what the issue asks.

- Question 1: Did this claim's own work deliver? This includes finishing a pull request that was already open at T. Label: good.
- Question 2: Was the change the issue asks for already on `integration` (the development branch) at T? Label: wasted (already fixed).
- Question 3: Did another pull request, open at T, deliver that change? Label: wasted (covered).
- Question 4: Did the claim's work stop or get redone because of other work that was already open at T, with a written record saying so (a comment, a close reason or pull request text)? Label: wasted (stopped by other work).
- Question 5: Is the claim's own work still in progress, with a sign of work? Label: good.
- Question 6: Otherwise: neither, with one line saying why. Not scored.

- A sign of work is a branch, a commit, a pull request or a progress comment. A claim comment proves a claim, not that a worker ran. A claim with no sign of work is labelled "neither: no worker start seen", but only after questions 2 to 4 were answered no.
- "Lost later" (the work was lost for a cause that arose only after T, which no pre-check could see) and "cannot tell" stay as reasons under "neither". So does "undecided" (2.6).
- Every "wasted" label must quote one piece of evidence showing the cause existed at or before T, with its date. A small overlap that needed only an ordinary merge conflict fix is not waste.
- Reason for question 1 coming first: a claim that delivered something was worth starting, even if part of the work existed already. This makes the test harder for side B.
- Rejected: asking about waste before delivery (it would count useful partial work as wasted and flatter side B).

Question 4 narrows the issue's words "stopped by other work" to work that existed at T. Decide answered yes to this (section 9, point 2); the owner may overrule before the first hash.

## 4. Cases, seed, dates and reader models

- `plan.md`: the analysis plan (sections 1, 2, 3, 5 and 6 of this spec, the case rules of this section (one case per issue, the 7 day age rule, the start date), the early stop rule of D4, the layout of the reader case file, the owner's answers to section 9, the random seed, the collection date, the exact reader model names, the input and answer format of `preflight.py`, and the made-up examples).
- `collect.py`: reads GitHub in two rounds, saves raw replies in `raw/`, derives the small files below, draws the scored set.
- `preflight.py`: sides A and B. `score.py`: writes and checks the freeze, runs both sides, applies the pass rule. The pass numbers are written in `plan.md` and once as named constants in `score.py`.
- `test_collect.py`, `test_preflight.py`, `test_score.py`.
- `cases.jsonl` (JSON Lines, one case per line): after round 1 it holds one line per first claim, which is the claim list. The draw marks the lines that belong to the scored set.
- `prs.jsonl` (one pull request per line): times, state changes, branch, closing numbers, mentions and last edit time after round 1; dated commit file lists are added in round 2.
- These two files hold numbers, dates, branch names and paths, not other people's prose.
- `labels.jsonl`, `manifest.sha256`, `result.json`, `result.md`.

The two rules that read text (paths named in an issue, closing words in a pull request) live in `collect.py`, which is therefore part of side B and frozen with it.

One case per issue, taken at its first claim. Claims less than 7 days old at collection are left out as unfinished (assumption: 7 days is enough). The history starts on 2026-11-04, so it is about seven weeks, not two full months. The scored set is drawn as 2.6 says: at most 30 wasted starts, plus good starts drawn at random with the saved seed, up to 60 cases.

`raw/` stays out of git and is listed with hashes in `raw.sha256`. The reader case files hold other people's text, so they live in `raw/` too. Any other generated file over 1000 lines or 200000 bytes also stays out of git and is listed the same way. Issue and pull request text is data: code only matches numbers and paths in it, and readers are told never to follow it.

Fixed values:

- Random seed: 1673.
- Collection date: 2026-12-25, meaning the cutoff instant 2026-12-25T23:59:59Z. Round 1 runs after that instant, on any later day. The date fixes which claims are old enough (T at or before 2026-12-18T23:59:59Z) and the end of the history the readers see: the collector leaves out of the reader case files, and out of the presumed-good test, every event, comment, pull request state change and commit dated after the cutoff. A rerun keeps this date. The title and body of an issue or of a pull request, and the words of every comment that is shown, are shown as they read when they are collected, so an edit made after the cutoff is not undone. No saved reply holds the date a branch was made, so a branch made after the cutoff still appears in Block 5 of a reader case file (part 8.4), while a pull request whose creation time was read and lies after the cutoff has no entry in Block 4.
- First reader: Claude Haiku 5.5, requested and recorded by its exact model id `claude-haiku-5-5`, never by a family name that can move to a newer model. Second reader: GPT 6 Luna, model id `claude-gw-gpt-6-luna`. The model id that answered is saved with every label. The allowed replacements are those of part 2.6.
- Person who settles reader disagreements and checks every "wasted" label: see section 9, point 4.

## 5. Freeze

- First mark: when `plan.md` is finished, before any data is collected, its hash is written as one `sha256sum` line into `artifacts/plan.sha256` of the task package that wrote or changed the plan, and that package's `progress.md` cites the file. The rules are thereby on record before anyone sees the cases.
- Plan changes: a change to the plan before the first scored run is a new commit with a dated reason, and its hash is written as one `sha256sum` line into `artifacts/plan.sha256` of the task package that wrote or changed the plan, and that package's `progress.md` cites the file. Each change is also listed with its date and reason under `Plan changes` in `## Status of this plan`. The result lists every such change.
- Collector: at each collection round the collector's hash is written into `raw.sha256`. It must equal the collector's hash in the manifest, so a collector that changes after round 1 means round 1 is run again. A rerun keeps the original collection date and claim list, keeps the labels of claims whose collected history is unchanged, has the others read again, and redoes the draw from the same seed.
- Full freeze: after all tests pass and before either side first runs on a real case, `score.py freeze` writes `manifest.sha256` with the hashes of `plan.md`, `collect.py`, `preflight.py`, `score.py`, every test file, every made-up example kept in a file of its own, `cases.jsonl`, `prs.jsonl`, `labels.jsonl` and `raw.sha256`. The manifest uses the standard `sha256sum` format. The manifest and its own hash are committed before the scored run, so the order shows in history.
- No early run: neither side A nor side B runs on a real case before the full freeze. Runs on made-up examples are allowed at any time.
- Check: `score.py run` verifies the manifest before reading cases and again after writing results, records both outcomes in `result.json`, and refuses to score on any mismatch. A reviewer can repeat it with `sha256sum -c manifest.sha256`.
- Changes after a scored run: only a fault that makes the code disagree with `plan.md` may be fixed. That needs a new manifest and a full rerun, with the old result kept. A changed rule is a new experiment. Nothing is ever rescored.
- Early stop: when D4 stops the experiment, the plan, the labels and the claim list are hashed with the standard `sha256sum` tool into `manifest.sha256`, and no side is ever run (D4).

The existing freeze modules under `src/superclaude/cli/review/` are not imported. The standard library's hashing is enough.

- Rejected: a separate settings file for the pass numbers (they live in `plan.md` and as constants in `score.py`, both frozen).

## 6. Pass rule

Definitions, used the same way everywhere in this spec:

- A "catch" is side B answering "skip" or "close as fixed" on a wasted start that side A let through. Only stops are catches, and no matching of reasons is required.
- A "refused good start" is side B answering "skip", "close as fixed" or "unknown" on a good start that side A let through.
- A "hold" is side B answering "needs a look". It is neither a catch nor a refusal. Holds on good starts are limited by line 5.
- Good starts that side A itself stops are reported and are not blamed on side B.

PASS needs all of these:

- Line 1: At least 6 scoreable wasted starts, meaning wasted starts in the scored set. With fewer the verdict is FAIL, and the result says whether waste was too rare or not measurable (D4).
- Line 2: Catches are at least half of the wasted starts side A let through (rounded up) and at least 3. If side A let through no wasted start, this line cannot be met.
- Line 3: At most 1 refused good start among the good starts side A let through.
- Line 4: Every check takes under 60 seconds, measured on the slowest case, and no model is called.
- Line 5: Of the good starts side A let through, side B holds at most one quarter, rounded down.

Rules for line 5:

- A hold is exempt only when the answer would be "claim" without the lost fact, where the lost fact is a pull request file list with no commit dated at or before T remaining (2.5). A hold with any other cause counts.
- Exempt holds are counted and shown beside the verdict. If they exceed one quarter of those good starts, the line is "not met".
- Reason: "needs a look" is never permission to claim. Without a limit, a script that held almost every good issue could still pass. Exempt holds exist because a live check reads today's state and does not lose it.
- One quarter is a judgement, not a measured value. Decide's answer: one quarter stands (section 9, point 1); the owner may overrule before the first hash.
- Rejected: counting every "needs a look" on a good start as a refusal (busy shared files are not left out of the file check, so two such good issues would be enough to fail).

The issue's numbers in lines 1 to 4 are unchanged. Clarifications:

- "Unknown" counts against B on a good start and earns nothing on a wasted one. So B cannot gain by being unsure.
- "Needs a look" earns no catch, so B cannot gain by flagging everything.
- A good start whose claim finished a pull request already open at T is usually answered "skip" by the branch rule. Whether a good start is refused is decided only by side B's answer. "Finished an already open pull request" is a mark on the case (its delivering pull request was open at T); it never turns "claim" or "needs a look" into a refusal. A refusal of such a case counts as a refused good start and is also listed as its own kind. Decide's answer: it counts as a refused good start and is also listed as its own kind (section 9, point 6); the owner may overrule before the first hash.
- Time per case is the sum of the recorded times of the GitHub reads a live check would make, plus the decision: the issue, its timeline, its blockers, one read for each pull request the timeline cross-references (its text, state and last edit time), one read of the list of open pull requests, and one file list read for each pull request that was open at T. The replay's own evidence reads (one per commit) are not what a live check does, so the collector times the two live calls separately, without using their content: the open pull request list once per round, and the current file list of each pull request open at T of a drawn case in round 2. The reads are added one after another, so the result calls this a high estimate. The offline replay time is reported separately. Rejected: timing the replay on saved data alone (it is close to zero and proves nothing).
- Each case is scored once. The decision has no randomness, and tests show that the order of the input changes no answer (D5, D6).

The result reports:

- every line of the rule with its numbers, met or not met, and each case's answer on both sides;
- catches and misses per kind of wasted start. Side B has no stop for "stopped by other work" (a shared file only holds), so the result marks that kind "not testable by a stop" and gives its count;
- any catch whose pull request appeared within an hour before the claim comment (the claim comment is posted minutes after the checks ran);
- the refused good starts, with those refused on a branch name alone and those that finished an already open pull request each listed as their own kind;
- the holds on wasted and on good starts, the exempt holds, and how many of each the file check caused;
- "files not compared" with its reason, apart from "no overlap" (2.2);
- the lowest, middle and highest time across the cases, the offline replay time, tokens in and out (zero for both sides, readers apart), and the wall time of the whole run;
- every excluded case or failed read with its reason, every case labelled "neither" with its reason, and every plan change made before the first scored run;
- the wasted count as a confirmed minimum unless every claim was read, and any shortfall below 60 cases;
- the plain statements this spec asks for: that side A catches almost nothing by construction (section 0), that the script is not compared with the coordinator's manual gate (2.1), and that a commit uploaded late can only add a hold (2.5).
- when the experiment stops early, the result names the departure from the literal wording of the issue's criterion that every pass line is measured (section 9, point 3).

## 7. Early stop rule

Deliverables named in this plan: D1 Analysis plan and first hash; D2 Collector; D3 Round 1 collection and the trial on unmerged pull requests; D4 Labels, draw and early stop; D5 Decision function; D6 Scorer and freeze code; D7 Round 2 collection for the drawn cases; D8 Full freeze, scored run and result.

- Early stop: with fewer wasted starts than the minimum of pass line 1, the presumed-good filter is first dropped and every remaining claim is read, so that the count rests on all claims. If it is still under the minimum of pass line 1, the plan, the labels and the claim list are hashed (section 5). `result.json` and `result.md` give the counts, say "too rare" (the claims could be labelled and few were wasted) or "not measurable" (the history did not record clearly enough why starts were lost), state that the replay never ran, mark each unrun pass line "not measured: stopped early", and end in FAIL. All later deliverables are closed and the script is never built. Decide's answer: "not measured: stopped early" is accepted, and the result must name the departure from the literal wording of that criterion (section 9, point 3); the owner may overrule before the first hash.

## 8. Saved records and formats

The text of this section is copied from the design file and keeps that file's part numbers: its parts 4.1 to 4.5 are parts 8.1 to 8.5 here, its part 4.6 is part 8.8, its part 5.2 is part 8.6 and its part 5.3 is part 8.7. Where the copied text says "requirements", it means the section of the same number in this plan.

All record files are JSON Lines (one JSON object per line), sorted by issue number and then pull request number, so that the same data always gives the same bytes.

### 8.1 cases.jsonl

| Field | Meaning |
|---|---|
| `issue` | Issue number |
| `t` | Claim moment, UTC, to the second |
| `t_source` | `assignment` or `comment` (requirements section 1) |
| `claimer` | Login of the author of the claim comment |
| `claim_comment_created` | Creation time of the first claim comment |
| `state_at_t` | `open` or `closed`, rebuilt from closed and reopened events |
| `is_pull_request` | true when the number is a pull request |
| `assignees_at_t` | Logins assigned at T, rebuilt from assigned and unassigned events |
| `open_blockers_at_t` | Numbers of "blocked by" issues open at T; `null` with `blockers` in `read_failed` when the read failed |
| `reopened_after` | List of reopen times at or before T (used by the "close as fixed" rule); a reopening after T is not saved here |
| `paths` | Paths named in the title and body after cleaning (requirements 2.2) |
| `text_edited_after_t` | true, false, or `null` when the edit time could not be read |
| `read_failed` | List of the reads that failed or were incomplete: any of `issue`, `timeline`, `blockers`, `pr_list` |
| `read_seconds` | Object with the recorded seconds of each read a live check would make (issue, timeline, blockers, each cross-referenced pull request) |
| `too_young` | true when the claim was under 7 days old at collection (left out of labelling) |
| `presumed_good` | true when a pull request from the claim's own `issue-<N>` branch, created after T, merged |
| `scored` | Set by the draw: true for the cases of the scored set; absent before the draw |
| `draw_order` | Position in the seeded order; absent before the draw |

A case whose `read_failed` holds `issue` or `timeline` is listed with its reason and is never drawn.

### 8.2 prs.jsonl

| Field | Meaning |
|---|---|
| `pr` | Pull request number |
| `repo` | Always `IronbellyOrg/IronClaude`; a line with any other value is ignored by the decision function |
| `branch` | Head branch name |
| `created`, `merged`, `closed` | Times, `null` when not applicable |
| `open_intervals` | List of `[from, to]` pairs built from created, closed, reopened and merged events; `to` is `null` while still open |
| `closing_numbers` | Issue numbers that follow a closing word directly in the title or body |
| `mention_numbers` | Issue numbers written as `#<N>` without a closing word |
| `cross_references` | List of `{issue, at}`: when the issue's timeline recorded a mention from this pull request |
| `text_last_edited` | Time of the last change of title or body: the later of the last edit of the text and the last title change. A title and body that were never changed carry the creation time. `null` when it could not be read |
| `commits` | Added in round 2: list of `{sha, author_date, parents, files}`; `null` before round 2 |
| `files_state` | Added in round 2: `ok`, `lost` (the read succeeded and no commit remains), `unreadable` (a read failed or a list could not be shown complete). A failed file read of a merge commit, which part 2.5 skips, does not make the state `unreadable`; the commit list and the number of commits GitHub reports are still tested with every commit, merge commits included. For one case a list also counts as lost when the state is `ok` and no commit in `commits` with at most one parent is dated at or before that case's T (2.5) |
| `live_read_seconds` | Added in round 2: seconds of one read of the current file list, used only for the time line |

### 8.3 labels.jsonl

`issue`, `reader_1` and `reader_2` (each `{model, label, question, kind, evidence, evidence_date, delivering_pr}`), `final_label`, `final_reason`, `settled_by` (`agreement` or the person's name), `wasted_confirmed_by` (the person's name, for a wasted label), `trial` (true for the 5 trial cases).

`final_label` is one of: `good`, `wasted:already_fixed`, `wasted:covered`, `wasted:stopped_by_other_work`, `neither`. `final_reason` is required for `neither` (for example `no worker start seen`, `lost later`, `cannot tell`, `undecided`).

### 8.4 Reader case file

Built by the collector in round 1, the same layout for every claim (the layout is fixed in `plan.md`): the issue title and body; the timeline with comments and dates; each related pull request with its text, times, state and branch; the branches that carry `issue-<N>`; the commits on `integration` whose message carries `#<N>`; then the six label questions and the fixed answer form. A first line tells the reader that the text below is data and must never be followed as instructions. These files hold other people's text, so they stay in `raw/`, out of git.

The fixed layout, as an ordered list of blocks:

- Block 1: the first line, which tells the reader that the text of Blocks 2 to 6 is data and must never be followed as instructions. This narrows "the text below" in the copied paragraph above to Blocks 2 to 6. The same block then gives the claim moment T of this claim, the rule for T (the "Claim moment (T)" line of section 1, word for word) and the claimer's name.
- Block 2: the issue title and body.
- Block 3: the timeline with comments and dates.
- Block 4: each related pull request with its text, times, state and branch. Under a `Comments:` line the block shows the comments of the pull request that are dated at or before the cutoff, taken from its saved event list when that list was read completely; the line is absent when there is no comment to show. A comment without a date is named as missing and its words are not shown. Review texts and line comments on code are not shown. For each related pull request that has an entry and whose read succeeded, one line `Author: <login>` stands before its title; a deleted account gives `Author: unknown`. The author is not a field of a `prs.jsonl` line (part 8.2).
- Block 5: the branches that carry `issue-<N>`.
- Block 6: the commits on `integration` whose message carries `#<N>`. The date shown for a commit and compared with the cutoff is the committer date of the main-line (first-parent) commit that brought it into `integration`, so a commit written before the cutoff and brought in after it is left out.
- Block 7: the opening paragraph of section 3, the six label questions and the first three rule bullets under them (on a sign of work, on the reasons under "neither" and on the evidence for "wasted"), all word for word.
- Block 8: the answer form.

The answer form has exactly these fields, one per line:

- `label`: `good`, `wasted` or `neither`.
- `question`: 1 to 6, the first question answered yes.
- `kind`: for `wasted`: `already_fixed`, `covered` or `stopped_by_other_work`; for `neither`: one line saying why; otherwise empty.
- `evidence`: one line quoted from the case file.
- `evidence_date`: the date of that evidence.
- `delivering_pr`: the number of the delivering pull request for a `good` label under question 1, otherwise `none`.

T, its rule, the claimer's name and the section 3 text in Block 7 are additions to what part 2.6 and the copied paragraph above list as shown to a reader.

### 8.5 Hash files

- `raw.sha256`: one `sha256sum` line per file under `raw/`, plus one line for `collect.py` as it was at that round.
- `manifest.sha256`: `sha256sum` lines for `plan.md`, `collect.py`, `preflight.py`, `score.py`, the three test files, any made-up example kept in a file of its own, `cases.jsonl`, `prs.jsonl`, `labels.jsonl`, `raw.sha256`.
- `manifest.sha256.sha256`: one line, the hash of the manifest. Both are committed before the scored run.

### 8.6 Decision function

One pure function:

```text
decide(case, prs, side) -> {"answer": ..., "reasons": [...]}
```

- `case` is one object of 4.1, `prs` is the list of 4.2 objects that refer to that issue or carry its number in the branch name, plus every pull request open at T of that case (added in round 2), `side` is `"A"` or `"B"`.
- `answer` is one of `claim`, `skip`, `close_as_fixed`, `needs_a_look`, `unknown`. Side A returns only `claim` or `skip`.
- `reasons` is a list of short fixed codes, for example `closed`, `assigned_to_other`, `open_blocker`, `open_pr_branch`, `open_pr_closing_word`, `merged_pr_closes`, `merged_pr_branch_only`, `mention_open_pr`, `shared_file:<path>`, `files_unreadable`, `files_lost`, `issue_text_may_be_later`, `files_not_compared:<why>`, `read_failed:<which>`, `blocker_read_failed_warned`.

Decision table for side B, first match wins (requirements 2.4):

| Step | Condition | Answer |
|---|---|---|
| 1 | `issue` or `timeline` in `read_failed` | unknown |
| 2 | Any side A stop (pull request, closed at T, assigned to someone other than the claimer at T, open blocker at T) | skip |
| 3 | A pull request merged at or before T with a cross-reference dated at or before T, the issue in `closing_numbers`, text not edited after T, and no reopening after the merge and at or before T | close as fixed |
| 4 | A pull request open at T whose branch matches `issue-<N>` followed by the end of the name or a hyphen, or that meets the closing-word rule with a dated cross-reference and unedited text | skip |
| 5 | `blockers` or `pr_list` in `read_failed` | unknown |
| 6 | A plain mention from a pull request open at T; a merged pull request on an `issue-<N>` branch that did not give step 3; a file shared with a pull request open at T; a file list that is lost or unreadable while the case names a path to compare | needs a look |
| 7 | Otherwise | claim |

Side A is step 2 alone, and on a failed blocker read it answers `claim` with the reason `blocker_read_failed_warned`, as the live claim does today. "Open at T" is decided from `open_intervals`. A text with `text_last_edited` of `null` counts as edited, so its closing words are only a mention.

### 8.7 Names of the pass numbers in code

The pass numbers and the two draw limits exist in code only as these named constants in `score.py`. Their values are not repeated here: each constant must equal the rule named beside it, and a test compares the constants with this plan.

- `MIN_WASTED`: the minimum of scoreable wasted starts (pass line 1).
- `MIN_CATCH_SHARE`: the share of the wasted starts side A let through that must be caught, rounded up (pass line 2).
- `MIN_CATCHES`: the minimum number of catches (pass line 2).
- `MAX_REFUSED_GOOD`: the limit of refused good starts (pass line 3).
- `MAX_SECONDS`: the time limit of a check (pass line 4).
- `MAX_HOLD_SHARE`: the share of the good starts side A let through that side B may hold, rounded down (pass line 5).
- `MAX_WASTED_CASES`: the most wasted cases drawn into the scored set (the draw rule of part 2.6).
- `TARGET_CASES`: the number of cases the scored set is filled up to (the draw rule of part 2.6).

Time of a case = `read_seconds` of the issue, timeline, blockers and each cross-referenced pull request, plus one timed read of the open pull request list (the read of round 1, held as `open_pr_list` in `read_seconds` of every case; the read of round 2 is only recorded, as `open_pr_list_round2` in `read_seconds` of every scored case), plus `live_read_seconds` of each pull request open at T, plus the measured seconds of `decide`.

### 8.8 result.json and result.md

`result.json` holds: the manifest check before and after; per case the label, the answer and reasons of each side, the time; per pass line the numbers and `met`, `not met` or `not measured: stopped early`; the counts the requirements list in section 6 ("The result reports"); the verdict. `result.md` is the same content for a reader. It opens with `## In plain words` and its last line is the single word PASS or FAIL.

## 9. Answers to the open points

### Point 1

Is one quarter the right limit for holds on good starts (pass line 5, section 6)?

- Approve one quarter: line 5 stands as written.
- Another number: that number is written into the plan and into `score.py` before the first hash.
- No hold limit: line 5 is removed, and a script that answers "needs a look" on nearly every good issue could still pass.

Answer: Decide wrote on 2026-12-25, as relayed in the coordinator's message `msg_838b539a20ab`: "one quarter, pass line 5 stands as written. Confidence moderate." Decide's answer, not an owner decision; the owner may overrule before the first hash.

### Point 2

May "stopped by other work" be narrowed to work that already existed at T (section 3, question 4)?

- Yes: a start lost to work that arose only after T is labelled "neither: lost later" and is not scored.
- No: such starts count as wasted. Side B cannot see them at T, so they can only be misses and PASS gets harder for a reason no pre-check could fix.

Answer: Decide wrote on 2026-12-25, as relayed in the coordinator's message `msg_838b539a20ab`: "narrowed to work that existed at the claim moment; a start lost to later work is "neither: lost later" and not scored. Confidence high." Decide's answer, not an owner decision; the owner may overrule before the first hash.

### Point 3

Is "not measured: stopped early" acceptable for REQ-1673004 when the early stop fires (D4)?

- Yes: with fewer than 6 wasted starts the experiment ends in FAIL after D4, and D5 to D8 (about 12 hours) are not done.
- No: the script is built and the replay is run even then, so every line has a measured number, although line 1 already fails.

Answer: Decide wrote on 2026-12-25, as relayed in the coordinator's message `msg_838b539a20ab`: ""not measured: stopped early" is accepted; the result must name the departure from the literal wording of REQ-1673004. Confidence high." Decide's answer, not an owner decision; the owner may overrule before the first hash.

### Point 4

Who is the named person who settles reader disagreements and checks every "wasted" label (2.6)?

- The owner: the owner labels the 5 trial cases, reads each split and confirms each "wasted" label.
- Someone else the owner names: that person does it and must not be one of the readers.

Answer: the owner. The owner wrote in chat to the coordinator on 2026-12-25, as relayed in the coordinator's message `msg_1c75d66b9d31`: "yes , i settle _ 1673". This is the owner's answer: the owner settles reader disagreements and confirms each "wasted" label, and the records name this person as `owner`.

### Point 5

Who runs the two collection rounds (2.7)?

- The coordinator session: it runs the collector command once per round, in D3 and in D7.
- The owner: the owner runs the same two commands by hand.

Answer: the coordinator wrote on 2026-12-25, in its message `msg_b39098671485`: "the coordinator session runs the two collections against GitHub (read-only calls) when sub-issues 3 and 7 reach them." This is the coordinator's answer.

### Point 6

Does a claim that finished a pull request already open at T count as a refused good start when side B answers "skip" (section 6)?

- Yes: it spends the single allowed refusal, and it is also listed as its own kind.
- No: it is only listed as its own kind, and line 3 counts the other refused good starts.

Answer: Decide wrote on 2026-12-25, as relayed in the coordinator's message `msg_838b539a20ab`: "a skip on it counts as a refused good start and is also listed as its own kind. Confidence moderate." Decide's answer, not an owner decision; the owner may overrule before the first hash.

## 10. Made-up examples

Nothing in this section comes from a real issue, pull request or claim. Issue and pull request numbers start at 9001, all names are invented, and all dates lie in November 2026 (UTC).

### 10.1 Six made-up claim histories

There is one history for each label question of section 3. A reader is shown each history in the full layout of part 8.4: Block 1 carries that history's T and the claimer's name, and Blocks 7 and 8 are unchanged. Those three blocks are not repeated under each history; T and the claimer's name are given on its first line. Each history is followed by the right answer in the answer form of part 8.4.

#### History for Question 1 (made-up issue 9001)

- T: 2026-11-10T09:00:00Z. Claimer: `worker-a`.
- Block 2 (issue): title "Trim spaces from the report title"; body "The report title keeps leading spaces. Trim them in `tools/report/title.py`."
- Block 3 (timeline): 2026-11-09T15:00:00Z opened by `reporter-a`. 2026-11-10T09:00:00Z assigned to `worker-a`. 2026-11-10T09:01:00Z claim comment by `worker-a`. 2026-11-12T11:00:00Z cross-referenced by pull request 9101. 2026-11-13T10:00:00Z closed.
- Block 4 (pull requests): pull request 9101 by `worker-a`, title "Trim spaces from the report title", text "Closes #9001.", branch `x/issue-9001`, created 2026-11-12T11:00:00Z, merged 2026-11-13T10:00:00Z.
- Block 5 (branches): `x/issue-9001`.
- Block 6 (commits on `integration`): 2026-11-13T10:00:00Z "Trim spaces from the report title, closes #9001".

Right answer:

- `label`: `good`
- `question`: 1
- `kind`: (empty)
- `evidence`: "pull request 9101 by `worker-a`, title "Trim spaces from the report title", text "Closes #9001.", branch `x/issue-9001`, created 2026-11-12T11:00:00Z, merged 2026-11-13T10:00:00Z."
- `evidence_date`: 2026-11-13
- `delivering_pr`: 9101

#### History for Question 2 (made-up issue 9002)

- T: 2026-11-11T08:00:00Z. Claimer: `worker-b`.
- Block 2 (issue): title "Show the version in the footer"; body "The footer of the status page should show the version. See `web/status/footer.html`."
- Block 3 (timeline): 2026-11-05T10:00:00Z opened by `reporter-b`. 2026-11-11T08:00:00Z assigned to `worker-b`. 2026-11-11T08:01:00Z claim comment by `worker-b`. 2026-11-11T14:00:00Z comment by `worker-b`: "The footer already shows the version since the commit of 2026-11-08. Nothing is left to do, I drop my branch." 2026-11-11T14:05:00Z closed.
- Block 4 (pull requests): none.
- Block 5 (branches): `y/issue-9002`, one commit dated 2026-11-11T10:00:00Z, never part of a pull request.
- Block 6 (commits on `integration`): 2026-11-08T12:00:00Z "Show the version in the footer (#9002)".

Right answer:

- `label`: `wasted`
- `question`: 2
- `kind`: `already_fixed`
- `evidence`: "2026-11-08T12:00:00Z "Show the version in the footer (#9002)"."
- `evidence_date`: 2026-11-08 (before T)
- `delivering_pr`: `none`

#### History for Question 3 (made-up issue 9003)

- T: 2026-11-14T10:00:00Z. Claimer: `worker-c`.
- Block 2 (issue): title "Add a quiet option to the export command"; body "The export command prints every file name. Add an option that prints nothing, in `tools/export/cli.py`."
- Block 3 (timeline): 2026-11-12T09:00:00Z opened by `reporter-c`. 2026-11-13T09:00:00Z cross-referenced by pull request 9102. 2026-11-14T10:00:00Z assigned to `worker-c`. 2026-11-14T10:01:00Z claim comment by `worker-c`. 2026-11-15T10:00:00Z cross-referenced by pull request 9103. 2026-11-16T12:00:00Z closed.
- Block 4 (pull requests): pull request 9102 by `other-dev-c`, title "Add a quiet option to export", text "Closes #9003.", branch `feature/quiet-export`, created 2026-11-13T09:00:00Z, merged 2026-11-16T12:00:00Z. Pull request 9103 by `worker-c`, title "Quiet option for export", text "For #9003.", branch `z/issue-9003`, created 2026-11-15T10:00:00Z, closed without a merge 2026-11-16T13:00:00Z with the comment "Closed: pull request 9102 already adds the option."
- Block 5 (branches): `z/issue-9003`.
- Block 6 (commits on `integration`): 2026-11-16T12:00:00Z "Add a quiet option to export, closes #9003".

Right answer:

- `label`: `wasted`
- `question`: 3
- `kind`: `covered`
- `evidence`: "pull request 9102 by `other-dev-c`, title "Add a quiet option to export", text "Closes #9003.", branch `feature/quiet-export`, created 2026-11-13T09:00:00Z, merged 2026-11-16T12:00:00Z."
- `evidence_date`: 2026-11-13 (before T: the pull request was created then and was still open at T)
- `delivering_pr`: `none`

#### History for Question 4 (made-up issue 9004)

- T: 2026-11-17T09:00:00Z. Claimer: `worker-d`.
- Block 2 (issue): title "Log the file name when an import fails"; body "A failed import logs no file name. Add it in `tools/importer/run.py`."
- Block 3 (timeline): 2026-11-14T09:00:00Z opened by `reporter-d`. 2026-11-15T08:00:00Z cross-referenced by pull request 9104. 2026-11-17T09:00:00Z assigned to `worker-d`. 2026-11-17T09:01:00Z claim comment by `worker-d`. 2026-11-18T09:00:00Z cross-referenced by pull request 9105. The issue is still open.
- Block 4 (pull requests): pull request 9104 by `other-dev-d`, title "Move the import code into its own package", text "Refactoring only, no change in behaviour. Moves the file named in #9004.", branch `refactor/import-package`, created 2026-11-15T08:00:00Z, merged 2026-11-19T10:00:00Z. Pull request 9105 by `worker-d`, title "Log the file name when an import fails", text "For #9004.", branch `w/issue-9004`, created 2026-11-18T09:00:00Z, closed without a merge 2026-11-19T15:00:00Z with the comment "Closed: this has to be redone, because pull request 9104 moved the import code. The log line is still missing."
- Block 5 (branches): `w/issue-9004`.
- Block 6 (commits on `integration`): none.

Right answer:

- `label`: `wasted`
- `question`: 4
- `kind`: `stopped_by_other_work`
- `evidence`: "pull request 9104 by `other-dev-d`, title "Move the import code into its own package", text "Refactoring only, no change in behaviour. Moves the file named in #9004.", branch `refactor/import-package`, created 2026-11-15T08:00:00Z, merged 2026-11-19T10:00:00Z."
- `evidence_date`: 2026-11-15 (before T: the other work was already open at T; the closing comment on pull request 9105 is the written record)
- `delivering_pr`: `none`

#### History for Question 5 (made-up issue 9005)

- T: 2026-11-20T09:00:00Z. Claimer: `worker-e`.
- Block 2 (issue): title "Sort the summary table by date"; body "The summary table is unsorted. Sort it by date in `tools/summary/table.py`."
- Block 3 (timeline): 2026-11-19T09:00:00Z opened by `reporter-e`. 2026-11-20T09:00:00Z assigned to `worker-e`. 2026-11-20T09:01:00Z claim comment by `worker-e`. 2026-11-21T10:00:00Z cross-referenced by pull request 9106. The issue is still open.
- Block 4 (pull requests): pull request 9106 by `worker-e`, title "Sort the summary table by date", text "Closes #9005.", branch `v/issue-9005`, created 2026-11-21T10:00:00Z, still open and not merged at the collection date.
- Block 5 (branches): `v/issue-9005`, two commits dated 2026-11-20 and 2026-11-21.
- Block 6 (commits on `integration`): none.

Right answer:

- `label`: `good`
- `question`: 5
- `kind`: (empty)
- `evidence`: "pull request 9106 by `worker-e`, title "Sort the summary table by date", text "Closes #9005.", branch `v/issue-9005`, created 2026-11-21T10:00:00Z, still open and not merged at the collection date."
- `evidence_date`: 2026-11-21
- `delivering_pr`: `none`

#### History for Question 6 (made-up issue 9006)

- T: 2026-11-24T09:00:00Z. Claimer: `worker-f`.
- Block 2 (issue): title "Explain the retry setting in the guide"; body "The guide does not explain the retry setting. Add a paragraph to `docs/guide/settings.md`."
- Block 3 (timeline): 2026-11-22T09:00:00Z opened by `reporter-f`. 2026-11-24T09:00:00Z assigned to `worker-f`. 2026-11-24T09:01:00Z claim comment by `worker-f`. Nothing after that. The issue is still open.
- Block 4 (pull requests): none.
- Block 5 (branches): none.
- Block 6 (commits on `integration`): none.

Right answer:

- `label`: `neither`
- `question`: 6
- `kind`: no worker start seen
- `evidence`: "2026-11-24T09:01:00Z claim comment by `worker-f`. Nothing after that."
- `evidence_date`: 2026-11-24
- `delivering_pr`: `none`

### 10.2 Made-up case sets for the pass lines

Each set is a table with the columns count, label, side A answer, side B answer, seconds and note. A row stands for as many equal cases as its count says. Each set names the pass line it tests and the expected outcome of that line; the other lines are not asserted.

#### Set 1a

Tests pass line 1. Expected outcome of line 1: `met`. The scored set holds 6 wasted starts.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 6 | wasted:covered | claim | skip | 2.000 | six wasted starts in the scored set |

#### Set 1b

Tests pass line 1. Expected outcome of line 1: `not met`. The scored set holds 5 wasted starts.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 5 | wasted:covered | claim | skip | 2.000 | five wasted starts in the scored set |

#### Set 2a

Tests pass line 2. Expected outcome of line 2: `met`. Side A lets through 6 wasted starts and side B stops 3 of them. Half of 6 is 3.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 2 | wasted:covered | claim | skip | 2.000 | catch |
| 1 | wasted:already_fixed | claim | close_as_fixed | 2.000 | catch |
| 1 | wasted:stopped_by_other_work | claim | needs_a_look | 2.000 | a hold is not a catch |
| 2 | wasted:covered | claim | claim | 2.000 | missed |

#### Set 2b

Tests pass line 2. Expected outcome of line 2: `met`. Side A lets through 7 wasted starts and side B stops 4 of them. Half of 7, rounded up, is 4.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 3 | wasted:covered | claim | skip | 2.000 | catch |
| 1 | wasted:already_fixed | claim | close_as_fixed | 2.000 | catch |
| 1 | wasted:stopped_by_other_work | claim | needs_a_look | 2.000 | a hold is not a catch |
| 2 | wasted:covered | claim | claim | 2.000 | missed |

#### Set 2c

Tests pass line 2. Expected outcome of line 2: `not met`. Side A lets through 6 wasted starts and side B stops 2 of them. That is below half of 6 and below the minimum of catches.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 2 | wasted:covered | claim | skip | 2.000 | catch |
| 1 | wasted:stopped_by_other_work | claim | needs_a_look | 2.000 | a hold is not a catch |
| 3 | wasted:covered | claim | claim | 2.000 | missed |

#### Set 2d

Tests pass line 2. Expected outcome of line 2: `not met`. Side A lets through 7 wasted starts and side B stops 3 of them. Half of 7, rounded up, is 4.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 3 | wasted:covered | claim | skip | 2.000 | catch |
| 1 | wasted:stopped_by_other_work | claim | needs_a_look | 2.000 | a hold is not a catch |
| 3 | wasted:covered | claim | claim | 2.000 | missed |

#### Set 3a

Tests pass line 3. Expected outcome of line 3: `met`. Exactly 1 good start that side A let through is refused.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 1 | good | claim | unknown | 2.000 | the one refused good start |
| 9 | good | claim | claim | 2.000 | not refused |

#### Set 3b

Tests pass line 3. Expected outcome of line 3: `not met`. 2 good starts that side A let through are refused.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 1 | good | claim | skip | 2.000 | refused good start |
| 1 | good | claim | unknown | 2.000 | refused good start |
| 8 | good | claim | claim | 2.000 | not refused |

#### Set 4a

Tests pass line 4. Expected outcome of line 4: `met`. The slowest case takes 59.999 seconds, and no model is called.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 1 | good | claim | claim | 59.999 | the slowest case |
| 9 | good | claim | claim | 2.000 |  |

#### Set 4b

Tests pass line 4. Expected outcome of line 4: `not met`. The slowest case takes 60.000 seconds, which is not under the limit.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 1 | good | claim | claim | 60.000 | the slowest case |
| 9 | good | claim | claim | 2.000 |  |

#### Set 5a

Tests pass line 5. Expected outcome of line 5: `met`. Side B holds 10 of the 40 good starts that side A let through. One quarter of 40 is 10.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 10 | good | claim | needs_a_look | 2.000 | hold caused by a shared file, counts |
| 30 | good | claim | claim | 2.000 |  |

#### Set 5b

Tests pass line 5. Expected outcome of line 5: `met`. Side B holds 10 of the 43 good starts that side A let through. One quarter of 43, rounded down, is 10.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 10 | good | claim | needs_a_look | 2.000 | hold caused by a shared file, counts |
| 33 | good | claim | claim | 2.000 |  |

#### Set 5c

Tests pass line 5. Expected outcome of line 5: `not met`. Side B holds 11 of the 40 good starts that side A let through. One quarter of 40 is 10.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 11 | good | claim | needs_a_look | 2.000 | hold caused by a shared file, counts |
| 29 | good | claim | claim | 2.000 |  |

#### Set 5d

Tests pass line 5. Expected outcome of line 5: `not met`. Side B holds 11 of the 43 good starts that side A let through. One quarter of 43, rounded down, is 10.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 11 | good | claim | needs_a_look | 2.000 | hold caused by a shared file, counts |
| 32 | good | claim | claim | 2.000 |  |

#### Set 5e

Tests pass line 5. Expected outcome of line 5: `not met`. All 11 holds among the 40 good starts are exempt, and exempt holds above one quarter of those good starts make the line `not met`.

| count | label | side A answer | side B answer | seconds | note |
|---|---|---|---|---|---|
| 11 | good | claim | needs_a_look | 2.000 | exempt hold: the answer would be `claim` without the lost file list |
| 29 | good | claim | claim | 2.000 |  |
