```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.74
citations_total: 56
citations_revalidated: 56
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of the build plan for sub-issue 1810 (the guard against instructions hidden in text that `superclaude swarm run` reviews) against its requirements. Two reviewers on different models read the plan, two advocates debated their reviews, a fault-finder probed the result and an independent checker re-read every cited line.
What each answer does: No answer needed. The plan workflow repairs the findings itself and then asks the coordinator to approve the repaired plan.
Risks: the three blocking findings are about how the plan words its fail-first checks, not about the design; if they were left in, the build step would stop on checks that cannot be met as written. No test was run for this review.

## Verdict

Plan verdict: FAIL until the blocking findings are repaired. Findings after the evidence check: 3 blocking, 0 labelled high, 5 medium, 4 notes. None was dropped.

- Plan reviewed: `.dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md` (sha256 43e4444b8cc3a71374a28a2c0f0311711861a0e63dc047e13fa4a6897214e0bd)
- Requirements: `.dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/source.md`
- Input unchanged during the review: the tree hash recomputed at the end equals the snapshot (6212ed3b8a3cd651a94eab1517520f15228a354637301815ab9a032002f59c74, 3 files).
- Requirement coverage: 1 labelled requirement and 31 inferred ones; 0.9375 of the combined list is matched to a task. Not matched by the automatic text match: REQ-1765004, INF-026. REQ-1765004 (source.md:37) is covered in substance by Task 2 (plan lines 55 and 62: every bundled lens, hostile target, no exact close marker); INF-026 is the parallel-work restriction, a scheduling rule the coordinator applies (finding F11).
- Debate: the advocates agreed on 12 of 13 points (0.9231). The fault-finder then found 2 high items the debate had missed; both are in the merged findings as F9 and F10.
- Reviewers: analyzer on claude-sonnet-5-6; qa on the haiku alias, observed as gpt-6.1-sol. Judge on claude-opus-5-6. The plan's author (this session, Fable) took no reviewer, advocate, judge or checker seat.

## Findings

| Id | Grade | Finding | Cited lines |
|---|---|---|---|
| F1 | Blocking (Decision) | Task 2 says t2-fail.log shows its new tests failing, but the marker-free and open-marker tests pass on today's code, and no listed test calls neutralize_target_markers. Neither is marked as already passing, so the check cannot be met. | TASK-WF-subIssue1810OfIs-20261225-062023.md:56; TASK-WF-subIssue1810OfIs-20261225-062023.md:60; source.md:93 |
| F9 | Blocking (Decision) | Task 3 lists tests that the default pair and a 2-character close marker are accepted. Both pass on today's schema (minLength 1), but the task excuses only the empty-string case, so the plan's failing-first rule cannot be met as written. Mark the two accepted cases as already passing. | TASK-WF-subIssue1810OfIs-20261225-062023.md:21; TASK-WF-subIssue1810OfIs-20261225-062023.md:75; TASK-WF-subIssue1810OfIs-20261225-062023.md:78 |
| F10 | Blocking (Decision) | Task 6 lists a test that a job record without accepted_delimiters still resumes and guards the default marker. After Task 2 it already passes, because resume rebuilds the default pair, but the task excuses only 'the default-marker resume test'. Name the old-record test as already passing too. | TASK-WF-subIssue1810OfIs-20261225-062023.md:21; TASK-WF-subIssue1810OfIs-20261225-062023.md:122; TASK-WF-subIssue1810OfIs-20261225-062023.md:125 |
| F2 | Medium | Task 3 points to a schema 'pattern' but tests no close marker that ends in a line break. A pattern anchored with $ accepts a marker ending in a newline, so the listed tests can pass while the refusal fails. Add tests for a marker ending in a line feed and one ending in a carriage return, on a new run and on resume. | TASK-WF-subIssue1810OfIs-20261225-062023.md:71-75; source.md:117 |
| F3 | Medium | Task 5 lets the run_preflight manifest test go in test_preflight.py, but the t5-pass command does not run that file, so the named check can pass without ever running the new test. | TASK-WF-subIssue1810OfIs-20261225-062023.md:106-110 |
| F4 | Medium | Task 6 allows a patched dispatch_wave1 alone, but resume builds no prompt on the stub transport, so a test on that transport cannot compare prompts. The plan should say the resume tests use a prompt-building transport kind with model calls isolated (a patched transport factory, or fake proxy settings plus a patched dispatch). | TASK-WF-subIssue1810OfIs-20261225-062023.md:122; source.md:141 |
| F6 | Medium | Task 6 says its listed files hold the test callers of resume_mode, but tests/swarm/test_inv_suite.py also calls it (line 194) and is missing from the t6-pass command. The full swarm gate would still run it. | TASK-WF-subIssue1810OfIs-20261225-062023.md:126 |
| F8 | Medium | Task 6 names a resume refusal test for the 1-character close marker only. The source asks the refusal for all three bad kinds (too short, holding a zero-width space, holding a line break), each leaving done.json unchanged; the plan should list all three. | TASK-WF-subIssue1810OfIs-20261225-062023.md:122; source.md:41 |
| F5 | Note | Tasks 2 and 4 cover every bundled lens, and Task 2 takes names from the registry, which also holds an empty 'custom' placeholder: its prompt never holds the target and preflight would refuse it, so the plan should say to skip it. | TASK-WF-subIssue1810OfIs-20261225-062023.md:55; TASK-WF-subIssue1810OfIs-20261225-062023.md:91 |
| F7 | Note | Task 4 gives line 1706 for run_preflight, but the function is defined at preflight.py line 1638; line 1706 is its first statement. | TASK-WF-subIssue1810OfIs-20261225-062023.md:87 |
| F11 | Note | The review's coverage table omits source obligations (exact overlap rule, unchanged default output, helper purity, background runs, no loosening, document scope, parallel-work restriction). The plan already addresses all but the parallel-work restriction, which is a scheduling rule. Note for the plan; one advocate graded it medium for the review record. | source.md:25; source.md:73; source.md:83-84; source.md:96-98 |
| F12 | Note | Task 6 lets the restored close marker be tested by a shared function. A job record edited to hold a number or null there could crash a hand-written check instead of stopping the resume cleanly; validating the restored pair against the job schema avoids this. Loader behaviour for non-text values was not checked. | TASK-WF-subIssue1810OfIs-20261225-062023.md:120 |

Each blocking finding is graded Blocking (Decision) because correcting it changes a named acceptance check of the plan. Follow-up candidates: none beyond the medium findings above, which the plan workflow repairs in its one medium pass.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | One new function in `src/superclaude/cli/swarm/preflight.py`, `neutralize_target_markers(text, delimiters)`, called once inside `_assemble_inline_prompt` (`s... | source.md:27 | Task 2 |
| INF-002 | Open markers are left alone. | source.md:27 | Task 2 |
| INF-003 | The existing helper `_neutralize_bypass` (`preflight.py:1311`) gets a rule that also covers short and repeating markers such as `>>` inside `>>>`. Its name a... | source.md:28 | Task 1 |
| INF-004 | The job's markers are saved in the job record (`manifest.json`) in a new optional field, `accepted_delimiters`, so that a resumed job keeps its protection. | source.md:29 | Task 6 |
| INF-005 | An old record resumes with the default markers. | source.md:29 | Task 6 |
| INF-006 | A close marker with fewer than 2 characters, with the invisible character, or with a line break is refused, on a new run and on resume. | source.md:30 | Task 3 |
| INF-007 | when the guard is on and the prompt template holds `{target_content}`, the template must contain the default or the declared close marker after it. | source.md:31 | Task 4 |
| INF-008 | A target without any marker gives a prompt that is byte for byte the same as today. | source.md:38 | Task 2 |
| INF-009 | An open marker in the target is unchanged. The target checksum is unchanged. | source.md:39 | Task 2 |
| INF-010 | Fresh and resumed prompts for the same job are identical. An old job record without the new field still resumes. | source.md:40 | Task 6 |
| INF-011 | a resume refused for this reason leaves the earlier completion file (`done.json`) in place. | source.md:41 | Task 6 |
| INF-012 | A new job with the guard on and a template without a close marker after `{target_content}` is refused before any model is called. | source.md:42 | Task 4 |
| INF-013 | Each is written first and must fail for the stated reason before the change. | source.md:46 | Task 4 |
| INF-014 | No test calls a model. | source.md:46 | Task 3 |
| INF-015 | For each bundled lens, built from `_build_spec_from_lens`: the prompt with the hostile target, compared with the prompt for a harmless target, holds no exact... | source.md:50 | Task 2 |
| INF-016 | No exact marker is left for `>>` in `>>>`, `====` in `=======`, `abcab` in `abcabcab`; a clean target and literal braces are unchanged; a custom close marker... | source.md:51 | Task 1 |
| INF-017 | `swarm run --transport stub` with the hostile target on the job-file, stdin and custom-prompt paths: the prompt handed to a patched `dispatch_wave1` is neutr... | source.md:52 | Task 2 |
| INF-018 | A resume sends the same neutralised prompt, also for custom markers; an old record still resumes; a bad restored marker stops the resume before `done.json` i... | source.md:53 | Task 6 |
| INF-019 | The new early check refuses a guarded job whose template has no close marker after the placeholder; the same job with the guard off is not checked. | source.md:54 | Task 4 |
| INF-020 | The new field survives saving and loading; the pinned field list at line 66 gains it. | source.md:55 | Task 5 |
| INF-021 | Stated limits, each shown by a test or a sentence in the pull request: a marker formed by custom template text joined with the start or end of the target; a ... | source.md:57 | Task 7 |
| INF-022 | `uv run pytest tests/swarm` and `make lint` pass before the single commit. | source.md:61 | Task 1 |
| INF-023 | The pull request shows that output and the passing output. | source.md:93 | Task 7 |
| INF-024 | A test that pins the faulty behaviour is changed in the same pull request, and the pull request names it with the reason. | source.md:96 | Task 7 |
| INF-025 | `contract_version` stays `"1.0"`. Resume never rewrites the manifest. | source.md:97 | Task 6 |
| INF-026 | No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded. | source.md:99 | no task matched |
| INF-027 | Do not call `wrap_target_with_delimiters`: every lens template already holds the marker pair, so it would add a second one. | source.md:114 | Task 2 |
| INF-028 | The guard runs even when `target.injection_guard.enabled` is false. | source.md:118 | Task 2 |
| INF-029 | Add one early check to the first checks, with its own rule name. | source.md:119 | Task 4 |
| INF-030 | Both joins, shown as stated limits: a marker formed by custom template text joined with the start of the target, and one formed with the end of the target. | source.md:139 | Task 7 |
| INF-031 | Apply the same test where resume restores `accepted_delimiters`, before the earlier marker file is removed. | source.md:117 | Task 6 |

