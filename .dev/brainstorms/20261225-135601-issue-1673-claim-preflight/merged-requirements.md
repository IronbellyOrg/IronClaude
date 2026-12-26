# Spec: claim pre-check experiment (issue 1673)

## In plain words
<!-- Source: new section asked for by the merge brief; facts from base V2 section 0 and the plan's list of open decisions -->

Background: Workers are sometimes started on issues that are already fixed or already covered by an open pull request. This spec describes an experiment. A small read-only script is replayed on 60 past claims, with no model call, to see whether it would have stopped those wasted starts without refusing good ones. Nothing live changes, and a PASS adopts nothing. Six points need the owner's answer before the plan is fixed (section 9).

What each answer does:
- Approve all six as recommended: the plan is written with a hold limit of one quarter, with "stopped by other work" narrowed to work that existed at the claim, with an early stop that ends in FAIL and marks the unrun lines "not measured", with the owner as the person who checks labels, with the coordinator session running the two collections, and with a claim that finished an already open pull request counted as a refused good start. Work then starts with deliverable D1.
- Change one: name the point and the answer you want. Section 9 says in one line what each other answer would do. Only that point changes in the plan. Nothing is collected until all six are settled.

Risks: The experiment may stop early with FAIL if fewer than 6 wasted starts are found. Today's checks let every past claim through, so a PASS shows less than it seems to. The work is estimated at 32 hours, plus the owner's time to check each "wasted" label.

## 0. What this is, and the one thing to know first
<!-- Source: base V2 section 0; R10 (the set may hold fewer than 60 cases) -->

A read-only script answers, for an issue about to be claimed: claim, skip, close as fixed, needs a look, or unknown. It is replayed on 60 past claims (fewer if fewer can be labelled) with no model call and compared with today's claim checks. A PASS adopts nothing.

The one thing to know: every case is a claim that did happen, so today's checks let it through at the time (apart from the blocker check, which is newer than the oldest claims). Today's checks will therefore catch almost nothing, and the experiment really asks whether the script beats doing nothing without refusing good issues. The result file must say this. The limit on refused good starts is the bar that matters.

## 1. Words used
<!-- Source: base V2 section 1; R1 from V1 section 2.5 (claim moment); "stop" and "hold" from the plan's Metadata and V1 section 1 -->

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
<!-- Source: base V2 section 2; R1, R2 from V1 sections 2.4 and 2.5; R3; R4; R8 from V1 section 2.7; R10; R13; R14 from V3; R15; R18; R19 -->

### 2.1 Side A
<!-- Source: base V2 section 2.1; R15 from V2 and V3 -->

Side A is the four stops in `refs/claim.md` lines 40-46 as of commit 74166bceb: the number is a pull request; the issue is closed; it is assigned to someone other than the claimer; it has an open "blocked by" issue. Any stop gives "skip", otherwise "claim". There is exactly one side A.

- Reason: these are the only checks that stop a claim today.
- Blocker dates: use the dated link event if GitHub gives one (assumption). If not, count a link that exists today when the blocking issue was open at T. This can only strengthen side A.
- Failed blocker read: side A warns and goes on, as the live claim does today. Side B answers "unknown" in the same situation (2.4).
- The result says that it does not compare the script with the coordinator's manual gate.
- Rejected: adding the accuracy check's "out of date" verdict, or reporting its number beside side A. It never stops a claim, it means the issue text is stale and not that the work is wasted, and a later claim overwrites the saved comment.
- Rejected: the coordinator's scoring gate of 2026-12-25. It existed at none of the past claims, its scores come from a model, and replaying it would use hindsight.
- Rejected: reporting several baselines. It invites picking the flattering one.

### 2.2 File source for side B
<!-- Source: base V2 section 2.2; R4 (edited issue text stays in); R14 from V3 (path cleaning); R19 (files not compared) -->

Side B uses only file paths written in the issue's title and body. A path counts only if it contains a slash. A trailing line number is stripped first. Absolute paths, paths containing `..`, wildcards and web addresses are ignored. A path matches a changed file that equals it or ends with a slash followed by it.

- Reason: this is all a script with no model can have before the claim writes anything.
- If the issue text was edited after T (GitHub's last edit time, assumption: readable by a GraphQL query, GitHub's second read interface), the case stays in the set. Today's text is used and marked "may be later". Such text can only produce "needs a look", never "unknown" and never a stop.
- When there is nothing to compare, the result says "files not compared" with its reason: no path named, all named paths under `.dev/`, or file list unreadable. This is reported apart from "no overlap", and the result counts these cases. Naming no path is a known fact, not a failed read.
- When the issue names no path (or only paths under `.dev/`), an unreadable pull request file list adds no hold, because there is nothing to compare it with.
- Rejected: leaving out every issue whose text was edited after T. The text feeds only the file comparison, which earns no catch, so later knowledge in it cannot help side B pass.
- Rejected: saved estimate paths. A model writes them after the issue is assigned, so no live pre-claim script could have them. No second version of B is built.
- Rejected: the solved-precedent file list. It was added on 2026-12-23, after nearly all the past claims.

