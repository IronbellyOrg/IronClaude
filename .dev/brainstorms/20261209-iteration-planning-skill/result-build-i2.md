# Result of the I-2 build run: iteration planning skill, increment I-2 (board write with read-back)

Status: STOPPED AT THE PLAN REVIEW CAP, AGAIN, AFTER THE ONE EXTRA ROUND CLAY ALLOWED. The plan exists and its review has two open blocking findings (new ones, R4-F1 and R4-F2); nothing was implemented, no test was run, no code changed. One question for Clay is in "Update after the extra round" and "What needs Clay".

## Update after the extra round (Clay's yes, relayed by the coordinator)

- Clay allowed one extra repair round (answer "1. extra repair round, yes"). I made plan 4 by the surgical route: `.dev/tasks/to-do/TASK-WF-buildIncrementI2-20261214-174417/TASK-WF-buildIncrementI2-20261214-174417.md` (23 tasks). Only the three `complete` expectations of tasks 17 and 19 were changed (R3-F1); the reviser edited only the copy (checkout digest and review report unchanged), plan 3 is archived with a SUPERSEDED line.
- One fresh reviewer (opus, read-only): R3-F1 resolved; two NEW blocking findings in the same acceptance text (report: `.dev/tasks/to-do/TASK-WF-buildIncrementI2-20261214-174417/artifacts/reflect-4/REPORT.md`):
  - R4-F1, task 17: a result block read right after `apply` or `ready-check` also carries "wave 11 has not ended" or "wave 13 has not ended"; only the block `status --final` writes has exactly the two not-built items. Fix: say it is the `status --final` block (or expect the extra item).
  - R4-F2, tasks 16, 17, 19: `ready-check.md` also lists the writer's own stories ("start left to a person"); task 17 would escalate them, so task 19's "no other escalation" fails. Fix: escalate only stories listed with a skip word or `blocked`, or expect the "start left to a person" items in task 19.
- The plan contract now says `review_verdict: FAIL`, `open_blockers: [R4-F1, R4-F2]`, `fix_cycles: 3`, so `/sc:implement` refuses it. I did not run it: Clay's yes covered one repair and one review, and that review did not pass; a second repair would be a second extra round, and I did not take it without a word.
- Nothing else changed: no code, no tests, no pull request, nothing written to GitHub or `~/.claude`.

The text below is the earlier result (before the extra round); where it says plan 3 or R3-F1 read it as superseded by this section.

## Summary

- Branch: `clayphi/iteration-plan-build-i2`, cut from `clayphi/iteration-plan-build-i1`. Head before the commit that holds this file: `a461ce0bd` (equal to `origin/clayphi/iteration-plan-build-i1`, so no merge was needed). Pull request 1326 (I-1) was still open and unmerged, so `origin/integration` was not merged in either.
- Pull request: none opened, as the brief says.
- Plan (the one to run): `.dev/tasks/to-do/TASK-WF-buildIncrementI2-20261214-144102/TASK-WF-buildIncrementI2-20261214-144102.md` (23 tasks, 7 phases, schema gate passed). Its package contract carries `review_verdict: FAIL` and `open_blockers: [R3-F1]`, so `/sc:implement` refuses it until the question below is answered.
- Plan lineage: plan 1 `.dev/tasks/archive/TASK-WF-buildIncrementI2-20261214-141042/` (20 tasks, 15 blocking findings), plan 2 `.dev/tasks/archive/TASK-WF-buildIncrementI2-20261214-143041/` (23 tasks, 7 blocking findings), plan 3 (the one above, 1 blocking finding). Each replacement fixed what the review of the one before it named.

## Plan check (reviews)

Three review rounds, the cap (a first review plus two fix cycles). Each round used three or two fresh read-only reviewers on different model classes (sonnet, haiku, opus); they read the code themselves and cited what they read.

| Round | Plan | Blocking | Medium | Route taken |
|---|---|---|---|---|
| 1 | plan 1 | 15 (2 labelled HIGH) | 10 | regenerate (more than three blockers) |
| 2 | plan 2 | 7 (14 of the 15 resolved) | 7 | regenerate (more than six blockers; the script decides this, not me) |
| 3 | plan 3 | 1 (all 7 earlier ones resolved) | 4 | stop: cap reached |

