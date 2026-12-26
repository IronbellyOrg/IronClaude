# Proof that each new check of Task 6 can fail (FR-2.7, FR-2.8, FR-2.9)

The four new checks are the functions `check_codegraph_two_conditions`, `check_codegraph_fallback`, `check_no_index_is_built` and `check_codegraph_tool_lists` in `tests/commands/test_auggie_review_engine.py`. Each takes the text of `SKILL.md` and of the agent file. The script below calls each one on the real text, then on copies altered in memory. Nothing altered is written to a file, and nothing under `src/` is changed by it.

Run with `uv run python <script>` from the repository root. It ended with exit 0, which means every altered copy made its check fail.

## Output

```text
PASS on the real text: check_codegraph_two_conditions
PASS on the real text: check_codegraph_fallback
PASS on the real text: check_no_index_is_built
PASS on the real text: check_codegraph_tool_lists
FAILS as expected: two conditions: Wave 1 sentence removed from SKILL -> AssertionError: 
FAILS as expected: two conditions: Wave 3 condition removed from SKILL -> AssertionError: 
FAILS as expected: two conditions: condition removed from the agent rule -> AssertionError: 
FAILS as expected: fallback: floor sentence removed from SKILL -> AssertionError: 
FAILS as expected: fallback: no-callers sentence removed from SKILL -> AssertionError: 
FAILS as expected: fallback: 'not used' header form removed from SKILL -> AssertionError: **Codegraph**: not used (<token or reason>)
FAILS as expected: fallback: 'used' header form removed from SKILL -> AssertionError: **Codegraph**: used, index fresh at <checked_at>
FAILS as expected: fallback: fallback words removed from the agent rule -> AssertionError: 
FAILS as expected: no index: 'codegraph init' inserted into SKILL -> AssertionError: SKILL holds 'codegraph init'
FAILS as expected: no index: 'codegraph init' inserted into the agent -> AssertionError: AGENT holds 'codegraph init'
FAILS as expected: tool lists: codegraph_impact inserted into the agent tools line -> AssertionError: 
FAILS as expected: tool lists: codegraph_impact inserted into the skill allowed-tools line -> AssertionError: 
FAILS as expected: tool lists: codegraph_files inserted into the skill allowed-tools line -> AssertionError: 
cases: 13, did not fail: 0
```

## What the cases show

- A check for a required sentence fails when that sentence is removed: cases 1 to 8 (the two conditions in Wave 1, in Wave 3 and in the agent rule; the two fallback sentences; the two `**Codegraph**` header forms; the fallback words of the agent rule).
- The check that no index is built fails when the words `codegraph init` are inserted: cases 9 and 10.
- The tool-list check fails when `codegraph_impact` (or `codegraph_files`) is inserted into the line it reads: cases 11 to 13.

## Other results of this task

- `make sync-dev`, then `make verify-sync`: "All components in sync.", exit 0.
- The test files the task names (`tests/commands/test_auggie_review_engine.py`, `tests/agents`, `tests/skills/test_worker_contract.py`, `tests/pr_submit/test_static_grep.py`, `tests/commands/test_impact_command.py`): 2263 passed, 2 skipped. After one line of the test file was re-wrapped for the formatter, `tests/commands/test_auggie_review_engine.py` alone was run again: 79 passed.
- `make lint`: "All checks passed!", exit 0.
- `git diff --stat` lists exactly `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` (1 line changed) and `tests/commands/test_auggie_review_engine.py` (96 lines added).

## The script

```python
"""Proof that each new check of Task 6 can fail. Alters copies of the two texts in memory only."""

import sys

sys.path.insert(0, "/home/coder/workspaces/worktrees/IronClaude/issue-1793/tests/commands")
import test_auggie_review_engine as t  # noqa: E402

S, A = t.SKILL, t.AGENT


def cut(text, piece):
    assert piece in text, piece
    return text.replace(piece, "")


def tool_line(text, start, extra):
    line = next(ln for ln in text.splitlines() if ln.startswith(start))
    return text.replace(line, line + extra, 1)


CASES = [
    ("two conditions: Wave 1 sentence removed from SKILL", t.check_codegraph_two_conditions,
     cut(S, "; codegraph also needs `index_state: fresh`"), A),
    ("two conditions: Wave 3 condition removed from SKILL", t.check_codegraph_two_conditions,
     cut(S, "only when `index_state: fresh` and `checkout_is_reviewed` is `yes`; "), A),
    ("two conditions: condition removed from the agent rule", t.check_codegraph_two_conditions,
     S, cut(A, " and `checkout_is_reviewed: yes`")),
    ("fallback: floor sentence removed from SKILL", t.check_codegraph_fallback, cut(S, t.FLOOR_SENTENCE), A),
    ("fallback: no-callers sentence removed from SKILL", t.check_codegraph_fallback, cut(S, t.NO_CALLERS_SENTENCE), A),
    ("fallback: 'not used' header form removed from SKILL", t.check_codegraph_fallback,
     cut(S, "**Codegraph**: not used (<token or reason>)"), A),
    ("fallback: 'used' header form removed from SKILL", t.check_codegraph_fallback,
     cut(S, "**Codegraph**: used, index fresh at <checked_at>"), A),
    ("fallback: fallback words removed from the agent rule", t.check_codegraph_fallback,
     S, cut(A, ", and fall back to Grep and Read when codegraph is not usable or returns nothing")),
    ("no index: 'codegraph init' inserted into SKILL", t.check_no_index_is_built, S + "\nRun codegraph init first.\n", A),
    ("no index: 'codegraph init' inserted into the agent", t.check_no_index_is_built, S, A + "\nRun codegraph init first.\n"),
    ("tool lists: codegraph_impact inserted into the agent tools line", t.check_codegraph_tool_lists,
     S, tool_line(A, "tools:", ", mcp__codegraph__codegraph_impact")),
    ("tool lists: codegraph_impact inserted into the skill allowed-tools line", t.check_codegraph_tool_lists,
     tool_line(S, "allowed-tools:", ", mcp__codegraph__codegraph_impact"), A),
    ("tool lists: codegraph_files inserted into the skill allowed-tools line", t.check_codegraph_tool_lists,
     tool_line(S, "allowed-tools:", ", mcp__codegraph__codegraph_files"), A),
]

bad = 0
for check in (t.check_codegraph_two_conditions, t.check_codegraph_fallback,
              t.check_no_index_is_built, t.check_codegraph_tool_lists):
    check(S, A)
    print(f"PASS on the real text: {check.__name__}")
for label, check, skill, agent in CASES:
    try:
        check(skill, agent)
    except AssertionError as e:
        print(f"FAILS as expected: {label} -> AssertionError: {str(e)[:110]}")
    else:
        bad += 1
        print(f"DID NOT FAIL: {label}")
print(f"cases: {len(CASES)}, did not fail: {bad}")
sys.exit(1 if bad else 0)
```
