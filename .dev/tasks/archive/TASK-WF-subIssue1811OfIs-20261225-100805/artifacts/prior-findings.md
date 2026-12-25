```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.88
citations_total: 67
citations_revalidated: 67
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of the build plan for sub-issue 1811 (a background `superclaude swarm run --detached` must keep the options typed on the command line and must be checked before it is launched) against its requirements. Two reviewers on different models read the plan, two advocates debated their reviews, a fault-finder probed the result and an independent checker re-read every cited line.
What each answer does: No answer needed. The plan workflow repairs the findings itself and then asks the coordinator to approve the repaired plan.
Risks: the three blocking findings are tests the plan describes that cannot pass as written (one expects a refusal the code cannot give, two use a job the background launch refuses for another reason). Left in, the build step would stop on them. No test was run for this review.

## Verdict

Plan verdict: FAIL until the blocking findings are repaired. Findings after the evidence check: 3 blocking, 0 labelled high, 2 medium, 2 notes. None was dropped.

- Plan reviewed: `.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md` (sha256 ad82027b06dc180a5a4083e5c22dc4f272ab612ad0c8459f9cd42cc3d3068145)
- Requirements: `.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/source.md`
- Input unchanged during the review: the tree hash recomputed at the end equals the snapshot (48b6c45abc989bf5335806a8a2b8cb4d8bab04a0ac5aab07e6d9b34942a70d0e, 3 files).
- Requirement coverage: 1 labelled requirement and 39 inferred ones; 0.8500 of the combined list is matched to a task. Not matched by the automatic text match: REQ-1765005, INF-020, INF-023, INF-024, INF-025, INF-026. Read by hand, none is a gap: REQ-1765005 (source.md:36, a background job with 4 reviewers) is Task 1's four-option test (plan line 40); INF-020 (source.md:62) says no document changes; INF-023 to INF-025 (source.md:87, 89, 92: test transports, no loosened test, no removed file) are the plan's constraints at lines 20 and 27; INF-026 (source.md:93, a full swarm test run after the pure move) is plan line 46.
- Debate: the advocates agreed on 7 of 8 points (0.8750). The fault-finder then found 2 high items the debate had missed; both are in the merged findings as F3 and F4.
- Reviewers: analyzer on claude-sonnet-5-6; qa on the haiku alias, observed as gpt-6.1-sol. Judge and calibrators on claude-opus-5-6. The plan's author (this session, Fable) took no reviewer, advocate, judge or checker seat.

## Findings

| Id | Grade | Finding | Cited lines |
|---|---|---|---|
| F1 | Blocking (Decision) | Task 4 expects exit 1 for an openai_compat job with no T2 variables set, but run_preflight never reads them (its pool is job.workers.models); only the child's later transport setup does. As planned the parent launches and exits 0. Repair: test a job with an empty workers.models list instead, and say that missing server settings are still caught only by the background job. | TASK-WF-subIssue1811OfIs-20261225-092918.md:95-98; TASK-WF-subIssue1811OfIs-20261225-092918.md:104; TASK-WF-subIssue1811OfIs-20261225-092918.md:109-110; preflight.py:1849-1853; commands.py:741-761; commands.py:1958-1975; source.md:109 |
| F3 | Blocking (Decision) | Tasks 2 and 3 build their custom prompt job from the case in test_injection_guard_all_paths.py, whose job id is job-T02.07. A background run refuses a job id with a dot (exit 2) before launch, and patching the two tmux functions does not skip that, so these tests cannot pass and t2-fail.log would show the wrong failure. Give the job an id without a dot. | TASK-WF-subIssue1811OfIs-20261225-092918.md:61; TASK-WF-subIssue1811OfIs-20261225-092918.md:64; TASK-WF-subIssue1811OfIs-20261225-092918.md:79; test_injection_guard_all_paths.py:83; tmux.py:117-120; commands.py:1302-1309 |
| F4 | Blocking (Decision) | Task 2 also starts its job without --auto-inject-guard and expects a launch, but the prompt folder from _write_three_files holds by default a system.txt without the guard sentence. After Task 4 the parent check refuses that job (exit 1), so t4-pass.log, which runs test_auto_inject_guard.py, cannot be all passing. The start without the option must use a system.txt that holds the sentence. | TASK-WF-subIssue1811OfIs-20261225-092918.md:61; TASK-WF-subIssue1811OfIs-20261225-092918.md:110; test_auto_inject_guard.py:51-53; test_auto_inject_guard.py:63-69; preflight.py:812-823 |
| F5 | Medium | Task 4's test that a passing custom job is staged unchanged does not say that the prompt folder's text must differ from the job file's prompt fields. If they are equal, the test passes even when the deep copy is missing. Say that the job file's prompt fields are empty or differ from the folder's text. | TASK-WF-subIssue1811OfIs-20261225-092918.md:96; TASK-WF-subIssue1811OfIs-20261225-092918.md:105; preflight.py:1596-1601 |
| F7 | Medium | Rule R1 of the source says the pull request shows the failing and the passing output. The plan saves both under ./artifacts/, but pr-notes.md (Task 5) holds three sentences only and does not point to the logs. Add a line to pr-notes.md that names the saved fail and pass logs. | TASK-WF-subIssue1811OfIs-20261225-092918.md:21; TASK-WF-subIssue1811OfIs-20261225-092918.md:129; source.md:86 |
| F2 | Note | The comment above the background branch says the parent never runs Wave 0 (the first checks). Task 1 updates that comment only for the branch's new place; Task 4 makes the claim false and does not say to rewrite it. Task 4 should say so. | commands.py:1759-1764; TASK-WF-subIssue1811OfIs-20261225-092918.md:34; TASK-WF-subIssue1811OfIs-20261225-092918.md:93 |
| F6 | Note | Task 3 reads target.path before the schema check and covers absolute, empty and missing values only. A target that is null or not an object should be left as it is for the schema check to refuse; the plan should say so, so that the code does not end in a traceback. | TASK-WF-subIssue1811OfIs-20261225-092918.md:73 |

Each blocking finding is graded Blocking (Decision) because correcting it changes a named acceptance check of the plan. The evidence checker noted that F3 touches Task 3 only through its prompt-folder test (plan line 79). Follow-up candidates: none beyond the medium findings above, which the plan workflow repairs in its one medium pass.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | `--detached --reviewers 9` (too many) is now refused before launch; today it is accepted and ignored. The job record of a background run now holds the absolu... | source.md:21 | Task 5 |
| INF-002 | In `run_cmd` (`src/superclaude/cli/swarm/commands.py`), the `if detached:` branch (lines 1760-1778) moves below the last option block (lines 1861-1865), and ... | source.md:27 | Task 1 |
| INF-003 | This is a pure move first: run the swarm tests after the move and before any behaviour change. | source.md:27 | Task 1 |
| INF-004 | `--auto-inject-guard` is passed to the background job as a flag, placed before the job file path, because the job file has no field for it. | source.md:28 | Task 2 |
| INF-005 | In the background branch, a relative `target.path` and `custom_prompt_dir` are turned into absolute paths before the job file is written. The background job ... | source.md:29 | Task 3 |
| INF-006 | Before launching, the parent checks the staged job with the same checks the background job would run, and writes nothing. A job that would be refused is refu... | source.md:30 | Task 4 |
| INF-007 | `--reviewers 9 --detached` is refused by the parent with exit 2, and nothing is launched. | source.md:37 | Task 5 |
| INF-008 | A staged job that the checks refuse is refused by the parent; nothing is launched and nothing is written. | source.md:38 | Task 4 |
| INF-009 | A background run started with a relative target succeeds, and its job record holds the absolute target path. | source.md:39 | Task 3 |
| INF-010 | A normal run with the same options produces the same job as before the move. | source.md:40 | Task 1 |
| INF-011 | The tmux launch is patched; the staged job is replayed with the stub transport from the recorded folder. No tmux session and no model call. | source.md:44 | Task 4 |
| INF-012 | With `--reviewers 4 --target-line-cap 100 --timeout-sec 30 --label L`, the staged job file holds all four values and the job record has `workers_requested ==... | source.md:48 | Task 1 |
| INF-013 | A relative `--target`, also with spaces in the path, ends with a success result; absolute paths are unchanged. | source.md:49 | Task 3 |
| INF-014 | `--reviewers 9`: exit 2, launch function not called. A staged job the checks refuse: not launched, no file written. | source.md:50 | Task 4 |
| INF-015 | The staged file holds no secret value. | source.md:50 | Task 2 |
| INF-016 | A background run with a relative `custom_prompt_dir` whose `system.txt` lacks the guard sentence succeeds with `--auto-inject-guard`; the child command holds... | source.md:51 | Task 3 |
| INF-017 | Every option of `run_cmd` is in exactly one of three written sets: carried in the job file, passed as a child flag, or used by the parent only. A new option ... | source.md:52 | Task 5 |
| INF-018 | Existing tests in `test_tmux_detached.py` that pin the positions of the output argument and of the last argument must keep passing. | source.md:54 | Task 2 |
| INF-019 | `uv run pytest tests/swarm` and `make lint` pass before the single commit. | source.md:58 | Task 3 |
| INF-020 | None: the documents already promise this behaviour. | source.md:62 | no task matched |
| INF-021 | Practice and mock transports only, tmux launch patched, no model call. | source.md:7 | Task 4 |
| INF-022 | Each new test is run before the change and must fail for the reason the finding gives, unless its row says that it already passes. The pull request shows tha... | source.md:86 | Task 3 |
| INF-023 | Tests use the stub transport, `httpx.MockTransport` or a patched dispatch function. No test starts a real swarm run against a proxy. | source.md:87 | no task matched |
| INF-024 | A test that pins the faulty behaviour is changed in the same pull request, and the pull request names it with the reason. No other test is loosened. | source.md:89 | no task matched |
| INF-025 | No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded. | source.md:92 | no task matched |
| INF-026 | Where a deliverable starts with a pure move (the branch move in D2, the single build of the resumed job in D3, `_finish_run` in D4), run `uv run pytest tests... | source.md:93 | no task matched |
| INF-027 | The option blocks (target, output, transport, reviewers, line cap, timeout, label) then run before the branch. The child reads a complete job file. | source.md:105 | Task 1 |
| INF-028 | Insert it before the job file path, because `test_tmux_detached.py` pins the position of the output argument and the path as the last argument. | source.md:106 | Task 2 |
| INF-029 | In the background branch only, turn a non-empty relative `target.path` and `custom_prompt_dir` into absolute paths, based on the caller's folder, before the ... | source.md:107 | Task 3 |
| INF-030 | The recorded target path of a background run is therefore the absolute path. The pull request says so. | source.md:107 | Task 3 |
| INF-031 | Keep starting the child in the output folder. | source.md:108 | Task 1 |
| INF-032 | Before launching, the parent validates the staged job with the schema check and the first checks, and writes nothing. A job that the child would refuse is re... | source.md:109 | Task 4 |
| INF-033 | With `--reviewers 4 --target-line-cap 100 --timeout-sec 30 --label L`, the staged job file holds all four values and 4 model entries, and the child's manifes... | source.md:125 | Task 1 |
| INF-034 | With a relative `--target`, the child exits 0 and the contract says `success`. The same holds for paths with spaces. | source.md:126 | Task 3 |
| INF-035 | Absolute paths are unchanged. The child's manifest records the absolute target path. | source.md:126 | Task 3 |
| INF-036 | A staged job that the first checks refuse: the parent refuses it, the launch function is not called and no file is written. | source.md:128 | Task 4 |
| INF-037 | Every option of `run_cmd` (read from its `params`) is in exactly one of three written sets: carried in the job file, passed as a child flag, or used by the p... | source.md:131 | Task 5 |
| INF-038 | The tests in `test_tmux_detached.py` that pin the argument positions (item 2) must keep passing. | source.md:133 | Task 1 |
| INF-039 | A background child that is refused for a reason only it can see leaves no state file. | source.md:147 | Task 5 |

Quotes longer than 160 characters are shortened here; the full text is in `artifacts/coverage-matrix.json`. The evidence check found all 39 quotes in their cited lines; none was dropped.

## Deviations

None rendered: this is a pre-execution review (no completed work to classify). The findings table above is the full list.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 67` = 0.00

