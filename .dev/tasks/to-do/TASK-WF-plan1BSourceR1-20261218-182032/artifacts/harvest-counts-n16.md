# Harvest counts at n = 16 (Task 10, 2026-12-18)

Numbers and rule ids only. No case text, no case ids, no references.

Commands run from the worktree root:

- Copied the earlier quota-draw `selection.json` to `selection-quota-draw.json` in the private study root (private root `~/.local/share/superclaude/decide-eval/owner30-s1/`, outside every git checkout).
- `uv run superclaude review decide eval select --pool ~/.local/share/superclaude/decide-eval/owner30-s1/pool.jsonl --n 16` printed `chosen=16; relaxed=["Q-WEEK-MAX"]` and exited 0.

## Eligible set

| Item | Value |
|---|---|
| `pool.jsonl` rows (E) | 16 |
| Sources | S1 15, S4 1 |
| Chosen | 16 |
| `relaxed` | `["Q-WEEK-MAX"]` (equals this list exactly) |
| `tail` | 0 |
| Beyond the drawn set (`beyond_drawn`) | 0 |

## Strata of the 16 chosen cases

| Stratum | Count |
|---|---|
| Binary (2 options) | 6 |
| Three or more options | 10 |
| Override cases | 2 |
| ISO week 2026-W45 | 1 |
| ISO week 2026-W46 | 10 |
| ISO week 2026-W47 | 3 |
| ISO week 2026-W49 | 2 |

## Excluded rows by rule (`excluded.jsonl`, 630 rows)

Each row has a recorded `rule` (the rule counted as its reason) and a list `rules` of every rule that hit it.

| Rule | Rows where it is the recorded `rule` | Rows where it is among all rules that hit |
|---|---|---|
| DUP | 145 | 145 |
| E1 | 134 | 134 |
| E2 | 85 | 92 |
| E3 | 157 | 444 |
| E4 | 0 | 94 |
| E5 | 5 | 7 |
| E6 | 0 | 5 |
| E7 | 0 | 2 |
| E8 | 0 | 0 |
| E9 | 13 | 74 |
| E10 | 6 | 30 |
| E11 | 0 | 0 |
| E12 | 0 | 0 |
| E13 | 85 | 97 |

The recorded-rule column sums to 630 (145 + 134 + 85 + 157 + 5 + 13 + 6 + 85). The last column counts a row once for each rule that hit it, so it sums to more.
