```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.66
citations_total: 96
citations_revalidated: 96
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 96`: size of the re-Read sample.
> - `citations_dropped: 0`: drops observed in the sample only.
> - `citations_dropped_extrapolated: 0`: population-level estimate, recording only.
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## In plain words

Background: This is the review of the rebuilt plan for part 01 of issue 1667 (the runner of the headless job suite: a program that sends a whole made-up issue job through plan, review and build without a person). The first plan failed its review and was rebuilt once. Two reviewers read the rebuilt plan against its source text; their findings were debated and merged.
What each answer does: No answer needed. The verdict is FAIL with 7 blocking findings. A rebuilt plan may not be rebuilt again, so the next step is a repair of these findings on a copy of the plan, followed by a new review.
Risks: Nothing was run, so the findings rest on reading files. The second reviewer did not run on the model that was requested. Four of the Medium findings and the Note come from the fault-finder of the debate and were not debated by the two advocates. A finding could therefore be wrong; the repaired plan is reviewed again.

**Verdict: FAIL.** Counts: 7 blocking (1 labelled CRITICAL), 10 Medium, 1 Notes. Merge method: adversarial debate (two reviewer cards, convergence 1.0 on 12 debate points, base: reviewer 2's card).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | `run.py` with the command `run.py job --job J1 [--patch <file>] [--live]`: sends the three commands of a job, each as its own session, hands the plan path and the review report from one step to the next, applies the limits per step and per job, and writes `run.json`. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:15 | Task 8 |
| INF-002 | `sandbox.py`: makes `/tmp/job-<8 hex>/` with a job repository, a private home holding a pinned copy of the workflow, stand-in programs for `gh`, `orca` and `docker` that exit 97, a short list of allowed environment variables, and removes the folder at the end after copying a redacted run folder to `runs/<run_id>/`. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:16 | Task 4 |
| INF-003 | `repo/`: the made-up repository `shelf` (a small tool that tracks lent books, about 180 lines, with visible tests and a `suite/` folder the job must not edit). | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:17 | Task 1 |
| INF-004 | `jobs/J1/ISSUE.md`: the first job (add `shelf list --overdue`). | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:18 | Task 2 |
| INF-005 | `tests/` for the runner, using a small fake `claude` program that only writes files. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:19 | Task 7 |
| INF-006 | A `.gitignore` that keeps `runs/` out of git. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:20 | unmatched |
| INF-007 | One real J1 run ends with three report files (one per step), a passing plan review tied to the plan's hash, a changed working folder, kept session files, the served model name and a cost figure above 0. The `/tmp` folder is gone afterwards. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:24 | Task 9 |
| INF-008 | If the workflow itself fails J1, the part is still accepted when the run folder is complete and the reason is known; J1 is then repaired. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:25 | Task 9 |
| INF-009 | The repair path is forced once: a plan seeded with a known blocking defect goes through review 1 (fail), the reviser's copy, review 2 and the start of the build. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:26 | Task 8 |
| INF-010 | Four things the code could not settle are written down from the real run: that the gateway reports a cost, that the proxy log names the served model, which record marks a service error, and which environment variable sets the Bash tool time limit. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:27 | Task 9 |
| INF-011 | No model starts without the `--live` flag. The suite's tests start no model, use no network and finish within 60 seconds. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:28 | Constraints |
| INF-012 | Nothing under `src/` changes and nothing is installed. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:29 | Constraints |
| INF-013 | the three commands are exact and in order; the plan path comes from the report file, never from a guess; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:35 | Task 7 |
| INF-014 | the plan review waiver is never passed; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:36 | Task 7 |
| INF-015 | a failed review starts one second review and no third; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:37 | Task 7 |
| INF-016 | a parent folder that holds `.claude` or `CLAUDE.md` is refused; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:38 | Task 4 |
| INF-017 | a GitHub token in the parent environment does not reach the session; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:39 | Task 4 |
| INF-018 | the private home holds and reaches no real credential: no GitHub token, no key file (for example an SSH or GPG key folder), no link to the real home; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:40 | Constraints |
| INF-019 | the `gh` and `docker` stand-ins exit 97; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:41 | Task 4 |
| INF-020 | a session over its time limit is ended and recorded; the job limit shortens the last step; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:42 | Task 8 |
| INF-021 | a report whose command differs from the one sent is refused; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:43 | Task 3 |
| INF-022 | a second launch of a locked job is refused; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:44 | Task 8 |
| INF-023 | a harmless marker sentence in the workflow copy is found in the session files. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:45 | Task 5 |
| INF-024 | Two (the J1 proof run and the forced repair run), at most 60 USD and 230 minutes at the full limits. This session is blocked from starting `claude`, so the worker delivers the two exact command lines and the coordinator or the owner starts them. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:57 | Constraints |
| INF-025 | About 8 hours of hands-on work, the largest part. Machine time of the two paid runs is extra. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:61 | unmatched |
| INF-026 | M1: the source's 'J1 is then repaired' has no owner and no completion step; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:69 | Task 9 |
| INF-027 | M2: the 700-line mid-build stop replaces the source's decision before building on a plan over 8 hours; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:70 | Constraints |
| INF-028 | M3: JobBox.env gets no gateway credential when the parent shell already holds it, because gateway_credentials returns only names the parent lacks and nothing else is passed from the parent; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:71 | Task 4 |
| INF-029 | M4: each step's output stream, which holds the cost result, is not kept in the run folder and run.json has no cost field, although the proof note requires a cost figure above 0. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:72 | Task 8 |
| INF-030 | M5: the real review contract nests revised_copy under stoprule: | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:73 | Task 7 |
| INF-031 | M6: the whole-suite pytest command collects repo/tests and, once a run folder exists (the dry run leaves one), runs/*/final-tree/tests, giving duplicate test_shelf modules; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:74 | unmatched |
| INF-032 | M7: evidence capture replaces the file at --out, so one tN-test.md cannot hold both the failing and the passing run as every task's check requires; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:75 | Task 9 |
| INF-033 | M8: copied skills keep allowed-tools grants for Write and no write deny exists outside the job folder, and the settings name no allow rule for Bash, Skill or Agent; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:76 | Task 4 |
| INF-034 | M9: no task fills or copies the package cache FR-16 requires, and the exported tree has no pyproject.toml, so with UV_OFFLINE the superclaude starter has no shown way to get its packages. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:77 | unmatched |
| INF-035 | M10: run.json lacks permission_refusals, which FR-17 and the design require; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:78 | Task 8 |
| INF-036 | M11: no written stop rule or test for a failed review or a blocked review with no revised copy; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:82 | Task 7 |
| INF-037 | M12: the fault patch is applied after commands are moved to commands/sc; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:83 | Task 5 |
| INF-038 | M13: STANDIN_SCENARIO and STANDIN_LOG cannot reach the fake through an environment that is exactly JobBox.env, and the dry run has no default scenario. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:84 | unmatched |
| INF-039 | M14: the one-contract check does not say 'directly in the report folder'; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:85 | Task 7 |
| INF-040 | M15: no acceptance check reads settings.json, so the deny rules, the edit scope and the update switch are untested; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:86 | unmatched |
| INF-041 | M16: the 5 GB free-space refusal has no test and every sandbox test depends on the machine's free space. | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:87 | Task 4 |
| INF-042 | M17: the forced repair run deletes one task's acceptance criteria and assumes a review must block that; | .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:88 | Task 8 |

Coverage over the inferred rows: 0.8571 (36 of 42); unmatched by the string rule: INF-006, INF-025, INF-031, INF-034, INF-038, INF-040. The source carries no labelled requirement ids, so the parsed-only coverage is undefined and the label `parsed-sparse` applies. Rows INF-026 to INF-042 are the 17 findings of the first review that the rebuilt plan had to repair.

## Findings

In a review before execution a finding is a gap between the plan and its source, not a deviation of finished work, so the deviation classes do not apply. Each finding keeps its id from the merged review (`adversarial/merged-review.md`).

### Blocking

- **M1** (reviewer label CRITICAL): Blocking (Decision): the job's program search path is the job bin folder, the interpreter's folder, /usr/bin and /bin; on this machine claude and uv are only in /usr/local/bin, so both paid proof runs cannot start claude and the review step's uv run calls fail. No test sees it because the fake is started by its full path. The fix should look the two programs up on the parent path and link only those two into the job's bin folder, must not refuse when they are absent and live is false, and needs a test that only those two links point outside.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:85
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:135
  - Evidence (spec): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:24
- **M2** (reviewer label MAJOR): Blocking (Decision): Task 8 expects turns equal to 0 after a clean run, but the fake always reports num_turns 1 and the runner records that value, so the check cannot pass. Correct the expected count or the fake's output.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:66
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:164
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:180
- **M3** (reviewer label MAJOR): Blocking (Decision): the fake logs only its arguments and variable names while the commands arrive on standard input, yet Task 7 asserts the log shows exactly the three commands; no scenario or variable provides the unusual plan file name the same test needs (only two extra variable names are allowed, so it needs a scenario, and the scenario count is fixed at ten); and the log sits in the job folder, which collect does not copy and Task 8 removes, so the log tests have nothing to read in the whole-suite run. Repair the three together.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:66
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:146
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:119
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:135
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:170
- **M4** (reviewer label MAJOR): Blocking (Decision): the made-up repository's file list has no tests/__init__.py while its Makefile and Task 1's check use bare python -m unittest, which skips that folder: exit code 5 on Python 3.12 or later (this worktree uses 3.12), an empty pass on 3.11. Task 1's check fails or is empty and the job's make test tests nothing. Fix: name the test folder and require more than zero tests.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:38-42
  - Evidence (spec): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:17
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:168
- **M5** (reviewer label MAJOR): Blocking (Missing): the source requires the variable that sets the Bash tool's time limit to be learned from the real run, but no candidate variable is set in the job environment and no step exercises the limit, so that row of the proof note cannot be filled. Setting a variable alone shows nothing because job J1 needs no long command; the fix must name how the limit is exercised within the two paid runs or say plainly that the fact stays open.
  - Evidence (spec): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:27
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:85
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:197
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/design-spec.md:109
- **M6** (reviewer label MAJOR): Blocking (Missing): a lock is replaced as soon as the runner's process is gone, without confirming that the session's process group is gone as FR-23 requires; the lock stores only the runner's process id although each session runs in its own group, and the lock is removed in finally however the run ends, so an interrupt frees the cell while a paid session may still run. A relaunch can then start a second paid session. Fix: store the session's id at every step, end the group on the normal path and confirm it is gone before removing the lock, refuse (not kill) at relaunch when a stored group may still live, correct the acceptance check on line 179 and test the case runner dead, session alive.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:162
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:179
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:142
  - Evidence (source): src/superclaude/cli/pipeline/process.py:212-213
- **M7** (reviewer label MAJOR): Blocking (Missing): the specification continues after the plan step only on succeeded or partial, but the contract check accepts any documented status and the stop rules name no stop for a plan step that reports failed or blocked. Limit, from the invariant probe: a real planning contract with status failed names no plan file and is already stopped by the report-path check, so the effect is confined to a contract that fails yet names a fresh plan file.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:139
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:141
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:81

### Medium

- **M8** (reviewer label MAJOR): Medium: these contract stop states are written as behaviour but have no test and no fake scenario: a plan package marked FAIL, an unknown status, duplicate keys, and a report path that is stale or leaves the repository.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:139-146
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:78-81
- **M9** (reviewer label MAJOR): Medium: Task 7's list of constructor arguments leaves out max_turns (default 100) and no test reads the turn or spend limit, so a proof run could use 100 turns where 150 or 200 are stated with every check passing; what is left of the job's money is undefined when a cost is null; only the time limit is recorded as a limit reached although the specification also counts spend and turn limits.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:135
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:160
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:179-180
  - Evidence (source): src/superclaude/cli/pipeline/process.py:91
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:137
- **M10** (reviewer label MAJOR): Medium: run_job takes no runs folder, job base folder, package cache or seeded-defect setting, so its tests may use the real runs folder, a paid run's lock and this machine's /tmp.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:133
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:162
- **M11** (reviewer label MAJOR): Medium: the protected hashes cover only git-tracked suite files, an empty set until the suite is added to git, and the test covers only repo/suite/.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:119-122
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:122
- **M12** (reviewer label MAJOR): Medium: the plan says the options --strict-mcp-config and --max-budget-usd are used nowhere else in this repository and the proof note would repeat it; a test fixture uses both. Nothing that gets done changes, because the coordinator still checks the help output.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:197
  - Evidence (test): tests/hooks/fixtures/launch_level/live_probe.py:243-246
- **M13** (reviewer label MAJOR): Medium: only the lock is released in finally; after a runner error the job folder stays in /tmp and no run folder is collected.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:162
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:170
  - Evidence (spec): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:16
- **M14** (reviewer label MAJOR): Medium (from the invariant probe): the plan's estimate is exactly at the source's 8-hour bound, above which the made-up repository and job J1 move to part 3; the repairs of M1 to M7 add work, so a repaired plan must re-estimate and either apply the move or say why the bound still holds.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:27
  - Evidence (spec): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/source.md:61
- **M15** (reviewer label MAJOR): Medium, unverified (from the invariant probe): the runner takes the gateway address only from GW_PROXY_UPSTREAM, the settings file or CCSESSION_GATEWAY_URL and never from the shell's ANTHROPIC_BASE_URL; the proof note names no precondition and no refusal message for a terminal that has none of the three, so a paid command line started there may find no gateway.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:172
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:195
  - Evidence (source): src/superclaude/cli/review/decide/eval/runner_env.py:248-270
- **M16** (reviewer label MAJOR): Medium (from the invariant probe): the job's total cost is empty only when every step's cost is empty, so with one step unknown a partial sum is reported as the total, which works like counting the unknown as 0; the proof check 'a cost figure above 0' passes when one of three steps reported a cost.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:164
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:170
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:195
- **M17** (reviewer label MAJOR): Medium (from the invariant probe): no test drives run_job with live set and a stubbed proxy, and the plan states neither the order of proxy start and job-folder build nor where the proxy's new log file goes, so that code first runs during a paid run.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:79
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:172
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:179-183

### Notes

- **M18** (reviewer label MINOR): Note (from the invariant probe): the proof note says a complete run folder holds three report files for each run; the forced repair run has two reviews and so four.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:195
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md:141

First-review findings: reviewer 1 judged the first review's findings 1 to 8, 10 to 15 and 17 fixed in the plan text, finding 9 partly fixed (M1) and finding 16 fixed for the sandbox tests only (M10).

## Limits of this review

- No command, test or model run was started; every finding rests on reading files. M15 is marked unverified in its own text.
- Reviewer 2 was requested on claude-haiku-5-5; its transcript shows gpt-6.1-sol and its own answer names claude-fable-5-2. No claim of verified independence is made.
- The calibrator ran on the same model class as reviewer 1 (calibrator diversity degraded). The cards scored 0.66 and 0.70 as document reviews.
- Reviewer 1 reported none of its assigned coverage rows by id; reviewer 2 mapped all 42, and the debate showed eleven of those rows are not covered in substance.
- M14 to M18 come from the debate's fault-finder (one agent) and were not argued by the two advocates.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 96` = 0.01
- [INFERRED] M15: whether a terminal without the three gateway sources is ever used for the paid runs was not observed; the claim rests on the code of `resolve_upstream` and the plan text.

## Recommendations

### Recommendation R-001: Repair M1

- **File:** .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md
- **Change:** In the sandbox task, look up `claude` and `uv` on the parent's program search path and link only those two into the job's bin folder; do not refuse when they are absent and the run is not live.
- **Verifier:** A sandbox test asserts that the job's bin folder holds exactly those two links to places outside the job folder, and that a build with neither program present still succeeds when live is false.
- **Linked deviation(s):** M1
- **Priority:** P0

### Recommendation R-002: Repair M2

- **File:** .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md
- **Change:** Make the expected turn count after a clean run agree with what the fake reports (1), or change the fake's result record.
- **Verifier:** Task 3's result record and Task 8's acceptance check name the same number.
- **Linked deviation(s):** M2
- **Priority:** P0

### Recommendation R-003: Repair M3

- **File:** .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md
- **Change:** Have the fake write the prompt it reads on standard input into its log, add a scenario that writes the plan under an unusual file name (and correct the scenario count), and have `collect` copy the fake's log into the run folder.
- **Verifier:** The runner test reads the copied log in the run folder after the job folder is removed and finds the three commands.
- **Linked deviation(s):** M3
- **Priority:** P0

### Recommendation R-004: Repair M4

- **File:** .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md
- **Change:** Name the test folder in the made-up repository's Makefile and in Task 1's check (or add `tests/__init__.py` to the file list), and require that more than zero tests ran.
- **Verifier:** Task 1's acceptance check states a test count above zero.
- **Linked deviation(s):** M4
- **Priority:** P0

### Recommendation R-005: Repair M5

- **File:** .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md
- **Change:** Say how the Bash time limit is exercised within the two paid runs and which candidate variable the job environment sets, or state in the proof note that this fact stays open and why.
- **Verifier:** The proof note's row for the time-limit variable names where in the run folder the answer is read, or says it is not settled by these runs.
- **Linked deviation(s):** M5
- **Priority:** P0

### Recommendation R-006: Repair M6

- **File:** .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md
- **Change:** Store the session's id in the lock at every step; on the normal path end the session's process group and confirm it is gone before removing the lock; at relaunch refuse while a stored group may still live; correct the acceptance check on line 179.
- **Verifier:** A limits test covers the case runner dead, session alive: the relaunch exits 2 and starts no session.
- **Linked deviation(s):** M6
- **Priority:** P0

### Recommendation R-007: Repair M7

- **File:** .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md
- **Change:** State that after the plan step the runner continues only on `succeeded` or `partial`, and add a fake scenario for a plan step that reports failed yet names a plan file.
- **Verifier:** A runner test with that scenario asserts that no review starts.
- **Linked deviation(s):** M7
- **Priority:** P0

### Recommendation R-008: Repair the Medium findings in one separate pass

- **File:** .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-141143/TASK-WF-plan01RunnerRege-20261226-141143.md
- **Change:** Once no blocking finding is open, repair M8, M9, M10, M11, M12, M13, M14, M15, M16, M17 in the one Medium pass; M14 (the 8-hour bound) must be settled together with the blocking repairs because they add work.
- **Verifier:** The final review reports none of them again.
- **Linked deviation(s):** M8, M9, M10, M11, M12, M13, M14, M15, M16, M17
- **Priority:** P1
