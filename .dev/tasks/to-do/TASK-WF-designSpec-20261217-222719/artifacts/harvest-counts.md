# Harvest counts, study owner30-s1 (Task 15)

Numbers and rule ids only. No case text. Source of the numbers: the coordinator's relay of the harvest and `eval select` run of 2026-12-18 03:40 UTC from this worktree (this worker cannot run them). The files were not read by this worker.

## Harvest

| Item | Count |
|---|---|
| S1 session files read | 1920 |
| S1 files unreadable | 0 |
| S1 candidates | 394 |
| S4 owner comments read | 5680 |
| S4 candidates | 252 |
| S2 pointers (index only) | 1 |
| S3 pointers (index only) | 50 |
| **E, eligible after every exclusion** | **16** |

## Excluded, by rule id

| Rule | Count |
|---|---|
| DUP (collapsed to the earliest ask) | 145 |
| E1 | 134 |
| E2 | 85 |
| E3 | 157 |
| E4 | not in the relayed list |
| E5 | 5 |
| E6 | not in the relayed list |
| E7 | not in the relayed list |
| E8 | not in the relayed list |
| E9 | 13 |
| E10 | 6 |
| E11 | not in the relayed list |
| E12 | not in the relayed list |
| E13 | 85 |

"Not in the relayed list" means the relay named no count for that rule; it is probably 0 but is not confirmed. Read `excluded.jsonl` to confirm before the counts are quoted anywhere.

## Select

| Item | Count |
|---|---|
| E | 16 |
| Drawn (quota-satisfying draw) | 10 |
| Skipped for a quota | 6 |
| Eligible decisions beyond the drawn 30 | 0 |
| Multi-option floor reached | 6 of 10 |
| Override floor reached | 1 of 6 |

## Stop rule

E is 16, below 30, and the draw is 10, below 30. Both commands printed the FR-A-026 stop: only 10 cases satisfy the quotas. No quota was relaxed and nothing was padded. Task 15 ends here with one `DECISION NEEDED:` line, and no later task starts. The beyond-the-30 reserve needed by Tasks 16 and 18 (3 development cases, 5 real-case probes, 6 replacements, 14 in all) does not exist.

## Files (private root, outside every git checkout)

- ~/.local/share/superclaude/decide-eval/owner30-s1/pool.jsonl
- ~/.local/share/superclaude/decide-eval/owner30-s1/excluded.jsonl
- ~/.local/share/superclaude/decide-eval/owner30-s1/selection.json
