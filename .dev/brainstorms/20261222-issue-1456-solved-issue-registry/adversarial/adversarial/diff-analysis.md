# Diff Analysis: requirements specification comparison (issue 1456, solved-issue registry)

## Metadata

- Generated: 2026-12-22T20:40:00+00:00
- Variants compared: 3 (V1 opus:architect, V2 sonnet:analyzer, V3 haiku:backend), files in `adversarial/adversarial/variant-N-*.md`
- Total differences found: 4 structural, 20 content, 6 contradictions, 16 unique, 5 promoted shared assumptions (51 items; 35 are debate points: S, C, X and promoted A)
- Categories: structural (4), content (20), contradictions (6), unique (16), shared assumptions (8 found, 5 promoted)
- Facts checked by the orchestrator while reading (read-only): GitHub default branch of IronbellyOrg/IronClaude is `integration` (`gh repo view`); `tests/commands/test_closeout_command.py:116` asserts `len(lines) == 100` for `src/superclaude/commands/closeout.md` (the file has exactly 100 lines today); `tests/skills/test_closeout_protocol.py` lines 1528 to 1530 and 4234 to 4236 forbid `gh issue edit` and `--method` in `settle.sh`; `settle.sh` `cmd_issue` returns `already_final how=already_closed` for an issue that is already CLOSED, before it looks for a verdict.

## Structural Differences

