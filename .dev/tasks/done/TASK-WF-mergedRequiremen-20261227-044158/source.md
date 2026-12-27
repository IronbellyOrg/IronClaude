---
title: "Readiness-verdict experiment (issue 1668): merged specification"
status: "draft for the coordinator; one meaning is open to correction before the first hash"
convergence: "24 of 24 debate points resolved (threshold 75%); not declared converged: 5 high-severity gaps found after the debate are answered here but were not debated again"
---

## In plain words
**Background.** Today a draft pull request can be marked ready while an Augment or Codex review (the two review bots) has not answered.
This experiment replays past commits, counts what that let through, and tests a read-only script that waits longer.
**What each answer does.**
The script says "passed" (ready), "checking" (still waiting) or "action required" (something known blocks).
The experiment ends in PASS or FAIL. FAIL stops the work. PASS changes nothing live and installs nothing.
It fails early if fewer than 5 past commits were marked ready and then got a serious late finding.
**Risks.**
The sample of 40 may hold too few of today's mistakes to show the improvement the pass rule asks for.
One pass line ("held back wrongly") may be nearly unable to fail.
GitHub history cannot show everything, so the replay is an approximation. Hours are estimates, not measured.

## Terms
<!-- source: base (variant 2), refactor plan changes 2 and 3 -->

- **A**: today's release behaviour, including its waits. **B**: the new script. **Reviewers**: Augment and Codex only; Greptile is dropped at collection.
- **Commit C**: one commit of one pull request. **p**: its push time (earliest check run; a force-push event when that is what moved the branch; never the commit date).
- **g**: the first moment checks are green and every bot review-thread root (the first comment of a review thread) posted at or before that moment has a reply. Ordinary pull request comments, which cannot be replied to, do not count.
- **Security answer**: Codex's completed `codex-security-review:v1` marker naming C (`codex_security_review` in `reviewers.py`).
- **w**: end of A's code-review wait. **e**: the later of g and w (A's evidence step). **tA**: the moment A would mark the pull request ready.
- **Started**: a trigger comment (`auggie review`, `@codex review`) after p while C is the head, a bot acknowledgement naming C, or an automatic review that later names C (start = p, or when the pull request was opened or marked ready if later).
- **Answered**: a formal review of C, or a Codex completed marker or clean summary naming C. If a completion time cannot be recovered from an edited comment, the case is excluded and counted.
- **Never answered**: started, and no answer within 24 hours of the start.
- **Medium or higher**: a review-thread root or Codex security finding comment from a reviewer, tied to C by its original commit, created after tA and within 24 hours of it. Severity is read by the existing `finding_from_comment` then `remap_severity`, with no category or diff adjustment. A missing label counts as Medium. The result says "reported", never "true defect".
- **F0, F1, F2**: the three hash freezes (see "What is frozen when").

## How A is replayed
<!-- source: change 2 (replaces base answer 1) -->

- Eligible: C was a head of a pull request merged in the 8 weeks before the window end, checks finished green, and every bot thread then open got a non-bot reply, all before the next push. The window ends 2 days before collection.
- Each started code review ends at the earlier of its answer and its latest visible start plus 600 seconds (p if there is no later start). A later start counts only when it is posted before the review's current end; one posted after that end changes nothing. A Codex that showed no activity ends when Augment settles (`codex_wait_outcome` in `reviewers.py`). w is the latest of these ends.
- **Held** (not a case, counted): no started reviewer completed by the end of the wait and at least one showed activity. One completed and one incomplete is released.
- tA = e. If Codex is configured and its security answer is not in by e, tA is the earlier of that answer and e + 600 seconds.
- A bot review-thread root posted before tA and not yet replied to moves tA to its reply.
- C is a case only if it is still the head of an open pull request at tA. Drops are counted.
- A is the real `final_release_decision`, imported and fed the facts as of tA. Facts that live only in run logs are "none" for both A and B, and the result says so.
- Stated limits: a reply counts as dealt with (history cannot show "fixed"); "thread resolved" is read as "thread has a non-bot reply"; only the default 600-second timeouts are modelled, not resumed or longer runs; a review with no visible start and no answer is invisible.

## How B answers
<!-- source: change 3; base answer 4 and Part 4 -->

