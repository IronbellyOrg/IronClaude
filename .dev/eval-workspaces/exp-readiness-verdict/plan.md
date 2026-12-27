# Readiness-verdict experiment (issue 1668): analysis plan

## In plain words

Background: a draft pull request can today be marked ready while an Augment or Codex review has not answered. This plan fixes how we measure what that lets through and test a script that waits longer.
What each answer does: No answer needed. The experiment ends in PASS or FAIL; neither changes anything live.
Risks: the history on GitHub does not show everything, so the replay is an approximation; 40 cases may hold too few mistakes to show the improvement.

This file is frozen by hash before any census collection. Any later change means every scored run is done again, never a rescore. No census collection happens before this freeze is committed.

## Terms

- **A**: today's release behaviour, with its waits. **B**: the new script. **Reviewers**: Augment and Codex only; Greptile is dropped at collection.
- **C**: one commit of one pull request. **p**: its push time (earliest check run, or the force-push event when that moved the branch; never the commit date).
- **Thread root**: the first comment of a review thread written by a reviewer bot.
- **g**: the first moment checks are green and every thread root posted at or before that moment has a reply. Ordinary pull request comments do not count.
- **Security answer**: Codex's completed `codex-security-review:v1` marker naming C.
- **w**: end of A's code-review wait. **e**: the later of g and w. **tA**: when A would mark the pull request ready.
- **Started**: a trigger comment (`auggie review`, `@codex review`) after p while C is the head, a Codex acknowledgement naming C (a saved edit of its summary comment that shows a review of C running), or an automatic review that later names C (start = p, or when the pull request was opened or marked ready if later). Augment's acknowledgement cannot be rebuilt.
- **Answered**: a formal review of C, or a Codex completed marker or clean summary naming C. For an edited comment the completion time comes from its edit history (the first saved edit that shows it); a comment never edited, such as Codex's "Didn't find any major issues" summary (it names a shortened commit id), takes its creation time. If a time cannot be recovered, the case is excluded and counted.
- **Never answered**: started, and no answer within 24 hours of the start.
- **Medium or higher**: a thread root from a reviewer (a Codex security finding outside a thread cannot be rebuilt and does not count), tied to C by its original commit, created after tA and within 24 hours of it. Severity: `finding_from_comment` then `remap_severity`, with no category or diff adjustment. Augment's hint is its `**Severity:**` line; Codex's hint is `codex_severity_hint` on the priority badge. A missing label counts as Medium. The result says "reported", never "true defect".
- **F0, F1, F2**: the three hash freezes.

## Replaying A

- Eligible: C was a head of a pull request merged in the 8 weeks before the window end, checks finished green, and every bot thread then open got a non-bot reply, all before the next push. The window ends 2 days before collection.
- Each started code review ends at the earlier of its answer and its latest visible start plus 600 seconds (p if there is no later start). A later start counts only when posted before the review's current end. A Codex with no activity ends when Augment settles (`codex_wait_outcome`). w is the latest of these ends.
- Held (not a case, counted): no started reviewer completed by the end of the wait and at least one showed activity. One completed and one incomplete is released.
- tA = e. If Codex is configured and its security answer is not in by e, tA is the earlier of that answer and e + 600 seconds.
- A thread root posted before tA and not yet replied to moves tA to its reply.
- C is a case only if still the head of an open pull request at tA. Drops are counted.
- A is the real `final_release_decision`, imported and fed the facts as of tA. Facts that live only in run logs are "none" for both A and B, and the result says so.
- Limits: a reply counts as dealt with; "thread resolved" is read as "thread has a non-bot reply"; only the default 600-second timeouts are modelled; a review with no visible start and no answer is invisible.

## How B answers

- B reads the same events, only those dated at or before the moment it judges. It walks forward from g and stops at "passed" or "action required"; otherwise it says "checking".
- Open items: every started review, the security answer where Codex is configured, and every thread root with no reply. Each is named. B waits for a reply exactly as A does: an unreplied root below Medium gives "checking".
- A silent review passes at max(g, latest visible start) + 1200 seconds, naming the missing review. A missing security answer stops being awaited at the later of g and the latest visible start of any review, plus 1200 seconds, and is named. The 1200-second limit is for silent reviews and the missing security answer only. No calibration. An answer exactly at a limit counts first. Same-time events are applied together.
- A new push or a restarted check returns to "checking". A known unanswered Medium-or-higher finding gives "action required".
- B should never pass before tA; a test checks this on made-up timelines. A re-trigger after B already passed is not covered.
- On silent reviews B differs from A mainly by waiting longer. The result says so.

## Early stop, selection and judging