### 2.3 File overlap
<!-- Source: base V2 section 2.3; R6 (holds are now limited by pass line 5) -->

A file shared with an open pull request gives "needs a look", never "skip". All paths under `.dev/` are ignored. No other folder or file is left out.

- Reason: central files are changed by several pull requests, and only one good start may be refused. With "needs a look" no list of central files has to be tuned.
- Consequence, stated plainly: the file check cannot help B pass. It can only cost B, through the hold limit in pass line 5 (section 6). The result reports how many wasted and how many good starts it flagged, so the owner can judge its worth.
- Rejected: "skip" on any overlap, and overlap thresholds (numbers that would need tuning on real cases).

### 2.4 What "an open pull request covers this issue" means
<!-- Source: base V2 section 2.4; R2 from V1 section 2.4 (close as fixed); R3 from V1 and V2 (branch rule, same repository); R4 (lost facts); R14 from V3 (reopened pull requests) -->

A pull request is open at T if it was created at or before T and was not merged or closed by T. Drafts count as open. A pull request that was closed and reopened is open only in the intervals when it was open. Only pull requests in `IronbellyOrg/IronClaude` count. An open pull request covers issue N if either:

1. its branch name contains `issue-<N>` followed by the end of the name or a hyphen (so `issue-14560` does not match 1456); or
2. its title or body has a closing word directly before `#<N>`, the issue timeline has a cross-reference from it dated at or before T, and its text was not edited after T.

Anything weaker from a pull request open at T (a dated cross-reference or a `#<N>` with no closing word) is a plain mention and gives "needs a look". A plain mention from a pull request that was merged or closed by T gives nothing, with one exception: a merged pull request whose branch carries `issue-<N>` and that does not meet the three "close as fixed" conditions below gives "needs a look", whatever its text or cross-reference says. If the date of the last text edit cannot be read, closing words count only as a mention.

A pull request merged at or before T gives "close as fixed" only when all three of these hold: the issue timeline has a cross-reference from it dated at or before T; its text has a closing word directly before `#<N>` and was not edited after T; and the issue was not reopened after the merge and at or before T. A merged pull request known only by its branch name gives "needs a look".

- Reason for the branch rule: the branch name is fixed when the pull request opens. Pull request 1663 delivered issue 1456 from the branch `ironbelly/issue-1456` while GitHub's closing-reference list for it was empty.
- Reason for the stricter merged rule: one issue can need several pull requests, so a merged branch alone does not prove the issue is done.
- The result lists every good start that was refused on a branch name alone.
- Rejected: GitHub's closing-reference list (empty on pull request 1663); search by bare number (matches unrelated text); treating every cross-reference as cover (refuses good starts); asking for a dated link in addition to the branch name (the branch name is already fixed at opening; refusals on a branch name alone are listed in the result instead).

Order of side B's answers, first match wins:

1. The issue or its timeline could not be read: unknown. (In the replay such a case has already left the set, 2.5.)
2. Any side A stop: skip.
3. A merged pull request meets the three conditions above: close as fixed.
4. An open pull request covers the issue: skip.
5. Any other needed fact is lost or failed to read (for example the pull request list or the blocker list): unknown.
6. A plain mention from a pull request open at T, a merged pull request whose branch carries `issue-<N>` and that did not give "close as fixed", a shared file, or a pull request file list that is lost or unreadable while the issue names a path to compare: needs a look.
7. Otherwise: claim.

### 2.5 Rebuilding the past state
<!-- Source: base V2 section 2.5; R1 from V1 section 2.5 (claim moment); R4 from V2 round 2 and V1 (what leaves the set, lost facts); R13 from V1, V2 round 2 and V3 (file lists from dated commits) -->

Trusted as of T: event times in the timeline (closed, reopened, assigned, unassigned, cross-referenced); each pull request's creation, merge, close and reopen times and its branch name; and the file lists of its commits on GitHub whose author date is at or before T. The author date is the date the commit was written (assumption: re-uploading a commit keeps it). Commits with more than one parent (merge commits) are skipped. Today's pull request file list is never used as evidence (it is read only to time the call, section 6). Who was assigned at T is rebuilt from both the assigned and the unassigned events. The claimer is the author of the claim comment.

- T is the assignment event, not the comment (section 1). Reason: the assignment comes first in a claim, so this avoids crediting side B with a pull request opened while the claim was running. Rejected: using only the comment's creation time.
- A case leaves the set only when its issue or its timeline could not be read. It is listed with its reason. No case is swapped for another.
- An issue whose text was edited after T stays in (2.2).
- A pull request's file list is lost only when no commit dated at or before T remains, for example after a force push (replacing already uploaded commits). A lost list gives "needs a look" if nothing stronger applies.
- Every list is read to its last page, and a list that cannot be read, or cannot be shown complete, is never treated as empty. Only a pull request's commit or file list that is unreadable gives "needs a look". Any other unreadable or incomplete list (the pull request list, the blocker list) is a failed read and gives "unknown" (2.4 step 5). An incomplete issue timeline removes the case, as above.
- Any other lost fact gives "unknown", unless another check already gave a stop.
- A closing-word match on text edited after T is downgraded to a mention. This can only weaken B.
- A commit uploaded late (written before T, sent to GitHub after it) can only add a hold. It never earns a catch. The result states this.
- Rejected: leaving out every case that overlaps a force-pushed pull request (it could empty the set, and it removes busy periods where wrong refusals are most likely); demanding proof of each pull request's past branch head (it feeds only holds and would often be missing).

