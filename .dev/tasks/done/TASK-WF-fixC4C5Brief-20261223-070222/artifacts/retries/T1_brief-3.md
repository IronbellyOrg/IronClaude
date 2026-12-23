pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 1: Settle a Bash ask only on a real answer

Acceptance criteria:
- After the background notice (also when the question text mentions `--wait`, R2:F8) or either receipt the ask is still listed; after a later real reply, plain or JSON, it is gone, also beside a give-up notice; after the give-up notice or either other notice alone (R2:F5) it is still listed (F1). Each new test fails on the unchanged code, except a check of behaviour that stays as today; a reply test first asserts the ask is still listed (R1:F10); that output is saved in `./artifacts/t1-before.log`.
- An `--all` or `--peek` check result and a reply that comes before the ask do not settle it. With two open asks one reply settles the later one only, also when it arrives twice; a refused later ask leaves it to the earlier one (R2:F4).
- A `--wait` ask with a background notice, and a plain answer as the command's own result, settle it as today.
- A reply that mentions a timeout settles the ask.
- `_settled_by` returns the reply record's uuid for a dispatch ask answered by a later reply, checked by a test in `tests/asks/test_decision_cursor.py`.
- `tests/sweep`, `tests/asks` and `tests/paid` pass unchanged apart from the added tests; `detect_asks` callers in `src/superclaude/cli/sweep/probes.py` and `src/superclaude/cli/asks/decision_ingest.py` keep their signatures.

Steps:
Start from the reverted tree (the task's start). Rebuild attempt 2 (`attempt-2.diff`), with its tests, and change it as follows.

First, `_bash_answers` and its descriptions in `src/superclaude/cli/sweep/asks.py`: replace the set `checks` with `checks: dict[str, bool] = {}`; for every `orchestration check` command store `checks[tid] = not _OLD_MESSAGES.search(command)`, so `--all` and `--peek` checks are recorded but may not answer. Replace `used` with `can_answer: dict[str, set[str]] = {}`, commented "reply id -> asks waiting when it was first seen".

Second, in the result branch, before the `if tid in asked:` block, register replies printed above the ask's own receipt:

```python
sent = _SENT.search(text)
if tid in asked and tid in checks and sent:
    # printed above the receipt: read before this question went out
    for mid in _reply_ids(text[: sent.start()]):
        can_answer.setdefault(mid, set(waiting))
```

Use `sent` in the existing block in place of its two `_SENT.search(text)` calls.

Third, replace the reply loop with this; the `setdefault` runs for every check result, before any test of whether a question is open:

```python
if tid in checks:
    for mid in _reply_ids(text):
        open_asks = can_answer.setdefault(mid, set(waiting)) - answered.keys()
        if checks[tid] and not b.get("is_error") and open_asks:
            can_answer[mid] = set()  # one reply answers once
            answered[max(open_asks, key=asked.__getitem__)] = record["uuid"]
```

A reply peeked at after the question must still answer it when an ordinary check delivers it.

Fourth, update the `_bash_answers` docstring and the module's opening description: a reply counts only for questions already out when it was first seen, and it answers once; a failure does not answer, and a failed ask never gets a reply. Update the `settled_by` description in `decision_ingest.py`.

Fifth, tests in `tests/sweep/test_asks.py`: seen before the ask (first command an ordinary, `--peek` and `--all` check, then the sent ask, then an ordinary check of the same reply: still listed; a further check holding that reply plus a new reply `msg_3`: gone); seen between two asks (sent `toolu_1`, `--peek` check, sent `toolu_2`: both listed; then an ordinary check of the same reply leaves `toolu_2`); one command doing both (`check && ask` with reply then receipt stays listed; `ask && check` with the receipt alone stays listed, and is gone with receipt then reply).

Sixth, run the new tests on the start tree before the source change into `t1-before.log`; after it run `uv run pytest tests/sweep tests/asks tests/paid -q -p no:cacheprovider` into `t1-after.log` and `uv run ruff check src/superclaude/cli`.

Limits to report, not to fix here: "first seen" covers only the records passed in; an `ask --wait` whose own result is Orca's give-up text still settles the ask; an ask and a check chained in one command, both with `--json`, stay open.

differs-by: Which questions a reply may answer is fixed when its id is first seen in any check result (`--all`, `--peek` and failed ones included), not worked out from the questions open when an ordinary check shows it.
