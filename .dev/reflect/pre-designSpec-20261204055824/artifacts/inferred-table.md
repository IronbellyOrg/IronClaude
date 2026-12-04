## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Rename `_read_prompts` to `read_prompts` (public); update its two callers in the same file | source.md:57 | task 1 (1.00) |
| INF-002 | Implemented by splitting the already validated string; no new regex. | source.md:58 | task 2 (0.71) |
| INF-003 | the `Stage:` and `Level:` values of a `next-steps.md` text (level through `normalize_level`), `None` when a line is absent. | source.md:59 | task 3 (1.00) |
| INF-004 | holds the logic as pure functions that take paths and return a plain dict | source.md:34 | none (best task 4, 0.56) |
| INF-005 | One new Click command, `pending-list`, is registered in `cli.py` beside `claim-status` and `handoff-show` | source.md:34 | task 6 (0.67) |
| INF-006 | required; the coordinator's approvals directory (must already exist) | source.md:67 | none (best task 5, 0.25) |
| INF-007 | one JSON object, `sort_keys`, no issue text, no file bodies | source.md:76 | task 6 (0.71) |
| INF-008 | Each is a candidate for the existing adoption steps. It is data, not authorization | source.md:97 | none (best task 9, 0.33) |
| INF-009 | both `issue-summary.md` and `next-steps.md` exist as regular files | source.md:98 | task 4 (1.00) |
| INF-010 | Closed `word` set: `level-unknown`, `level-conflict`, `launch-prompt-invalid`, `stage-no-brief` | source.md:99 | task 4 (0.71) |
| INF-011 | `copies` is the number of worktrees holding that same (issue, kind) | source.md:100 | task 5 (1.00) |
| INF-012 | with `--all` they are listed in an `adopted` array with the row state, `updated_at` and the entry's `claimed_at` | source.md:101 | task 4 (0.70) |
| INF-013 | `0` for a successful read (even when `report` is non-empty), `1` for `refused:<reason>` | source.md:104 | task 6 (0.89) |
| INF-014 | exist as real directories (lstat; symlink or missing is a refusal) | source.md:108 | task 5 (0.86) |
| INF-015 | Entries in any other state are not listed | source.md:109 | task 4 (1.00) |
| INF-016 | For each claimed entry resolve `(level, stage, source)` in the contract's order | source.md:110 | task 4 (0.89) |
| INF-017 | `row-invalid` is `adoption-row-invalid` (never read as absent) | source.md:115 | task 4 (0.80) |
| INF-018 | at most 500 names per `.dev/issues` folder | source.md:116 | task 5 (0.83) |
| INF-019 | Repeated wakes: the command keeps no state. | source.md:119 | none (best task 1, 0.20) |
| INF-020 | Verified by a test that runs the command with `subprocess`, `socket` and file-write functions patched to fail | source.md:131 | none (best task 4, 0.40) |
| INF-021 | A worktree outside it, a symlinked child or a symlink anywhere on the path is never listed. | source.md:132 | task 5 (1.00) |
| INF-022 | No file bodies or issue text in output | source.md:133 | task 5 (0.80) |
| INF-023 | Foreign or unclaimed issue numbers in worktrees are ignored | source.md:134 | task 5 (0.67) |
| INF-024 | once per wake, before the per-issue steps, run `superclaude issue-pipeline pending-list | source.md:142 | task 7 (1.00) |
| INF-025 | noticed through the `/sc:sweep` report it already reads, WC-16 | source.md:144 | task 8 (1.00) |
| INF-026 | keep the closed result format, the rename-to-done rules and the presence-not-time rule as they stand | source.md:147 | task 8 (0.90) |
| INF-027 | with the empty acceptance table of section 10 | source.md:148 | task 9 (0.80) |
| INF-028 | no change, except that if its scaffolding names a discovery step, add one line pointing to `pending-list` as the existing read | source.md:149 | none (best task 7, 0.58) |
| INF-029 | no longer occurs in the contract | source.md:157 | none (best task 1, 0.33) |
| INF-030 | assert `pending-list` appears in `issue-pipeline --help` (extend the existing group test) | source.md:156 | none (best task 6, 0.56) |
| INF-031 | then `make lint`, `make sync-dev`, `make verify-sync` | source.md:160 | task 9 (1.00) |
| INF-032 | Do not mark a row met without its evidence; a missing row stays `Not observed`. | source.md:176 | task 9 (0.62) |
| INF-033 | if no scheduled wake exists, the record states that the wake was started by hand | source.md:176 | task 9 (0.88) |
| INF-034 | a `report` row is told to the owner and starts nothing | source.md:143 | task 7 (1.00) |
| INF-035 | Leave WC-16 and WC-19 untouched: they describe what the sweep does, which is correct. | source.md:146 | task 7 (0.62) |
| INF-036 | no write, no lock, no rename, no `subprocess`, no network, no GitHub or ClickUp call | source.md:131 | none (best task 4, 0.50) |
| INF-037 | a value above 1 means the coordinator must report and act on none of them | source.md:100 | none (best task 4, 0.50) |
| INF-038 | older schema-1 and schema-2 stores read without writing (file bytes and mtime unchanged) | source.md:155 | task 4 (0.70) |
| INF-039 | `result.done` and `stage.done` never appear. | source.md:100 | task 5 (0.75) |

Dropped at emission (quote not found in the spec): INF-040.