### 2.6 Readers and labels
<!-- Source: base V2 section 2.6; R18 (named person is not a reader, reader swap); R10 from V1 section 2.6 and V3 (the draw); point-tally C-008 (30-claim filter check) -->

Two small models from different families read each case: Claude Haiku and GPT 6 Luna. They have no tools. Each is shown one fixed case file per claim, built by the collector in round 1: the issue title and body, its timeline with comments, every related pull request with its text, times, state and branch, the branches that carry `issue-<N>`, and the commits on `integration` whose message carries `#<N>` (read from the local repository, read-only). Each reader returns one label and the dated evidence for it, and for a "good" label under question 1 the number of the delivering pull request, which is saved in `labels.jsonl` so that the scorer can tell when that pull request was open at T. A person named in the plan (open decision 4 in section 9) settles every disagreement and checks every "wasted" label. That person is not one of the readers. A case the person cannot settle is labelled "neither: undecided". No third reader votes.

- Smallest paid test first: 5 cases, also labelled by the person. If a reader differs from the person on 2 or more, that reader is swapped for another small model of a different family, so that the two readers still come from different families, and the trial is repeated (the threshold is an assumption). A reader that labels any of the 6 made-up histories wrongly is swapped under the same rule. Allowed readers: Claude Haiku, GPT 6 Luna, Muse Ember, a small Flash model. If no allowed pair passes, the experiment ends in FAIL, "not measurable": the reading step is skipped, the plan, the claim list and any trial labels are hashed, every pass line is marked "not measured", and all later deliverables are closed.
- Reader tokens are recorded from the session files and reported apart from the two sides, which use zero.
- Rejected: letting the person take over a failed reader's seat (the person would then check their own labels); two people (much more human time); two large models (forbidden); one reader (the issue asks for two); any GLM 5.4 seat (forbidden).

To save labelling, a claim is "presumed good" when a pull request from its own `issue-<N>` branch, created after T, merged. Only the rest go to the readers at first. This filter looks at what happened to the claim's own work, not at what side B could see at T, so it does not steer the result toward B. It is checked by reading 30 randomly chosen presumed-good claims. If even one is labelled wasted, the filter is dropped and every claim is read.

The draw of the scored set happens at the end of the labelling deliverable (D4), not at collection time:

- Candidates are sorted by T and then by issue number. The saved seed sets the random order.
- At most 30 wasted cases are drawn, so that good starts remain in the set. With 30 or fewer wasted cases, all are taken.
- Good starts are drawn from all claims, presumed good or not, until the set holds 60. Both readers read every drawn case that has not been read yet.
- If a drawn presumed-good claim is labelled wasted, the filter is dropped, every claim is read, and the draw starts again from the same seed.
- Any other drawn claim whose final label is not "good" (a "neither", or a wasted start outside the 30) is skipped, does not count toward the 60, and the next claim in the seeded order is taken.
- With fewer than 60 labelled cases, all are scored and the shortfall is reported. With fewer than 6 wasted cases in the scored set, the verdict is FAIL.
- The wasted count is reported as a confirmed minimum unless every claim was read.
- Rejected: drawing good starts only from presumed-good claims (it would hide the good starts side B is most likely to refuse); drawing at collection time (the labels the draw depends on do not exist yet).

### 2.7 Who collects the data
<!-- Source: base V2 section 2.7; R8 from V1 deliverables 2 and 6 (two rounds) -->

