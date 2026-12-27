# Task 7 notes

judge.py changed twice in this task. `_limits` writes the three limit reasons out in full (same behaviour). `judge` now raises ValueError on a reason outside REASONS, so an unlisted reason is caught when the program runs, not by reading the source. Lines: 641 of 660.
