96e03b9b40de0c7ddd8a5bc5acbb8c390d9da7cb
family: uncaught-path-error
defect form: a `.resolve()` call on a path built from a value the caller or the result file supplies, outside any try block, so a NUL character or a link loop raises and the command prints a traceback instead of one closed word.
command: grep -n -F -e '.resolve()' src/superclaude/cli/coordinator.py tests/cli/test_coordinator_plan_check.py
before:
src/superclaude/cli/coordinator.py:45:    return Path(line).resolve()
src/superclaude/cli/coordinator.py:52:    return (folder / value).resolve().parent == folder
src/superclaude/cli/coordinator.py:60:    plan_file = Path(plan).resolve()
src/superclaude/cli/coordinator.py:76:    result = Path(review).resolve()
coupled sites: line 52 is the flagged site (value from the result file). Lines 60 and 76 resolve the `--plan` and `--review` arguments (same form, value from the caller). Line 45 resolves a path git itself printed for an existing folder and is left as it is.
note: this entry was written after the fix edits, from the search output taken before them.
after:
src/superclaude/cli/coordinator.py:47:    return Path(line).resolve()
src/superclaude/cli/coordinator.py:55:        return (folder / value).resolve().parent == folder
src/superclaude/cli/coordinator.py:66:        plan_file = Path(plan).resolve()
src/superclaude/cli/coordinator.py:82:        result = Path(review).resolve()
after (meaning): lines 55, 66 and 82 are now inside `try` blocks that catch OSError, ValueError and RuntimeError and return a closed word; line 47 is unchanged.
