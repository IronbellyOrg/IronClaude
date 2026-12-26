```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.77
citations_total: 83
citations_revalidated: 83
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of the build plan for part 06 of issue 1765 (the commands that attach to or stop a background swarm job must reach only the job they name, and stopping must work from inside a terminal multiplexer session; the merged report must not carry the old text of a reviewer that failed in this run; the readiness script must give the same answer as the command's own check). Two reviewers on different models read the plan against its requirements, two advocates debated their reviews, a fault-finder probed the result, a judge settled the grades and an independent checker re-read every cited line.
What each answer does: No answer needed. The plan workflow repairs the one blocking finding on a copy of the plan, has the repair reviewed, then repairs the medium findings once and asks the coordinator to approve the final plan.
Risks: one finding blocks the plan. Task 4 says its new tests fail before the change and names three cases that pass today, but one planned test already passes today for five of its six environments, so the proof the plan demands cannot be produced as written. Five medium findings are real gaps that no named check rests on. Everything was established by reading; no test was run for this review, and what is said about the terminal multiplexer's choice of server is from knowledge, not from a run.

## Verdict

Plan verdict: FAIL until the blocking finding is repaired. Findings after the evidence check: 1 blocking, 0 labelled high, 5 medium, 3 note. Evidence check: all 83 citations re-read (34 in findings, 49 requirement quotes); all hold, none was dropped and no finding was dropped or corrected; one hand mapping in this report was corrected (the proxy key rule is at plan line 22). The debate converged (7 of 8 points agreed after two rounds; the judge settled the eighth).

- Plan reviewed: `.dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md` (sha256 5b08730b06639cfe2040b50c2169e443de6d7ad62778af09f5e38973f5a0623c)
- Requirements: `.dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/source.md`
- Input unchanged during the review: the tree hash recomputed after the debate equals the snapshot (e75ca8cf44e8a4e46d90692f505e129a7c7febec66875c50b3533942b0cc07cb, 3 files).
- Requirement coverage: 0 labelled requirements and 49 inferred ones; 0.8776 of the combined list is matched to a task by the automatic text match, which does not read the plan's Constraints section. Not matched: INF-002, INF-004, INF-033, INF-041, INF-046, INF-047. Read by hand: INF-002 (a reviewer whose answer could not be read leaves the merged report, its own file stays) is the stated effect at plan line 96; INF-004 (three separate parts, each with its own checks and tests) is plan line 19; INF-033, INF-041 and INF-047 (the gate before the single commit, with tests/cli/reflect and the proxy key unset) are the constraints at plan lines 22 (the key unset) and 26 (the gate) and the pass list of Task 3 at plan line 106; INF-046 (one commit, one pull request, the Refs text, no closing word, no issue) is plan line 31.
- A remark on this review's own record, not on the plan: the coverage list has no row for source line 75 (whichever part merges second brings the development branch in first; with one agent this part goes last). Reviewer 2 raised it. Its disposition: the rule governs merge time, and source line 3 shows that the part before is merged, so the plan needs no change.
- Debate: two rounds, 7 of 8 points agreed. The advocate of reviewer 2 withdrew that card's statement that cases which already pass are separated, and agreed that the plan fails. The open point (the grade of the finding about stopping a job from inside another server) was settled by the judge as Medium, as the fault-finder had also found. The fault-finder found no high item that is unaddressed, 5 medium items and 3 low items that no advocate had addressed; the judge graded them and they are in the merged findings (F4 to F9; one is part of F1 and one equals F2).
- The copied base checks of the merged card are narrowed by finding F5 in two sentences of check 5 (the merge log says so); the findings are the correct statement.
- Reviewers: analyzer on claude-sonnet-5-6; qa on the haiku alias, observed as gpt-6.1-sol. Judge, fault-finder and calibrators on claude-opus-5-6; merge helper and evidence checker on claude-sonnet-5-6. The plan's author (this session, Fable) took no reviewer, advocate, judge, merge or checker seat.

## Findings

| Id | Grade | Finding | Cited lines |
|---|---|---|---|
| F1 | Blocking (Decision) | Blocking (Decision): Task 4 makes the same-verdict check one parametrized test over the six environments (plan line 133). Today the script and read_env() already agree for five of them (only the skipped-models case differs), so five new test cases pass before the change. The plan allows a passing case only when the task names it (plan line 23), and the acceptance line names only the three cases that pass today (plan line 138), so that check cannot be met as written. Repair: plan lines 133 and 134 say that neither check is a separate test: each of the six environment cases also asserts that the script exits 0 exactly when read_env(env) returns without raising, and each case that sets the marker key (the five environments other than blank credentials, and the package-cannot-be-imported case) asserts that the marker is in neither output. The blank-credentials case has a key of spaces and no key assertion, because the script prints runs of spaces (script lines 43 and 152); plan line 125 names that exception. Line 138 keeps its three passing cases. | TASK-WF-part06Source-20261226-084437.md:133-134; TASK-WF-part06Source-20261226-084437.md:138; TASK-WF-part06Source-20261226-084437.md:23; TASK-WF-part06Source-20261226-084437.md:125; TASK-WF-part06Source-20261226-084437.md:130; swarm_env_readiness.sh:43; swarm_env_readiness.sh:152 |
| F2 | Medium | Medium: after Task 2 deletes the availability check, swarm kill can be typed inside a session of another server of the terminal multiplexer. The lookup and kill calls pass no server option and no changed environment (tmux.py lines 129 to 134 and 212 to 215), so they ask the server the caller sits in. A job started by the command lives on the server chosen without the TMUX variable, because launch refuses inside a session (commands.py line 1469). Typed inside a server on another socket, the lookup finds nothing and kill_cmd prints 'treating as already-terminated', exits 0 and, with --output, records the job as killed while it still runs (commands.py lines 4510 to 4530). Today that case is refused with exit 2. The server rule is from knowledge of the program and was not run. Repair: the help text of Task 2 and the stated effects of Task 6 say that kill looks only in the server it is typed in, so it is run from outside when that server uses another socket. | TASK-WF-part06Source-20261226-084437.md:65-67; tmux.py:129-134; tmux.py:212-215; commands.py:1469; commands.py:4510-4530; source.md:33 |
| F3 | Medium | Medium: the source says the pull request text names three limits (source line 111). Task 6 writes all three into ./artifacts/pr-notes.md (plan lines 171 to 172), but the plan's only rule for the pull request text names the Refs line and the ban on a closing word (plan line 31). No task opens the pull request, so the step that carries the limits into its text is unstated. Repair: plan line 31 says that the pull request text includes the three limits from ./artifacts/pr-notes.md. | source.md:111; TASK-WF-part06Source-20261226-084437.md:31; TASK-WF-part06Source-20261226-084437.md:171-172 |
| F4 | Medium | Medium: the goal says merged.md never holds the text of a reviewer that did not succeed in this run (plan line 15). When fewer reviewers succeed than the minimum, the merge is not run (reduce.py lines 262 to 263) and an old merged.md is removed only on a resume (reduce.py lines 678 to 679); a new run passes resume=False (commands.py line 2640). In a reused folder such a run leaves the whole old merged.md on disk, although the result file names no merged file. The source rules out deleting old files (source line 35), and the planned test has two successes (plan line 100), so no named check rests on the wide wording. Repair: the goal is limited to a merged.md written by this run, and the stated effects of Task 6 name the leftover file of a run below the minimum. | TASK-WF-part06Source-20261226-084437.md:15; reduce.py:262-263; reduce.py:678-679; commands.py:2640; source.md:35; TASK-WF-part06Source-20261226-084437.md:100 |
| F5 | Medium | Medium: the package-cannot-be-imported case starts Python with -S (plan line 135). With -S the three dependency checks of the script also fail (script lines 76 to 94), so the script already exits 1 and does not print 'environment ready' today; only the new message is missing. The plan's 'fails today' stays true, but the case cannot show that the new branch counts a failure: code that prints the message and counts nothing would pass. Repair: the case sets a complete valid environment, lets httpx, click and rich import normally and makes only superclaude fail to import (for example a folder first on PYTHONPATH that holds a superclaude package raising ImportError). | TASK-WF-part06Source-20261226-084437.md:135; swarm_env_readiness.sh:76-94 |
| F6 | Medium | Medium: Task 4 names three outcomes of the Python call (plan line 119) and no exit codes. An uncaught Python error and a plain failure code both give 1, and an error other than an import error or TransportEnvError has no stated outcome. The plan also requires a second way of starting Python when the first could not import the package (plan line 118), and no listed test has the first way fail and the second work. Any result other than success still counts a failure, so the risk is a wrong message or a broken fallback, not a false 'ready'. Repair: the missing-variable result gets its own exit code, every other result that is not success is reported as could not be checked, and one case is added where uv fails and the plain interpreter works, named as failing or passing today. | TASK-WF-part06Source-20261226-084437.md:118-119 |
| F7 | Note | Note: the blank-credentials and missing-address cases assert that the output names T2ProxyKey or T2ProxyUrl (plan lines 130 and 132). Both the script's message (script line 147) and the error text of read_env (openai_compat.py lines 164 to 168) always name both variables, so those assertions cannot catch a wrong name. Optional: assert on 'missing: T2ProxyKey' and 'missing: T2ProxyUrl'. | TASK-WF-part06Source-20261226-084437.md:130; TASK-WF-part06Source-20261226-084437.md:132; swarm_env_readiness.sh:147; openai_compat.py:164-168 |
| F8 | Note | Note: the evidence command writes to ./artifacts/ (plan line 24), and the command resolves --out from the current folder (src/superclaude/cli/evidence/cli.py line 245). Typed in the repository root as written, it would write to the root artifacts folder, not the plan's own. Repair: plan line 24 gives the full path of the plan's artifacts folder. | TASK-WF-part06Source-20261226-084437.md:24; cli.py:245 |
| F9 | Note | Note: two descriptions show attach with the plain name after -t and go out of date with Task 1: the module text at tmux.py line 24 and the header of tests/swarm/test_attach_cmd.py lines 8 to 9. Task 1 (plan lines 41 to 43) does not list them. Repair: Task 1 updates both. | tmux.py:24; test_attach_cmd.py:8-9; TASK-WF-part06Source-20261226-084437.md:41-43 |

F1 is Blocking (Decision): an acceptance check of Task 4 cannot be met as written. Follow-up candidates: the Medium findings F2 to F6; the plan workflow repairs them in its one Medium pass, so no issue is proposed for them here.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | `swarm kill` typed inside the job's own tmux session can end itself before it writes the final state (a known limit, stated in the help text). | source.md:27 | Task 2 |
| INF-002 | A reviewer whose answer could not be read no longer appears in the merged report, although its own file stays. | source.md:27 | no task matched |
| INF-003 | Attaching with the exact name form is not proven by a test and needs one check by hand. | source.md:27 | Task 6 |
| INF-004 | Three separate parts, each with its own checks and tests. One passing part does not stand in for the others. | source.md:31 | no task matched |
| INF-005 | A private helper `_exact_target(job_id)` in `src/superclaude/cli/swarm/tmux.py` returns `=swarm-<job>`, the form tmux reads as an exact name. | source.md:33 | Task 1 |
| INF-006 | It is used for the lookup, attach and kill calls (lines 130, 195, 213). | source.md:33 | Task 1 |
| INF-007 | New sessions keep the plain name. | source.md:33 | Task 1 |
| INF-008 | the "tmux available" check is deleted; a missing tmux is still reported with exit 2. | source.md:33 | Task 2 |
| INF-009 | Launch and attach keep the check. | source.md:33 | Task 2 |
| INF-010 | the merge gets a copy of each reviewer that did not succeed with an empty file path. | source.md:35 | Task 3 |
| INF-011 | The heading of that reviewer stays, with no text. | source.md:35 | Task 3 |
| INF-012 | The result file still holds the original path. | source.md:35 | Task 3 |
| INF-013 | `merge.py` is not changed, and no old file is deleted. | source.md:35 | Task 6 |
| INF-014 | The script's own reading of the variables (lines 103-148) is replaced by one call to the command's own check, `read_env()`. | source.md:37 | Task 4 |
| INF-015 | If the check cannot be loaded, the script fails and says so. | source.md:37 | Task 4 |
| INF-016 | Its output says that "ready" covers the default variable names and the environment's model slots only. | source.md:37 | Task 4 |
| INF-017 | with only `swarm-job10` alive, a lookup for `job1` finds nothing and a kill for `job1` kills nothing. | source.md:43 | Task 1 |
| INF-018 | With both alive, killing `job1` leaves only `swarm-job10`. | source.md:43 | Task 1 |
| INF-019 | `swarm kill` works with the `TMUX` variable set; `swarm attach` still exits 2 there. | source.md:43 | Task 2 |
| INF-020 | `merged.md` has that reviewer's heading and none of the old text; the result file still holds the original path. | source.md:44 | Task 3 |
| INF-021 | with only skipped models set, blank credentials, or slots holding only white space, it exits 1 and does not print "environment ready". | source.md:45 | Task 4 |
| INF-022 | Its verdict equals that of `read_env()` for the same environment. | source.md:45 | Task 4 |
| INF-023 | It never prints the key. | source.md:45 | Task 4 |
| INF-024 | Tests live in `tests/swarm/`. No swarm run and no model call. | source.md:49 | Task 4 |
| INF-025 | With `TMUX` set and the kill function patched, `swarm kill` exits 0 and calls it. | source.md:53 | Task 1 |
| INF-026 | With recorded subprocess calls, every `-t` value of lookup and kill starts with `=swarm-`. | source.md:53 | Task 1 |
| INF-027 | With real tmux on a private socket folder (skipped if tmux is missing): start `job1` and `job10` running `sleep`, kill `job1`, only `job10` remains. | source.md:54 | Task 1 |
| INF-028 | The `-t` value of attach starts with `=swarm-`. Attach inside tmux is still refused (passes today). | source.md:55 | Task 1 |
| INF-029 | Two successful reviewers and one timed-out reviewer whose file path holds old text: three headings, old text absent, original path still in the result file. | source.md:56 | Task 3 |
| INF-030 | The script, run with a clean environment and a stand-in `uv` that starts the test's own Python | source.md:57 | Task 4 |
| INF-031 | skipped-only, blank credentials and white-space slots fail; sparse slots count only usable ones; enough models pass; the key never appears. | source.md:57 | Task 4 |
| INF-032 | `test_kill_cmd.py:104` patches the deleted check; it must make tmux missing instead and expect the "tmux is not installed" message. | source.md:59 | Task 2 |
| INF-033 | `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` (the reflect command uses the same merge step) and `make lint` pass before the single commit. | source.md:63 | no task matched |
| INF-034 | `docs/swarm/command-reference.md:248-249, 267`; `docs/swarm/operator-runbook.md:254-255`; `docs/swarm/env-readiness.md:155-156`. | source.md:67 | Task 5 |
| INF-035 | Check each line before editing; the list comes from reading. | source.md:67 | Task 6 |
| INF-036 | `launch_detached` (line 169) names the new session with `-s` and must keep the plain name. | source.md:81 | Task 1 |
| INF-037 | name the deleted check and change with it. | source.md:82 | Task 6 |
| INF-038 | `attach_cmd` (line 4248) keeps its check at line 4280. `_launch_detached_run` keeps its check at line 1469. | source.md:83 | Task 2 |
| INF-039 | The help text of `swarm kill` must state the known limit: typed inside the job's own tmux session it can end itself before it writes the final state. | source.md:84 | Task 2 |
| INF-040 | `tests/swarm/test_attach_cmd.py` line 93 expects "tmux is not available" for attach and stays valid. | source.md:85 | Task 2 |
| INF-041 | `tests/cli/reflect` uses the same merge step and is part of the gate. | source.md:90 | no task matched |
| INF-042 | The plan must check that row against the new merged report behaviour and state what it found. | source.md:100 | Task 6 |
| INF-043 | Only lines that this part's code change makes wrong are corrected. | source.md:103 | Task 5 |
| INF-044 | Practice and mock transports only: no paid or real swarm run and no model call. | source.md:107 | Task 4 |
| INF-045 | The job-control test with a real tmux server uses a private socket folder, starts only `sleep`, and is skipped when tmux is missing. | source.md:107 | Task 1 |
| INF-046 | One commit, one pull request, text "Refs IronbellyOrg/IronClaude#1765 (part 06)", never a closing word. No GitHub issue is created. | source.md:108 | no task matched |
| INF-047 | Gate before the commit: `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect`, `make lint`, the format check, `make sync-dev` and `make verify-sync`... | source.md:109 | no task matched |
| INF-048 | New test ids that two CI lanes collect get their keep rows in `tests/ci_support/ledger.yaml` in the first commit. | source.md:110 | Task 6 |
| INF-049 | a `parse_error` reviewer's text leaves `merged.md` but stays in its own file; old files are not deleted and `merge.py` is not changed. | source.md:111 | Task 6 |

Quotes longer than 160 characters are shortened here; the full text is in `artifacts/coverage-matrix.json`.

## Grounding Gaps

- No citation was dropped. The protocol treats a report without a dropped citation as one to look at twice: the checker's table of the six environments of F1 (script exit code today against the command's own check) was compared by the orchestrator with the fault-finder's independent trace (probe item INV-006) and they agree.
- Unproven by any run: finding F2 rests on how the terminal multiplexer chooses its server when a command is typed inside a session of another server. The checker confirmed the code side (no server option, no changed environment, the killed record written after a missed lookup) and did not check that rule.
- Uncited support inside kept findings: the 'five of six' statement of F1 rests on `scripts/swarm_env_readiness.sh` lines 103 to 148 and `src/superclaude/cli/swarm/transports/openai_compat.py` lines 242 to 265, and the 'refused with exit 2 today' statement of F2 on `src/superclaude/cli/swarm/commands.py` lines 4488 to 4495; the checker read both and they hold.
- An inference inside a kept finding: F6 says that any result of the Python call other than success still counts a failure; the plan states this for the three named outcomes (plan lines 119 and 123), not for other errors.
- F5 assumes that httpx, click and rich are installed only as site packages, so that starting Python with -S hides them.
- Hand mapping corrected: the clause 'with the proxy key unset' of INF-047 is at plan line 22, not at plan line 26 or 106; the Verdict section now cites lines 22, 26 and 106.
- The evidence checker ran no test and did not recompute the plan's hashes or the automatic match figure 0.8776.

## Deviations

None rendered: this is a pre-execution review (no completed work to classify). The findings table above is the full list.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 83` = 0.00

