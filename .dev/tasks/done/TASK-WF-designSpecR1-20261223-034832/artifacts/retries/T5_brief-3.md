pick: advice-3-a.md; runner-up: advice-3-b.md; reason: 2 vs 1 review findings cited
## Task 5: Add the per-kind summarizers
Acceptance criteria:
- `tests/evidence/test_summarize_pytest.py`, `test_summarize_lint.py`, `test_summarize_command.py`, `test_summarize_diff.py` and `test_summarize_prompt.py` generate fixtures at test time (for example a 10,000-line verbose pytest log with two failures) and assert the cap, verbatim `@@ raw` ranges, the result line, determinism, and that the header SHA-256 equals the spool bytes.
- A CRLF line has its CR dropped and a lone CR becomes the two characters `\r`, shown by one test case for each input; the summary ends with exactly one line feed.
- A saved prompt with an elided diff slot keeps every template line outside the slots unchanged.
- Tests over generated fixtures show an exit-zero run with failing output is not `pass`, unrecognized output is not `pass`, and an incomplete or interrupted diagnostic is rejected as launch-success evidence.
- `tests/evidence/test_summarize_review.py` and `tests/evidence/test_summarize_transcript.py` generate one fixture each: the review report stays whole within the cap with its verdict and every `path:line` finding, and the transcript summary keeps the first and last 30 lines, every `error`, `FAIL` or `refused` line and the result line.
- The summarizers stream their input: a generated 50 MB raw log is summarized with at most 64 MiB of memory, the measured peak is recorded in `./artifacts/`, and a runner that exceeds the bound stops the task with a report instead of loosening it.
- A new kind is added by one function and one registry row with no change to any other module, shown by a test that registers a fake kind.
Steps:
1. Restore the nine files with `git show 340f9a1e24605659b6888101df645d512fa907a7:<path>`: `src/superclaude/cli/evidence/summarize.py`, `tests/evidence/conftest.py`, and `tests/evidence/test_summarize_{command,diff,lint,never_pass,prompt,pytest,review,transcript}.py`. Change them as below.

2. In `summarize.py`, merge `_FAILING_LINE` and `_FAILING_WORD` into one `_FAILING`. It also gains `Errors: 3`, `failed=1`, `a.c:3:5: error: x`, `Fatal error:` and dotted exception names:
```python
_FAILING = re.compile(
    rb"\s*(?:\xe2\x9d\x8c|(?:FAIL(?:ED|URE)?|BATCH_FAIL|ERROR|INTERNALERROR)\b|"
    rb"[\w.]*(?:Error|Exception):|(?i:(?:fatal |internal )?error|fatal|panic):|"
    rb"(?i:failed to )|Traceback \(most recent call last\)|"
    rb"make(?:\[\d+\])?: \*\*\*|Segmentation fault|npm ERR!)|"
    rb".*(?:\b[1-9]\d* (?:failed|failures?|errors?)\b|"
    rb"(?i:\b(?:failed|failures?|errors?)\s*[:=]\s*[1-9])|"
    rb"(?i::\s(?:fatal )?error: )|\bcommand not found\b|"
    rb"\b(?:FAIL|FAILED|FAILURE|ERROR)\b|"
    rb"(?i:\b(?:build|compilation|tests?|checks?|command|job) failed\b))"
)
```

3. Add the shared reader. `unread` starts True, so a kind that stops reading early cannot pass either:
```python
@dataclass
class _Seen:
    failing: bool = False
    unread: bool = True  # until the last byte was read

def _read(path, quoted, seen):
    skipped = False
    for number, chunk, starts in _chunks(path):
        if not starts:
            skipped = True  # the rest of an over-long line is not examined
        elif not seen.failing:
            line = _ANSI.sub(b"", chunk).removesuffix(b"\n")
            if quoted:
                line = quoted.sub(b"", line)
            seen.failing = any(map(_FAILING.match, line.split(b"\r")))
        yield number, chunk, starts
    seen.unread = skipped
```
   - `summarize` creates `seen = _Seen()`, calls `row.pick(_read(raw, row.quoted, seen))`, and passes `seen` to `_result`.
   - In `_result`, use `if pick.failing or seen.failing or exit_code` for `fail`, and `recognized and pick.passed and not seen.unread` for `pass`.
   - Delete `Pick.unread` and the `pick` parameter of `_lines`. `_lines` just skips continuation chunks.

