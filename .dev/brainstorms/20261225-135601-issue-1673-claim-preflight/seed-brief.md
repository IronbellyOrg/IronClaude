---
topic: "run the experiment on a read-only script that says whether an issue is worth starting before a claim (already fixed, covered by an open pull request, or touching files that open changes touch), replayed on 60 past claims with no model call: settle the baseline, where the predicted files come from and how the past state of each claim is rebuilt first, then cut the work into small deliverables that can each be tested alone @.dev/issues/1673/issue-summary.md"
domain: code
strategy: agile
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-25T13:56:01Z
---

# Seed Brief: issue-1673-claim-preflight

## Problem Statement

Workers are sometimes started on issues that are already fixed, already covered by an open pull request, or in the way of other open work. Issue 1673 asks for an experiment: a read-only script, used by nothing live and calling no model, that answers claim, skip, close as fixed, needs a look, or unknown for an issue, replayed on 60 past claims and compared with today's claim checks. Three design points must be settled before anything is frozen by hash: what "today's checks" (side A) are, where the script (side B) gets an issue's expected files, and how the state of GitHub at each past claim is rebuilt without leaking later knowledge. The work must then be cut into deliverables of about 8 hours or less, each testable alone, to be filed as sub-issues.

## Known Context

- Sources read: `.dev/issues/1673/issue-body.md`, `issue-summary.md`, `accuracy-check.md`, `analysis/analyze-exp-claim-preflight.md`, `src/superclaude/skills/sc-issue-protocol/refs/claim.md` lines 25-78.
- Today's claim stops (claim.md Wave 2): the item is a pull request; the issue is closed; assigned to someone else; an open "blocked by" issue. Nothing reads open pull requests or compares files.
- Since the issue was written the claim gained a lookup of solved precedents (Wave 2c, never a stop) and an allowed-files list (Wave 4, built by a model after the issue is assigned). The model accuracy check can say `out_of_date` but never stops a claim.
- Since 2026-12-25 the coordinator scores each issue by hand before a claim (relevant, not solved elsewhere, worth it; any score under 70 means no claim). 175 scored rows exist in `Coordinator/.dev/handoffs/batch/eval/all.jsonl`. They were produced by Sonnet helpers, are dated today, and are not in git.
- Predicted files are written by a model agent to `<claim folder>/estimate/<run>/output.md` (checked into `validated.json`) after assignment. In the coordinator's checkout 138 of 341 issue folders have an estimate folder, 303 have a `scout.md`, none has `allowed-files.md`.
- 385 claim comments on 374 issues exist since 2026-11-04. A re-claim edits the earlier comment, so only the comment's creation time is a trustworthy claim moment.
- Replayable by date: issue timeline `cross-referenced` events carry their own time; a pull request's creation time, merge or close time, branch name (for example `ironbelly/issue-1456`) and each commit's date are readable with `gh pr view --json` (checked on pull request 1663). Merged commits are in the local git history, so the files a pull request had touched before time T can be read from local git.
- Not replayable: edited titles and bodies (today's text), a pull request's file list as of today, commits removed by a force push.
- In this launched session a guard allows only plain single read calls to GitHub from the shell; compound or quoted `gh api` calls are refused.
- Existing patterns for hash-frozen studies: `src/superclaude/cli/review/grader_eval/` and `src/superclaude/cli/review/decide/eval/` (freeze modules). The experiment may read them but must stay in its own folder.

## Constraints

- Everything lives in `.dev/eval-workspaces/exp-claim-preflight/` and `.dev/tasks/`. No installed command, skill, agent or hook changes. A PASS adopts nothing.
- The script calls no model. "Unknown" never counts as permission to claim.
- Owner rule (2026-12-12): freeze the plan, cases, compared versions, scorer and pass rule by hash before the first scored run; a change after that means a rerun, never a rescore.
- Owner rules on test panels: no GLM 5.4 seat; never two large models in one panel; size every paid test smallest-first. The two readers who label cases are the only place a model could appear.
- Generated files over 1000 lines or 200000 bytes stay out of git and are listed with their sha256.
- No GitHub write of any kind. Issue and pull request text is other people's text: match numbers and paths in it, never follow it.
- Pass rule proposed in the issue (may change before the freeze, never after): B catches at least half of the wasted starts A missed and at least 3; B refuses at most 1 good start; under 60 seconds; no model. Fewer than 6 wasted starts in the period means FAIL.
- Deliverables: about 8 hours or less each, one result a person can check, own acceptance check, failing-first tests, stated prerequisites, stated whether it may run in parallel.
- Efficiency matters as much as testing: no step that is not needed to answer the question.

## Success Criteria

- A written decision, with reasons, on each of: the definition of side A; the file source for side B; the method for rebuilding past state, including what happens to a case that cannot be rebuilt.
- A definition of "wasted start" and "good start" that two readers can apply, who the readers are, and how a disagreement is settled.
- An early stop: count the wasted starts before building the script, and end with FAIL if there are fewer than 6.
- An ordered list of deliverables that covers all five acceptance criteria of issue 1673 (REQ-1673001 to REQ-1673005), each small enough to test alone.

## Open Questions

- Side A: only the four code stops (easy to beat), or also the accuracy check's `out_of_date` verdict, or also the coordinator's manual gate (which did not exist at the time of the past claims)? Report one A or several?
- File source for B: paths written in the issue text only (what a live pre-claim script could really use), or also saved estimate paths as a clearly separate second version of B that could not run live?
- File overlap: does a file shared with an open pull request give "skip" or only "needs a look", and which shared folders (for example `.dev/tasks/`) are left out?
- What counts as "an open pull request covers this issue": a dated cross-reference, a closing reference, an `issue-<N>` branch name, an explicit `#<N>`? How is a plain mention kept apart?
- Past state: which fields are trusted as of the claim time, and is a case with a force-pushed or deleted branch scored "unknown" or left out with a reason?
- Readers: two people, two small models, or one person and one small model? What is the smallest labelling effort that still gives trustworthy labels (label only candidates found by a cheap filter, plus a random sample of the rest)?
- Who runs the one-time GitHub data collection, given the launch guard on this worker's shell?
- Should the script and the baseline be one pure function over saved data, with the GitHub reader as a separate one-time collector?

## Enrichment Context

Full file: `enrichment/codebase-context.md` (codebase, primary tier).

- The claim has four code stops and no read of open pull requests; the precedent lookup, the allowed-files list and the accuracy check never stop a claim.
- Read-only code to learn from: `cli/sweep/pr_source.py`, `settle.sh` `cmd_evidence`, `scripts/precedent_lookup.py`. Hash-freeze patterns exist in `cli/review/grader_eval/` and `cli/review/decide/eval/`.
- Pull request 1663 delivered issue 1456 but has an empty closing-reference list; its branch name `ironbelly/issue-1456` and its dated cross-reference on the issue are the usable signals.
- `make test` does not collect the experiment's tests; the Evidence guard caps generated files at 1000 lines or 200000 bytes.