## Recommendations

### Recommendation R-001: Repair F1 in Task 4, test list and limits

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md
- **Change:** Replace the test of an openai_compat job with no server variables by a test of a job with an empty workers.models list (exit 1, rule inv007.env_missing, not launched, file list unchanged, no return-contract.yaml), and say that missing server settings are still caught only by the background job. Add no parent environment check.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F1)
- **Priority:** P0

### Recommendation R-002: Repair F3 in Tasks 2 and 3, custom-prompt test setup

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md
- **Change:** Give the copied custom-prompt job a job id without a dot.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F3)
- **Priority:** P0

### Recommendation R-003: Repair F4 in Task 2, test setup

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md
- **Change:** Say the start without --auto-inject-guard uses a system.txt that holds the guard sentence.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F4)
- **Priority:** P0

### Recommendation R-004: Repair F5 in Task 4, staged-unchanged test

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md
- **Change:** Say the job file's prompt fields are empty or differ from the prompt folder's text.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F5)
- **Priority:** P1

### Recommendation R-005: Repair F7 in Task 5, pr-notes.md

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md
- **Change:** Add a line that names the saved fail and pass logs.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F7)
- **Priority:** P1

Notes F2 and F6 are recorded only and are not repaired.

## Process notes

- Both reviewers wrote the citation role `code`, which my dispatch prompt had wrongly named; the grouping step accepts `source`. Only the copies under `panel/cards/` were relabelled; the saved cards are unchanged. Findings blocks valid as returned: 0 of 2.
- The panel resolve command ran before the Tier 1 calibration (0.48) came back; no reviewer was launched until after it.
- Reviewer 2 and one advocate were asked on the haiku alias and observed as gpt-6.1-sol: recorded as a suspected identity mismatch.
- The automatic citation pre-check flagged 5 code citations as missing files, because it looks only inside the 3-file input snapshot; the evidence checker found all five files and ranges.
- Helper replies were read from the helpers' saved records, because their completion notices did not arrive in this session.
- The times of the run log rows for waves 1 to 4 are approximate (written by hand, up to a few minutes off).
- Not raised as a finding and not verified: whether the early prompt check added for sub-issue 1810 accepts the default user.txt of `_write_three_files` in the custom-prompt job that Tasks 2 and 3 replay.

