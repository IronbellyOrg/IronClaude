review: 3 of 3

# Re-review 3 of 3 of the repaired plan (scope: changed lines plus prior blockers)

Reviewer: `reflect-reviewer` agent (opus alias), read-only, fresh context. Candidate: `.dev/tasks/to-do/TASK-WF-planTheDecideFir-20261201-211351/TASK-WF-planTheDecideFir-20261201-211351.md`. Baseline: `.dev/tasks/archive/TASK-WF-planTheDecideFir-20261201-210207/TASK-WF-planTheDecideFir-20261201-210207.md`. Prior report (review 2 of 3): `.dev/tasks/archive/TASK-WF-planTheDecideFir-20261201-210207/artifacts/re-review.md`. The coordinator supplied `diff -w baseline candidate` (58 lines). The reviewer could not run commands, so it did not recompute sha256 values or run the `grep -nF` self-check. This is a scoped re-review, not a full ensemble run. This was the last review of the loop: the routing rule allows 3 reviews in all.

Verdict: the plan does not pass. 2 of the 5 prior blockers are still open and 1 new blocker was found.

## Evidence block (changed lines, shortened; line numbers are the candidate's)

BEFORE (baseline): "so each call's proxy-log window holds its own REQUEST line"; "Start this task only on the branch that `./artifacts/engine-pr-handoff.md` names."; the `assign_aliases` check for every picker id; "the converted exemplar replay, the counterexample, the five-card pack with its recorded replay data".

AFTER (candidate): l.21 "with a REQUEST line only when the request names a gateway model (M-02)"; l.67 "Start this task only when `./artifacts/engine-pr-status.md` says both engine pull requests are merged or accepted for owner review ... Work on a new branch created from the base branch, not on an engine branch (M-06)."; l.194 "the rebuilt synthetic five-card pack stands in for it, and the owner confirms this (M-11)"; l.242 "calls to `superclaude review decide calls-reserve` before each agent call (Task 23, N-02)"; l.271 "checks each picker id of a model that is not a Claude model against the output of `assign_aliases`"; l.278 "when exactly one served line in the window equals it, and INVALID when none or more than one does (M-02)"; l.290 "`calls-reserve`, which increments the stored `calls_made` in the checks store and refuses with the reason "cap reached" at the cap".

## Prior blockers

| Id | Status | Reasoning |
|---|---|---|
| M-02 | open | l.278 attributes a Claude-named request when exactly one served line equals its id. One proxy serves every session (proxy.py:1081-1082). The pilot log window holds 21 `served model=claude-sonnet-5-5` lines in 26 seconds before any eval call (pilot run2 proxy-window.log:1-42), and model-aliases.md:219 says the baseline rows "cannot be told apart from the session's own traffic". A `claude -p` call that uses a tool also sends one request per tool turn. So Sonnet, Opus and Haiku rows still end up INVALID and Task 25 (l.315) leaves them out of the ranking; the canned test at l.281 passes anyway |
| M-06 | resolved | l.67 names the status file and a new branch from the base branch. A rerun still stops: Task 3 writes the status file as "not filed", Task 4 refuses to start (l.67, l.76) and its acceptance (l.72-75) cannot pass, so sc-implement stops (SKILL.md:156 "Else STOP"). The fix introduced P-01 |
| M-11 | open | l.194 says the owner confirms the synthetic five-card pack, but nothing records that confirmation: it is not in the l.21 list of decisions for the owner to confirm or in the Task 26 list (l.328), and spec l.374 still requires "one real five-card pack" |
| N-01 | resolved | l.271 limits the `assign_aliases` check to non-Claude models (models.py:343 and :370; Claude names are in review-tiers.default.json:16) |
| N-02 | resolved | l.290 `calls-reserve` and `producers-write` are reached through `superclaude review decide` (l.242), with no `src/superclaude` path |

The ten blockers that review 2 marked resolved (M-01, M-03, M-04, M-05, M-07, M-08, M-09, M-10, M-12, M-13) did not regress through the changed lines.

## New findings

- P-01, Blocking (Decision). Task 8. The changed l.67 lets Task 4 start when both engine pull requests are only "accepted for owner review", on a branch "from the base branch, not on an engine branch". Until they merge, the base branch has no `citation_check.py`, and Task 8 calls `check_quote(..., hard_fail=True, strict=True)` (l.118), so its acceptance cannot pass unless the engine edit is copied.
- P-02, Medium. l.54 "names two engine branches (one per engine edit, each created from the base branch)": no step creates those branches or moves the Task 1 and Task 2 edits onto them; uncommitted engine edits would also carry over onto the Task 4 branch.
- P-03, Medium. l.242 and l.290: the plan does not say what the skill does when `calls-reserve` refuses, which exit code signals it (l.27 fixes the codes), or how parallel reserves are locked, so with up to three calls at once the cap can be overrun.
- P-04, Note. l.278 uses INVALID as an attribution state next to ATTRIBUTED, ATTRIBUTED-WEAK and UNKNOWN; l.54 has a stray period before "; and".

Other checks: a Claude model name is not "neither": `named_fallback` (proxy.py:720-724) sends a Claude name that is listed in a tier to the tier router, so its window can also hold a TIER line; this does not change M-02. The plan has no checkbox or numbered list lines and no absolute paths, Tasks 1 to 26 are contiguous, and every `Depends on` names a lower task.

Counts of the new findings: blocking 1, label_high 0, medium 2, note 1.

open or regressed blockers: M-02, M-11, P-01

## Findings block

```findings-v1
{"id": "P-01", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "Work on a new branch created from the base branch, not on an engine branch (M-06).", "anchor2": "says both engine pull requests are merged or accepted for owner review", "claim": "If the pull requests are accepted but not merged, the Decide branch lacks citation_check.py and Task 8 cannot pass."}
{"id": "P-02", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "names two engine branches (one per engine edit, each created from the base branch)", "claim": "No step creates the engine branches or moves the Task 1 and 2 edits onto them."}
{"id": "P-03", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "calls to `superclaude review decide calls-reserve` before each agent call (Task 23, N-02)", "claim": "Refusal handling, exit code and locking are unstated; parallel calls can overrun the cap."}
{"id": "P-04", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and INVALID when none or more than one does (M-02)", "claim": "INVALID is used as an attribution state."}
{"prior": "M-02", "status": "open"}
{"prior": "M-06", "status": "resolved"}
{"prior": "M-11", "status": "open"}
{"prior": "N-01", "status": "resolved"}
{"prior": "N-02", "status": "resolved"}
```

Not checked by the reviewer: the sha256 prefixes, the `grep -nF` self-check, and whether the gateway returns dated Claude model ids in its responses.