The one open blocker, R3-F1 (task 17 and 19): the plan says a clean wave 11 run ends with outcome `complete`, but waves 8 and 12 stay unbuilt (they belong to I-3), and `lib/closeout.py` lines 153 to 164 add a "wave N is not built" escalation for each, which makes the outcome `partial`. Two acceptance checks (task 17 "a clean apply that wrote rows leaves `outcome` `complete`", task 19 "the wave 11 part ends `complete`") cannot pass as written. The fix is two sentences: say a clean I-2 run ends `partial` with exactly the wave 8 and wave 12 items. The review report is `.dev/tasks/to-do/TASK-WF-buildIncrementI2-20261214-144102/artifacts/reflect-3/REPORT.md` (it also lists the four medium findings and three notes, none repaired by rule).

Said plainly: the reflect reviews were the shortened form (the same shortening as I-1): no separate blind-calibration agent, no `sc-adversarial-protocol` debate, no separate evidence-validator agent; I merged the reviewers' returns by hand, so there is no convergence score. The reviewers returned text, so the `reviewer-cards/` folder is empty on purpose.

## Test and lint output

None. No code was changed and no test was run; the working tree holds only plan packages and this file.

## Follow-ups fixed and not fixed

Fixed: none yet (nothing implemented). Planned, each with a failing-first test: the selection rebuild reading `live/plan-facts.tsv` (task 1), the map iteration check honouring `include` (task 2), the QA blocker repository from `repository_url` (task 3), `run_reads` no longer deleting files (task 4), `ruling approve` refusing a stale write plan (task 5), the apply-plan staleness check inside wave 11 (task 10), `status --final` checking the lock before writing `result.md` and board counts from the journal in the escalations (task 17). Not planned, by the brief's own scope: the plan-2 mediums beyond those named, the T16/T18/T19 notes, the developer guide page, the guard header and `jq` path note, the two gitignore lines, the fixture theme names.

## Not built

Everything of I-2: `apply`, `set_approved()`, `ready-check`, the journal, `restricted-writes.md`, the opt-in live smoke test (it will be skipped by default, and running it needs Clay's yes and a throwaway Project item that Clay names), the registrations. I-3 and the ClickUp skill are out of scope.

## Deviations and decisions, with reasons

- Stopped at the plan review cap and did not run `/sc:implement`, as the brief says ("at most the review cap, then stop and write the question into your result file"). The plan's contract is marked FAIL by `remediate.py mark`; I did not edit it by hand.
- Interpretation kept from the request: the `move` ruling's `iteration` row is built in I-2 (the request says it stays and may write over a set Iteration), while design section 15 lists "the `move` ruling and its addendum" under I-3; the addendum, folders and messages stay unbuilt. If that reading is wrong, task 9 and the `move` cases of tasks 11 and 18 come out.
- Recorded departure from REQ 7.8 in the plan: `apply` does not run `live` itself; the session runs `live`, `plan-writes`, then `apply`, and `apply` refuses on a stale plan or a live read older than the approval (a repeat `apply` runs without a new `live`).
- Plan 2 and plan 1 are archived with a `SUPERSEDED` line by `remediate.py archive`; nothing was deleted.
- `~/.claude` was not changed. The installed `/sc:workflow` and `remediate.py` were used as installed.

## What needs Clay

One question (updated after the extra round: the open findings are now R4-F1 and R4-F2 of plan 4, both small wording fixes to the same acceptance text; the options below read the same with "plan 4" and "those two sentences" in place of the old ones). Allow one more repair round, run plan 4 as it stands, or stop?

- Yes, allow one extra repair: I make a fourth package that changes only those two sentences (plus the four medium wording fixes if you want), have one fresh reviewer check it, then run `/sc:implement` on it. Costs one more review; nothing outside the plan changes.
- No, run the plan as it stands: the plan's owner clears `review_verdict` by an explicit decision, and the executor's per-task review will meet the two wrong "complete" expectations and must resolve them by asserting `partial`. I would not do this without your word, because `/sc:implement` is built to refuse a FAIL plan.
- No, stop here: the plan and this file stay committed on the branch for someone else to take over.

My recommendation: the first option. The fix is two sentences and the cost is one review.
