# Task 5: peak memory of the summarizers on 50 MB logs

Measured 2026-12-23 by `tests/evidence/test_summarize_pytest.py::test_fifty_megabytes_stay_within_64_mib`
(a fresh process per shape, `VmHWM` of `/proc/self/status`). Bound: 65536 KiB.

| Shape | Kind | Peak KiB |
|---|---|---|
| verbose-pytest | pytest | 46564 |
| every-line-fails | command | 46896 |
| one-line | command | 46856 |
| review | review | 46664 |
| blank-slot | prompt | 46424 |
| lint | lint | 46876 |
| diff | diff | 46664 |
| transcript | transcript | 46648 |

All eight shapes are within the bound.