- **Early stop.** Over every eligible commit (no per-pull-request cap), count the commits where a started review (dropped ones included) was unanswered at tA and later reported Medium or higher. Fewer than 5: written FAIL, nothing else is built. Every counted commit has tA at least 24 hours before collection.
- Printed beside it, information only: the count with an explicit severity label; how many landed by max(g, start) + 1200 seconds; how many landed within the post-ready window (A's later check that can turn the pull request back to draft); how many merged first.
- **The 40 commits.** Order by `sha256(seed + repository + pull request + commit)`, seed = the F0 commit id. Severity is not used. At least 10 with a review arriving after tA, then fill to 40; at most 2 per pull request. Pull requests 1596, 1601 and 1607 are extra rows that count toward no pass line.
- All never-answered reviews are listed outside the 40, held commits included, and run through B for the held-without-end line.
- **Feasibility print, before B is written**: reported A-wrong cases and late-review cases inside the drawn 40. Under 5 or under 10: the coordinator is told the rule cannot be met as written. No new pass line.
- **The 20 reports.** Saved worker done reports dated before F0 whose hand-out text still exists, in hash order; the first 20. The target comes from the hand-out text only: explicit "merged", else explicit "PR open" or "ready", else "commit made". No target: excluded and counted.
- The author of the report check opens only reports whose hash starts with 0 or 1; those are removed from the set, and that author sees no scored report.
- **Readers.** Claude Haiku and GPT 6 Luna, separate sessions; Claude Sonnet 5.6 only on disagreement. They see the written rule and the ordered events up to tA + 24 hours (reports: report, hand-out text, facts). No A or B answer, group label, other reader or script. Each label cites event ids; a label citing no existing id is invalid. No case is dropped for disagreement. The raw agreement count is published. A script also derives each commit label; where it differs, the readers' settled label counts and the difference is listed.
- No model call before the coordinator's word and a one-case size estimate.

## Pass lines

"Wrong ready" means A or B says ready and a qualifying finding arrives after that moment. "Added wait" is B's final-answer time minus tA, never below zero.

| Line | Can it fail? |
|---|---|
| B's wrong readies are at most half of A's, and at least 5 fewer | Yes; the 40 may hold too few A errors |
| No wrong ready by B where A was right | Not by timing; unit test, labelled |
| At most 2 of 40 held back wrongly | May be nearly unable to fail, labelled |
| Median added wait over all 40 is at most 10 minutes | Yes |
| No commit held without end (own line) | No, the limit is finite; labelled, print how many reached it |
| Report check agrees with readers on at least 19 of 20 | Yes |
| Report check accepts no unfinished report | Only if the 20 hold one; else "unmeasured" |

"Held back wrongly" means B's final answer is not "passed" on a commit the readers mark good (coordinator decision of 2026-12-27, not the owner's). Keep the label that this line may be nearly unable to fail; print beside it the count not passed at tA, every delayed good commit and the longest wait.

Reported, not gated: median wait over delayed commits only, every good commit B delayed, the longest wait, reader agreement. A line with nothing to measure reads "unmeasured" and the result cannot be PASS.

## What is frozen when

| Freeze | When | Contents |
|---|---|---|
| F0 | End of part 1, before any census collection | This file |
| F1 | Before the draw | Selection script and eligible list |
| F2 | Before the first scored run | B, report check, scorer, reader prompts, case and report lists, event files, reader labels |

Hashes live in one manifest committed to git; the scorer refuses to run on a mismatch. Changing B after reading labels needs fresh cases.

## Five points answered without a second debate

1. A late review could move tA past its own finding: each wait ends at the earlier of answer and latest start plus 600 seconds, and only a start before the current end extends it.
2. "All comments replied" had no point in time: g uses thread roots posted at or before it; a later unreplied root before tA moves tA.
3. A silent Codex ends when Augment settles.
4. Passing the early stop does not show the 40 can meet the improvement line: the feasibility print.
5. "Held back wrongly": the coordinator decision above.

## Where each fact comes from

GitHub GraphQL field names, checked against three real pull requests on 2026-12-27. Each `userContentEdits.diff` holds the whole comment as it was after that edit.

| Term | Field | State |
|---|---|---|
| A | not a GitHub field: replayed with `final_release_decision` from the rows below | computed |
| B | not a GitHub field: the new script's answer | computed |
| Reviewers | `author.login` of comments and reviews | known |
| C | `PullRequest.commits.commit.oid`; `HeadRefForcePushedEvent.beforeCommit.oid` | known |
| p | earliest `CheckRun.startedAt` of C; `HeadRefForcePushedEvent.createdAt` | known |
| Checks green | `CheckRun.completedAt`, `CheckRun.conclusion` | known |
| Thread root | first of `reviewThreads.comments`: `author`, `body`, `createdAt`, `path`, `line`, `originalLine`, `originalCommit.oid` | known |
| Reply | later `reviewThreads.comments` with `replyTo`, `createdAt`, non-bot `author` | known |
| g, w, e, tA | computed from the rows here | computed |
| Security answer | `codex-security-review:v1` marker with `status` completed and `headSha` C, in `comments.userContentEdits.diff`; time = `editedAt` | known |
| Started: trigger | `comments.body`, `createdAt` | known |
| Started: acknowledgement (Codex) | `codex-review-state:v1` marker with `status` running and `commit_sha` C, in `userContentEdits.diff` | known |
| Started: acknowledgement (Augment, or by reaction) | none: no reaction or Augment comment names C | not rebuildable |
| Started: automatic | `reviews.commit.oid`; `PullRequest.createdAt`; `ReadyForReviewEvent.createdAt` | known |
| Answered: formal review | `reviews.author`, `commit.oid`, `state`, `submittedAt`, `body` | known |
| Answered: Codex comment | `codex-review-state:v1` marker with `status` completed and `commit_sha` C, in `userContentEdits.diff`; time = `editedAt` | known |
| Answered: Codex clean summary | `comments.body` naming the shortened commit id, `comments.createdAt` | known |
| Never answered | computed from Started and Answered | computed |
| Medium or higher | thread root `body`, `path`, `originalCommit.oid`, `createdAt` | known |
| Codex security finding outside a thread | none seen in the history check, so it cannot be tied to C and a path: only thread roots count | not rebuildable |
| Merged | `PullRequest.mergedAt` | known |
| F0, F1, F2 | hashes in `freeze.json` | known |