4. Add `quoted: re.Pattern[bytes] | None = None` to `Kind`: text the kind repeats rather than reports. The default None checks every line. Set these rows:
   - pytest: the existing `_PY_PASSED_ID`.
   - lint: the existing `_LINT_FIXED`.
   - command: none.
   - diff: `rb"(?s)^(?:[+\- ].*|(?:diff |@@|index |Binary files |rename |copy )[^\r]*)"`.
   - prompt: `rb"(?s).+"`.
   - review: `rb"^[\s*-]*F\d+\.\d+\b[^\r]*"` (finding lines; `_BLOCKING` in `_review` still catches blocking ones).
   - transcript: `rb"^\s*\{[^\r]*"` (JSON events, but not text after a real carriage return).

5. Change the `Pick.passed` default to False.
   - `_command`, `_diff`, `_review` and `_transcript` start with `Pick(passed=True)`, because their `recognized` value or exit zero carries the success. `_pytest` and `_lint` keep setting it from their success line.
   - Remove the generic failure checks from `_pytest`, `_lint`, `_command` and `_transcript`, and remove `_DIFF_FAILED`.
   - Keep the checks only the kind knows: `_PY_FAILING`, `_PY_FAILED`, the pytest sections, `_LINT_DIAGNOSTIC`, `_LINT_FAILED`, the failing verdicts and the failing result records.

6. Fix the lost result lines.
   - `_transcript`: add both `failed` and `result or last` at `OUTCOME` when they exist (`Keep.add` already ignores a repeated line). Keep a line at `FAILING` when `_TRANSCRIPT_MATCH` finds it or `_FAILING` matches one of its parts, so a `Traceback` line is still shown.
   - `_review`: add both `failed` and `stated` at `OUTCOME`.
   - `_lint`: remember the last result line that is not a `[*]` or `No fixes available` hint, and add it at `OUTCOME` together with `last`.

7. In `test_summarize_never_pass.py`, keep the existing cases and add a matrix.
   - Define one passing sample for each kind except prompt. Assert that the sample names plus `prompt` equal `set(KINDS)`, and that each sample alone is `pass`.
   - Put each of these both before and after every sample and assert the result is `fail` or `error`: `Traceback (most recent call last):`, `error: boom`, `50%\rerror: boom`, a coloured `FAILED a`, and `b"x" * 300_000 + b"\rerror: boom\n"`. The transcript sample with the last shape after it is F2.7.
   - Add `command` cases for `Errors: 3` and `a.c:3:5: error: x`.
   - Add cases that must stay `pass`: a diff holding `+error: boom` and a file named `ERROR.md`; a JSON event whose text says `3 failed` before a passing JSON result; a passing review with a minor finding line that says `3 failed`.

8. Update the other tests.
   - `test_summarize_transcript.py`: the existing fixture has the plain line `the test FAIL-ed`, so its result becomes `fail`; its kept-lines assertion stays the same. Add the F2.8 case (40 filler lines, `{"type":"result","subtype":"success"}`, `error: boom`, 40 filler lines) and assert both middle lines are kept.
   - `test_summarize_lint.py`: add 5,000 diagnostics followed by `Found 5000 errors.` and a `[*]` fixable line, and assert both closing lines are kept.
   - `test_summarize_review.py`: add an over-cap report with `Verdict: pass` and a blocking finding, and assert both lines are kept.
   - `test_summarize_pytest.py`: add lint, diff and transcript shapes to `SHAPES`, using lines of about 60 bytes.

9. Run `uv run pytest tests/evidence -q -p no:cacheprovider` and `uv run ruff check src/superclaude/cli/evidence tests/evidence`. Rewrite `./artifacts/t5-memory.md` with the new peak for every shape. If any shape exceeds 65536 KiB, stop and report.

10. Accept these two costs and state each in a one-line code comment. A plain-text failure line anywhere in a transcript or review blocks `pass`, even if the run recovered. A diff with one line over 200,000 bytes is `error` at exit zero. Both err toward "not pass", and the raw copy stays cited. I ran nothing; the code above is traced by reading only.
differs-by: Whether `pass` is possible is decided by one shared reader that every kind must read through. It records failing text and unread bytes itself, so a kind can add a failure or withhold success but can never skip or clear these checks.