The worker writes and tests the collector. The coordinator session runs it, once per round (assumption: its shell is not under the worker's launch guard); if it cannot, the owner runs the same command (open decision 5 in section 9). The worker must not use a script to get GitHub calls past its own guard. The collector only reads, and every call names `IronbellyOrg/IronClaude` outright.

There are two collection rounds:

- Round 1, for every claim: the issue, its timeline, its blockers, and for every pull request that refers to the issue or carries its number in the branch name: its times, state changes, branch, cross-references, text and last edit time; also the branches that carry `issue-<N>`, the commits on `integration` whose message carries `#<N>`, and from these the reader case file of 2.6.
- Round 2, only for the drawn cases and only after the early stop (D4) is passed: the pull requests open at T and the per-commit file lists of each of them.

- Reason: the file lists are the costly part and are needed only for the drawn cases. If the early stop fires, round 2 never happens.
- Rejected: collecting everything in a single round (it reads pull request file lists before anyone knows which cases are scored, or whether the early stop fires); hundreds of single calls by the worker (slow and not repeatable); loosening the guard.

### 2.8 Collector and decision function
<!-- Source: base V2 section 2.8 -->

They are split. `collect.py` does all reading and saves dated facts. `preflight.py` is one pure function (same input, same output, no network, no model) taking the case, the pull request records and the side (A or B) and returning an answer with reasons. A failed read is stored as a flag, which the function turns into the answer that the order in 2.4 gives: "unknown" for side B, except that a lost or unreadable pull request file list gives "needs a look".

- Rejected: one script that reads and decides (not repeatable, hard to test); separate A and B scripts (duplicated stops that could drift apart).

## 3. Wasted start and good start
<!-- Source: base V2 section 3; R5 from V1 section 3 with V2's unscored labels; R18 ("neither: undecided"); R21 (finishing an already open pull request) -->

Readers judge from the history up to the collection date and apply the questions in order. The first "yes" sets the label. "Delivered" means that a merged pull request from the claim did at least part of what the issue asks.

1. Did this claim's own work deliver? This includes finishing a pull request that was already open at T. Label: good.
2. Was the change the issue asks for already on `integration` (the development branch) at T? Label: wasted (already fixed).
3. Did another pull request, open at T, deliver that change? Label: wasted (covered).
4. Did the claim's work stop or get redone because of other work that was already open at T, with a written record saying so (a comment, a close reason or pull request text)? Label: wasted (stopped by other work).
5. Is the claim's own work still in progress, with a sign of work? Label: good.
6. Otherwise: neither, with one line saying why. Not scored.

- A sign of work is a branch, a commit, a pull request or a progress comment. A claim comment proves a claim, not that a worker ran. A claim with no sign of work is labelled "neither: no worker start seen", but only after questions 2 to 4 were answered no.
- "Lost later" (the work was lost for a cause that arose only after T, which no pre-check could see) and "cannot tell" stay as reasons under "neither". So does "undecided" (2.6).
- Every "wasted" label must quote one piece of evidence showing the cause existed at or before T, with its date. A small overlap that needed only an ordinary merge conflict fix is not waste.
- Reason for question 1 coming first: a claim that delivered something was worth starting, even if part of the work existed already. This makes the test harder for side B.
- Rejected: asking about waste before delivery (it would count useful partial work as wasted and flatter side B).

Question 4 narrows the issue's words "stopped by other work" to work that existed at T. This is a proposed change that the owner must agree to before the first hash (open decision 2 in section 9).

## 4. Files and data
<!-- Source: base V2 section 4; R8 (two rounds); R10 (draw at the end of labelling, at most 30 wasted) -->

Everything new is in `.dev/eval-workspaces/exp-claim-preflight/`; the task package is in `.dev/tasks/`.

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

## 5. Freeze
<!-- Source: base V2 section 5; R16 (plan changes, manifest content, collector hash); R17 (no side runs on a real case before the full freeze); R9 (hashes on the early-stop path) -->

- First mark: when `plan.md` is finished, before any data is collected, its hash is written into the task's `progress.md`. The rules are thereby on record before anyone sees the cases.
- Plan changes: a change to the plan before the first scored run is a new commit with a dated reason and a new plan hash in `progress.md`. The result lists every such change.
- Collector: at each collection round the collector's hash is written into `raw.sha256`. It must equal the collector's hash in the manifest, so a collector that changes after round 1 means round 1 is run again. A rerun keeps the original collection date and claim list, keeps the labels of claims whose collected history is unchanged, has the others read again, and redoes the draw from the same seed.
- Full freeze: after all tests pass and before either side first runs on a real case, `score.py freeze` writes `manifest.sha256` with the hashes of `plan.md`, `collect.py`, `preflight.py`, `score.py`, every test file, every made-up example kept in a file of its own, `cases.jsonl`, `prs.jsonl`, `labels.jsonl` and `raw.sha256`. The manifest uses the standard `sha256sum` format. The manifest and its own hash are committed before the scored run, so the order shows in history.
- No early run: neither side A nor side B runs on a real case before the full freeze. Runs on made-up examples are allowed at any time.
- Check: `score.py run` verifies the manifest before reading cases and again after writing results, records both outcomes in `result.json`, and refuses to score on any mismatch. A reviewer can repeat it with `sha256sum -c manifest.sha256`.
- Changes after a scored run: only a fault that makes the code disagree with `plan.md` may be fixed. That needs a new manifest and a full rerun, with the old result kept. A changed rule is a new experiment. Nothing is ever rescored.
- Early stop: when D4 stops the experiment, the plan, the labels and the claim list are hashed with the standard `sha256sum` tool into `manifest.sha256`, and no side is ever run (D4).

The existing freeze modules under `src/superclaude/cli/review/` are not imported. The standard library's hashing is enough.

- Rejected: a separate settings file for the pass numbers (they live in `plan.md` and as constants in `score.py`, both frozen).

## 6. Pass rule
<!-- Source: base V2 section 6; R3 (refusals on a branch name alone); R6 from V1 section 5 line 4 (hold line); R7 from V1 section 5 and V3 (time); R9 (early stop); R11 from V3 (one run per case); R19; R20; R21; merge brief rule 4 (final numbering) -->

Definitions, used the same way everywhere in this spec:

- A "catch" is side B answering "skip" or "close as fixed" on a wasted start that side A let through. Only stops are catches, and no matching of reasons is required.
- A "refused good start" is side B answering "skip", "close as fixed" or "unknown" on a good start that side A let through.
- A "hold" is side B answering "needs a look". It is neither a catch nor a refusal. Holds on good starts are limited by line 5.
- Good starts that side A itself stops are reported and are not blamed on side B.

PASS needs all of these:

1. At least 6 scoreable wasted starts, meaning wasted starts in the scored set. With fewer the verdict is FAIL, and the result says whether waste was too rare or not measurable (D4).
2. Catches are at least half of the wasted starts side A let through (rounded up) and at least 3. If side A let through no wasted start, this line cannot be met.
3. At most 1 refused good start among the good starts side A let through.
4. Every check takes under 60 seconds, measured on the slowest case, and no model is called.
5. Of the good starts side A let through, side B holds at most one quarter, rounded down.

Rules for line 5:

- A hold is exempt only when the answer would be "claim" without the lost fact, where the lost fact is a pull request file list with no commit dated at or before T remaining (2.5). A hold with any other cause counts.
- Exempt holds are counted and shown beside the verdict. If they exceed one quarter of those good starts, the line is "not met".
- Reason: "needs a look" is never permission to claim. Without a limit, a script that held almost every good issue could still pass. Exempt holds exist because a live check reads today's state and does not lose it.
- One quarter is a judgement, not a measured value. The owner must approve it before the first hash (open decision 1 in section 9).
- Rejected: counting every "needs a look" on a good start as a refusal (busy shared files are not left out of the file check, so two such good issues would be enough to fail).

The issue's numbers in lines 1 to 4 are unchanged. Clarifications:

- "Unknown" counts against B on a good start and earns nothing on a wasted one. So B cannot gain by being unsure.
- "Needs a look" earns no catch, so B cannot gain by flagging everything.
- A good start whose claim finished a pull request already open at T is usually answered "skip" by the branch rule. Whether a good start is refused is decided only by side B's answer. "Finished an already open pull request" is a mark on the case (its delivering pull request was open at T); it never turns "claim" or "needs a look" into a refusal. A refusal of such a case counts as a refused good start and is also listed as its own kind. Whether it should count is open decision 6 in section 9.
- Time per case is the sum of the recorded times of the GitHub reads a live check would make, plus the decision: the issue, its timeline, its blockers, one read for each pull request the timeline cross-references (its text, state and last edit time), one read of the list of open pull requests, and one file list read for each pull request that was open at T. The replay's own evidence reads (one per commit) are not what a live check does, so the collector times the two live calls separately, without using their content: the open pull request list once per round, and the current file list of each pull request open at T of a drawn case in round 2. The reads are added one after another, so the result calls this a high estimate. The offline replay time is reported separately. Rejected: timing the replay on saved data alone (it is close to zero and proves nothing).
- Each case is scored once. The decision has no randomness, and tests show that the order of the input changes no answer (D5, D6).

The result reports:

- every line of the rule with its numbers, met or not met, and each case's answer on both sides;
- catches and misses per kind of wasted start. Side B has no stop for "stopped by other work" (a shared file only holds), so the result marks that kind "not testable by a stop" and gives its count;
- the refused good starts, with those refused on a branch name alone and those that finished an already open pull request each listed as their own kind;
- the holds on wasted and on good starts, the exempt holds, and how many of each the file check caused;
- "files not compared" with its reason, apart from "no overlap" (2.2);
- the lowest, middle and highest time across the cases, the offline replay time, tokens in and out (zero for both sides, readers apart), and the wall time of the whole run;
- every excluded case or failed read with its reason, every case labelled "neither" with its reason, and every plan change made before the first scored run;
- the wasted count as a confirmed minimum unless every claim was read, and any shortfall below 60 cases;
- the plain statements this spec asks for: that side A catches almost nothing by construction (section 0), that the script is not compared with the coordinator's manual gate (2.1), and that a commit uploaded late can only add a hold (2.5).

## 7. Deliverables
<!-- Source: base V2 section 7; the plan's new deliverable cut D1 to D8; R7; R8; R9 from V1 section 6; R10; R11; R12 from V3; R13; R14; R16; R17; R22 (hours); R23 (a failing-first check for every deliverable) -->

Order: D1, D2, D3, D4, then D5, D6 and D7 side by side, then D8. Hours are estimates (assumption): 3 + 8 + 3 + 6 + 4 + 4 + 2 + 2 = 32 in all, and no deliverable is over 8. "Tests first" means the named tests or checks are written and seen failing before the work that makes them pass. REQ-1673001 to REQ-1673005 are the issue's acceptance criteria: 001 freeze, 002 result file, 003 PASS or FAIL with nothing live changed, 004 every pass-rule line reported, 005 the runner's tests pass.

### D1. Analysis plan and first hash (3 hours)
<!-- Source: base V2 D1; R12 (example sets per pass line); R18 (named person); R23 -->

- Delivers: `plan.md` with its hash recorded in `progress.md`. Covers REQ-1673001.
- Accept: every decision of sections 1, 2, 3, 5 and 6, the case rules of section 4 and the early stop rule of D4 are in it; it fixes the layout of the reader case file; the owner's six answers to section 9 are recorded in it; it names the seed, the collection date, the exact reader models and the person who settles labels; it fixes the input and answer format of `preflight.py`; it holds 6 made-up histories, one per label question, each with the right label; for each of the five pass lines it holds one made-up case set that passes the line and one that fails it.
- Tests first: the plan hash check. `sha256sum -c` on the plan's line in `progress.md` is seen failing on a copy of the plan with one character changed, then passing on the plan.
- Needs: the owner's answers to section 9. Parallel: no.

### D2. Collector (8 hours)
<!-- Source: base V2 D2; R1; R7; R8; R10; R11; R13; R14; R16 -->

- Delivers: `collect.py` with the round 1 command, the round 2 command and the draw, proven on made-up GitHub replies in `test_collect.py`. Covers REQ-1673005.
- Accept: it makes only read calls, all naming `IronbellyOrg/IronClaude`; it rebuilds the small files from `raw/` without reading GitHub again; it records the time of every read, and times the two live calls of section 6 separately; it builds the reader case files; it reads every list to its last page; it writes its own hash into `raw.sha256` at each round.
- Tests first: a failed read sets the flag; an assigned and then unassigned person is not assigned at T; an incomplete pull request list is a failed read, and an incomplete file list is marked unreadable; T is the claimer's last assignment event in the two hours before the claim comment, the comment's creation time when there is none, and an edited comment still gives its creation time; a fact dated exactly at T counts as known; a second claim on the same issue adds no case; only paths with a slash are extracted, a trailing line number is stripped, and absolute paths, `..`, wildcards and web addresses are ignored; a closing word is told apart from a plain mention; a late text edit and an unreadable edit date are both marked; a pull request that was closed and reopened gives its open intervals; a commit with an author date after T is left out; a commit with more than one parent is skipped; a pull request with no commit dated at or before T is marked lost; a list that is not complete to its last page is marked unreadable and is never empty; the same seed gives the same set; shuffling the candidate list gives the same 60 cases; at most 30 wasted cases are drawn; a presumed-good claim can be drawn; a drawn claim labelled "neither" is skipped and the next one is taken; a drawn presumed-good claim labelled wasted stops the draw; the count check fails on a wrong total.
- Needs: D1. Parallel: no.

### D3. Round 1 collection and the trial on unmerged pull requests (3 hours)
<!-- Source: base V2 D3; R8 (round 1); R13 and point-tally A-001 (trial on 3 pull requests closed without a merge); R23 -->

- Delivers: `raw/`, `raw.sha256`, `cases.jsonl` (the claim list) and `prs.jsonl` from round 1, and a recorded trial of the round 2 read on at least 3 pull requests closed without a merge. Supports REQ-1673002 (read times, cases left out).
- Accept: the trial is run first and says whether GitHub still returns the commits of such pull requests; the counts add up (claim comments, first claims, too young, presumed good, to be read, issue or timeline unreadable with reason); 3 cases are checked by hand against GitHub pages; nothing is written to GitHub.
- Tests first: the count check. It is run on a made-up claim list with one claim removed and seen failing, before it is run on the real list.
- Needs: D2 and the coordinator's run (or the owner's, open decision 5). Parallel: no.

