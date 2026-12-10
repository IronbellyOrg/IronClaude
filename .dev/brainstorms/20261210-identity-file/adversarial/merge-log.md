# Merge log (Step 5): applying refactor-plan.md to variant 2

Base: `variant-2-sonnet-analyzer.md` (V2). Output: `merged-output.md`. "Applied" means the plan row is in the merged file as written unless the last column says otherwise.

## Section A

| Plan | Applied | Where in merged-output.md | Changed from the plan, and why |
|---|---|---|---|
| A1 file `.github/branch-roles.conf`, `[roles]`, four keys, read command | yes | section 1 (Path, file text, HANDOFF line) | none. The header comment is mine (plan asks for "its header comment" without text) |
| A2 no-file sentence, pr-submit `--base`, origin/HEAD is master | yes | section 1 (exact rule; next paragraph), section 8 Q2 | V1's parenthesis placed right after "when there is no file", which is where the plan's own text puts the pr-submit exception. Grep result added: `scripts/` and `src/superclaude/cli/pr_submit` have no hit for `defaultBranchRef` or `--base`; the rest of the skill is still UNVERIFIED |
| A3 one reader function, call time not import time | yes | section 1 (Python reader); section 2a | module path `src/superclaude/cli/branch_roles.py` taken from V1 and V3 (plan says "one package module"); `scripts/` importing the package is UNVERIFIED for the two scripts that need it (four other scripts do, checked) |
| A4 hook floor, `identity-floor` tag, T2 and T4, version bump and re-pin | yes | section 2a (hook exception), section 4 (1c), section 5 (T2, T4), section 8 Q5 | none. Lines 2, 1022, 1386 and 1151-1152 re-read and matched |
| A5 T1 per-file counts, stale-row check, one-word reason, scan scope, about 35 rows | yes | section 5 (T1), section 4 (slices 2 to 5 table) | I derived the 35 as 8 code, 8 text, 14 live docs, 5 GitHub-read (R2-V2 P-A numbers, rechecked against `inventory.tsv`: 44 non-test non-mirror rows minus 9 dated) |
| A6 covers for workflows and floors, equals for ruleset files | yes | section 2d, section 5 (T2) | none. The rename-PR CI claim stays UNVERIFIED (section 9) |
| A7 conf file is the reference page, one pointer line in `branch-protection.md`, "generated" changed on purpose | yes | section 2c, section 8 Q4 | none |
| A8 slice 1 as one issue, three PRs 1a, 1b, 1c; staging after 1c plus install | yes | section 4 | file lists built from the slice column of `inventory.tsv`: 1a 0 rows, 1b 17, 1c 13 (30 total, matches). New files listed separately. T2 split over 1b and 1c is my placement (the plan names no PR for it) |
| A9 rename rollout, prose, no names | yes | section 6 | none |
| A10 read contract, five cases | yes | section 1 (table) | none |
| A11 rename drill in T3 | yes | section 5 (T3) | T3 also requires `daily` differs from `release` (V2) with a note that a one-branch repo may share a value, so it does not contradict the Coder file |
| A12 `merge-gate.md:5` early in the text slice | yes | section 4 (slice 3 row) | none. Line 5 re-read and matched |
| A13 V2's five holes as the acceptance check, census corrections | yes | section 4 (holes table), section 3 | counts re-derived from `inventory.tsv` with awk: 92 real (a 11, a-test 44, b 9, c 23, d 5), 59 and 65, 4 mirrors, 12 promotion; all match the plan |
| A14 staging ruleset copy, A-003, Coder 3-line file by a separate PR | yes | section 2d, section 8 Q1 and Q3 | Q1 spells out that both existing rulesets hold `deletion`, `non_fast_forward`, `pull_request` (read with `jq`) |

## Section B (weaknesses of the base)

| Item | Applied | Where |
|---|---|---|
| no version bump or sha re-pin | yes (A4) | sections 2a, 4 (1c) |
| path-only `ALLOWED` list | yes (A5) | section 5 (T1) |
| no stale-row check, no rename rollout | yes (A5, A9) | sections 5, 6 |
| scans `tests/` through the baseline | yes (A5) | section 5 (T1 scope) |
| one big slice 1b | yes (A8) | section 4 |

## Section C (not made)

| Item | Respected | Where |
|---|---|---|
| V1's union in hooks | yes | section 7 |
| V1's markers, `tests/` scan, slice 5 | yes | section 7; the `inventory.tsv` slice 5 column (32 rows) is shown in section 4 as "not scheduled", since the column is data, not work |
| V3's role table, 10-case table, `vcs.py` file read, `.ini`, "no default anywhere" | yes | section 7 |
| generating workflows or rulesets, generated page, env var, per-role file, patterns, release lines | yes | section 7 |

## Other changes by the merge executor

- Slice 2: the plan says nothing about `issue_watch/defaults.py`; the debate settled it as a pinned literal (K-3), so slice 2 converts only `reflect/config.py`. The inventory slice column counts both (2 rows).
- Slice 4: `release-procedure.md` and `test_release_procedure.py` are left to the release piece (V2, V3 agree); three history-looking docs raised as open question 8, which is not in the plan.
- Section 7 also lists V1 and V3 items not in plan section C (fill at install, shipping the file, failing closed in hooks, reading the file from the release branch) because the task asked for all three variants.
- No em or en dashes; no model set; nothing posted; no commit.
