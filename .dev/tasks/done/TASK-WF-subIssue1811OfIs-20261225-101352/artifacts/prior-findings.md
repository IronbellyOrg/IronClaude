review: 2 of 4

## Evidence block

The `diff -w` output is the one the team lead supplied. I read both files and confirmed that all six quoted lines are there, at lines 6, 61 and 104 of each.

**BEFORE (baseline)**

```
< slug: TASK-WF-subIssue1811OfIs-20261225-092918
< Write the test first, in `tests/swarm/test_auto_inject_guard.py`, with the tmux functions patched as in Task 1: a job file with `lens` `custom` and an absolute `custom_prompt_dir` built with `_write_three_files` (line 63; the job dict as in the custom prompt case of `_recorded_run_prompt`, `tests/swarm/test_injection_guard_all_paths.py` lines 640 to 652), started with `--detached --auto-inject-guard --output <dir>`. The recorded argument list holds `--auto-inject-guard` exactly once, at the place just before the last argument, `argv[5:7]` is still the output argument and `argv[-1]` is the staged file. The same start without the option gives an argument list without the flag. The staged job file holds no key named `auto_inject_guard`.
< - A job with `transport.kind` `openai_compat` and none of the variables `T2ProxyUrl`, `T2ProxyKey` and `T2Model01` to `T2Model09` set (removed with `monkeypatch.delenv`): exit 1, not launched, file list unchanged, and no `return-contract.yaml` anywhere under `tmp_path`.
```

**AFTER (candidate)**

```
> slug: TASK-WF-subIssue1811OfIs-20261225-100805
> Write the test first, in `tests/swarm/test_auto_inject_guard.py`, with the tmux functions patched as in Task 1: a job file with `lens` `custom` and an absolute `custom_prompt_dir` built with `_write_three_files` (line 63; the job dict as in the custom prompt case of `_recorded_run_prompt`, `tests/swarm/test_injection_guard_all_paths.py` lines 640 to 652; give it a `job_id` without a dot, F3), started with `--detached --auto-inject-guard --output <dir>`. The recorded argument list holds `--auto-inject-guard` exactly once, at the place just before the last argument, `argv[5:7]` is still the output argument and `argv[-1]` is the staged file. The same start without the option, with a `system.txt` that holds the guard sentence (F4), gives an argument list without the flag. The staged job file holds no key named `auto_inject_guard`.
> - A job with `transport.kind` `openai_compat` and an empty `workers.models` list: exit 1, rule `inv007.env_missing` is printed, not launched, file list unchanged, and no `return-contract.yaml` anywhere under `tmp_path`. Missing server settings (the `T2*` variables) are still caught only by the background job (F1).
```

The slug line changed only because the package has a new id.

## Prior blocking findings

**F1 (a test expected the parent to refuse a job with no server settings, which its checks never read): resolved.**
- Candidate line 104 now uses an empty model list. The schema accepts an empty list (`schema.py:222-225`), and the first checks refuse it under `inv007.env_missing` (`preflight.py:1851-1853`, `956-970`). The refusal prints that rule name (`commands.py:1414-1418`) and exits with code 1 (`commands.py:221`).
- No result file is written, because the checked copy has an empty output folder (candidate line 97, `preflight.py:1069-1073`).
- Leaving missing server settings to the background job matches the design: `.dev/issues/1765/design-spec.md:187` limits the parent to the schema check and first checks, and line 317 handles missing settings in a later deliverable.

**F3 (the copied job id has a dot, which a background run refuses): resolved.**
- Candidate line 61 now requires an id without a dot. The copied id is `job-T02.07` (`test_injection_guard_all_paths.py:83`), and the dot is what gets it refused (`tmux.py:117-120`, `commands.py:1302-1309`).
- The prompt folder test at candidate line 79 reuses this job, so it gets the fix too.

**F4 (the start without `--auto-inject-guard` would be refused because `system.txt` lacks the guard sentence): resolved.**
- Candidate line 61 now gives that start a `system.txt` with the sentence, which passes the reader's check (`preflight.py:1635-1639`). The test helper lets the caller set that text (`test_auto_inject_guard.py:63-69`).
- Review 1 left open whether the default `user.txt` would be refused. It would not: the close-marker check applies only to a template holding `{target_content}` (`preflight.py:1788`), and the default is `Review: {{target}}`.

## New findings

None. The changed lines agree with the rest of Task 4: line 109 still correctly says the three refused cases fail before the change because the parent exits 0 and launches.

## Follow-up candidates

These two Medium findings come from review 1 (origin=unchanged). The diff shows their lines were not edited. I did not recheck them, and they do not affect the verdict.
- **F5:** the test that a passing custom-prompt job is staged unchanged (candidate line 105) does not require the folder's text to differ from the job file's prompt fields, so it could pass without the deep copy.
- **F7:** the pull request notes file (candidate line 129) does not point to the saved failing and passing test logs.

## Coverage

**Covered:** the three changed lines, the three prior blockers, and the code those lines rely on in `commands.py`, `preflight.py`, `schema.py`, `tmux.py` and the two test files.

**Not covered:**
- I ran no commands or tests and did not recompute the file hashes.
- No existing test I read proves that the custom-prompt replay at candidate line 79 exits 0. The existing custom-prompt case only asserts that dispatch was reached (`test_injection_guard_all_paths.py:673`). I found no check in the code that would refuse it.
- Unchanged lines that the changes do not depend on were not reviewed again.

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"prior": "F4", "status": "resolved"}
```
