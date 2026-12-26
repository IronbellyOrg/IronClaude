bcd4a77b739ca0da1ccd2fc635309abc8f4d0c29
Review one task for spec compliance.

Task brief: 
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

AC ids (in source order):
T7.AC1: The two join tests exist, pass, and say in a comment that they record a stated limit.
T7.AC2: `./artifacts/t7-pass.log` holds the run of `uv run pytest tests/swarm/test_prompt_injection_neutralization.py` with every test passing.
T7.AC3: `./artifacts/pr-notes.md` names all four limits, the changed pinned test with its reason, and every `t<N>-fail.log` and `t<N>-pass.log` file of Tasks 1 to 6 that exists in `./artifacts/`.
T7.AC4: No file outside `tests/swarm/test_prompt_injection_neutralization.py` and `./artifacts/` is changed by this task.

Global constraints: 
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


Start sha: bcd4a77b739ca0da1ccd2fc635309abc8f4d0c29
Diff against the start snapshot: 
diff --git a/tests/swarm/test_prompt_injection_neutralization.py b/tests/swarm/test_prompt_injection_neutralization.py
index c4d733c9d..ca3f05969 100644
--- a/tests/swarm/test_prompt_injection_neutralization.py
+++ b/tests/swarm/test_prompt_injection_neutralization.py
@@ -774,3 +774,31 @@ def test_assembled_prompt_uses_neutralize_bypass_by_module_name(
     assert _assemble_inline_prompt(job, hostile).count(
         DEFAULT_CLOSE_DELIM
     ) > _assemble_inline_prompt(job, _harmless_twin(hostile)).count(DEFAULT_CLOSE_DELIM)
+
+
+# Stated limit, not a target (issue 1810): the guard looks at the target text
+# alone, so a close marker formed at the join of custom template text and the
+# target is not broken. These two tests record that known behaviour.
+
+
+def test_stated_limit_marker_formed_at_start_join_survives() -> None:
+    # Stated limit, not a target: the template ends with the first part of
+    # the close marker and the target starts with the rest.
+    job = _lens_job()
+    job.prompt.user_template = (
+        f"Review:\n<<<END {{target_content}}\n{DEFAULT_CLOSE_DELIM}"
+    )
+    prompt = _assemble_inline_prompt(job, f"TARGET>>>\n{INSTRUCTION_PAYLOAD}\n")
+    assert f"{DEFAULT_CLOSE_DELIM}\n{INSTRUCTION_PAYLOAD}" in prompt
+
+
+def test_stated_limit_marker_formed_at_end_join_survives() -> None:
+    # Stated limit, not a target: the mirror case, the target ends with the
+    # first part of the close marker and the template goes on with the rest.
+    job = _lens_job()
+    job.prompt.user_template = (
+        f"Review:\n{DEFAULT_OPEN_DELIM}\n{{target_content}}TARGET>>>\n"
+        f"{INSTRUCTION_PAYLOAD}\n{DEFAULT_CLOSE_DELIM}"
+    )
+    prompt = _assemble_inline_prompt(job, "code\n<<<END ")
+    assert f"code\n{DEFAULT_CLOSE_DELIM}\n{INSTRUCTION_PAYLOAD}" in prompt

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/pr-notes.md ---
# Notes for the pull request (sub-issue 1810)

## Stated limits

These four limits are accepted on purpose. Each is shown by a test or stated here only.

1. A close marker formed at the join of custom template text and the start or end of the target is not broken, because the guard looks at the target text alone. Shown by `tests/swarm/test_prompt_injection_neutralization.py::test_stated_limit_marker_formed_at_start_join_survives` and `tests/swarm/test_prompt_injection_neutralization.py::test_stated_limit_marker_formed_at_end_join_survives`.
2. A job with the guard off and a template without markers is not checked by the early template check. Shown by `tests/swarm/test_preflight.py::test_template_close_marker_not_checked_when_guard_is_off`.
3. An old job record without saved markers resumes with only the default close marker guarded. Shown by `tests/swarm/test_resume_context.py::test_resume_of_record_without_saved_markers_guards_default_only`.
4. A model may still read a broken marker as a marker. Sentence only.

## Tests that pinned the old behaviour and were changed

- `EXPECTED_TOP_LEVEL_FIELDS` in `tests/swarm/test_manifest.py`: the name `accepted_delimiters` was added at the end, because the job record has one new optional field that holds the job's marker pair. No other name changed.
- The expected set of `test_public_surface` in `tests/swarm/test_preflight.py`: the names `neutralize_target_markers`, `RULE_TEMPLATE_CLOSE_MARKER` and `ResumeDelimitersError` were added, because the module lists three new public names. This makes the test stricter; nothing was removed.

## Failing and passing logs of Tasks 1 to 6

All under `./artifacts/` of this package.

- `t1-fail.log`, `t1-pass.log`
- `t2-fail.log`, `t2-pass.log`
- `t3-fail.log`, `t3-pass.log`
- `t4-fail.log`, `t4-pass.log`
- `t5-fail.log`, `t5-pass.log`
- `t6-fail.log`, `t6-pass.log`

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t7-pass.log ---
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 30 items

tests/swarm/test_prompt_injection_neutralization.py .................... [ 66%]
..........                                                               [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================== 30 passed, 1 warning in 0.60s =========================

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:05:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. This task changes no production symbol: it adds two tests and one notes file, so there are no dependents outside the diff.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