- B reads the same event list and only events dated at or before the moment it evaluates. It walks forward from g and stops at "passed" or "action required"; otherwise it says "checking".
- Open items are every started review, where Codex is configured its security answer, and every bot review-thread root with no reply. Each is named. B waits for a reply exactly as A does: an unreplied root below Medium gives "checking". The 1200-second limit applies to silent reviews only.
- A silent review passes at max(g, latest visible start) + 1200 seconds, naming the missing review. An answer exactly at that limit counts first. Events with the same time are applied together. No calibration.
- A new push or a restarted check returns to "checking". A known unanswered Medium-or-higher finding gives "action required".
- B should never pass before tA; a test checks this on made-up timelines. A re-trigger that arrives after B has already passed is not covered by that argument.
- On silent reviews B differs from A mainly by waiting longer. The result says so.

## Early stop, selection and judging
<!-- source: changes 4, 5, 6, 7, 10; base answers 5 and 6 -->

**Early stop.** Count over every eligible commit (no per-pull-request cap) the commits where a started review (dropped ones included) was unanswered at tA and later reported Medium or higher.
Fewer than 5: written FAIL, nothing else is built. Every counted commit has tA at least 24 hours before collection.
Printed beside it, for information only: the count with an explicit severity label; how many landed by max(g, start) + 1200 seconds (what B could catch); how many landed within the post-ready window (A's later check that can turn the pull request back to draft); how many merged first.

**The 40 commits.** Order by `sha256(seed + repository + pull request + commit)`, where the seed is the F0 commit id. Severity is not used. Take at least 10 with a review arriving after tA, then fill to 40; at most 2 per pull request.
Pull requests 1596, 1601 and 1607 (they inspired the idea) are extra rows that count toward no pass line.
All never-answered reviews are listed outside the 40, held commits included, and run through B for the held-without-end line.

**Feasibility print, before B is written.** Number of reported A-wrong cases and of late-review cases inside the drawn 40. Under 5 or under 10 respectively: tell the coordinator the rule cannot be met as written. No new pass line.

**The 20 reports.** Saved worker done reports dated before F0 whose hand-out text still exists, in hash order; the first 20.
The target comes from the hand-out text only, in this order: explicit "merged", else explicit "PR open" or "ready", else "commit made". No target: excluded and counted.
Whoever builds the report check opens only reports whose hash starts with 0 or 1; those are removed from the set. That author sees no scored report.

**Readers.** Claude Haiku and GPT 6 Luna, separate sessions. Claude Sonnet 5.6 only on disagreement.
They see the written rule and the ordered events up to tA + 24 hours (for reports: report, hand-out text, facts). They see no A or B answer, no group label, no other reader, no script.
Each label cites event ids; a label citing no existing id is invalid. No case is dropped for disagreement. The raw agreement count is published.
A script also derives each commit label; where it differs, the readers' settled label counts and the difference is listed.

## Pass lines
<!-- source: changes 8 and 9; base answer 4 -->

"Wrong ready" means A or B says ready and a qualifying finding arrives after that moment. "Added wait" is B's final-answer time minus tA, never below zero.

| Line | Can it fail? |
|---|---|
| B's wrong readies are at most half of A's, and at least 5 fewer | Yes. The 40 may hold too few A errors, see the feasibility print |
| No wrong ready by B where A was right | Not by timing; keep a unit test and label it |
| At most 2 of 40 held back wrongly | May be nearly unable to fail, label it |
| Median added wait over all 40 is at most 10 minutes | Yes |
| No commit held without end (own line) | No, the limit is finite; label it. Print how many reached the limit |
| Report check agrees with readers on at least 19 of 20 | Yes |
| Report check accepts no unfinished report | Only if the 20 hold one; otherwise "unmeasured" |

**"Held back wrongly"** means B's final answer is not "passed" on a commit the readers mark good. Print beside it the count not passed at A's ready moment (tA). Label that the line may be nearly unable to fail: temporary waiting is bounded by the median-wait line, not by this one.
*Confirmed by the coordinator on 2026-12-27 (a coordinator decision, not the owner's answer): this meaning stands. Fixed before the first hash: keep the label that the line may be nearly unable to fail; print beside it the count not passed at tA, every delayed good commit and the longest wait.*

Reported but not gated: median wait over only the delayed commits, every good commit B delayed, the longest wait, reader agreement.

## What is frozen when
<!-- source: base freeze table, adjusted for changes 3 and 6 -->

| Freeze | When | Contents |
|---|---|---|
| F0 | End of part 1, before any census collection | These definitions, eligibility, B's behaviour in words and its 1200-second limit, selection rule, pass rule, analysis plan |
| F1 | Before the draw | Selection script and the eligible list |
| F2 | Before the first scored run | B, report check, scorer, reader prompts, case and report lists, event files, reader labels |

Hashes live in one manifest committed to git; the scorer refuses to run on a mismatch. Any later change means all scored runs again, never a rescore. Changing B after reading labels needs fresh cases.

## Parts
<!-- source: change 1 (replaces base's eight parts) and change 11 -->

Six parts, each one commit and one pull request, at most 8 hours, all under `.dev/eval-workspaces/exp-readiness-verdict/` (plans in `.dev/tasks/`).
All six together stay under 1,500 changed lines. Raw data stays out of git; files over 1,000 lines are listed with sha256.
The coordinator runs every GitHub read from the worker's exact command line. Every new check is first shown rejecting a broken fixture. Tests guard against network calls and writes. Total estimate: 44 hours.

### Part 1: rules, hash tool, collector, history probe
- Delivers: rules file, hash tool, read-only collector, probe of whether Codex comment edit history can be read (up to 3 pull requests). Ends with F0.
- Acceptance: every term above maps to a named GitHub field or is listed as not rebuildable; no write call in any command.
- Failing-first tests: the hash check fails after a one-byte change and on a missing file; a write command is refused.
- Needs first: nothing. Parallel: no. Hours: 8.

### Part 2: replay of A and the early-stop count
- Delivers: event list, tA, the facts for `final_release_decision`, a size estimate from 10 pull requests, then the census count. Under 5 ends the experiment with a written FAIL.
- Acceptance: count and excluded, held and dropped commits with reasons; explicit-label count printed; each hit links its evidence.
- Failing-first tests: an answer at p + 3000 seconds leaves tA unchanged; a Greptile finding is ignored; an event after the moment is invisible; a force-push uses push time; 4 gives FAIL and 5 continues.
- Needs first: part 1. Parallel: no; it gates everything below. Hours: 8.

### Part 3: severity-blind draw, then script B
- Delivers: selection script, F1, the 40 and the never-answered list, the feasibility print, then B with its three answers and named open items. Runs only after part 2 passes.
- Acceptance: a rerun of the draw gives the same list; B uses only events up to the moment; no live command imports it.
- Failing-first tests: same seed gives the same list and severity does not change it; an unanswered review gives "checking"; expiry gives "passed" with the name; an answer exactly at the limit counts first; a new push returns to "checking"; B never passes before tA on made-up timelines.
- Needs first: part 2 passing. Parallel: with parts 4 and 5. Hours: 8.

### Part 4: report check and the 20 reports
- Delivers: target derivation, report comparison reusing `contract_problems`, the list of 20.
- Acceptance: the three targets are handled; an unknown target is refused, not guessed; report files are only read.
- Failing-first tests: target "merged" with an unmerged pull request is unfinished; ready at an old commit is unfinished; a missing target is excluded.
- Needs first: part 2 passing. Parallel: with parts 3 and 5. Hours: 6.

### Part 5: scorer and hash manifest
- Delivers: scorer and manifest, written on made-up fixtures.
- Acceptance: every pass line is printed with whether it could fail.
- Failing-first tests: each pass line has a fixture that fails it (lines true by construction only through a deliberately broken B); a manifest mismatch stops the run; PASS is not printed while any line is unmeasured.
- Needs first: part 2 passing. Parallel: with parts 3 and 4. Hours: 6.

### Part 6: readers, freeze, one scored run, result
- Delivers: blind reader packs, settled labels, F2, one scored run, and a result: per-case table, every pass line, results with and without the three named pull requests and the unlabelled severities, excluded cases and failures with reasons, tokens, time, PASS or FAIL.
- Acceptance: the coordinator has given the word for model calls after a one-case size estimate; packs hold no A or B answer or group label; hashes match before and after; nothing live changed.
- Failing-first tests: a pack containing an A or B answer field is rejected; a label citing a missing event id is rejected.
- Needs first: parts 3, 4, 5 and the coordinator's word. Parallel: no. Hours: 8.

## This plan: part 01 only

Plan only part 1 above. Parts 2 to 6 get their own plans later. All files are in `.dev/eval-workspaces/exp-readiness-verdict/`, about 350 changed lines of the 1,500 for all parts.

| File | Holds |
|---|---|
| `plan.md` | The frozen definitions: every section above from "Terms" to "What is frozen when", plus the severity detail below |
| `manifest.py`, `freeze.json` | `manifest.py write <file>...` records sha256 per file; `manifest.py check` fails on a changed or missing file |
| `collect.py` | `collect.py --repo OWNER/NAME --since DATE --until DATE --out raw/`, plus a probe mode for named pull request numbers; saves each reply with its sha256 |
| `conftest.py`, `tests/`, `.gitignore` | Imports, tests, and `raw/` kept out of git |

- The collector sends only GraphQL queries and GET calls and refuses a mutation or any other method. It must fetch, per pull request: opened time, merge time, commits, check runs for every listed commit and for every commit a force-push replaced (ids taken from the force-push events), force-push and ready-for-review events, reviews (author, commit, state, body, time), review threads (each comment's author, body, file path, line and original line, original commit, time, reply-to), issue comments (author, body, created and updated time, edit history). It reads every page of a long list, or fails; it never returns a cut list silently.
- To confirm in the history check: whether a Codex security finding that is not a review-thread root carries a commit and a path. If not, only thread roots count as findings.
- Severity detail: `finding_from_comment` (`src/superclaude/pr_submit/severity_router.py`) reads only Augment's `**Severity:**` line. For a Codex comment the hint comes from `codex_severity_hint` (`src/superclaude/pr_submit/reviewers.py`) on the priority badge.
- History check: on up to 3 pull requests, record which times GitHub keeps, above all whether a Codex comment's edit history can be read. Its findings go into `plan.md` before the freeze. If a term cannot be mapped to a named field, `plan.md` lists it as not rebuildable.
- Freeze F0 is the last step: the hash of `plan.md` is written to `freeze.json` before any census collection.
- Every GitHub read is run by the coordinator from the exact command line the worker states. No model call. No Opus and no GLM.
- One commit and one pull request with the line `Refs IronbellyOrg/IronClaude#1668 (part 01)`, never a closing word. Regression gate: the experiment's tests, then `make test`, `make lint`, `make verify-sync`.
- The issue's acceptance criteria belong to the whole experiment. Part 01 delivers only the written and hashed analysis plan and pass rule (not yet the cases, arms or scorer) and tests of its own tools, so no criteria block is copied here; the block is in `design-spec.md`.

## Five gaps answered without a second debate

A check after the debate found these. The answers are in the text above and were not debated again. The plan review should test them, because `plan.md` freezes them.

1. The first formula let a very late review move tA past its own finding. Answer: each code review's wait ends at the earlier of its answer and its latest start plus 600 seconds, and only a start posted before the current end extends it.
2. "All bot comments replied" had no point in time. Answer: g is the first moment every bot review-thread root posted at or before it has a reply; a later unreplied root before tA moves tA.
3. A silent Codex is dropped earlier than the formula assumed. Answer: it ends when Augment settles (`codex_wait_outcome`).
4. Passing the early stop does not show the 40 cases can meet the improvement line. Answer: print the reported A-wrong and late-review counts after the draw, before B is written.
5. "Held back wrongly" had no settled meaning. Answer: the coordinator's decision above.

## Revision 1: findings of the first plan review

The new plan must fix these (the text above is already corrected for the second to fifth):

- Blocking: the plan omitted the regression gate. The last task and the Constraints must require the experiment's tests, then `make test`, `make lint` and `make verify-sync`.
- Blocking: the collector's field list lacked comment author, body, path and line, the pull request opened time and the review state.
- Blocking: "every bot comment" made g unreachable for comments that cannot be replied to.
- Blocking: a re-request after a wait had ended moved tA past a late finding.
- Blocking: B could pass before tA while A waited for a reply.
- Medium, not to be repeated: a Codex security finding outside a thread may not be tied to a commit (history check); "security answer" was undefined; checks of force-pushed-away commits were not fetched.

## Revision 2

- Replaces package: TASK-WF-mergedRequiremen-20261227-043929 (archived under .dev/tasks/archive/TASK-WF-mergedRequiremen-20261227-043929/)
- Review report: .dev/reflect/pre-issue1668-part01-review2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