### D4. Labels, draw and early stop (6 hours)
<!-- Source: base V2 D4; R9 from V1 section 6 (early stop); R10 (draw); R18 (reader trial); point-tally C-008 and A-003; R23 -->

- Delivers: `labels.jsonl`, the draw marked in `cases.jsonl`, and the count of wasted starts. Covers REQ-1673001 (the cases).
- Accept: the 5-case trial is done first; each reader labels the made-up histories correctly; every claim read has two labels and a final one; the person has confirmed each "wasted"; the 30-claim filter check is recorded; the draw follows 2.6 and both readers have read every drawn case; the counts of wasted, good, neither and undecided are given.
- Early stop: with fewer than 6 wasted starts, the presumed-good filter is first dropped and every remaining claim is read, so that the count rests on all claims. If it is still under 6, the plan, the labels and the claim list are hashed (section 5). `result.json` and `result.md` give the counts, say "too rare" (the claims could be labelled and few were wasted) or "not measurable" (the history did not record clearly enough why starts were lost), state that the replay never ran, mark each unrun pass line "not measured: stopped early", and end in FAIL. All later deliverables are closed and the script is never built. REQ-1673004 says every line is "measured and reported", so the owner must accept "not measured" for this path (open decision 3 in section 9).
- Tests first: the label completeness check. It is run on the 5-case trial file with one label removed and seen failing; the draw does not run until it passes.
- Needs: D3. Parallel: no, but the two readers work at the same time.

