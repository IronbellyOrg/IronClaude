# Reflect report: plan TASK-WF-localRehearsalPl-20261221-234118 (UC-1, Tier 1, depth quick)

## In plain words

Background: This is a check of the eight-task plan for the local rehearsal of the release pipeline against the issue text it was written from. It ran at the quick depth, so one reviewer and one blind re-grade, no second reviewer round.
What each answer does: No answer needed. The route after this report is decided by the finding counts: one blocking finding (B-01, a check in Task 2 that cannot pass), so the plan is repaired on a copy before it is run; the Medium findings wait for the one Medium pass.
Risks: The quick depth has one reviewer. The plan was forced to Tier 1 by the pin although the source has no labelled requirement ids (WARN below). The blind re-grade found B-01, which the first card missed, so the card's own confidence of 0.88 was too high.

WARN: `coverage_degraded: parsed-sparse` would force Tier 2; the explicit `--depth quick` pin outranks it (section 5.3, pre-filter precedence), so the run stayed at Tier 1.

- Tier reached: 1. Mode: pre. Status: partial (see below).
- Confidence (calibrated): 0.55 (self-reported 0.88; the blind re-grade added finding B-01 and removed 0.33 from the card's claim). Citations: 2 of the first draft were dropped by the evidence validator and re-cited (plan:35 of N-03 and plan:46 of M-03), so status is partial.
- Input tree sha256: 2093df785b27db7a3fe9e452a102fe3eba7b335ba798499a96614ac853c03134 (2 files); unchanged at Wave 5.
- Codegraph: index fresh at 2026-12-21T23:41Z; the stage scripts are shell files and were read with Read and Grep (the floor).

## Coverage matrix

The source (`source.md`) has no labelled requirement ids, so Pass 1 found 0 parsed rows and Pass 2 enumerated 17 inferred rows (all quote-pinned to `.dev/tasks/to-do/TASK-WF-localRehearsalPl-20261221-234118/source.md`). `coverage_pct` (parsed only) is null; `coverage_pct_union` is 1.0.

| Row | Source quote (short) | Task | Match |
|---|---|---|---|
| INF-001 | "No scratch GitHub repository, no second GitHub account, no GitHub Project, no Actions" | Constraints, Task 1 | covered |
| INF-002 | "Reuse the pattern ... `tests/skills/release_testing_fakes.py`" | Task 1 | covered |
| INF-003 | "never starts it and never merges anything on IronClaude" | Constraints, Task 8 | covered |
| INF-004 | "The fix of the stale Coder Dockerfile path ... stays" | Task 7 | covered |
| INF-005 | "Status file ... one line per step" | Constraints | covered |
| INF-006 | "One pull request through `/sc:pr-submit --monitor 3` ... `Refs #1476`" | Task 8 | covered |
| INF-007 | "The version pick: `scripts/release_prep.py propose`" | Task 2 | covered |
| INF-008 | "Prep and the prep pull request step ... `release.sh state`" | Task 2 | covered |
| INF-009 | "W1 ... stop, then start again ... nothing was done twice" | Task 3 | covered |
| INF-010 | "Promotion into staging, the test issues and the scripted tests" | Task 4 | covered |
| INF-011 | "W2 ... `WAITING needs_approval` ... no second candidate" | Task 5 | covered |
| INF-012 | "Each stage's reader ... read at each stop" | Tasks 3 and 5 | covered |
| INF-013 | "cannot run locally ... The record names them" | Constraints, Tasks 4 and 6 | covered |
| INF-014 | "One record, `.dev/issues/1476/local-rehearsal-record.md`" | Task 6 | covered |
| INF-015 | "driver and its log live in `.dev/issues/1476/local-rehearsal/`" | Task 1, Task 7 file list | covered |
| INF-016 | "Fix only the defects the run finds ... `docs/testing/release/rehearsal.md` is not edited" | Task 7 | partial (the no-edit rule for the runbook is not stated; Task 7's file list only implies it) |
| INF-017 | "Plain English; no em or en dashes in changed text; no prose-pinning tests; CHANGELOG headings ... Use `uv run` ... Never stage `.claude/` contents." | Constraints | partial (see N-01) |

## Findings

Finding counts: blocking 1, label_high 1, medium 3, note 3.

- **B-01 (Blocking (Decision): a check of Task 2 cannot pass).** Task 2 tells the executor to start `RELEASE_WAIT_SECONDS=1 release.sh wait X.Y.Z --pr <n>` while the request is open and to "read its line" (plan:39), and its first acceptance bullet requires "the wait line while the request is open" in the log (plan:42). `cmd_wait` prints nothing while the request is open and not approved: it loops and prints one CHECK line only when it ends, as `merged`, `approved` or a failure (`src/superclaude/skills/sc-release-protocol/scripts/release.sh:670-706`, comment at 672, header at lines 9-10). An implementer who follows the text builds a driver that waits for a line that never comes, and that bullet cannot pass; the source never asked for such a line (`.dev/tasks/to-do/TASK-WF-localRehearsalPl-20261221-234118/source.md:23`). Suggested wording: the W1 stop is the end of a bounded `timeout` run of `wait` that printed no CHECK line, which the log records as "still waiting"; the line is checked only in Task 3. origin=changed. Found by the blind re-grade, not by the first card.
- **M-01 (Medium: the plan does not say which skill copy the local run uses).** The stage scripts look for a skill file under the HOME folder first, then under the clone's own skills folder (`src/superclaude/skills/sc-release-protocol/scripts/release.sh:654-664`, and `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:21`). Task 1 (`.dev/tasks/to-do/TASK-WF-localRehearsalPl-20261221-234118/TASK-WF-localRehearsalPl-20261221-234118.md:28`) builds the throwaway folder but names no HOME. A driver that keeps the real HOME would run the installed 6.4.1 copy, so a pass proves nothing about this worktree and the Dockerfile fix. Suggested wording: build a throwaway HOME whose skills folder is a copy of `src/superclaude/skills` from the worktree.
- **M-02 (Medium: the stand-in origin URL names the wrong repository for release.sh).** The fakes answer `git@github.com:acme/widgets.git` (`tests/skills/release_testing_fakes.py:41-42`), and `release.sh` stops with `fetch_url_not_fork` unless origin names the fork (`src/superclaude/skills/sc-release-protocol/scripts/release.sh:130-146`). Task 1's origin bullet (plan line 32) says "a local path or the stand-in URL" and so allows the default; a local path would also fail the check, and the first `release.sh` call of Task 2 is `state`. Suggested wording: the stand-in answers the fork's URL as text, and nothing is contacted.
- **M-03 (Medium: branch-landed.sh is not named as a fixture need).** `release.sh wait` takes `branch-landed.sh` from the closeout skill with the same HOME-first lookup (`src/superclaude/skills/sc-release-protocol/scripts/release.sh:677-678`) and fails with `reason=missing_script` when the lookup finds nothing; `wait` first runs in Task 2 (plan:39) and again in Task 3 (plan:50), and neither mentions it. It is covered by the M-01 wording once the HOME holds the whole skills folder.
- **N-01 (Note).** The Constraints (plan line 22) leave out the source's rules on prose-pinning tests, CHANGELOG heading words and never staging `.claude/` contents, and the rule that the first line of the status file is the model; Task 7 may add a test, so the first rule can apply there.
- **N-02 (Note).** Task 7's Start state opt-out cites `release.sh:4`, a usage comment, as the launch path (plan line 103).
- **N-03 (Note).** Task 2's "one write" bullet counts the `gh pr create` the driver itself logs (plan:39 and plan:43); no stage script makes it (a reading of the stage scripts, not separately cited), so it checks the driver and not a stage.

## Deviations and grounding gaps

UC-1 has no deviation ledger. Grounding gaps: none. `[INFERRED]` claims: none beyond the 17 inferred coverage rows.

## Follow-up candidates

- M-01, M-02, M-03 (Medium) and N-01 to N-03 (Notes). Also: M-01's fallback folder is the clone's gitignored `.claude/skills` (`release.sh:658`), not `src/superclaude/skills`; Task 4's scripts (`promote.sh`, `file-tests.sh`, `run-test.sh`, `record.sh`) have their own origin checks that were not read by this quick review.

## Inferred requirements (Pass 2)

All 17 rows above are inferred; each quote comes from `source.md` (ellipses mark the cuts) and was matched by the content-word containment rule (threshold 0.6). The evidence validator found 15 quotes supported, INF-016 supported with a generous match (re-graded partial) and INF-017 stitched from two lines (now written with its ellipses).

## Findings block

```findings-v1
{"id": "B-01", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "and the wait line while the request is open", "refs": [], "claim": "release.sh wait prints nothing while the prep request is open and not approved, so the Task 2 bullet that requires a wait line at the W1 stop cannot pass."}
{"id": "M-01", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "builds a throwaway folder outside the repository", "refs": [], "claim": "Task 1 names no HOME, so the run may use the installed skill copy and not the worktree's."}
{"id": "M-02", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "a local path or the stand-in URL", "refs": [], "claim": "The default stand-in origin URL makes release.sh stop with fetch_url_not_fork."}
{"id": "M-03", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "read `release.sh wait X.Y.Z --pr <n>` until `ended=merged`", "refs": [], "claim": "The fixture must supply branch-landed.sh of the closeout skill, which the plan does not name."}
{"id": "N-01", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Plain English, no em or en dashes in changed text.", "refs": [], "claim": "Three source rules and the model first line rule are missing from the Constraints."}
{"id": "N-02", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Start state: none, launch path unchanged", "refs": [], "claim": "The opt-out cites a usage comment line as the launch path."}
{"id": "N-03", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "exactly one write (the `pr create`)", "refs": [], "claim": "The one-write bullet checks the driver's own write, not a stage script."}
```
