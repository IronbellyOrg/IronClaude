# Task 5: peak memory of the summarizers

Limit: 65536 KiB (64 MiB). Peak is `VmHWM` of a fresh Python process that imports the
module and summarizes one generated raw file with exit code 1. Measured 2026-12-23 on
the code of this attempt.

## Shapes in the suite (50 MB each)

Command: `uv run pytest tests/evidence/test_summarize_pytest.py -k fifty -s`

| Shape | Kind | Peak KiB |
|---|---|---|
| verbose-pytest | pytest | 46280 |
| every-line-fails | command | 47188 |
| one-line | command | 46892 |
| review | review | 46932 |
| blank-slot | prompt | 46368 |
| lint | lint | 46592 |
| diff | diff | 46552 |
| transcript | transcript | 46132 |

## Outside the suite: 50 MB of `x` lines (about 26 million lines)

52,428,800 bytes of `x` followed by a line feed, repeated; measured once with a
throwaway script.

| Kind | Peak KiB | Wall time |
|---|---|---|
| command | 46256 | 84 s |
| review | 49796 | 90 s |
| pytest | 46272 | 94 s |
| lint | 49468 | 126 s |

Every peak is under the limit; the highest is 49796 KiB. The wall times are the cost of
matching each line in pure Python; no time limit is set by the plan.
