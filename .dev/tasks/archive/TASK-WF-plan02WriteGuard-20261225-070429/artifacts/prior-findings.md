```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 49
citations_revalidated: 49
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 49`: the sample is every citation (49 of 49), so nothing was left unread.
> - `citations_dropped: 1`: one citation named the wrong line (E06, see Findings, F1).
> - `citations_dropped_extrapolated: 1`: the same number, because the sample is the whole set.
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## In plain words

Background: this is the review of the work plan for sub-issue 1829 (repair the checks on where the evaluation harness may write) before any code is changed. Two reviewers read the plan against the sub-issue text, a structured debate merged their findings, and a separate checker re-read every cited line.
What each answer does: No answer needed. The plan fails this review with two blocking findings; the planning command repairs them on a copy of the plan and reviews the copy again before anyone is asked to approve it.
Risks: if the plan were followed as written, its first test run would list and read the files of the real `~/.claude` folder of the machine, which the plan itself forbids, and the work could be handed over without the full evaluation test run, the lint run and the changed-files check that the sub-issue requires.

## Verdict

FAIL: 2 blocking findings, 2 Medium findings and 1 Note. The debate ended with all 7 points of difference agreed (convergence 1.0). The report status is `partial` only because one citation was dropped; no finding lost its support.

Reviewed plan: `.dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/TASK-WF-plan02WriteGuard-20261225-062736.md` (sha256 `fa3610da0bb80113c6eab47669bf6070a5212671f130696057395ac316e5c6f0`).
Driving text: `.dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md` (sha256 `000fc61650eff073c35b7e6d83dafd15d0ebccd32b4a8725df5a632ef325fbc7`).

## Coverage

- Requirements with a label in the driving text: 0. Requirements taken from its sentences: 28 (all 28 quotes survived the re-read).
- Requirements matched to a plan task: 17 of 28 (`coverage_pct_union` 0.6071). The 11 unmatched rows were read one by one by the reviewers; the two that are real gaps are findings F1 and F2 below, and the rest are covered by plan text the word matcher did not link.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | The pull request must say so. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:7 | matched: Task 4 |
| INF-002 | Audit findings: C-1047, C-0423, C-0511, done in that order. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:9 | matched: Task 4 |
| INF-003 | First (C-1047): `tests/cli/eval/test_hard_guard_real_home.py` uses a stand-in home folder inside a temporary folder. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:14 | matched: Task 1 |
| INF-004 | The skip for machines without `~/.claude`, the clean-up fixture and the assertions that accept a leaked folder are removed. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:14 | matched: Task 1 |
| INF-005 | Then (C-0423): `_resolve_prefix` in `src/superclaude/cli/eval/config.py` resolves the parent of an allowed folder but leaves the folder's own name unresolved. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:15 | matched: Task 2 |
| INF-006 | An allowed folder that is a link no longer allows its target. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:15 | matched: Task 2 |
| INF-007 | A linked parent such as `/tmp` keeps working. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:15 | no task matched by the word matcher |
| INF-008 | The two other checks in `src/superclaude/cli/eval/isolation.py` use the same helper and change with it. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:15 | matched: Constraints |
| INF-009 | Then (C-0511): the path-safety pattern in `src/superclaude/cli/eval/artifact_layout.py` rejects `.` and `..`. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:16 | matched: Constraints |
| INF-010 | Names such as `my_eval-1.0` stay valid. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:16 | no task matched by the word matcher |
| INF-011 | One sentence in `docs/eval/scratch-roots.md` (line 38) is corrected. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:17 | matched: Task 4 |
| INF-012 | The existing test `test_resolve_prefix_helper_handles_relative_and_absolute` gets an expected value that does not depend on the machine. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:17 | no task matched by the word matcher |
| INF-013 | Not included: a link deeper inside a folder given with `--output-dir` is still followed (a different hole, recorded as not done) | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:19 | no task matched by the word matcher |
| INF-014 | a folder replaced by a link after the check. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:19 | matched: Constraints |
| INF-015 | A path below an allowed folder that is a link is refused with exit code 2, before anything is written in the link's target. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:23 | matched: Task 2 |
| INF-016 | A normal allowed folder inside a linked parent is still accepted. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:24 | matched: Task 4 |
| INF-017 | No test in `tests/cli/eval/test_hard_guard_real_home.py` reads or writes the real `~/.claude`. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:25 | matched: Goal |
| INF-018 | `uv run pytest tests/cli/eval -q` and `make lint` pass. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:26 | matched: Constraints |
| INF-019 | Only allowed files changed. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:26 | matched: Constraints |
| INF-020 | The pull request has one line each for C-1047, C-0423 and C-0511 and says "Refs" with this sub-issue's number. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:27 | matched: Task 4 |
| INF-021 | `test_stand_in_claude_dir_is_temporary`, `test_hard_guard_real_home.py` | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:33 | no task matched by the word matcher |
| INF-022 | `test_symlinked_root_does_not_allow_its_target`, `test_scratch_root_allowlist.py` | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:34 | no task matched by the word matcher |
| INF-023 | `test_root_below_a_symlinked_parent_is_accepted`, same file | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:35 | matched: Task 2 |
| INF-024 | `test_allowlisted_symlink_root_is_refused_before_any_write`, `test_symlink_attacks.py` | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:36 | no task matched by the word matcher |
| INF-025 | `test_compose_per_eval_dir_rejects_dot_names` (`.` and `..`), `test_artifact_layout.py` | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:37 | no task matched by the word matcher |
| INF-026 | Nothing to build it. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:41 | no task matched by the word matcher |
| INF-027 | It may be built beside every other part; it shares no file with any of them. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:45 | no task matched by the word matcher |
| INF-028 | It merges after part 1. | .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md:45 | no task matched by the word matcher |

