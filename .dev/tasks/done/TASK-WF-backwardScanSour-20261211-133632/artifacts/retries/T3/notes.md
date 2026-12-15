f5ce056795f9ac8610aaf33f32767fad1b986520
F1.1 note (wording): grep of TRANSCRIPT_TAIL in tests also finds uses meaning "just over the threshold" or "old window as the cap"; the threshold meaning holds. Cleared, no edit.
F1.2 note (perf): one line longer than the cap is concatenated up to 32 times in _read_backward (carry = block + carry); bounded by the 32 MiB cap; Task 6 measures wall time. Cleared, no edit.
