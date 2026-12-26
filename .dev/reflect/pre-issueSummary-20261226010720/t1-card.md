# Tier 1 reflection card (UC-1, pre-execution)

mode: pre
spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md
tasklist: .dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md
coverage_pct: 1.0 (parsed, 1 of 1)
coverage_pct_union: 0.5714 (12 of 21 by word containment; 9 unmatched inferred rows)
coverage_degraded: parsed-sparse (1 parsed id against 20 inferred rows)
S_scope: 5 tasks
S_domains: 3 (tests, docs, config-like fixtures)
S_dev_density: 0.4286 (union, containment only)

## Root-cause / deviation section (analyzer)

T1-A. The plan narrows two spec steps without naming who allowed it. Spec step 4 (source.md:39) says "For each such reply, feed it to a main session", where "such reply" is every reply holding a line other than `#<number>` or `None` (source.md:38). Plan Task 4 (plan:85) observes only replies whose record has `refused: true`, so a reply with a bullet-form line the checker accepts is never observed. Plan Constraints (plan:17-27) and Task 4 give no authority for that narrowing. A reader comparing plan with spec reads it as an unapproved deviation. Class: Drift unless the authority is recorded. Fix: one Constraints line naming the decision that allows it, or observe every literal-violation reply.

T1-B. The observer is a stand-in subagent, not a main session (plan:85, "The worker session cannot start a true main session, so the observer is a stand-in"). The plan states the limit and repeats it in every observation file (plan:90) and in the result limits (plan:100). The claim "cannot start a true main session" has no evidence line in the plan. Class: Necessary deviation if the cause is recorded, otherwise Drift. Fix: name the evidence (the launch guard refuses a session start) in Constraints.

T1-C. `Covers: REQ-1459001` (plan:98) sits on a task that says "this plan delivers neither branch" (plan:102). The spec criterion (source.md:75) cannot be met inside the narrowed scope (source.md:32 forbids changing the create protocol). The label overstates; the task body is honest. Form defect on a true statement.

## Coverage / acceptance section (qa)

T1-D. Empty reply reaches the stand-in. `build_shortlist.py` reports an empty reply as a problem and exits 1 (build_shortlist.py:52-66), so `refused` is true for an empty reply file (plan:57 defines `refused` as "true when the checker exits 1"). Task 3 saves an empty reply as an empty file (plan:72). Task 4 then runs a stand-in on a reply with no line to act on (plan:85), and Task 4's count criterion (plan:89) forces it. This wastes a live call and adds a meaningless "refused only" row to the result counts. Fix: exclude empty replies from the observation and from the refused-line count, and count them separately.

T1-E. "Done when" items that need a posted comment and an owner answer (source.md:44-46) cannot be true when the plan finishes; the plan delivers the comment as a file (plan:23, plan:102). This matches source.md:50 ("Preparing and running the test must not be treated as permission to post its result"). Deferred by design, not a gap.

T1-F. Task 2's acceptance criterion requires the three agent copies to have the same sha256 (plan:63) and stops otherwise. The installed copy under the home folder is outside the repo and may lag the source; a stop here blocks the whole run for a cause the worker may not repair (no install allowed). The plan should say what happens then: report and ask, which it does ("the task stops and reports it"). No defect; risk noted.

## Structural / tech-debt section (refactorer)

T1-G. `check_replies.py` runs `build_shortlist.py` in a temporary directory holding `candidates.json`, `index-1.txt` and `screen-1.md` (plan:57). The checker reads those three names from its `--out` directory, so the layout matches. The self-check is assert-based on three inline samples; it does not cover the empty-reply case (see T1-D).

T1-H. The new test compares the committed `index-1.txt` with the lines `index_line` produces (plan:45). It imports the product module by path, as `tests/skills/test_issue_fetch_candidates.py:24-28` does. If the product's `clean` or `index_line` later changes, this fixture test fails for an unrelated change. That is the intended drift alarm for a frozen fixture, but the test docstring should say so; otherwise a future contributor will read the failure as their bug.

T1-I. Scratch run directories sit under `.dev/issues/1459/screen-probe/` (plan:27), which is never staged, while the frozen hashes cover `W/cases/` only (plan:59). The helpers read the scratch copy, not the hashed one. Nothing checks that the scratch copy equals the frozen case at run time. Fix: Task 3 compares the scratch copy with `W/cases/<case>/` before the runs (one `diff -r`), and records it in `W/runs.md`.

## Gap registry

| id | gap | grade proposal |
|---|---|---|
| T1-A | narrowing of step 4 to checker-refused replies has no recorded authority | Blocking (Decision) if no authority exists; Medium if only the citation is missing |
| T1-B | stand-in claim has no evidence line | Medium |
| T1-C | Covers label on a deferring task | Note |
| T1-D | empty reply counted as refused and observed | Medium |
| T1-I | scratch copy not compared with frozen case | Medium |
| T1-H | test docstring should name the drift-alarm purpose | Note |

## Recommendations

1. Add to plan Constraints: the authority for observing only checker-refused replies and for the stand-in, and the evidence that a true main session cannot be started.
2. Task 2 and Task 4: treat an empty reply as its own count; no stand-in for it.
3. Task 3: compare each scratch case folder with its frozen case before the runs.