### D5. Decision function (4 hours)
<!-- Source: base V2 D5; R2; R3; R4; R11; R15; R17; R19 -->

- Delivers: `preflight.py` answering made-up cases correctly, with `test_preflight.py`. Covers REQ-1673005.
- Accept: the answer order of 2.4 holds; it imports nothing that reaches a network or a model. It is written from `plan.md` and made-up examples by a session or agent that has not opened `labels.jsonl`, `raw/` or real case lines, so that session does not do D7.
- Tests first: an open pull request names the issue: skip (the issue's own test); a failed read: unknown; a failed blocker read: claim with a warning on side A, unknown on side B; a pull request or commit after T is invisible; a plain mention from an open pull request: needs a look; a plain mention from a merged or closed pull request: no hold; a failed pull request list read: unknown, not needs a look; `issue-14560` does not cover 1456; a pull request in another repository is ignored; a shared file: needs a look; `.dev/` is ignored; a merged pull request with a dated cross-reference and a closing word: close as fixed; a merged pull request known only by its branch name: needs a look; an issue reopened after the merge: no "close as fixed"; a merged pull request on an `issue-<N>` branch that says only "part of #N", or whose issue was reopened: needs a look; an unreadable edit date turns closing words into a mention; an edited issue text never gives "unknown" or a stop; a lost or unreadable file list: needs a look, and no hold when the issue names no path; side A ignores pull requests; reordering the case rows and pull request records changes no answer.
- Needs: D1, and D4 passing the early stop. Parallel: with D6 and D7 (separate files; the input and answer format is fixed in `plan.md`).

### D6. Scorer and freeze code (4 hours)
<!-- Source: base V2 D6; R6; R11; R12 from V3; R16; R20; R21; plan's deliverable cut (starts only after D4) -->

- Delivers: `score.py` with `freeze` and `run`, and `test_score.py`, tested on made-up answer records. Covers REQ-1673001, 002, 004 and 005.
- Accept: the output holds everything listed in section 6; the pass numbers are named constants that match `plan.md`.
- Tests first, on every exact limit: 5 against 6 wasted starts; 2 against 3 catches of 6; 3 against 4 catches of 7; 1 against 2 refused good starts; 59.999 against 60 seconds; zero wasted starts let through by side A cannot pass; the quarter line at its limit (10 against 11 holds of 40 good starts, and of 43); exempt holds above one quarter give "not met". Also: "unknown" on a good start counts as refused; a hold is never a catch; a good start whose delivering pull request was open at T and that side B answers "skip" counts as refused and is listed as its own kind, and the same case answered "claim" or "needs a look" is not refused; the kind "stopped by other work" is marked "not testable by a stop"; reordering the case rows changes no number; a changed frozen file blocks scoring; a file changed during the run removes the verdict.
- Needs: D1, and D4 passing the early stop. Parallel: with D5 and D7.

### D7. Round 2 collection for the drawn cases (2 hours)
<!-- Source: the plan's deliverable cut; R8 from V1 deliverable 6 (round 2); R13; R16; R23 -->

- Delivers: for each drawn case, the pull requests open at T with their dated commit file lists in `prs.jsonl`, the raw replies in `raw/`, and the updated `raw.sha256`. Supports REQ-1673002 (the time of each read).
- Accept: every pull request open at T of every drawn case has a file list, or is marked lost or unreadable with its reason; the lost and unreadable lists are counted; the time of one current file list read per such pull request is recorded for the time line of section 6; the collector's hash in `raw.sha256` equals the one from round 1; nothing is written to GitHub.
- Tests first: the raw hash check. `sha256sum -c raw.sha256` is seen failing on a copy with one raw file changed, then passing on the real folder.
- Needs: D3, D4 passing the early stop, and the coordinator's run (or the owner's). Parallel: with D5 and D6, but not by the session that writes D5.