## Recommendations

### Recommendation R-001: Repair F1 in Task 4

- **File:** .dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md
- **Change:** plan lines 133 and 134 say that neither check is a separate test: each of the six environment cases also asserts that the script exits 0 exactly when read_env(env) returns without raising, and each case that sets the marker key (the five environments other than blank credentials, and the package-cannot-be-imported case) asserts that the marker is in neither output. The blank-credentials case has a key of spaces and no key assertion, because the script prints runs of spaces (script lines 43 and 152); plan line 125 names that exception. Line 138 keeps its three passing cases.
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F1)
- **Priority:** P0

### Recommendation R-002: Repair F2 in Tasks 2 and 6

- **File:** .dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md
- **Change:** the help text of Task 2 and the stated effects of Task 6 say that kill looks only in the server it is typed in, so it is run from outside when that server uses another socket.
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F2)
- **Priority:** P1

### Recommendation R-003: Repair F3 in the Constraints (pull request line)

- **File:** .dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md
- **Change:** plan line 31 says that the pull request text includes the three limits from ./artifacts/pr-notes.md.
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F3)
- **Priority:** P1

### Recommendation R-004: Repair F4 in the Goal and Task 6

- **File:** .dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md
- **Change:** the goal is limited to a merged.md written by this run, and the stated effects of Task 6 name the leftover file of a run below the minimum.
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F4)
- **Priority:** P1

