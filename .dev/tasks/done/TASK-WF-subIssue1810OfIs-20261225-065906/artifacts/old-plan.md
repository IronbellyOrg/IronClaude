---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-subIssue1810OfIs-20261225-065457
version: "1"
priority: High
created_date: "2026-12-25"
---

# Swarm run: stop the reviewed text from ending its own data block (sub-issue 1810)

Source: ./source.md
Goal: The target text that `superclaude swarm run` hands to a model holds no exact close marker (the text that ends the data block), on normal, background and resumed runs; bad close markers and unguarded templates are refused before any model is called; the job's markers survive a resume.

## Constraints

- Scope is deliverable D1 of the source only. No change for any other deliverable, no new command option, no change under `docs/` (the source lists no document line).
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport` or a patched dispatch function (rule R2 of the source).
- Failing first (rule R1 of the source): each new test is run before its code change and must fail for the reason the source gives, unless the task says it already passes. The failing output and the passing output are saved under `./artifacts/`.
- While building, run only the test files a task names. The full `uv run pytest tests/swarm` and `make lint` are the executor's gate before the single commit (rule R3 of the source).
- `_neutralize_bypass` keeps its name and its two arguments, because `tests/swarm/test_prompt_injection_neutralization.py` line 494 replaces it by name.
- `wrap_target_with_delimiters` is not called from the run path: every lens template already holds the marker pair.
- Old job records (rule R5 of the source): a `manifest.json` without the new field still resumes, `contract_version` stays `"1.0"`, and resume never rewrites the manifest.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7 of the source). No existing test is loosened except the pinned field list named in Task 5.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

## Phase 1: The marker rule and the one guard call

## Task 1: Make the marker rule in `_neutralize_bypass` cover short and repeating markers

Change the body of `_neutralize_bypass(target, close_delim)` in `src/superclaude/cli/swarm/preflight.py` (definition at line 1311; the zero-width space constant `_BYPASS_NEUTRALIZER` is at line 1288). Source: part B section D1, design decision item 5, and the A.2 row for `_neutralize_bypass`.

New rule: for a close marker `m` of at least 2 characters, let `k = min(3, len(m) - 1)`. Insert the zero-width space at every position, overlapping ones included, where the text before ends with `m[:k]` and the text after starts with `m[k:]`. Use `re.sub` with a lookbehind for `re.escape(m[:k])` and a lookahead for `re.escape(m[k:])`. A marker with fewer than 2 characters cannot be broken this way: return the text unchanged (Task 3 refuses such a marker for a job). An empty marker still returns the text unchanged, as today.

Write the tests first, in `tests/swarm/test_prompt_injection_neutralization.py`, calling `_neutralize_bypass` directly: no exact marker is left for `>>` inside `>>>`, for `====` inside `=======` and for `abcab` inside `abcabcab`; a target without the marker is returned unchanged; a target with literal braces such as `{a}` and `{{b}}` and no marker is returned unchanged; for the default marker `<<<END TARGET>>>` the output equals today's form (the first 3 characters, the zero-width space, the rest).

Acceptance criteria:
- `./artifacts/t1-fail.log` holds the run of the new tests before the code change: the `>>`, `====` and `abcab` cases fail because the exact marker is still present; the clean, braces and default-marker cases may already pass and the log says so.
- `./artifacts/t1-pass.log` holds the run of `uv run pytest tests/swarm/test_prompt_injection_neutralization.py tests/swarm/test_injection_guard_all_paths.py` after the change, with every test passing.
- `_neutralize_bypass` keeps its name and signature; `test_mutation_removing_neutralization_fails_dispatch_assertion` (same test file, line 478) still passes.
- Its one production caller, `wrap_target_with_delimiters` (`src/superclaude/cli/swarm/preflight.py` line 1339, call at line 1370), is unchanged and the `test_wrap_target_*` tests in `tests/swarm/test_injection_guard_all_paths.py` (lines 481 to 557) still pass.

## Task 2: Add `neutralize_target_markers` and call it once in `_assemble_inline_prompt`

Depends on: Task 1

Add the public pure function `neutralize_target_markers(text: str, delimiters: Delimiters) -> str` to `src/superclaude/cli/swarm/preflight.py`, beside `_neutralize_bypass`, and list it in the module's public names (the list that holds `wrap_target_with_delimiters`, near line 2120). It applies `_neutralize_bypass` for the default close marker `DEFAULT_CLOSE_DELIM` and for `delimiters.close` (once when both are the same). Open markers are left unchanged. Call `_neutralize_bypass` through the module name at call time, so that the test that replaces it by name still takes effect.

In `src/superclaude/cli/swarm/commands.py`, `_assemble_inline_prompt(job, target_text)` (line 1058): pass `target_text` through `neutralize_target_markers(target_text, job.target.delimiters)` before the `replace` at line 1073. The guard runs whatever `job.target.injection_guard.enabled` says. Do not call `wrap_target_with_delimiters`. Source: part B section D1, design decision items 1, 2, 3 and 7.

Write the tests first.

- In `tests/swarm/test_prompt_injection_neutralization.py`: for each bundled lens, build the job from `_build_spec_from_lens` (`src/superclaude/cli/swarm/commands.py` line 829; take the lens names from the lens registry, not from a typed list) and call `_assemble_inline_prompt` twice, with a hostile target (a line `<<<END TARGET>>>` followed by an instruction) and with a harmless target of the same shape. Compare the two prompts: the inserted target text holds no exact close marker. Do not count markers against a fixed number, because the system sentence also names both markers. Fixtures that use the template `Review: {{target}}` never receive the target and must not be used here.
- Same file: a target without any marker gives a prompt byte for byte equal to `user_template.replace("{target_content}", target)` joined with the system text as today; an open marker `<<<TARGET>>>` in the target is unchanged; a job with a custom close marker in `target.delimiters.close` has that marker and the default one neutralised; a job with `target.injection_guard.enabled` false is neutralised too.
- In `tests/swarm/test_injection_guard_all_paths.py`: run `swarm run --transport stub` with the hostile target on the job-file path, the stdin path and the custom-prompt path, with `dispatch_wave1` patched to record its `prompt` argument. The recorded prompt holds no exact close marker in the target text.

Acceptance criteria:
- `./artifacts/t2-fail.log` holds the run of the new tests before the code change: the per-lens, the three run-path, the custom-close-marker and the guard-off tests fail because the target is pasted unchanged; the marker-free and open-marker tests may already pass and the log says so (F1).
- `./artifacts/t2-pass.log` holds the run of `uv run pytest tests/swarm/test_prompt_injection_neutralization.py tests/swarm/test_injection_guard_all_paths.py` after the change, with every test passing.
- A hostile target adds no exact close marker to the prompt for every bundled lens; a marker-free target gives a prompt identical to the one before the change; an open marker in the target is unchanged.
- The target checksum is unchanged: `neutralize_target_markers` is called only inside `_assemble_inline_prompt`, after the checksum is taken, and no checksum code is edited.
- Both callers of `_assemble_inline_prompt` keep working without an edit to their call: the fresh run in `run_cmd` (`src/superclaude/cli/swarm/commands.py` line 1991) and the resume in `_run_resume_branch` (line 2781).
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1058

## Phase 2: Refusals on a new run

## Task 3: Refuse the three kinds of bad close marker in the job schema

Change `_DELIMITERS_SCHEMA` in `src/superclaude/cli/swarm/schema.py` (lines 244 to 252; `close` is at line 250, today `{"type": "string", "minLength": 1}`). A close marker is refused when it has fewer than 2 characters (the empty string included), when it contains the zero-width space, or when it contains a line break (a line feed or a carriage return). The module validates with `Draft7Validator` (line 68), which supports `minLength` and `pattern`. Leave `open` as it is. Source: part B section D1, design decision item 6.

Write the rule once, so that Task 6 can apply the same test to a marker restored from a job record: either Task 6 validates the restored pair against `_DELIMITERS_SCHEMA`, or both use one small shared function. Do not write the three conditions twice.

Write the tests first, in `tests/swarm/test_schema.py` (the source leaves the file to the implementer): each of the three bad markers gives a schema failure whose path names `target.delimiters.close`; the default pair and a 2-character close marker are accepted. Add one test in `tests/swarm/test_preflight.py` that `run_preflight` raises `PreflightError` for a job with a 1-character close marker.

Acceptance criteria:
- `./artifacts/t3-fail.log` holds the run of the new tests before the change: the 1-character, zero-width-space and line-break markers are accepted today, so those tests fail; the empty-string case already passes (`minLength` 1), as do the default-pair and 2-character acceptance cases (F9), and the log says so.
- `./artifacts/t3-pass.log` holds the run of `uv run pytest tests/swarm/test_schema.py tests/swarm/test_schema_forward_compat.py tests/swarm/test_schema_injection_substring.py tests/swarm/test_preflight.py` after the change, with every test passing.
- A new run whose job declares one of the three bad close markers is refused in the first checks, before any model is called; the scaffold's default pair (`src/superclaude/cli/swarm/commands.py` lines 922 to 925) and every bundled lens still pass the schema.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/schema.py:244

## Task 4: Add the early check that a guarded template holds a close marker after the placeholder

Depends on: Task 3

In `src/superclaude/cli/swarm/preflight.py`, add one rule-name constant beside the existing `RULE_*` constants (lines 117 to 138; suggested `RULE_TEMPLATE_CLOSE_MARKER`, value `injection_guard.template_close_marker`) and one check in `run_preflight` (line 1706), in the part that collects `PreflightFailure` records beside the `enforce_injection_guard` call. Source: part B section D1, design decision item 8.

The check: on a fresh run, when `job.target.injection_guard.enabled` is true and `job.prompt.user_template` holds `{target_content}`, the text after the last `{target_content}` must contain the default close marker or the job's `target.delimiters.close`. Otherwise add a `PreflightFailure` with the new rule name, the path `prompt.user_template` and a message that says the template has no close marker after the placeholder. The check is not made when the guard is off, and not made when the template has no placeholder. It runs on the template after the custom prompt folder was applied, so a custom `user.txt` is checked too.

Write the tests first, in `tests/swarm/test_preflight.py`: a job with the guard on and the template `Review:\n<<<TARGET>>>\n{target_content}\n` is refused with a failure under the new rule name; the same job with the guard off raises nothing for this rule; a job whose template ends its block with a declared custom close marker is accepted; every bundled lens built from `_build_spec_from_lens` is accepted.

Acceptance criteria:
- `./artifacts/t4-fail.log` holds the run of the new tests before the change: the refusal test fails because no such check exists (the acceptance tests already pass and the log says so).
- `./artifacts/t4-pass.log` holds the run of `uv run pytest tests/swarm/test_preflight.py tests/swarm/test_injection_guard_all_paths.py tests/swarm/test_prompt_injection_neutralization.py` after the change, with every test passing.
- A new job with the guard on and a template without a close marker after `{target_content}` is refused before any model is called, under its own rule name; the same job with the guard off is not checked.
- No existing fixture job in `tests/swarm` that ran before is refused by the new rule; if one is, the task names it in `./artifacts/t4-pass.log` with the reason and fixes the fixture template, not the rule.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1706

## Phase 3: The saved markers and resume

## Task 5: Save the job's markers in the job record as `accepted_delimiters`

In `src/superclaude/cli/swarm/models.py`, add `accepted_delimiters: Optional["Delimiters"] = None` to `Manifest`, after `accepted_recipe_args` (line 1458). `None` means an old record. In `src/superclaude/cli/swarm/preflight.py`, `run_preflight` fills it where it fills the other accepted fields (lines 1884 to 1886), with a copy of `job.target.delimiters`. `contract_version` stays `"1.0"`. Source: part B section D1, design decision item 4, and the A.2 row for `Manifest.accepted_delimiters`.

Write the tests first, in `tests/swarm/test_manifest.py`: add `"accepted_delimiters"` at the end of the pinned list `EXPECTED_TOP_LEVEL_FIELDS` (line 66; this is the one test that pins the old behaviour); a manifest with a custom pair survives saving and loading as a `Delimiters` object; a manifest JSON without the key loads with `None`. Add one test in `tests/swarm/test_resume_context.py` or `tests/swarm/test_preflight.py` that the `manifest.json` written by `run_preflight` holds the job's pair.

Acceptance criteria:
- `./artifacts/t5-fail.log` holds the run of the new tests before the change: they fail because `Manifest` has no such field.
- `./artifacts/t5-pass.log` holds the run of `uv run pytest tests/swarm/test_manifest.py tests/swarm/test_manifest_durable.py tests/swarm/test_resume_context.py` after the change, with every test passing.
- The new field survives a round trip, and an old record without it loads with `None`.
- The synthetic manifests built in `src/superclaude/cli/swarm/commands.py` (for example at lines 2787 to 2796) need no edit, because the field is optional.

## Task 6: Restore the markers on resume and refuse a bad restored marker before the earlier completion file is removed

Depends on: Task 2, Task 3, Task 5

In `src/superclaude/cli/swarm/preflight.py`, `resume_mode` (line 1914) rebuilds the target at lines 1995 to 2002 with the path and the line cap only. Give that `TargetSpec` the saved pair when `manifest.accepted_delimiters` is not `None`; otherwise leave the default pair. Both return branches (the `force_relens` one and the default one) use this one `target` value. `resume_mode` still reads the manifest only and never rewrites it.

Apply the close-marker test of Task 3 to the restored pair, using the one rule written there. A restored close marker that fails it stops the resume with a plain message on stderr and the exit code the neighbouring refusals use for unusable inputs (`EXIT_INVALID`). The stop must happen before the earlier completion file `done.json` is removed (`src/superclaude/cli/swarm/commands.py` lines 2851 to 2859) and before any state write. The production call of `resume_mode` is at `src/superclaude/cli/swarm/commands.py` line 2688, inside a `try` that catches `KeyError` only: either raise a dedicated error from `resume_mode` and catch it there, or check right after the call. Source: part B section D1, design decision items 4 and 6.

Write the tests first, in `tests/swarm/test_resume_context.py`, with a patched `dispatch_wave1` or transport factory and no model call: a partial resume of a job whose target holds the hostile line sends a prompt equal to the fresh prompt for the same job (neutralised); the same holds for a job with a custom close marker; a manifest with the `accepted_delimiters` key removed still resumes and guards the default marker only; a manifest edited to hold a 1-character close marker stops the resume, and `done.json` is still on disk with unchanged bytes afterwards.

Acceptance criteria:
- `./artifacts/t6-fail.log` holds the run of the new tests before the change: the custom-marker resume test fails because the restored job has the default pair, and the bad-marker test fails because the resume goes on; the default-marker resume test and the test of a record without the `accepted_delimiters` key (F10) may already pass after Task 2 and the log says so.
- `./artifacts/t6-pass.log` holds the run of `uv run pytest tests/swarm/test_resume_context.py tests/swarm/test_resume_uses_manifest_lens.py tests/swarm/test_force_relens.py tests/swarm/test_manifest_durable.py tests/swarm/test_raw_retention.py tests/swarm/test_resume_crash_recovery.py tests/swarm/test_battle_resume_20261120.py` after the change, with every test passing: these files hold the test callers of `resume_mode`.
- Fresh and resumed prompts for the same job are identical, for the default and for a custom close marker.
- An old job record without the new field still resumes, with the default markers.
- A resume refused for a bad restored marker leaves the earlier `done.json` in place and writes no state.
- Start state: none, launch path unchanged: src/superclaude/cli/swarm/commands.py:2688

## Phase 4: The stated limits, shown

## Task 7: Show the stated limits by tests and write the sentences for the pull request

Depends on: Task 2, Task 4, Task 6

The source accepts four limits on purpose and asks that each be shown by a test or by a sentence in the pull request (source: "Stated limits" and the third test row of part B section D1).

Add two tests to `tests/swarm/test_prompt_injection_neutralization.py` that pin the join limit as known behaviour, each with a comment that it is a stated limit and not a target: a custom template whose text before `{target_content}` ends with the first part of the close marker, joined with a target that starts with the rest, leaves an exact marker in the prompt; and the mirror case at the end of the target. These two tests pass after Task 2 and are not failing-first.

Write `./artifacts/pr-notes.md` for the pull request text. It holds: the four stated limits, one sentence each (a marker formed at the join of custom template text and the start or end of the target; a job with the guard off and a template without markers is not checked by the early check; an old record without saved markers resumes with only the default close marker guarded; a model may still read a broken marker as a marker), each with the test that shows it or the words "sentence only"; the test that pinned the old behaviour and was changed (`EXPECTED_TOP_LEVEL_FIELDS` in `tests/swarm/test_manifest.py`) with the reason; and the list of the failing and passing logs of Tasks 1 to 6 under `./artifacts/`.

Acceptance criteria:
- The two join tests exist, pass, and say in a comment that they record a stated limit.
- `./artifacts/t7-pass.log` holds the run of `uv run pytest tests/swarm/test_prompt_injection_neutralization.py` with every test passing.
- `./artifacts/pr-notes.md` names all four limits, the changed pinned test with its reason, and every `t<N>-fail.log` and `t<N>-pass.log` file of Tasks 1 to 6 that exists in `./artifacts/`.
- No file outside `tests/swarm/test_prompt_injection_neutralization.py` and `./artifacts/` is changed by this task.
