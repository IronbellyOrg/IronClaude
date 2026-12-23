# Task 5: peak memory of the summarizers on 50 MB logs

Measured 2026-12-23, one fresh process per shape (`VmHWM` of `/proc/self/status`).
Bound: 65536 KiB (64 MiB).

## Shapes in the test suite

`tests/evidence/test_summarize_pytest.py::test_fifty_megabytes_stay_within_64_mib`

| Shape | Kind | Peak KiB |
|---|---|---|
| verbose-pytest | pytest | 46256 |
| every-line-fails | command | 47128 |
| one-line | command | 47292 |
| review | review | 47224 |
| blank-slot | prompt | 46576 |
| lint | lint | 46788 |
| diff | diff | 46548 |
| transcript | transcript | 46160 |

## Very short lines, measured once outside the suite

50 MB of `x` plus a line feed (26 million lines), which makes the line-number sets largest.
Measured before the last repair, which changed how lint pairs two lines.

| Kind | Peak KiB | Seconds |
|---|---|---|
| command | 48412 | 77 |
| review | 49572 | 85 |
| pytest | 48380 | 105 |

All peaks are within the bound.