### Recommendation R-005: Repair F5 in Task 4

- **File:** .dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md
- **Change:** the case sets a complete valid environment, lets httpx, click and rich import normally and makes only superclaude fail to import (for example a folder first on PYTHONPATH that holds a superclaude package raising ImportError).
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F5)
- **Priority:** P1

### Recommendation R-006: Repair F6 in Task 4

- **File:** .dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md
- **Change:** the missing-variable result gets its own exit code, every other result that is not success is reported as could not be checked, and one case is added where uv fails and the plain interpreter works, named as failing or passing today.
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F6)
- **Priority:** P1

Notes F7 to F9 are recorded only. 

## Process notes

- This is review 1 of at most 4 for this plan.
- The orchestrator (the plan's author) wrote the merge plan from the judge's rulings; every merged finding goes against the author's own plan.
- Finding F2 rests on how the terminal multiplexer chooses its server; that rule is from knowledge and was not run, and the finding says so.
- Reviewer 2 and one advocate were asked on the haiku alias and observed as gpt-6.1-sol; the panel had one slot fewer than its template (2 reviewers). The judge's self-report names another model; the session record says claude-opus-5-6.
- claude-opus-5-6 ran five times in this review: three blind calibrations, the fault-finder and the judge, chosen by the rule that these seats use a model class different from the reviewers.
- The judge made its two scoring passes in one session, so the second pass is not fully independent of the first. The base card was chosen by score (0.8768 against 0.8119), without a tiebreaker.
- Helper replies were read from the helpers' saved records, because the helpers could not send messages in this session.
- The times of the run log rows from wave 3 step 3C on are approximate (written at the end).

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): Task 4 makes the same-verdict check one parametrized test over the six environments (plan line 133). Today the script and read_env() already agree for five of them (only the skipped-models case differs), so five new test cases pass before the change. The plan allows a passing case only when the task names it (plan line 23), and the acceptance line names only the three cases that pass today (plan line 138), so that check cannot be met as written. Repair: plan lines 133 and 134 say that neither check is a separate test: each of the six environment cases also asserts that the script exits 0 exactly when read_env(env) returns without raising, and each case that sets the marker key (the five environments other than blank credentials, and the package-cannot-be-imported case) asserts that the marker is in neither output. The blank-credentials case has a key of spaces and no key assertion, because the script prints runs of spaces (script lines 43 and 152); plan line 125 names that exception. Line 138 keeps its three passing cases.","refs":["X-001","U-003","INV-003","INV-006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":133,"line_end":134},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":138,"line_end":138},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":23,"line_end":23},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":125,"line_end":125},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":130,"line_end":130},{"role":"source","path":"scripts/swarm_env_readiness.sh","line_start":43,"line_end":43},{"role":"source","path":"scripts/swarm_env_readiness.sh","line_start":152,"line_end":152}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: after Task 2 deletes the availability check, swarm kill can be typed inside a session of another server of the terminal multiplexer. The lookup and kill calls pass no server option and no changed environment (tmux.py lines 129 to 134 and 212 to 215), so they ask the server the caller sits in. A job started by the command lives on the server chosen without the TMUX variable, because launch refuses inside a session (commands.py line 1469). Typed inside a server on another socket, the lookup finds nothing and kill_cmd prints 'treating as already-terminated', exits 0 and, with --output, records the job as killed while it still runs (commands.py lines 4510 to 4530). Today that case is refused with exit 2. The server rule is from knowledge of the program and was not run. Repair: the help text of Task 2 and the stated effects of Task 6 say that kill looks only in the server it is typed in, so it is run from outside when that server uses another socket.","refs":["U-001","INV-002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":65,"line_end":67},{"role":"source","path":"src/superclaude/cli/swarm/tmux.py","line_start":129,"line_end":134},{"role":"source","path":"src/superclaude/cli/swarm/tmux.py","line_start":212,"line_end":215},{"role":"source","path":"src/superclaude/cli/swarm/commands.py","line_start":1469,"line_end":1469},{"role":"source","path":"src/superclaude/cli/swarm/commands.py","line_start":4510,"line_end":4530},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/source.md","line_start":33,"line_end":33}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Medium: the source says the pull request text names three limits (source line 111). Task 6 writes all three into ./artifacts/pr-notes.md (plan lines 171 to 172), but the plan's only rule for the pull request text names the Refs line and the ban on a closing word (plan line 31). No task opens the pull request, so the step that carries the limits into its text is unstated. Repair: plan line 31 says that the pull request text includes the three limits from ./artifacts/pr-notes.md.","refs":["U-002"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/source.md","line_start":111,"line_end":111},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":31,"line_end":31},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":171,"line_end":172}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: the goal says merged.md never holds the text of a reviewer that did not succeed in this run (plan line 15). When fewer reviewers succeed than the minimum, the merge is not run (reduce.py lines 262 to 263) and an old merged.md is removed only on a resume (reduce.py lines 678 to 679); a new run passes resume=False (commands.py line 2640). In a reused folder such a run leaves the whole old merged.md on disk, although the result file names no merged file. The source rules out deleting old files (source line 35), and the planned test has two successes (plan line 100), so no named check rests on the wide wording. Repair: the goal is limited to a merged.md written by this run, and the stated effects of Task 6 name the leftover file of a run below the minimum.","refs":["INV-001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":15,"line_end":15},{"role":"source","path":"src/superclaude/cli/swarm/reduce.py","line_start":262,"line_end":263},{"role":"source","path":"src/superclaude/cli/swarm/reduce.py","line_start":678,"line_end":679},{"role":"source","path":"src/superclaude/cli/swarm/commands.py","line_start":2640,"line_end":2640},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/source.md","line_start":35,"line_end":35},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":100,"line_end":100}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: the package-cannot-be-imported case starts Python with -S (plan line 135). With -S the three dependency checks of the script also fail (script lines 76 to 94), so the script already exits 1 and does not print 'environment ready' today; only the new message is missing. The plan's 'fails today' stays true, but the case cannot show that the new branch counts a failure: code that prints the message and counts nothing would pass. Repair: the case sets a complete valid environment, lets httpx, click and rich import normally and makes only superclaude fail to import (for example a folder first on PYTHONPATH that holds a superclaude package raising ImportError).","refs":["INV-004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":135,"line_end":135},{"role":"source","path":"scripts/swarm_env_readiness.sh","line_start":76,"line_end":94}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: Task 4 names three outcomes of the Python call (plan line 119) and no exit codes. An uncaught Python error and a plain failure code both give 1, and an error other than an import error or TransportEnvError has no stated outcome. The plan also requires a second way of starting Python when the first could not import the package (plan line 118), and no listed test has the first way fail and the second work. Any result other than success still counts a failure, so the risk is a wrong message or a broken fallback, not a false 'ready'. Repair: the missing-variable result gets its own exit code, every other result that is not success is reported as could not be checked, and one case is added where uv fails and the plain interpreter works, named as failing or passing today.","refs":["INV-005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":118,"line_end":119}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: the blank-credentials and missing-address cases assert that the output names T2ProxyKey or T2ProxyUrl (plan lines 130 and 132). Both the script's message (script line 147) and the error text of read_env (openai_compat.py lines 164 to 168) always name both variables, so those assertions cannot catch a wrong name. Optional: assert on 'missing: T2ProxyKey' and 'missing: T2ProxyUrl'.","refs":["INV-008"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":130,"line_end":130},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":132,"line_end":132},{"role":"source","path":"scripts/swarm_env_readiness.sh","line_start":147,"line_end":147},{"role":"source","path":"src/superclaude/cli/swarm/transports/openai_compat.py","line_start":164,"line_end":168}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: the evidence command writes to ./artifacts/ (plan line 24), and the command resolves --out from the current folder (src/superclaude/cli/evidence/cli.py line 245). Typed in the repository root as written, it would write to the root artifacts folder, not the plan's own. Repair: plan line 24 gives the full path of the plan's artifacts folder.","refs":["INV-015"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":24,"line_end":24},{"role":"source","path":"src/superclaude/cli/evidence/cli.py","line_start":245,"line_end":245}]}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: two descriptions show attach with the plain name after -t and go out of date with Task 1: the module text at tmux.py line 24 and the header of tests/swarm/test_attach_cmd.py lines 8 to 9. Task 1 (plan lines 41 to 43) does not list them. Repair: Task 1 updates both.","refs":["INV-016"],"citations":[{"role":"source","path":"src/superclaude/cli/swarm/tmux.py","line_start":24,"line_end":24},{"role":"test","path":"tests/swarm/test_attach_cmd.py","line_start":8,"line_end":9},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part06Source-20261226-084437/TASK-WF-part06Source-20261226-084437.md","line_start":41,"line_end":43}]}
```
