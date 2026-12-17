# Tasklist: /sc:tally (executed)

| Task | Spec | Status | Completion note |
|------|------|--------|-----------------|
| T1 | R1 | done | `count_levels` and `order` in `src/superclaude/cli/tally.py`. |
| T2 | R1 | done | Deviation (Necessary deviation): ties are not ordered by name. `sorted()` is not stable on ties, see the comment at `src/superclaude/cli/tally.py:24`, so ties stay in first-seen order. |
| T3 | R2 | done | Missing file prints the stderr message and nothing on stdout. |
| T4 | R3 | done | Non-matching lines are counted, `skipped: N` is printed last. |
| T5 | R4 | done | `src/superclaude/commands/sc/tally.md` added. |
| T6 | R5 | done | Only `argparse`, `json`, `re`, `sys`, `collections` are imported. |
| T7 | Decision 3 | done | `--json` flag added. |