### D8. Full freeze, scored run and result (2 hours)
<!-- Source: base V2 D7; R16; R17; R23 -->

- Delivers: `manifest.sha256`, `result.json`, `result.md`. Covers all five criteria.
- Accept: the manifest and its own hash are committed before the run, and the manifest check passes before and after; the verdict is one word, PASS or FAIL, and follows from the per-case numbers; every wrong answer is listed; `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q`, `make test`, `make lint` and `make verify-sync` pass (`make test` does not collect the experiment's tests, so the first command is required); changed files lie only in the two allowed folders, under about 1,500 changed lines.
- Tests first: the manifest check. `sha256sum -c manifest.sha256` is seen failing on a copy of the folder with one frozen file changed, before the real run.
- Needs: D5, D6, D7. Parallel: no.

## 8. Risks and limits
<!-- Source: base V2 section 8; R24 (likelihood and impact columns, sorted); R1; R6; R9; R13 and point-tally A-001 (unmerged pull requests, late commits); R16; R17 -->

The table is sorted by likelihood, then by impact. Both ratings are judgements, not measurements.

| Risk | Likelihood | Impact | Limit |
|---|---|---|---|
| Today's checks are so weak that PASS is easy | High | High | The result says so; the limit of 1 refusal, the minimum of 3 catches and the hold limit stay |
| Too few wasted starts are found | Medium | High | Early stop after every claim was read; the result says "too rare" or "not measurable" and ends in FAIL |
| Small readers mislabel | Medium | High | 5-case trial, two readers from different families, a person who is not a reader checks every "wasted" and every split |
| Later knowledge leaks into B | Medium | High | Dated events and commits only; late edits downgrade a match; edited issue text can only give "needs a look"; today's file lists are never used |
| GitHub no longer returns the commits of pull requests closed without a merge | Medium | Medium | Trial on at least 3 of them before round 2; an unreadable list gives "needs a look", is counted, and is never treated as empty |
| The file check looks useless because it cannot help PASS | Medium | Low | Report its flags on both kinds of case and leave any stronger rule to a later experiment |
| The worker cannot run the collection | Medium | Low | The coordinator or the owner runs it; the guard is not worked around |
| Rules bent toward known examples | Low | High | Plan hashed before collection; every plan change is a dated commit listed in the result; the author of D5 does not see labels; no side runs on a real case before the freeze; a changed rule after a scored run is a new experiment |
| The filter hides a wasted start | Low | High | 30 random checks; one miss drops the filter; a drawn presumed-good claim labelled wasted drops it too; before an early FAIL every claim is read |
| Exclusions remove the hard cases | Low | High | A case leaves only when its issue or timeline is unreadable; every excluded case is listed with its reason; no case is swapped |
| Text written by others steers a reader | Low | High | Readers have no tools and answer in a fixed form |
| The claim comment is posted minutes after the checks ran | Low | Medium | T is the assignment event when there is one; the result lists any catch whose pull request appeared within an hour before the claim comment |
| A commit dated before T was uploaded after it | Low | Medium | It can only add a hold, never a catch, so it can only make PASS harder; the result states this |
| `raw/` is lost when the worktree is deleted | Low | Medium | Before cleanup, copy `raw/` to an archive outside the worktree and write its path in `result.md` |

Rollback: delete `.dev/eval-workspaces/exp-claim-preflight/`. Nothing else depends on it.

## 9. Open decisions for the owner
<!-- Source: the plan's "Open decisions for the owner"; R6 (1); base V2 section 3 (2); R9 (3); R18 (4); base V2 section 2.7 (5); R21 (6) -->

All six must be answered before the first hash (D1). Each recommendation is the merge's reading of the debate, not an owner ruling.

1. Is one quarter the right limit for holds on good starts (pass line 5, section 6)?
   - Approve one quarter: line 5 stands as written.
   - Another number: that number is written into the plan and into `score.py` before the first hash.
   - No hold limit: line 5 is removed, and a script that answers "needs a look" on nearly every good issue could still pass.
   - Recommendation: approve one quarter.
2. May "stopped by other work" be narrowed to work that already existed at T (section 3, question 4)?
   - Yes: a start lost to work that arose only after T is labelled "neither: lost later" and is not scored.
   - No: such starts count as wasted. Side B cannot see them at T, so they can only be misses and PASS gets harder for a reason no pre-check could fix.
   - Recommendation: yes.
3. Is "not measured: stopped early" acceptable for REQ-1673004 when the early stop fires (D4)?
   - Yes: with fewer than 6 wasted starts the experiment ends in FAIL after D4, and D5 to D8 (about 12 hours) are not done.
   - No: the script is built and the replay is run even then, so every line has a measured number, although line 1 already fails.
   - Recommendation: yes.
4. Who is the named person who settles reader disagreements and checks every "wasted" label (2.6)?
   - The owner: the owner labels the 5 trial cases, reads each split and confirms each "wasted" label.
   - Someone else the owner names: that person does it and must not be one of the readers.
   - Recommendation: the owner, which is the base's assumption.
5. Who runs the two collection rounds (2.7)?
   - The coordinator session: it runs the collector command once per round, in D3 and in D7.
   - The owner: the owner runs the same two commands by hand.
   - Recommendation: the coordinator session, with the owner as the fallback if its shell is also blocked.
6. Does a claim that finished a pull request already open at T count as a refused good start when side B answers "skip" (section 6)?
   - Yes: it spends the single allowed refusal, and it is also listed as its own kind.
   - No: it is only listed as its own kind, and line 3 counts the other refused good starts.
   - Recommendation: yes. The script would in fact have refused a start that delivered, and this is the stricter reading for side B.

Correction of 2026-12-25: in part 2.4 the "close as fixed" rule now says "not reopened after the merge and at or before T", so that a reopening after the claim moment cannot change a replayed answer. This follows the plan change of the same date in the analysis plan `plan.md` (review of pull request 1906).