Quotes longer than 160 characters are shortened here; the full text is in `artifacts/coverage-matrix.json`. The evidence check found all 31 quotes word for word in their cited lines; none was dropped.

## Deviations

None rendered: this is a pre-execution review (no completed work to classify). The findings table above is the full list.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 56` = 0.00

## Recommendations

### Recommendation R-001: Repair F1 in Task 2, acceptance criteria

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md
- **Change:** State that the marker-free and open-marker tests of the second test bullet already pass before the change and that the fail log says so.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F1)
- **Priority:** P0

### Recommendation R-002: Repair F9 in Task 3, acceptance criteria

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md
- **Change:** State that the default-pair and 2-character acceptance tests already pass before the change and that the fail log says so.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F9)
- **Priority:** P0

### Recommendation R-003: Repair F10 in Task 6, acceptance criteria

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md
- **Change:** State that the test of an old job record without the saved markers may already pass after Task 2 and that the fail log says so.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F10)
- **Priority:** P0

### Recommendation R-004: Repair F2 in Task 3, test list

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md
- **Change:** Add tests for a close marker ending in a line feed and one ending in a carriage return, on a new run and on resume.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F2)
- **Priority:** P1

### Recommendation R-005: Repair F3 in Task 5, pass command

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md
- **Change:** Add tests/swarm/test_preflight.py to the pass command, or fix the manifest test's file to one the command runs.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F3)
- **Priority:** P1

### Recommendation R-006: Repair F4 in Task 6, test setup

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md
- **Change:** Say the resume tests use a prompt-building transport kind with model calls isolated, not the stub transport.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F4)
- **Priority:** P1

### Recommendation R-007: Repair F6 in Task 6, pass command

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md
- **Change:** Add tests/swarm/test_inv_suite.py to the pass command.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F6)
- **Priority:** P1

### Recommendation R-008: Repair F8 in Task 6, test list

- **File:** .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md
- **Change:** List the resume refusal test for all three bad close-marker kinds, each leaving done.json unchanged.
- **Verifier:** the re-review of the repaired plan marks the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F8)
- **Priority:** P1

Notes F5, F7, F11 and F12 are recorded only and are not repaired.

## Process notes

- The reviewers were launched before the Tier 1 calibration (0.42) came back; the route did not depend on it.
- Reviewer 2 named itself claude-fable-5-2, but its transcript shows gpt-6.1-sol: recorded as a suspected identity mismatch.
- The scoring judge was started before the fault-finder reported; scoring runs whatever the probe finds.
- The automatic citation pre-check flagged one of reviewer 2's citations as a missing file; the evidence checker found the file and the lines present, and the merged finding no longer cites it.
- This audit log was written at the end of the run, not opened at its start.

## Findings block

```findings-v2
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "lens": "reflect-pre", "claim": "Task 2 says t2-fail.log shows its new tests failing, but the marker-free and open-marker tests pass on today's code, and no listed test calls neutralize_target_markers. Neither is marked as already passing, so the check cannot be met.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 56, "line_end": 56}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 60, "line_end": 60}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/source.md", "line_start": 93, "line_end": 93}]}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "lens": "reflect-pre", "claim": "Task 3 points to a schema 'pattern' but tests no close marker that ends in a line break. A pattern anchored with $ accepts a marker ending in a newline, so the listed tests can pass while the refusal fails. Add tests for a marker ending in a line feed and one ending in a carriage return, on a new run and on resume.", "refs": ["INF-006"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 71, "line_end": 75}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/source.md", "line_start": 117, "line_end": 117}]}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Task 5 lets the run_preflight manifest test go in test_preflight.py, but the t5-pass command does not run that file, so the named check can pass without ever running the new test.", "refs": ["INF-004"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 106, "line_end": 110}]}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Task 6 allows a patched dispatch_wave1 alone, but resume builds no prompt on the stub transport, so a test on that transport cannot compare prompts. The plan should say the resume tests use a prompt-building transport kind with model calls isolated (a patched transport factory, or fake proxy settings plus a patched dispatch).", "refs": ["INF-018"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 122, "line_end": 122}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/source.md", "line_start": 141, "line_end": 141}]}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Tasks 2 and 4 cover every bundled lens, and Task 2 takes names from the registry, which also holds an empty 'custom' placeholder: its prompt never holds the target and preflight would refuse it, so the plan should say to skip it.", "refs": ["INF-015"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 55, "line_end": 55}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 91, "line_end": 91}]}
{"id": "F6", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Task 6 says its listed files hold the test callers of resume_mode, but tests/swarm/test_inv_suite.py also calls it (line 194) and is missing from the t6-pass command. The full swarm gate would still run it.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 126, "line_end": 126}]}
{"id": "F7", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Task 4 gives line 1706 for run_preflight, but the function is defined at preflight.py line 1638; line 1706 is its first statement.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 87, "line_end": 87}]}
{"id": "F8", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "lens": "reflect-pre", "claim": "Task 6 names a resume refusal test for the 1-character close marker only. The source asks the refusal for all three bad kinds (too short, holding a zero-width space, holding a line break), each leaving done.json unchanged; the plan should list all three.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 122, "line_end": 122}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/source.md", "line_start": 41, "line_end": 41}]}
{"id": "F9", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "lens": "reflect-pre", "claim": "Task 3 lists tests that the default pair and a 2-character close marker are accepted. Both pass on today's schema (minLength 1), but the task excuses only the empty-string case, so the plan's failing-first rule cannot be met as written. Mark the two accepted cases as already passing.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 21, "line_end": 21}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 75, "line_end": 75}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 78, "line_end": 78}]}
{"id": "F10", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "lens": "reflect-pre", "claim": "Task 6 lists a test that a job record without accepted_delimiters still resumes and guards the default marker. After Task 2 it already passes, because resume rebuilds the default pair, but the task excuses only 'the default-marker resume test'. Name the old-record test as already passing too.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 21, "line_end": 21}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 122, "line_end": 122}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 125, "line_end": 125}]}
{"id": "F11", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "The review's coverage table omits source obligations (exact overlap rule, unchanged default output, helper purity, background runs, no loosening, document scope, parallel-work restriction). The plan already addresses all but the parallel-work restriction, which is a scheduling rule. Note for the plan; one advocate graded it medium for the review record.", "refs": [], "citations": [{"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/source.md", "line_start": 25, "line_end": 25}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/source.md", "line_start": 73, "line_end": 73}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/source.md", "line_start": 83, "line_end": 84}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/source.md", "line_start": 96, "line_end": 98}]}
{"id": "F12", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Task 6 lets the restored close marker be tested by a shared function. A job record edited to hold a number or null there could crash a hand-written check instead of stopping the resume cleanly; validating the restored pair against the job schema avoids this. Loader behaviour for non-text values was not checked.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-062023/TASK-WF-subIssue1810OfIs-20261225-062023.md", "line_start": 120, "line_end": 120}]}
```