No inferred row was dropped by the evidence validator.

## Findings

### F1. Blocking (Safety): the first test run of Task 1 reads the real `~/.claude`

- **Location:** plan lines 33, 41 and 42.
- **Evidence:** plan line 33 says to add the new test, run the file and save the failing output before the file is changed; plan line 41 takes `t1-red.log` from `uv run pytest tests/cli/eval/test_hard_guard_real_home.py -q`. At that moment the old tests still run, and `tests/cli/eval/test_hard_guard_real_home.py:174-179` walks every direct child of the folder and hashes the bytes of each regular file. Plan line 22 says "No test may read or write the real `~/.claude`." and source.md line 25 says the same for this test file.
- **Wrong outcome:** an implementer who follows lines 33 and 41 as written reads the files of the real `~/.claude`, which line 22 forbids, so the acceptance of Task 1 cannot be met without breaking a stated limit.
- **Dropped citation:** the report draft also cited line 122 of the test file for "the fixture returns `Path.home() / ".claude"`". The statement is true, but line 122 only assigns the path and the return is at line 134, so the citation was dropped (E06).
- **Remedy (merged in the debate):** change plan lines 33, 41 and 42. Before the first run, create a temporary folder with `mktemp -d` (outside the repository and outside pytest's temporary tree) that holds `.claude` with one file, and type the literal path it prints into every later command (no shell variable). Take `t1-red.log` with `uv run env HOME=<literal folder> pytest tests/cli/eval/test_hard_guard_real_home.py -q -k test_stand_in_claude_dir_is_temporary`. The new test asserts "inside `tmp_path`" before "holds at least one entry". Every later run of this file in Task 1 uses the same `env HOME=` form without `-k` until one such run shows the new test passing; only then take `t1-green.log` with the plain command, which line 42 spells out; delete the temporary folder after that.

### F2. Blocking (Decision): no task requires the full test run, the lint run or the changed-files check

- **Location:** plan lines 22, 23 and 95 to 100; source.md line 26.
- **Evidence:** source.md line 26 requires the full evaluation test run, `make lint` and that only allowed files changed. Plan line 23 says both runs happen "once, before the commit", but no acceptance line in plan lines 29 to 100 names the full run, `make lint` or a changed-files check; plan line 67 is the plan's only `git diff` check and covers two files. `tests/cli/eval/test_hook_adapter.py:64-67` reads the modification time of the real `~/.claude`, so plan line 22 as worded ("No test") cannot hold for the full run.
- **Wrong outcome:** an implementer can meet every acceptance line of the plan and hand over work on which the three required checks never ran.
- **Remedy (merged in the debate):** add the three checks to the acceptance of Task 4. Narrow plan line 22 to what source.md line 25 says (no test in `tests/cli/eval/test_hard_guard_real_home.py` may read or write the real `~/.claude`). The changed-files check is the porcelain status listing with all untracked files, which outside `.dev/` and `./artifacts/` lists only the seven files of plan line 19. If the full run or `make lint` fails only in files outside plan line 19, edit nothing, record the failure in `./artifacts/pr-notes.md` and stop for the coordinator.

### F3. Medium: the linked-folder case is never exercised through `eval run`

- **Location:** plan line 68.
- **Evidence:** plan line 68 rests exit code 2 on the `except ScratchRootViolation` block and on `test_scratch_root_violation_exit_code_is_two`, which only asserts that a constant equals 2 (`tests/cli/eval/test_scratch_root_allowlist.py:34-37`). A command-level refusal test exists (`tests/cli/eval/test_scratch_root_policy.py:212-236`), but not for a linked folder.
- **Remedy:** add a command test for the linked-folder case, or say in the plan that this case rests on reading.

### F4. Medium: no test checks that `.hidden` and `a..b` stay accepted

- **Location:** plan line 84.
- **Evidence:** plan line 84 says `.hidden` and `a..b` are still accepted; a search of `tests/cli/eval` for both names found no test.
- **Remedy:** add asserts for both names to the Task 3 test.

### F5. Note: one sentence of the scratch-roots document becomes imprecise

- **Location:** plan line 93.
- **Evidence:** `docs/eval/scratch-roots.md:19` says "Anchors against process CWD via `Path.resolve()`."; after the change the folder's own name is no longer resolved, and plan line 93 bars editing any other sentence.
- **Remedy:** mention it in the pull request notes.

### Not a finding

Reviewer 2 reported that the "merge after part 1" condition of source.md line 45 is missing from the plan. It was dropped in the debate: the coordinator's brief for this work says "Your texts say these merge after part 1; because part 1 is waiting, build them on the current integration branch and I merge them as they are ready." (coordinator, dispatch brief of 2026-12-25, a chat message and not a file).

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 49` = 0.00

## Recommendations

### Recommendation R-001: Take the first failing run of Task 1 against a stand-in home folder

- **File:** .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/TASK-WF-plan02WriteGuard-20261225-062736.md
- **Change:** Rewrite plan lines 33, 41 and 42 as the remedy of F1 says.
- **Verifier:** Re-read the three lines: every run of the test file before the new test passes carries `env HOME=<literal folder>`, and line 42 spells out the plain command.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Put the three required checks into the acceptance of Task 4

- **File:** .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/TASK-WF-plan02WriteGuard-20261225-062736.md
- **Change:** Add the full `uv run pytest tests/cli/eval -q` run, `make lint` and the changed-files check to Task 4's acceptance, and narrow plan line 22 to the wording of source.md line 25.
- **Verifier:** Re-read Task 4's acceptance and plan line 22.
- **Linked deviation(s):** F2
- **Priority:** P0

### Recommendation R-003: Test the linked-folder refusal through the command

- **File:** tests/cli/eval/test_scratch_root_policy.py
- **Change:** Have the plan add a test that runs `eval run` with an output folder that is a link out of an allowed folder and asserts exit code 2.
- **Verifier:** `uv run pytest tests/cli/eval/test_scratch_root_policy.py -q` passes with the new test.
- **Linked deviation(s):** F3
- **Priority:** P1

### Recommendation R-004: Assert that `.hidden` and `a..b` stay accepted

- **File:** .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/TASK-WF-plan02WriteGuard-20261225-062736.md
- **Change:** Have Task 3 name a test that asserts both names pass the name check.
- **Verifier:** Re-read Task 3's acceptance for the named test.
- **Linked deviation(s):** F4
- **Priority:** P1

### Recommendation R-005: Name the imprecise document sentence in the pull request notes

- **File:** n/a
- **Change:** Add one line to `./artifacts/pr-notes.md` about `docs/eval/scratch-roots.md:19`.
- **Verifier:** Re-read the notes file.
- **Linked deviation(s):** F5
- **Priority:** P2

## Findings block

```findings-v2
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Task 1 red run reads the real ~/.claude, which the plan forbids.","refs":["INF-017"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/TASK-WF-plan02WriteGuard-20261225-062736.md","line_start":22,"line_end":41},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/TASK-WF-plan02WriteGuard-20261225-062736.md","line_start":31,"line_end":35},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/TASK-WF-plan02WriteGuard-20261225-062736.md","line_start":41,"line_end":41},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md","line_start":25,"line_end":25}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"No task acceptance requires the full eval suite, lint or the allowed-files check.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/source.md","line_start":26,"line_end":26}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The linked-folder case is never exercised through eval run.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/TASK-WF-plan02WriteGuard-20261225-062736.md","line_start":68,"line_end":68,"quote":"- The refusal is a `ScratchRootViolation`, which `eval run` already turns into exit code 2 in `src/superclaude/cli/eval/commands.py` (the `except ScratchRootViolation` block after the output-folder ch"}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"No named test checks that .hidden and a..b stay accepted.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/TASK-WF-plan02WriteGuard-20261225-062736.md","line_start":84,"line_end":84,"quote":"- `my_eval-1.0`, `E1`, `.hidden` and `a..b` are still accepted by the pattern; `.`, `..`, the empty name, `../escape` and a name with a slash are refused. `tests/cli/eval/test_eval_id_regex.py` is not"}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Line 19 of scratch-roots.md goes stale and the plan bars editing it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-062736/TASK-WF-plan02WriteGuard-20261225-062736.md","line_start":93,"line_end":93}]}
```
