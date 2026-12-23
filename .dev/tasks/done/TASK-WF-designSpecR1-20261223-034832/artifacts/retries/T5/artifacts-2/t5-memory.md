# Task 5: measured memory peak of the summarizers

Test: `tests/evidence/test_summarize_pytest.py::test_fifty_megabytes_stay_within_64_mib`
(one fresh process per input shape; peak is `VmHWM` from `/proc/self/status`).
Input: a generated raw log of just over 50 MB. Bound: 65536 KiB (64 MiB). Python 3.11.15, Linux.

| Input shape | Kind | Peak (KiB) |
|---|---|---|
| verbose pytest passes | pytest | 48016 |
| every line is an error | command | 47820 |
| one single line | command | 48156 |
| every line is a finding | review | 47892 |
| one saved-prompt slot of nothing but blank lines | prompt | 48460 |

A process that only imports the module peaks at 48052 KiB, so summarizing adds no measurable
memory. Nearly all of the peak is the import of the `superclaude` package itself; the margin
under the bound is about 17 MB.

The blank-line prompt shape peaked at 145580 KiB (over the bound) with the earlier code that held
every pending blank line; the slot now hashes them as they come and holds at most 1003.
