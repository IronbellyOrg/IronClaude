review: 3 of 4

# Re-review of the revised plan for issue 1717 (stop choosing GLM automatically)

F1 is resolved, but its fix creates one new blocking problem. If the constant is imported at the top of the file, the usual way, the whole `superclaude` command line stops loading on a system without `fcntl` (Python's Unix-only file-locking module). An existing test checks for exactly that. The repair is one phrase in Task 4.

## Step 1: evidence block

**BEFORE (baseline)**

```
< slug: TASK-WF-issueSummaryR2-20261224-192903
< Eval runs can reach GLM through `haiku`. In `src/superclaude/cli/eval/claude_process.py`, set `ANTHROPIC_DEFAULT_HAIKU_MODEL` to `claude-haiku-5-5` in both `ClaudeProcessAdapter._build_process` and `ClaudeProcessAdapter.build_env`, over the value inherited from the workspace, as `tests/paid/harness.py` line 223 does; a value passed in `extra_env` still wins. The three suites that launch `haiku` are `adversarial_merge_consistency.yaml`, `model_capability_matrix.yaml` and `frontier_vs_cheap_combo.yaml` in `src/superclaude/cli/eval/suites/`. Today `superclaude eval run` starts no child process (`_resolve_executor_factory` in `src/superclaude/cli/eval/commands.py` returns `_NullLifecycleExecutor`), so the pin protects the launch path for when it is wired (C3).
```

**AFTER (candidate)**

```
> slug: TASK-WF-issueSummaryR2-20261224-193538
> Eval runs can reach GLM through `haiku`. In `src/superclaude/cli/eval/claude_process.py`, set `ANTHROPIC_DEFAULT_HAIKU_MODEL` to `case_audit.READER_MODEL` (`claude-haiku-5-5`, so no new model literal; F1) in both `ClaudeProcessAdapter._build_process` and `ClaudeProcessAdapter.build_env`, over the value inherited from the workspace; a value passed in `extra_env` still wins. The three suites that launch `haiku` are `adversarial_merge_consistency.yaml`, `model_capability_matrix.yaml` and `frontier_vs_cheap_combo.yaml` in `src/superclaude/cli/eval/suites/`. Today `superclaude eval run` starts no child process (`_resolve_executor_factory` in `src/superclaude/cli/eval/commands.py` returns `_NullLifecycleExecutor`), so the pin protects the launch path for when it is wired (C3).
```

I searched for the slug line and the changed part of the Task 4 line in each file. Each was found where expected, so the roles are not swapped.

## Prior finding

**F1 (a model name written directly in the code breaks the model-name test): resolved.**
- Task 4 now refers to `case_audit.READER_MODEL`, which holds `claude-haiku-5-5` (`case_audit.py:86`).
- `tests/skills/test_model_alias_policy.py:332-354` rejects only model names written as text, and `case_audit.py` is on its exception list (line 137). A reference to the constant does not trigger it.
- From reading the code, this change no longer makes that test fail.

## Finding

**F5. Blocking (Decision): importing the constant the usual way stops the command line loading without `fcntl`, and an existing test fails. origin=changed**

- **What the plan says:** use `case_audit.READER_MODEL` in `src/superclaude/cli/eval/claude_process.py`. It does not say where to import it. The usual place is the top of the file.
- **What happens then:**
  1. `src/superclaude/cli/main.py:568` loads the eval package for every command.
  2. The eval package loads `claude_process.py` (`src/superclaude/cli/eval/__init__.py:9`).
  3. That would load `case_audit.py`, which loads `runner_supervisor.py` (`case_audit.py:79`).
  4. `runner_supervisor.py:26` runs `import fcntl` at the top of the file.
- **Why this is new:** I traced today's startup imports through the review package and none reaches `fcntl`. Other files import it inside a function on purpose, for example `src/superclaude/cli/evidence/spool.py:289`: "the command line must import off Linux".
- **Check that fails:** `test_the_command_line_imports_without_the_linux_only_parts` (`tests/evidence/test_capture.py:357-365`). It blocks `fcntl`, imports `superclaude.cli.main` and requires success. It is part of the full suite that the plan requires before the commit (Constraints and Task 2).
- **When it would show:** none of the test commands named in the tasks runs `tests/evidence/`, so Task 4 would look finished and the failure would appear only at the end.
- **Affected action:** Task 4's edit to `claude_process.py`. Correcting the text changes the product: whether every `superclaude` command loads on a system without `fcntl`.
- **How sure the grade is:** an import inside a function also fits the text and passes. I still grade it blocking because the ordinary reading fails a check the plan states. If you treat the import position as the implementer's free choice, this is Medium.
- **Fix:** add to Task 4: "import it inside the function that uses it, not at the top of the file, because `case_audit` loads `fcntl`". Also add `tests/evidence/test_capture.py` to Task 4's test command.

## What I checked

- **No import cycle.** Nothing in the review package imports `superclaude.cli.eval`. Its only import of `superclaude.cli.main` is inside a function (`decide_arm.py:180`).
- **On Linux and macOS the eval package still imports,** even with the import at the top of the file.
- **Layer rules still hold.** `tests/review/decide/test_layers.py` and `test_case_audit.py` restrict only the Decide evaluation's core modules, not `claude_process.py`.
- **The ban on the `anthropic` library still holds.** I saw no import of it in the review modules that would be loaded.
- **Task 3 is not affected.** It uses the same constant in `decide_arm.py`, which already loads `runner_supervisor.py`.
- **Order of values is unchanged.** The value can still be set before `extra_env` is applied, so `extra_env` wins.

I had read-only tools, so I ran no tests and did not recompute the file hash. F5 comes from following the imports, not from seeing the test fail. I did not recheck the previous round's Medium finding or its notes.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"id": "F5", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "set `ANTHROPIC_DEFAULT_HAIKU_MODEL` to `case_audit.READER_MODEL` (`claude-haiku-5-5`, so no new model literal; F1)", "anchor2": "the full suite runs once, before the commit", "refs": ["C3", "Task 4", "Constraints"], "claim": "origin=changed; Decision: importing case_audit at the top of claude_process.py loads runner_supervisor.py and its top-level fcntl import on every CLI start, so the command line no longer imports without fcntl and test_the_command_line_imports_without_the_linux_only_parts fails in the required full suite."}
```

verdict: FAIL