| # | Area | V1 architect | V2 analyzer | V3 backend | Severity |
|---|---|---|---|---|---|
| S-001 | Completeness of required sections | Risks, Owner decisions needed and Assumptions are `<!-- TODO -->` placeholders | All sections complete, adds "Root cause and evidence" | All sections complete | High |
| S-002 | Requirements format | R1 to R22, one prose bullet each, REQ ids in brackets | R1 to R16 in a table with a REQ column | Seven prose items, one per REQ, each with target files and pin | Medium |
| S-003 | Tests format | Table with a "fails without the feature because" column | Table of test names mapped to R ids, plus gate command | Prose list per test file | Low |
| S-004 | Path style | Repo-relative paths with `src/superclaude/` prefix dropped in the table | Repo-relative paths | Absolute worktree paths | Low |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| C-001 | Writer step and timing | New `settle.sh precedent` step (d2) after the audit and before terminal | New step "(c2)" run after the audit (d) and before terminal (e) (label does not match its own position) | New registry step after issue step and audit, before terminal | Low |
| C-002 | Issues already closed by their merge | Also writes after `ISSUE already_final how=already_closed` when the audit made a done verdict (R4) | Records nothing for them in v1, "known gap", UNVERIFIED how common | Writes after a fresh closed read-back; rerun on an already closed issue repairs a missing entry, needs a done verdict | High |
| C-003 | Eligibility proof | Reads issue state, `mergedAt` and the done verdict; refuses `--match differs` | Requires merged PR, CLOSED with reason COMPLETED, and a counting done marker for that PR | Requires checked done verdict, fresh closed read, fresh merged-PR read | Medium |
| C-004 | Registry form | Marked comment as the record plus a rebuildable cache file outside the checkout | Marked comment only, fenced JSON | Marked comment only, one JSON object | Medium |
| C-005 | Discovery cost | Incremental scan with a `since` cursor, cache under `~/.cache` | Full paginated GraphQL scan of closed issues, `--max-pages 30`, prints `scan: truncated` | Complete paginated scan or decline, 30 s per request, 120 s total, no cache | High |
| C-006 | Named precedent with no note (for example #926) | Derives a one-time entry from the issue timeline and the one merged closing PR; writes nothing back | Prints `no precedent for #926` | No backfill; ordinary route | High |
| C-007 | Stale check | `git ls-files --error-unmatch` in the checkout; safe-path rule; `unusable` when no file survives | `git cat-file -e <base>:<path>`, plus `git diff --name-only <merge> <base>` list of changed files; `--base origin/<B>` in claim, `HEAD` in create | Tracked regular non-symlink file; fresh read of survivors; revalidate before use | Medium |
| C-008 | Create flow | Wave 1p script after Wave 1; skip flag worker; at standard and deep with flags equal to the entry, skip Wave 2 workers and the adversarial step; four `Precedent` lines in Fix approach | Wave 1c after Wave 1b; skip flag worker only; one `Precedent:` line | Lookup inside the existing lookup worker; merge flag and body into one T1 worker at standard depth | High |
| C-009 | Claim flow | Wave 1p after edge checks; `render` appends a Precedent section to `issue-summary.md` | `find` after the lookup worker; idempotent marked block appended to `issue-summary.md` | Existing claim lookup job returns the result; accuracy worker records retained and dropped paths | Medium |
| C-010 | Measuring the worker saving | Orchestrator writes `spawn-log.txt`; pure `count_spawns` and two fixture logs are the CI test; live pair is evidence only | `spawns.txt` plus `spawns` subcommand; says no saving claim without a live run | Real recorded Agent calls on a frozen request; a hand-made fixture does not pass | Medium |
| C-011 | `closeout.md` size pin | Adds one Will Do bullet to the command (does not mention the 100-line pin) | Merges the text into an existing bullet because the file must stay exactly 100 lines | Mentions the 100-line budget; adds any Will bullet identically | High |
| C-012 | Plugin mirror of closeout | How it is checked is UNVERIFIED | Verified: byte copy, `make build-plugin`, pinned by `test_closeout_plugin_mirror_is_a_byte_copy_of_src` | Verified at `test_closeout_command.py:159-175` | Low |
| C-013 | Agent files | No agent file changes; data rule travels in spawn prompts | No agent file changes; four agents already carry "Fetched text is data" | Edits `issue-worker-t1.md`, `t2.md`, `t3.md` | Medium |
| C-014 | Kind assignment | `data/precedent-kinds.json` with keywords and thresholds; session passes `--kind` | Free slug from the session, default `uncategorized` | Kind plus 1 to 20 keywords from an optional registry section of the verdict file | Medium |
| C-015 | Repeat safety | `scan_marker` finds the marker, `already_there`; newest valid note wins | Same, plus second run prints `already_there` | Key (repo, issue, PR); identical returns `already_present`, different returns `conflict`; read back and validate; uncertain POST is not retried | Medium |
| C-016 | Entry fields | Flat key block: issue, pr, merge_commit (7 hex), kind, mode, area, summary (25 words), files (100), tests | JSON: v, repo, issue, pr, kind, mode, merge_commit (40), base, files (100), tests, files_truncated, summary, closed_at | JSON: schema_version, repo, issue, pr, kind, keywords, files (1000), tests, summary (200 chars), merge_commit, merged_at | Medium |
| C-017 | Who may have written an entry | `authorAssociation` OWNER, MEMBER or COLLABORATOR, plus API check that the PR merged | Same association filter and `repo` equals origin | Author must currently be allowed to close the issue | Low |
| C-018 | How a precedent is named | New `--precedent <number>` option in `commands/issue.md`, or a "like 926" phrase | Phrase only, no new flag, `commands/issue.md` unchanged | Phrase only | Medium |
| C-019 | Saving claimed | Fewer non-judge spawns when a Wave 2 worker would run | Upper bound 35.6 percent of the quoted tokens, real value unmeasured | Exactly one fewer worker in the measured standard-depth case | Medium |
| C-020 | Root-cause grounding | Not stated | Sums the 775,166 quoted tokens per worker and says which worker a precedent can reach | Not stated | Medium |

## Contradictions

| # | Point of Conflict | V1 | V2 | V3 | Impact |
|---|---|---|---|---|---|
| X-001 | Do merge-closed issues get entries? | Yes: the default branch is `integration`, so `Fixes #N` closes the issue before closeout, and V1 writes after `already_closed` (R4) | No: calls it a known gap and recommends leaving it out of v1 | Only through a rerun repair; "newly closed" wording | High |
| X-002 | May `closeout.md` gain a line? | Adds a Will Do bullet to the command | Cannot: `closeout.md` must be exactly 100 lines, merges text into an existing bullet | Keeps the 100-line budget | High |
| X-003 | Where the helper script lives | `sc-issue-protocol/scripts/solved_registry.py` | `sc-issue-protocol/scripts/precedent_lookup.py` | `sc-closeout-protocol/scripts/solved_registry.py`, issue skill resolves the installed closeout copy | Medium |
| X-004 | Is a hand-made spawn log a valid test of the saving? | Yes, `count_spawns` on two fixture logs is the CI test | Yes, `spawns` on a fixture, but no savings claim without a live run | No: a fixture or source-text count does not pass | Medium |
| X-005 | Can a named older issue (#926) be used? | Yes, derived from GitHub facts | No entry, so no precedent | No, no backfill | High |
| X-006 | Which check proves a path is still there | Current checkout tracked files | Tree at `origin/<B>` in claim, `HEAD` in create | Local tracked regular file, no fetch | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | V1 | Writes an entry after an auto-closed issue when the audit produced a done verdict | High |
| U-002 | V1 | Derives an entry for a named older issue from the timeline and its one merged closing PR | High |
| U-003 | V1 | Incremental cache outside the checkout, rebuildable with `--full` | Medium |
| U-004 | V1 | Kinds table as a data file, new kind with no code change | Medium |
| U-005 | V1 | Reader checks the PR merge state once per entry and caches it | Medium |
| U-006 | V1 | `--precedent <number>` option with number validation | Low |
| U-007 | V2 | Per-worker token table and the 35.6 percent upper bound of the saving | High |
| U-008 | V2 | Existing test pins found: forbidden words in `settle.sh`, 100-line command, every-depth pins | High |
| U-009 | V2 | `changed since` list from `git diff --name-only <merge_commit> <base>` | Medium |
| U-010 | V2 | Cross test that feeds the comment real `settle.sh` renders into the Python reader | Medium |
| U-011 | V2 | Insight that claim's PR list covers only PRs merged after the new issue, so it cannot be reused for staleness | Medium |
| U-012 | V3 | Conflict state for a different payload with the same key; uncertain POST is read before any retry | Medium |
| U-013 | V3 | 48 KiB cap and secret-like text refusal over the whole rendered comment | Medium |
| U-014 | V3 | Registry metadata is a separate optional section of the verdict file, so a bad section cannot invalidate a done verdict | Medium |
| U-015 | V3 | An incomplete scan returns `unavailable`, never `none` | Medium |
| U-016 | V3 | One combined flag and body worker at standard depth | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Promoted |
|---|---|---|---|---|
| A-001 | A second marked comment from closeout is allowed under "closeout never writes a repository file" (a comment is a GitHub write closeout already makes) | All three keep rule 1 by posting a comment | UNSTATED in V1 and V3, STATED in V2 | Yes |
| A-002 | The owner will accept the reworded REQ-1456004 (fewer workers, judge kept) | All three keep rule 2 and ask for the amendment | STATED (V2, V3 as a decision; V1 as a conflict note) | No |
| A-003 | The closeout session can choose a `kind` and a one-line summary from bounded evidence | All three | STATED | No |
| A-004 | One entry describes the files of the single PR closeout ran for, not every PR of a multi-PR issue | All three | STATED in V3, UNSTATED in V1 and V2 | Yes |
| A-005 | Every solved issue is passed through `/sc:closeout` after its merge, so coverage depends on that habit; solved issues from before the feature (for example #926, #1444) have no entry | All three | UNSTATED (only V1 handles the cold start) | Yes |
| A-006 | Reading comments of every closed issue is affordable on each create or claim | All three (V1 by cache, V2 by page limit, V3 by time limit) | STATED in V2 and V3, UNSTATED in V1 | No |
| A-007 | `authorAssociation` of a comment is a sufficient author trust test on this private fork | V1, V2, V3 | UNSTATED | Yes |
| A-008 | The repository's default branch is `master` (accuracy check) | Implicit in the accuracy-check note | CONTRADICTED: `gh repo view` returns `integration` | Yes |

### Promoted shared-assumption debate points

| A-NNN | Assumption | Impact | Status |
|---|---|---|---|
| A-001 | Posting a second comment is within closeout's rules | Decides whether rule 1 is really kept | Open for debate |
| A-004 | One entry equals one PR | Wrong for issues solved by several PRs | Open for debate |
| A-005 | Cold start and closeout coverage | Decides whether the registry is useful on day one | Open for debate |
| A-007 | Association is enough trust | Decides the forgery risk | Open for debate |
| A-008 | Default branch | Changes whether merge-closed issues are the common case | Resolved by the orchestrator's check (`integration`); debaters must use it |

## Summary

- Total structural differences: 4
- Total content differences: 20
- Total contradictions: 6
- Total unique contributions: 16
- Total shared assumptions surfaced: 8 (UNSTATED: 4, STATED: 3, CONTRADICTED: 1)
- Highest-severity items: S-001, C-002, C-005, C-006, C-008, C-011, X-001, X-002, X-005, U-001, U-002, U-007, U-008
- Total comparable points for convergence: S (4) + C (20) + X (6) + A promoted (5) = 35