## Findings block

```findings-v2
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "lens": "reflect-pre", "claim": "Task 4 expects exit 1 for an openai_compat job with no T2 variables set, but run_preflight never reads them (its pool is job.workers.models); only the child's later transport setup does. As planned the parent launches and exits 0. Repair: test a job with an empty workers.models list instead, and say that missing server settings are still caught only by the background job.", "refs": ["INF-006", "INF-008", "INF-032", "INF-036"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 95, "line_end": 98}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 104, "line_end": 104}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 109, "line_end": 110}, {"role": "source", "path": "src/superclaude/cli/swarm/preflight.py", "line_start": 1849, "line_end": 1853}, {"role": "source", "path": "src/superclaude/cli/swarm/commands.py", "line_start": 741, "line_end": 761}, {"role": "source", "path": "src/superclaude/cli/swarm/commands.py", "line_start": 1958, "line_end": 1975}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/source.md", "line_start": 109, "line_end": 109}]}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The comment above the background branch says the parent never runs Wave 0 (the first checks). Task 1 updates that comment only for the branch's new place; Task 4 makes the claim false and does not say to rewrite it. Task 4 should say so.", "refs": ["INF-032"], "citations": [{"role": "source", "path": "src/superclaude/cli/swarm/commands.py", "line_start": 1759, "line_end": 1764}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 34, "line_end": 34}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 93, "line_end": 93}]}
{"id": "F3", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "lens": "reflect-pre", "claim": "Tasks 2 and 3 build their custom prompt job from the case in test_injection_guard_all_paths.py, whose job id is job-T02.07. A background run refuses a job id with a dot (exit 2) before launch, and patching the two tmux functions does not skip that, so these tests cannot pass and t2-fail.log would show the wrong failure. Give the job an id without a dot.", "refs": ["INF-004", "INF-016"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 61, "line_end": 61}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 64, "line_end": 64}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 79, "line_end": 79}, {"role": "test", "path": "tests/swarm/test_injection_guard_all_paths.py", "line_start": 83, "line_end": 83}, {"role": "source", "path": "src/superclaude/cli/swarm/tmux.py", "line_start": 117, "line_end": 120}, {"role": "source", "path": "src/superclaude/cli/swarm/commands.py", "line_start": 1302, "line_end": 1309}]}
{"id": "F4", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "lens": "reflect-pre", "claim": "Task 2 also starts its job without --auto-inject-guard and expects a launch, but the prompt folder from _write_three_files holds by default a system.txt without the guard sentence. After Task 4 the parent check refuses that job (exit 1), so t4-pass.log, which runs test_auto_inject_guard.py, cannot be all passing. The start without the option must use a system.txt that holds the sentence.", "refs": ["INF-004", "INF-032"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 61, "line_end": 61}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 110, "line_end": 110}, {"role": "test", "path": "tests/swarm/test_auto_inject_guard.py", "line_start": 51, "line_end": 53}, {"role": "test", "path": "tests/swarm/test_auto_inject_guard.py", "line_start": 63, "line_end": 69}, {"role": "source", "path": "src/superclaude/cli/swarm/preflight.py", "line_start": 812, "line_end": 823}]}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Task 4's test that a passing custom job is staged unchanged does not say that the prompt folder's text must differ from the job file's prompt fields. If they are equal, the test passes even when the deep copy is missing. Say that the job file's prompt fields are empty or differ from the folder's text.", "refs": ["INF-032"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 96, "line_end": 96}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 105, "line_end": 105}, {"role": "source", "path": "src/superclaude/cli/swarm/preflight.py", "line_start": 1596, "line_end": 1601}]}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Task 3 reads target.path before the schema check and covers absolute, empty and missing values only. A target that is null or not an object should be left as it is for the schema check to refuse; the plan should say so, so that the code does not end in a traceback.", "refs": ["INF-005"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 73, "line_end": 73}]}
{"id": "F7", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "lens": "reflect-pre", "claim": "Rule R1 of the source says the pull request shows the failing and the passing output. The plan saves both under ./artifacts/, but pr-notes.md (Task 5) holds three sentences only and does not point to the logs. Add a line to pr-notes.md that names the saved fail and pass logs.", "refs": ["INF-022"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 21, "line_end": 21}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/TASK-WF-subIssue1811OfIs-20261225-092918.md", "line_start": 129, "line_end": 129}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-092918/source.md", "line_start": 86, "line_end": 86}]}
```
